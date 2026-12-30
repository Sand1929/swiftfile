"""Tests for TaxPack v2 guided interview condition evaluation, planning, and auto-activation."""

from __future__ import annotations

from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest

from swiftfile.flow.audit import audit_taxpack_interview
from swiftfile.flow.interview import build_interview_plan
from swiftfile.model import (
    W2,
    Address,
    Box12Entry,
    CapitalAssetLot,
    Dependent,
    Filer,
    FilingStatus,
    Form1098T,
    Form1099B,
    Form1099DIV,
    ResidencyStatus,
    StateResidency,
    TaxReturnInput,
    Tin,
    TinType,
    W2StateRow,
    dollars,
)
from swiftfile.pipeline import evaluate_return
from swiftfile.rpc.server import SwiftFileRpcServer
from swiftfile.storage import open_encrypted_return, save_encrypted_return
from swiftfile.taxpack import InterviewArtifact, TaxPackRepository


def _single_w2_model(
    *,
    state: str = "CA",
    withheld_dollars: str = "12000",
    dob: date = date(1990, 5, 10),
    box12_items: tuple[Box12Entry, ...] = (),
    box13_retirement_plan: bool = False,
    dependents: tuple[Dependent, ...] = (),
    form1098_ts: tuple[Form1098T, ...] = (),
    interview_answers: dict | None = None,
    manual_facts: dict | None = None,
    topic_states: dict | None = None,
) -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=dob,
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        address=Address(
            line1="123 Market St", city="San Francisco", state=state, postal_code="94105"
        ),
        dependents=dependents,
        state_residencies=(StateResidency(state=state, status=ResidencyStatus.FULL_YEAR),),
        w2s=(
            W2(
                id="w2_1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("65000"),
                box2_federal_income_tax_withheld=dollars(withheld_dollars),
                box12_items=box12_items,
                box13_retirement_plan=box13_retirement_plan,
                state_rows=(
                    W2StateRow(
                        state=state,
                        box16_state_wages=dollars("65000"),
                        box17_state_income_tax=dollars("3000"),
                    ),
                ),
            ),
        ),
        form1098_ts=form1098_ts,
        interview_answers=interview_answers or {},
        manual_facts=manual_facts or {},
        topic_states=topic_states or {},
    )


def test_all_bundled_taxpacks_ship_valid_v2_interviews() -> None:
    repo = TaxPackRepository()
    expected_topics = {
        "federal": 18,
        "ca": 7,
        "ny": 8,
        "ma": 7,
        "md": 5,
        "va": 5,
    }
    for jur, min_topics in expected_topics.items():
        pack = repo.load(jur, 2025)
        assert pack.interview is not None
        assert pack.interview.schema_version == 2
        assert len(pack.interview.essentials) >= 2
        assert len(pack.interview.categories) >= 2
        assert len(pack.interview.topics) == min_topics


