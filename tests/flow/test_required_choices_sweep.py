"""All-schedules structural required-choice sweep, PDF checkbox round-trip, and multi-status archetypes."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pymupdf
import pytest

from swiftfile.export.pdf_filler import fill_form_pdf, is_checkbox_selected
from swiftfile.flow.interview import ResolvedStepItem, build_interview_plan
from swiftfile.model import (
    W2,
    Address,
    CapitalAssetLot,
    Dependent,
    Filer,
    FilingStatus,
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
from swiftfile.taxpack import TaxPackRepository, forms_compatible


def _base_model(
    *,
    state: str = "CA",
    filing_status: FilingStatus = FilingStatus.SINGLE,
    spouse: Filer | None = None,
    dependents: tuple[Dependent, ...] = (),
) -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=filing_status,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        spouse=spouse,
        address=Address(
            line1="123 Market St",
            city="San Francisco",
            state=state,
            postal_code="94105",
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
                box2_federal_income_tax_withheld=dollars("1000"),
                state_rows=(
                    W2StateRow(
                        state=state,
                        box16_state_wages=dollars("65000"),
                        box17_state_income_tax=dollars("100"),
                    ),
                ),
            ),
        ),
    )


def _sample_value(item: ResolvedStepItem) -> object:
    if item.storage == "manual_choices":
        for opt in item.options:
            if opt.lower() == "no":
                return opt
        return item.options[0] if item.options else "no"
    if item.value_type == "money":
        return 100
    if item.value_type == "whole_number":
        return 1
    if item.value_type == "boolean":
        return False
    if item.value_type == "date":
        return "2025-06-01"
    return "Test"


def _read_pdf_widget_values(pdf_path: Path) -> tuple[dict[tuple[int, int], object], dict[tuple[int, str], object]]:
    w_by_pos: dict[tuple[int, int], object] = {}
    w_by_name: dict[tuple[int, str], object] = {}
    with pymupdf.open(pdf_path) as doc:  # type: ignore[no-untyped-call]
        for pno, page in enumerate(doc, start=1):
            for widx, w in enumerate(page.widgets() or [], start=1):
                w_by_pos[(pno, widx)] = w.field_value
                if w.field_name:
                    w_by_name[(pno, w.field_name)] = w.field_value
    return w_by_pos, w_by_name


@pytest.mark.parametrize("jur", ["federal", "ca", "ma", "md", "ny", "va"])
def test_all_schedules_required_choices_converge_and_round_trip_pdf_checkboxes(
    jur: str, tmp_path: Path
) -> None:
    """For every compatible schedule in each bundled TaxPack:
    1. Every item surfaced in `required_unanswered` has a valid widget `control` (and non-empty
       `options` for choices) and does not duplicate items in `essentials`, `topics`, or
       `remaining_unanswered`.
    2. Answering every surfaced `required_unanswered` item converges in <= 4 rounds to 0
       `missing_required_form_input` diagnostics for that schedule, with answered items staying
       mounted (`status == "answered"`).
    3. Exporting the filled PDF (`flatten=False`) actually toggles ON every populated CheckBox
       widget in `field_values`.
    """
    repo = TaxPackRepository()
    pack = repo.load(jur, 2025)
    state = "CA" if jur == "federal" else jur.upper()
    m0 = _base_model(state=state)
    ev0 = evaluate_return(m0, repo)
    jres0 = ev0.federal if jur == "federal" else ev0.states[jur]
    ret_manifest = pack.forms[jres0.active_return_form_id].manifest

    pdf_out = tmp_path / f"{jur}_out.pdf"
    checked_schedules = 0

    for fid, loaded_form in sorted(pack.forms.items()):
        if loaded_form.manifest.is_return or not forms_compatible(ret_manifest, loaded_form.manifest):
            continue
        checked_schedules += 1
        m = m0.model_copy(update={"enabled_schedules": (fid,)})
        answered_ids: set[str] = set()

        for _ in range(4):
            ev = evaluate_return(m, repo)
            jres = ev.federal if jur == "federal" else ev.states[jur]
            if fid not in jres.forms:
                break
            plan = build_interview_plan(
                m,
                jres,
                taxpack=pack,
                compiled_inputs=ev.compiled_inputs[jur],
                federal_result=ev.federal,
            )
            curated_ids = {
                it.id
                for st in (*plan.essentials, *(s for t in plan.topics for s in t.steps))
                for it in st.items
                if it.kind == "input" and it.id
            }
            optional_ids = {it.id for g in plan.remaining_unanswered for it in g.items if it.id}
            group = next((g for g in plan.required_unanswered if g.form_id == fid), None)
            if group is None:
                break

            unans: list[ResolvedStepItem] = []
            for it in group.items:
                assert it.id not in curated_ids, f"{fid}: {it.id} duplicated in curated + required"
                assert it.id not in optional_ids, f"{fid}: {it.id} duplicated in optional + required"
                assert it.required is True, f"{fid}: {it.id} in required_unanswered lacks required=True"
                if it.storage == "manual_choices":
                    assert it.control in {"yes_no_pills", "radio_pills", "select"}, (
                        f"{fid}: choice {it.id} has invalid control={it.control!r}"
                    )
                    assert len(it.options) > 0, f"{fid}: choice {it.id} has empty options"
                elif it.value_type == "money":
                    assert it.control == "money", f"{fid}: money {it.id} has control={it.control!r}"
                elif it.value_type == "whole_number":
                    assert it.control == "whole_number", f"{fid}: int {it.id} has control={it.control!r}"
                elif it.value_type == "date":
                    assert it.control == "date", f"{fid}: date {it.id} has control={it.control!r}"

                if it.status == "unanswered":
                    unans.append(it)

            if not unans:
                break

            mf = dict(m.manual_facts)
            mc = dict(m.manual_choices)
            el = dict(m.elections)
            for it in unans:
                assert it.id is not None
                key = f"{jur}.{it.id}"
                val = _sample_value(it)
                if it.storage == "manual_choices":
                    mc[key] = str(val)
                elif it.storage == "elections":
                    el[key] = bool(val)
                else:
                    mf[key] = val
                answered_ids.add(it.id)
            m = m.model_copy(update={"manual_facts": mf, "manual_choices": mc, "elections": el})

        ev_fin = evaluate_return(m, repo)
        rem_diags = [
            d for d in ev_fin.diagnostics if d.code == "missing_required_form_input" and d.form_id == fid
        ]
        assert rem_diags == [], f"{fid} failed to clear diagnostics after answering: {rem_diags}"

        jres_fin = ev_fin.federal if jur == "federal" else ev_fin.states[jur]
        if answered_ids and fid in jres_fin.forms:
            plan_fin = build_interview_plan(
                m,
                jres_fin,
                taxpack=pack,
                compiled_inputs=ev_fin.compiled_inputs[jur],
                federal_result=ev_fin.federal,
            )
            mounted = {
                it.id: it.status
                for g in plan_fin.required_unanswered
                if g.form_id == fid
                for it in g.items
            }
            for aid in answered_ids:
                if aid in mounted:
                    assert mounted[aid] == "answered", f"{fid}: answered {aid} reverted to {mounted[aid]}"

        # Generalized PDF CheckBox round-trip on every populated checkbox of this schedule
        if fid in jres_fin.forms:
            fres = jres_fin.forms[fid]
            field_meta_by_id = {f.field_id: f for f in loaded_form.field_map.fields}
            expected_on = [
                (field_id, box)
                for field_id, val in fres.field_values.items()
                if (box := loaded_form.widget_map.widgets.get(field_id)) is not None
                and not box.read_only
                and box.pdf_field_type == "CheckBox"
                and is_checkbox_selected(val, field_meta_by_id.get(field_id))
            ]
            if expected_on:
                fill_form_pdf(loaded_form, fres, pdf_out, flatten=False)
                w_by_pos, w_by_name = _read_pdf_widget_values(pdf_out)
                for field_id, box in expected_on:
                    wval = w_by_pos.get((box.page, box.widget_index))
                    if wval is None and box.pdf_field_name:
                        wval = w_by_name.get((box.page, box.pdf_field_name))
                    assert wval and str(wval) not in {"Off", "False", "0", ""}, (
                        f"{fid} field {field_id} ({box.pdf_field_name}) expected ON "
                        f"(on_state={box.on_state!r}) but PDF widget has {wval!r}"
                    )

    assert checked_schedules > 0


def test_pdf_yes_no_checkbox_mutual_exclusivity_on_toggle(tmp_path: Path) -> None:
    """Flipping Yes/No required choices across Form 1040, Schedule B, and Schedule D must toggle
    the PDF widgets cleanly (Yes ON / No OFF <-> No ON / Yes OFF), never both on or both off.
    """
    repo = TaxPackRepository()
    base = _base_model(state="CA").model_copy(
        update={
            "form1099_divs": (
                Form1099DIV(
                    id="div1",
                    recipient_filer_id="f1",
                    payer_name="Merrill Lynch",
                    box1a_ordinary_dividends=dollars("2580.67"),
                    box1b_qualified_dividends=dollars("2214.45"),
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

    def _active_checkbox_ids(form_id: str, choices: dict[str, str]) -> set[str]:
        m = base.model_copy(update={"manual_choices": choices})
        ev = evaluate_return(m, repo)
        loaded_form = ev.packs["federal"].forms[form_id]
        fres = ev.federal.forms[form_id]
        out_pdf = tmp_path / f"{form_id.replace('.', '_')}.pdf"
        fill_form_pdf(loaded_form, fres, out_pdf, flatten=False)
        w_by_pos, w_by_name = _read_pdf_widget_values(out_pdf)
        on_ids: set[str] = set()
        for fid, box in loaded_form.widget_map.widgets.items():
            if box.read_only or box.pdf_field_type != "CheckBox":
                continue
            wval = w_by_pos.get((box.page, box.widget_index))
            if wval is None and box.pdf_field_name:
                wval = w_by_name.get((box.page, box.pdf_field_name))
            if wval and str(wval) not in {"Off", "False", "0", ""}:
                on_ids.add(fid)
        return on_ids

    # Schedule B Part III (line 7a & line 8): flip both from "no" to "yes"
    sb_no = _active_checkbox_ids(
        "federal.scheduleb",
        {
            "federal.foreign_financial_account": "no",
            "federal.foreign_trust_distribution_grantor_or_transferor": "no",
        },
    )
    sb_yes = _active_checkbox_ids(
        "federal.scheduleb",
        {
            "federal.foreign_financial_account": "yes",
            "federal.foreign_trust_distribution_grantor_or_transferor": "yes",
        },
    )
    assert sb_no == {
        "federal.source_documents.f1040sb.page_1.field_66",
        "federal.source_documents.f1040sb.page_1.field_72",
    }
    assert sb_yes == {
        "federal.source_documents.f1040sb.page_1.field_65",
        "federal.source_documents.f1040sb.page_1.field_71",
    }
    assert sb_no.isdisjoint(sb_yes)

    # Schedule D QOF checkbox: flip "no" <-> "yes"
    sd_no = _active_checkbox_ids(
        "federal.scheduled",
        {"federal.disposed_investment_in_qualified_opportunity_fund": "no"},
    )
    sd_yes = _active_checkbox_ids(
        "federal.scheduled",
        {"federal.disposed_investment_in_qualified_opportunity_fund": "yes"},
    )
    assert (sd_no - sd_yes) and (sd_yes - sd_no)


def test_mfj_with_two_dependents_and_mfs_archetypes() -> None:
    """Multi-filing-status & dependent-slot archetypes:
    1. MFJ + 2 dependents: unused dependent slots (dependent_3/4) do not leak, and MFJ spouse
       questions (e.g., MA Schedule HC `spouse_mcc_enrolled_period`) DO surface.
    2. MFS: MFS-only IRA lived-apart field surfaces for MFS and stays hidden for Single & MFJ.
    """
    repo = TaxPackRepository()
    spouse = Filer(
        id="f2",
        first_name="John",
        last_name="Doe",
        date_of_birth=date(1989, 8, 20),
        tin=Tin(value="111-22-3333", type=TinType.SSN),
    )
    deps = (
        Dependent(
            id="d1",
            first_name="Kid1",
            last_name="Doe",
            date_of_birth=date(2019, 3, 15),
            relationship="Child",
            months_lived_with_taxpayer=12,
            tin=Tin(value="222-33-4444", type=TinType.SSN),
        ),
        Dependent(
            id="d2",
            first_name="Kid2",
            last_name="Doe",
            date_of_birth=date(2021, 7, 10),
            relationship="Child",
            months_lived_with_taxpayer=12,
            tin=Tin(value="333-44-5555", type=TinType.SSN),
        ),
    )

    # 1. MFJ + 2 dependents in MA: Schedule HC surfaces spouse_mcc_enrolled_period, no dependent_3/4 leak
    mfj_ma = _base_model(
        state="MA",
        filing_status=FilingStatus.MARRIED_FILING_JOINTLY,
        spouse=spouse,
        dependents=deps,
    )
    ev_mfj = evaluate_return(mfj_ma, repo)
    assert not ev_mfj.has_blocking_errors
    fed_plan = build_interview_plan(
        mfj_ma,
        ev_mfj.federal,
        taxpack=ev_mfj.packs["federal"],
        compiled_inputs=ev_mfj.compiled_inputs["federal"],
    )
    fed_req_ids = {it.id for g in fed_plan.required_unanswered for it in g.items}
    assert "dependent_credit.dependent_3" not in fed_req_ids
    assert "dependent_credit.dependent_4" not in fed_req_ids

    ma_plan = build_interview_plan(
        mfj_ma,
        ev_mfj.states["ma"],
        taxpack=ev_mfj.packs["ma"],
        compiled_inputs=ev_mfj.compiled_inputs["ma"],
        federal_result=ev_mfj.federal,
    )
    ma_req_ids = {it.id for g in ma_plan.required_unanswered for it in g.items}
    assert "taxpayer_mcc_enrolled_period" in ma_req_ids
    assert "spouse_mcc_enrolled_period" in ma_req_ids

    # 2. MFS vs Single/MFJ: MFS-only IRA lived-apart field shows ONLY for MFS
    for fs, expect_mfs_field in [
        (FilingStatus.SINGLE, False),
        (FilingStatus.MARRIED_FILING_JOINTLY, False),
        (FilingStatus.MARRIED_FILING_SEPARATELY, True),
    ]:
        m = _base_model(
            state="CA",
            filing_status=fs,
            spouse=spouse if fs == FilingStatus.MARRIED_FILING_JOINTLY else None,
        ).model_copy(
            update={
                "interview_answers": {"federal._ira_type": "traditional"},
                "manual_facts": {"federal.traditional_ira_contributions.taxpayer": 7000},
            }
        )
        ev = evaluate_return(m, repo)
        plan = build_interview_plan(
            m,
            ev.federal,
            taxpack=ev.packs["federal"],
            compiled_inputs=ev.compiled_inputs["federal"],
        )
        ira_topic = next(t for t in plan.topics if t.id == "ira_contributions")
        ira_item_ids = {it.id for st in ira_topic.steps for it in st.items if it.id}
        assert ("ira_deduction_mfs_lived_apart_entire_year_checked" in ira_item_ids) is expect_mfs_field
