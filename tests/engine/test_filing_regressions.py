"""TY2025 regressions from intake through the submitted packet."""

from dataclasses import replace
from datetime import date
from pathlib import Path

import pymupdf
import pytest

from swiftfile.engine import Money, TaxPackEvaluator, run_taxpack_intake
from swiftfile.export import export_filing_packet
from swiftfile.model import (
    W2,
    Address,
    Dependent,
    FilingStatus,
    ResidencyStatus,
    StateResidency,
    TaxReturnInput,
    Tin,
    TinType,
    W2StateRow,
    dollars,
)
from swiftfile.pipeline import evaluate_return
from swiftfile.rpc import SwiftFileRpcServer
from swiftfile.taxpack import TaxPackRepository
from tests.engine.test_jurisdictions_e2e import _base_filer


@pytest.fixture(scope="module")
def repo() -> TaxPackRepository:
    return TaxPackRepository()


def _return(state: str, wages: int, dob: date) -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=_base_filer(),
        address=Address(line1="1 Main St", city="Test", state=state, postal_code="10001"),
        state_residencies=(StateResidency(state=state),),
        dependents=(
            Dependent(
                id="d1", first_name="Sam", last_name="Taylor", date_of_birth=dob,
                relationship="child", months_lived_with_taxpayer=12,
                tin=Tin(value="234-56-7890", type=TinType.SSN),
            ),
        ),
        w2s=(
            W2(
                id="w1", filer_id="f1", employer_name="Example", employer_ein="12-3456789",
                box1_wages=dollars(wages), box2_federal_income_tax_withheld=dollars(0),
                state_rows=(
                    W2StateRow(
                        state=state, box16_state_wages=dollars(wages),
                        box17_state_income_tax=dollars(0),
                    ),
                ),
            ),
        ),
    )


@pytest.mark.parametrize(
    ("state", "agi", "credit"),
    [
        ("MD", 15_000, 500), ("MD", 15_001, 450), ("MD", 18_000, 350),
        ("MD", 24_000, 50), ("MD", 24_001, 0),
        ("NY", 75_999, 330), ("NY", 76_000, 313), ("NY", 94_500, 16),
        ("NY", 94_999, 16), ("NY", 95_000, 0),
    ],
)
def test_credit_and_attachment_boundaries(
    repo: TaxPackRepository, tmp_path: Path, state: str, agi: int, credit: int
) -> None:
    if state == "MD":
        dob, schedule, line = date(2022, 1, 1), "md.form502cr", "45"
        worksheet_field = "md.source_documents.2025_form_502cr.page_4.field_12"
    else:
        dob, schedule, line = date(2017, 3, 2), "ny.formit213", "63"
        worksheet_field = "ny.source_documents.it213_2025_fill_in.page_1.field_11"
    ev = evaluate_return(_return(state, agi, dob), repo)
    assert not ev.has_blocking_errors
    pack, result = ev.packs[state.lower()], ev.states[state.lower()]
    main = pack.forms[result.active_return_form_id]
    (main_field,) = (
        f.field_id for f in main.field_map.fields
        if f.line_id == line and f.value_type == "money" and f.component != "cents"
    )
    assert (schedule in result.active_form_ids) == bool(credit)
    assert result.schedule_decisions[schedule].outcome == ("required" if credit else "not_applicable")
    expected = Money(credit * 100) if credit else None
    assert result.get_field(main_field) == result.get_field(worksheet_field) == expected

    if agi in (18_000, 94_500):
        packet = export_filing_packet(pack, result, tmp_path)
        files = {f.form_id: f.pdf_path for f in packet.individual_forms}
        for form_id, field_id in [(main.form_id, main_field), (schedule, worksheet_field)]:
            binding = pack.forms[form_id].widget_map.widgets[field_id]
            with pymupdf.open(files[form_id]) as pdf:  # type: ignore[no-untyped-call]
                values = [
                    w.field_value for w in pdf[binding.page - 1].widgets()
                    if w.field_name == binding.pdf_field_name
                ]
                assert values == [str(credit)]
        with pymupdf.open(packet.combined_pdf_path) as pdf:  # type: ignore[no-untyped-call]
            assert len(pdf) == sum(len(pack.forms[f].manifest.form_pages) for f in files)