def test_ira_topic_auto_activates_schedule1_and_keeps_answered_fields_mounted() -> None:
    repo = TaxPackRepository()

    # Step 0: Initially only the screener step is visible inside ira_contributions
    base = _single_w2_model()
    ev0 = evaluate_return(base, repo)
    plan0 = build_interview_plan(
        base, ev0.federal, taxpack=ev0.packs["federal"], compiled_inputs=ev0.compiled_inputs["federal"]
    )
    ira0 = next(t for t in plan0.topics if t.id == "ira_contributions")
    assert [s.id for s in ira0.steps] == ["ira_screener"]
    assert ira0.status == "not_started"

    # Step 1: User selects "traditional" and enters $7,000 — WITHOUT touching enabled_schedules!
    m_ira = _single_w2_model(
        interview_answers={"federal._ira_type": "traditional"},
        manual_facts={"federal.traditional_ira_contributions.taxpayer": 7000},
    )
    assert m_ira.enabled_schedules == ()
    ev1 = evaluate_return(m_ira, repo)
    assert "federal.schedule1" in ev1.federal.active_form_ids

    plan1 = build_interview_plan(
        m_ira, ev1.federal, taxpack=ev1.packs["federal"], compiled_inputs=ev1.compiled_inputs["federal"]
    )
    ira1 = next(t for t in plan1.topics if t.id == "ira_contributions")
    assert ira1.status == "in_progress"

    step_ids = [s.id for s in ira1.steps]
    assert "traditional_amounts" in step_ids
    assert "workplace_plan" in step_ids

    # Answered field stays mounted with its current value!
    trad_step = next(s for s in ira1.steps if s.id == "traditional_amounts")
    contrib_item = next(it for it in trad_step.items if it.id == "traditional_ira_contributions.taxpayer")
    assert contrib_item.status == "answered"
    assert contrib_item.value == 7000
    assert "Traditional IRA" in (contrib_item.question or "")

    # MFS-only field is suppressed for a Single filer!
    work_step = next(s for s in ira1.steps if s.id == "workplace_plan")
    work_ids = [it.id for it in work_step.items]
    assert "ira_deduction_mfs_lived_apart_entire_year_checked" not in work_ids

    # Live summary metric reflects the $7,000 IRA deduction!
    assert any(m.label == "IRA Deduction" and m.formatted_value == "$7,000" for m in ira1.summary_metrics)

    # Curated fields do not duplicate into remaining_unanswered
    remaining_ids = {it.id for g in plan1.remaining_unanswered for it in g.items}
    assert "traditional_ira_contributions.taxpayer" not in remaining_ids
    assert "digital_assets_indicator" not in remaining_ids


def test_auto_suggestions_and_auto_filled_provenance() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(
        state="NY",
        box12_items=(Box12Entry(code="W", amount=dollars("2500")),),
        box13_retirement_plan=True,
        form1098_ts=(
            Form1098T(
                id="t1",
                recipient_filer_id="f1",
                institution_name="State University",
                box1_payments_received=dollars("8000"),
                box5_scholarships_or_grants=dollars("1000"),
            ),
        ),
        dependents=(
            Dependent(
                id="d1",
                first_name="Kid",
                last_name="Doe",
                date_of_birth=date(2020, 3, 15),
                relationship="Child",
                months_lived_with_taxpayer=12,
                tin=Tin(value="987-65-4321", type=TinType.SSN),
            ),
        ),
    )
    ev = evaluate_return(model, repo)
    fed_plan = build_interview_plan(
        model, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
    )
    fed_topics = {t.id: t for t in fed_plan.topics}

    assert fed_topics["hsa"].status == "recommended"
    assert "Box 12 Code W" in (fed_topics["hsa"].recommended_reason or "")
    assert fed_topics["college_education"].status == "recommended"
    assert fed_topics["child_dependent_care"].status == "recommended"

    # Employer HSA contribution is auto_filled from W-2 Box 12 Code W with provenance
    hsa_cov = next(s for s in fed_topics["hsa"].steps if s.id == "hsa_coverage")
    emp_item = next(it for it in hsa_cov.items if it.id == "hsa_employer_contributions")
    assert emp_item.status == "auto_filled"
    assert emp_item.value == 2500
    assert emp_item.auto_filled_source is not None

    # NY state plan also auto-suggests NY College Tuition and NY Family Credits!
    ny_plan = build_interview_plan(
        model,
        ev.states["ny"],
        taxpack=ev.packs["ny"],
        compiled_inputs=ev.compiled_inputs["ny"],
        federal_result=ev.federal,
    )
    ny_topics = {t.id: t for t in ny_plan.topics}
    assert ny_topics["ny_college_tuition"].status == "recommended"
    assert ny_topics["ny_family_credits"].status == "recommended"
    assert [s.id for s in ny_plan.essentials] == ["ny_county_school", "ny_nyc_yonkers", "ny_use_tax"]


def test_refund_delivery_essential_suppressed_when_owing() -> None:
    repo = TaxPackRepository()
    refund_model = _single_w2_model(withheld_dollars="12000")
    owing_model = _single_w2_model(withheld_dollars="1000")

    ev_ref = evaluate_return(refund_model, repo)
    plan_ref = build_interview_plan(
        refund_model,
        ev_ref.federal,
        taxpack=ev_ref.packs["federal"],
        compiled_inputs=ev_ref.compiled_inputs["federal"],
    )
    assert "refund_delivery" in [s.id for s in plan_ref.essentials]

    ev_owe = evaluate_return(owing_model, repo)
    plan_owe = build_interview_plan(
        owing_model,
        ev_owe.federal,
        taxpack=ev_owe.packs["federal"],
        compiled_inputs=ev_owe.compiled_inputs["federal"],
    )
    assert "refund_delivery" not in [s.id for s in plan_owe.essentials]


def test_age_65_plus_auto_suggests_federal_senior_and_ma_circuit_breaker() -> None:
    repo = TaxPackRepository()
    senior = _single_w2_model(state="MA", dob=date(1958, 6, 1))
    ev = evaluate_return(senior, repo)

    fed_plan = build_interview_plan(
        senior, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
    )
    ma_plan = build_interview_plan(
        senior,
        ev.states["ma"],
        taxpack=ev.packs["ma"],
        compiled_inputs=ev.compiled_inputs["ma"],
        federal_result=ev.federal,
    )
    assert next(t for t in fed_plan.topics if t.id == "additional_deductions_2025").status == "recommended"
    assert next(t for t in ma_plan.topics if t.id == "ma_circuit_breaker").status == "recommended"


def test_rpc_evaluate_includes_serialized_interview_plan() -> None:
    server = SwiftFileRpcServer()
    model = _single_w2_model()
    resp = server.handle_request(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "return.evaluate",
            "params": {"return_input": model.model_dump(mode="json")},
        }
    )
    assert "result" in resp
    fed_plan = resp["result"]["federal"]["interview_plan"]
    ca_plan = resp["result"]["states"]["ca"]["interview_plan"]
    assert fed_plan["jurisdiction"] == "federal"
    assert len(fed_plan["topics"]) == 18
    assert ca_plan["jurisdiction"] == "ca"
    assert len(ca_plan["essentials"]) == 3
    assert len(ca_plan["topics"]) == 7


def test_interview_artifact_rejects_broken_references() -> None:
    with pytest.raises(ValueError, match="unknown category_id"):
        InterviewArtifact.model_validate(
            {
                "schema_version": 2,
                "jurisdiction": "federal",
                "tax_year": 2025,
                "categories": [{"id": "cat1", "title": "Cat 1"}],
                "topics": [
                    {
                        "id": "t1",
                        "category_id": "missing_cat",
                        "title": "T1",
                        "steps": [
                            {
                                "id": "s1",
                                "title": "S1",
                                "items": [{"kind": "callout", "title": "Hi", "body": "Body"}],
                            }
                        ],
                    }
                ],
                "fields": {},
            }
        )


def test_cleared_manual_override_does_not_clobber_auto_filled_w2_value() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(
        box12_items=(Box12Entry(code="W", amount=dollars("2500")),),
        manual_facts={"federal.hsa_employer_contributions": None},
    )
    ev = evaluate_return(model, repo)
    plan = build_interview_plan(
        model, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
    )
    hsa = next(t for t in plan.topics if t.id == "hsa")
    emp = next(it for s in hsa.steps for it in s.items if it.id == "hsa_employer_contributions")
    assert emp.status == "auto_filled"
    assert emp.value == 2500


def test_pre_v2_saved_direct_deposit_stays_visible_without_screener() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(
        withheld_dollars="12000",
        manual_facts={"federal.direct_deposit_routing_number": "121000358"},
    )
    ev = evaluate_return(model, repo)
    plan = build_interview_plan(
        model, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
    )
    dd = next(s for s in plan.essentials if s.id == "refund_delivery")
    item_ids = [it.id for it in dd.items]
    assert "direct_deposit_routing_number" in item_ids
    routing = next(it for it in dd.items if it.id == "direct_deposit_routing_number")
    assert routing.status == "answered"
    assert routing.value == "121000358"


def test_rare_uncurated_field_stays_mounted_after_user_answers() -> None:
    repo = TaxPackRepository()
    # combat_zone_indicator is an uncurated Form 1040 field; answering it must keep it mounted
    model = _single_w2_model(manual_facts={"federal.combat_zone_indicator": True})
    ev = evaluate_return(model, repo)
    plan = build_interview_plan(
        model, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
    )
    all_rem = {it.id: it for g in plan.remaining_unanswered for it in g.items}
    assert "combat_zone_indicator" in all_rem
    assert all_rem["combat_zone_indicator"].status == "answered"
    assert all_rem["combat_zone_indicator"].value is True