def test_dependent_birth_year_boundary(repo: TaxPackRepository, tmp_path: Path) -> None:
    model = _return("NY", 60_000, date(2026, 1, 1))
    rpc = SwiftFileRpcServer(repo)
    rpc.handle_request({
        "method": "return.evaluate", "params": {"return_input": model.model_dump(mode="json")}
    })
    ev = rpc.current_eval
    assert ev is not None and ev.has_blocking_errors
    assert "dependent_born_after_tax_year" in {d.code for d in ev.diagnostics}
    assert ev.federal.get_field("federal.source_documents.f1040.page_2.field_22") is None
    assert "ny.formit213" not in ev.states["ny"].active_form_ids
    assert "error" in rpc.handle_request({
        "method": "export.filing_packet", "params": {"output_dir": str(tmp_path)}
    })
    assert not list(tmp_path.iterdir())
    valid = evaluate_return(_return("NY", 60_000, date(2025, 12, 31)), repo)
    assert not valid.has_blocking_errors
    assert valid.federal.get_field("federal.source_documents.f1040.page_2.field_22") == Money(2200_00)
    assert valid.states["ny"].get_semantic("empire_state_child_credit") == Money(1000_00)


@pytest.mark.parametrize("status", [ResidencyStatus.PART_YEAR, ResidencyStatus.NONRESIDENT])
@pytest.mark.parametrize("with_ca_wages", [False, True])
def test_no_in_state_wages(
    repo: TaxPackRepository, status: ResidencyStatus, with_ca_wages: bool
) -> None:
    part_year = status == ResidencyStatus.PART_YEAR
    expected = {
        "MA": "ma.form1nrpy", "MD": "md.form502" if part_year else "md.form505",
        "NY": "ny.formit203", "VA": "va.form760py" if part_year else "va.form763",
    }
    if not with_ca_wages:
        expected["CA"] = "ca.form540nr"
    model = _return("CA", 85_000, date(2022, 1, 1))
    model = model.model_copy(update={
        "state_residencies": tuple(StateResidency(state=s, status=status) for s in expected),
        "w2s": model.w2s if with_ca_wages else (),
    })
    ev = evaluate_return(model, repo)
    assert not ev.has_blocking_errors
    for state, form in expected.items():
        result = ev.states[state.lower()]
        assert result.active_return_form_id == form
        assert result.filing_decision and result.filing_decision.outcome != "not_applicable"
    assert "ny.formit213" not in ev.states["ny"].active_form_ids
    if not part_year:
        assert "md.form502cr" not in ev.states["md"].active_form_ids


def test_va_part_year_all_income_exception(repo: TaxPackRepository) -> None:
    model = _return("VA", 60_000, date(2022, 1, 1)).model_copy(update={
        "state_residencies": (StateResidency(state="VA", status=ResidencyStatus.PART_YEAR),),
        "manual_facts": {"va.all_income_from_virginia_sources_or_while_va_resident": True},
    })
    result = evaluate_return(model, repo).states["va"]
    assert result.active_return_form_id == "va.form760"
    assert "va.form760pyincome" not in result.active_form_ids


def test_preferred_return_cannot_override_residency(repo: TaxPackRepository) -> None:
    model = _return("CA", 60_000, date(2022, 1, 1)).model_copy(update={
        "state_residencies": (StateResidency(state="NY", status=ResidencyStatus.NONRESIDENT),),
    })
    ev = evaluate_return(model, repo, preferred_returns={"ny": "ny.formit201"})
    assert ev.has_blocking_errors
    assert "inapplicable_return" in {d.code for d in ev.diagnostics}


def test_decision_probe_cannot_supply_a_credit_from_an_excluded_schedule(
    repo: TaxPackRepository,
) -> None:
    # Recreate the historical mismatch independently of the corrected phaseout.
    model = _return("NY", 94_500, date(2017, 3, 2))
    ev = evaluate_return(model, repo)
    pack = ev.packs["ny"]
    schedule = "ny.formit213"
    forms = dict(pack.forms)
    forms[schedule] = replace(forms[schedule], decision_source="""
@decision_rule(target="ny.formit213", kind="schedule")
def exclude(context):
    field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_3", type="money")
    return outcome("not_applicable")
""")
    evaluator = TaxPackEvaluator(replace(pack, forms=forms))
    inputs = run_taxpack_intake(pack, model, ev.federal)
    result = evaluator.evaluate(facts=inputs.facts, choices=inputs.choices)
    line = "ny.source_documents.it201_2025_fill_in.page_4.field_3"
    assert ev.states["ny"].get_field(line) == Money(16_00)
    assert schedule not in result.forms
    assert result.get_field(line) is None
    trace = result.explain_field(line)
    assert trace is not None and not trace.upstream_fields