def test_standard_vs_itemized_callout_switches_dynamically() -> None:
    repo = TaxPackRepository()
    std_model = _single_w2_model()
    ev_std = evaluate_return(std_model, repo)
    plan_std = build_interview_plan(
        std_model,
        ev_std.federal,
        taxpack=ev_std.packs["federal"],
        compiled_inputs=ev_std.compiled_inputs["federal"],
    )
    charity_std = next(t for t in plan_std.topics if t.id == "charitable_donations")
    callouts_std = [it.title for s in charity_std.steps for it in s.items if it.kind == "callout"]
    assert callouts_std == ["Standard Deduction Is Currently Higher"]

    item_model = _single_w2_model(manual_facts={"federal.charitable_cash_contributions": 20000})
    ev_item = evaluate_return(item_model, repo)
    plan_item = build_interview_plan(
        item_model,
        ev_item.federal,
        taxpack=ev_item.packs["federal"],
        compiled_inputs=ev_item.compiled_inputs["federal"],
    )
    charity_item = next(t for t in plan_item.topics if t.id == "charitable_donations")
    callouts_item = [it.title for s in charity_item.steps for it in s.items if it.kind == "callout"]
    assert callouts_item == ["Itemized Deductions Are Currently Higher"]


def test_encrypted_save_open_preserves_interview_answers_and_topic_states(tmp_path: Path) -> None:
    model = _single_w2_model(
        interview_answers={"federal._ira_type": "traditional", "federal._s1a_areas": ["tips", "overtime"]},
        topic_states={"federal.ira_contributions": "completed", "ca.ca_renters_credit": "skipped"},
    )
    target = tmp_path / "test.swiftfile"
    save_encrypted_return(target, model, "test-passphrase-123")
    opened = open_encrypted_return(target, "test-passphrase-123")
    assert opened.return_input.interview_answers == {
        "federal._ira_type": "traditional",
        "federal._s1a_areas": ["tips", "overtime"],
    }
    assert opened.return_input.topic_states == {
        "federal.ira_contributions": "completed",
        "ca.ca_renters_credit": "skipped",
    }


def test_ca_use_tax_defaults_zero_reason_in_one_click_and_allows_override() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(
        state="CA",
        manual_facts={"ca.use_tax.has_reportable_unpaid_purchases": False},
    )
    ev = evaluate_return(model, repo)
    assert ev.compiled_inputs["ca"].choices["zero_use_tax_reason"] == "no_use_tax_owed"

    ca_plan = build_interview_plan(
        model,
        ev.states["ca"],
        taxpack=ev.packs["ca"],
        compiled_inputs=ev.compiled_inputs["ca"],
        federal_result=ev.federal,
    )
    use_tax_step = next(s for s in ca_plan.essentials if s.id == "ca_use_tax")
    assert use_tax_step.complete is True
    reason_item = next(it for it in use_tax_step.items if it.id == "zero_use_tax_reason")
    assert reason_item.status == "auto_filled"
    assert reason_item.value == "no_use_tax_owed"

    # Explicit user override still wins over the derived default
    override_model = model.model_copy(
        update={"manual_choices": {"ca.zero_use_tax_reason": "paid_use_tax_directly_to_cdtfa"}}
    )
    ev_ov = evaluate_return(override_model, repo)
    assert ev_ov.compiled_inputs["ca"].choices["zero_use_tax_reason"] == "paid_use_tax_directly_to_cdtfa"


def test_federal_direct_deposit_bridges_into_all_5_states_and_allows_override() -> None:
    repo = TaxPackRepository()
    expected = {
        "CA": (
            "direct_deposit.routing_number.account_1",
            "direct_deposit.account_number.account_1",
            "direct_deposit.account_type.account_1",
            "checking",
        ),
        "NY": ("bank_routing_number", "bank_account_number", "bank_account_type", "personal_checking"),
        "MA": (
            "return.direct_deposit.routing_number",
            "return.direct_deposit.account_number",
            "return.direct_deposit.account_type",
            "checking",
        ),
        "MD": (
            "direct_deposit_routing_number",
            "direct_deposit_account_number",
            "direct_deposit_account_type",
            "checking",
        ),
        "VA": (
            "direct_deposit_routing_number",
            "direct_deposit_account_number",
            "direct_deposit_account_type",
            "checking",
        ),
    }
    for st, (r_key, a_key, t_key, exp_type) in expected.items():
        m = _single_w2_model(
            state=st,
            manual_facts={
                "federal.direct_deposit_routing_number": "121000358",
                "federal.direct_deposit_account_number": "987654321",
            },
        ).model_copy(update={"manual_choices": {"federal.direct_deposit_account_type": "checking"}})
        ev = evaluate_return(m, repo)
        st_in = ev.compiled_inputs[st.lower()]
        assert st_in.facts[r_key] == "121000358", f"{st} routing mismatch"
        assert st_in.facts[a_key] == "987654321", f"{st} account mismatch"
        assert st_in.choices[t_key] == exp_type, f"{st} account_type mismatch"

    # State-specific override replaces CA bank without changing Federal
    ca_override = _single_w2_model(
        state="CA",
        manual_facts={
            "federal.direct_deposit_routing_number": "121000358",
            "ca.direct_deposit.routing_number.account_1": "021000021",
        },
    )
    ev_ca = evaluate_return(ca_override, repo)
    assert ev_ca.compiled_inputs["federal"].facts["direct_deposit_routing_number"] == "121000358"
    assert ev_ca.compiled_inputs["ca"].facts["direct_deposit.routing_number.account_1"] == "021000021"


def test_audit_catches_unreachable_screener_invalid_option_duplicate_and_raw_copy() -> None:
    repo = TaxPackRepository()
    fed = repo.load("federal", 2025)
    bad_iv = InterviewArtifact.model_validate(
        {
            "schema_version": 2,
            "jurisdiction": "federal",
            "tax_year": 2025,
            "categories": [{"id": "c1", "title": "Cat"}],
            "topics": [
                {
                    "id": "bad_topic",
                    "category_id": "c1",
                    "title": "Bad Topic",
                    "keywords": ["only_one"],
                    "steps": [
                        {
                            "id": "step_1",
                            "title": "Step 1",
                            "show_when": {"op": "input", "id": "_later_screener", "equals": "yes"},
                            "items": [
                                {
                                    "kind": "screener",
                                    "id": "_later_screener",
                                    "question": "1 (a) Raw form prefix (see instructions)",
                                    "control": "radio_pills",
                                    "options": ["yes", "no"],
                                },
                                {
                                    "kind": "input",
                                    "input_id": "hdhp_coverage_type",
                                    "show_when": {
                                        "op": "input",
                                        "id": "hdhp_coverage_type",
                                        "equals": "self-only-typo",
                                    },
                                },
                                {
                                    "kind": "input",
                                    "input_id": "hsa_contributions_made",
                                    "question_override": "1 (a) Raw form prefix (see instructions)",
                                },
                            ],
                        }
                    ],
                }
            ],
            "fields": {
                "hdhp_coverage_type": {
                    "question": "Coverage type",
                    "control": "text",  # wrong control for choice
                },
                "hsa_contributions_made": {
                    "question": "HSA contributions",
                    "control": "money",
                },
            },
        }
    )
    bad_pack = replace(fed, interview=bad_iv)
    report = audit_taxpack_interview(bad_pack)
    err_codes = {f.code for f in report.errors}
    warn_codes = {f.code for f in report.warnings}
    assert "unreachable_screener_ref" in err_codes
    assert "invalid_option_value" in err_codes
    assert "control_type_mismatch" in err_codes
    assert "duplicate_step_question" in warn_codes or "duplicate_step_question" in err_codes
    assert "too_few_keywords" in warn_codes
    assert "copy_raw_line_prefix" in warn_codes
    assert "copy_see_instructions" in warn_codes


def test_active_schedule_b_and_d_choices_surface_as_required_and_cascade() -> None:
    repo = TaxPackRepository()
    base = _single_w2_model(
        state="CA",
        manual_facts={
            "ca.principal_residence.county": "San Francisco",
            "ca.had_full_year_health_care_coverage": True,
            "ca.use_tax.has_reportable_unpaid_purchases": False,
        },
    ).model_copy(
        update={
            "manual_choices": {"federal.digital_assets_indicator": "no"},
            "form1099_divs": (
                Form1099DIV(
                    id="div1",
                    recipient_filer_id="f1",
                    payer_name="Merrill Lynch",
                    box1a_ordinary_dividends=dollars("2580.67"),
                    box1b_qualified_dividends=dollars("2214.45"),
                    box5_section_199a_dividends=dollars("16.55"),
                ),
            ),
            "form1099_bs": (
                Form1099B(
                    id="b1",
                    recipient_filer_id="f1",
                    broker_name="Merrill Lynch",
                    lots=(
                        CapitalAssetLot(
                            description="VOO",
                            date_acquired=date(2020, 1, 10),
                            date_sold=date(2025, 12, 16),
                            proceeds=dollars("50000"),
                            cost_basis=dollars("30000"),
                            term="long",
                            basis_reported_to_irs=True,
                        ),
                    ),
                ),
            ),
        }
    )

    ev = evaluate_return(base, repo)
    assert not ev.has_blocking_errors
    assert "federal.scheduleb" in ev.federal.active_form_ids
    assert "federal.scheduled" in ev.federal.active_form_ids
    assert "federal.form8995" in ev.federal.active_form_ids

    fed_plan = build_interview_plan(
        base,
        ev.federal,
        taxpack=ev.packs["federal"],
        compiled_inputs=ev.compiled_inputs["federal"],
    )
    req_by_id = {it.id: it for g in fed_plan.required_unanswered for it in g.items}
    rem_by_id = {it.id: it for g in fed_plan.remaining_unanswered for it in g.items}

    # Schedule B Part III (7a, 8) and Schedule D QOF automatically surface as required
    assert "foreign_financial_account" in req_by_id
    assert "foreign_trust_distribution_grantor_or_transferor" in req_by_id
    assert "disposed_investment_in_qualified_opportunity_fund" in req_by_id
    assert req_by_id["foreign_financial_account"].required is True
    # Conditional follow-up 7a Q2 stays hidden until 7a Q1 == "yes"
    assert "fincen_form_114_required" not in req_by_id
    # Optional Form 1040 choice stays in optional remaining_unanswered
    assert "third_party_designee_authorization" not in req_by_id
    assert "third_party_designee_authorization" in rem_by_id
    assert rem_by_id["third_party_designee_authorization"].required is False

    # Diagnostics flag exactly the 3 unanswered active-form required questions (no self_employment false alarm!)
    diag_fields = {(d.code, d.field_id) for d in ev.diagnostics}
    assert diag_fields == {
        ("missing_required_form_input", "foreign_financial_account"),
        ("missing_required_form_input", "foreign_trust_distribution_grantor_or_transferor"),
        ("missing_required_form_input", "disposed_investment_in_qualified_opportunity_fund"),
    }

    # Answering "no" keeps them mounted in required_unanswered and clears all diagnostics
    answered_no = base.model_copy(
        update={
            "manual_choices": {
                "federal.digital_assets_indicator": "no",
                "federal.foreign_financial_account": "no",
                "federal.foreign_trust_distribution_grantor_or_transferor": "no",
                "federal.disposed_investment_in_qualified_opportunity_fund": "no",
            }
        }
    )
    ev_no = evaluate_return(answered_no, repo)
    assert ev_no.diagnostics == ()
    plan_no = build_interview_plan(
        answered_no,
        ev_no.federal,
        taxpack=ev_no.packs["federal"],
        compiled_inputs=ev_no.compiled_inputs["federal"],
    )
    req_no = {it.id: it for g in plan_no.required_unanswered for it in g.items}
    assert req_no["foreign_financial_account"].status == "answered"
    assert req_no["foreign_financial_account"].value == "no"
    assert "fincen_form_114_required" not in req_no

    # Answering 7a = "yes" dynamically cascades into FBAR (7a Q2) -> foreign country (7b)
    answered_yes = base.model_copy(
        update={
            "manual_choices": {
                "federal.digital_assets_indicator": "no",
                "federal.foreign_financial_account": "yes",
                "federal.foreign_trust_distribution_grantor_or_transferor": "no",
                "federal.disposed_investment_in_qualified_opportunity_fund": "no",
            }
        }
    )
    ev_yes = evaluate_return(answered_yes, repo)
    assert {(d.code, d.field_id) for d in ev_yes.diagnostics} == {
        ("missing_required_form_input", "fincen_form_114_required"),
    }

    answered_fbar = answered_yes.model_copy(
        update={
            "manual_choices": {
                **answered_yes.manual_choices,
                "federal.fincen_form_114_required": "yes",
            }
        }
    )
    ev_fbar = evaluate_return(answered_fbar, repo)
    assert {(d.code, d.field_id) for d in ev_fbar.diagnostics} == {
        ("missing_required_form_input", "foreign_financial_account_countries.occurrence_1"),
    }


def test_optional_choices_and_spouse_only_fields_excluded_from_required_unanswered() -> None:
    repo = TaxPackRepository()
    # Simple W-2 Single return across all 6 jurisdictions must not flag optional/spouse choices
    forbidden = {
        "federal": {"third_party_designee_authorization", "direct_deposit_account_type"},
        "ca": {
            "third_party_designee_authorization",
            "health_care_coverage_information_authorization",
            "direct_deposit.account_type.account_2",
            "ca.form5805.annualized_income_installment_method_used",
            "ca.form5805.penalty_waiver_requested",
            "ca.form5805.withholding_not_equal_installments",
        },
        "ma": {
            "spouse_mcc_enrolled_period",
            "spouse_claiming_religious_exemption",
            "taxpayer_claiming_religious_exemption",
        },
        "md": {"deduction_method"},
        "ny": {"third_party_designee", "refund_choice", "deduction_type"},
        "va": set(),
    }
    for state in ("CA", "MA", "MD", "NY", "VA"):
        m = _single_w2_model(state=state, withheld_dollars="1000")
        ev = evaluate_return(m, repo)
        if state == "CA":
            fed_plan = build_interview_plan(
                m, ev.federal, taxpack=ev.packs["federal"], compiled_inputs=ev.compiled_inputs["federal"]
            )
            fed_req = {it.id for g in fed_plan.required_unanswered for it in g.items}
            assert fed_req.isdisjoint(forbidden["federal"])
        st_code = state.lower()
        st_plan = build_interview_plan(
            m,
            ev.states[st_code],
            taxpack=ev.packs[st_code],
            compiled_inputs=ev.compiled_inputs[st_code],
            federal_result=ev.federal,
        )
        st_req = {it.id for g in st_plan.required_unanswered for it in g.items}
        assert st_req.isdisjoint(forbidden[st_code]), f"{state} leaked optional choices: {st_req & forbidden[st_code]}"


def test_diagnostics_flag_missing_essentials_and_started_topics_only() -> None:
    repo = TaxPackRepository()
    # Unanswered digital_assets essential + started IRA topic missing contribution amount
    m = _single_w2_model(
        state="CA",
        interview_answers={"federal._ira_type": "traditional"},
        manual_facts={
            "ca.principal_residence.county": "San Francisco",
            "ca.had_full_year_health_care_coverage": True,
            "ca.use_tax.has_reportable_unpaid_purchases": False,
        },
    )
    ev = evaluate_return(m, repo)
    diag_pairs = {(d.code, d.field_id) for d in ev.diagnostics}
    assert ("missing_required_essential", "digital_assets_indicator") in diag_pairs
    assert ("missing_required_topic_input", "traditional_ira_contributions.taxpayer") in diag_pairs
    # Unstarted topics (e.g., farming_fishing, hsa) must NOT trigger diagnostics
    assert not any(fid == "hdhp_coverage_type" for _, fid in diag_pairs)
    assert not any(fid == "federal.schedulef.accounting_method" for _, fid in diag_pairs)
