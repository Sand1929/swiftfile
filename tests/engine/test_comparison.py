"""Compare amounts against independent filed copies of the installed return forms."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pymupdf
import pytest

from swiftfile.comparison import comparison_lines, read_filed_amounts
from swiftfile.engine import Money
from swiftfile.export import fill_form_pdf
from swiftfile.model import ResidencyStatus, StateResidency, W2StateRow, dollars
from swiftfile.pipeline import evaluate_return
from swiftfile.rpc import SwiftFileRpcServer
from swiftfile.taxpack import TaxPackRepository
from tests.engine.test_end_to_end_federal_ca import _sample_return


@pytest.mark.parametrize("flatten", [True, False])
def test_comparison_roundtrip_all_installed_states(tmp_path: Path, flatten: bool) -> None:
    repo = TaxPackRepository()
    states = [j.upper() for j, year in repo.available_packs() if year == 2025 and j != "federal"]
    model = _sample_return()
    status = ResidencyStatus.FULL_YEAR if flatten else ResidencyStatus.NONRESIDENT
    rows = tuple(
        W2StateRow(state=s, box16_state_wages=dollars("40000"), box17_state_income_tax=200000)
        for s in states
    )
    model = model.model_copy(
        update={
            "state_residencies": tuple(StateResidency(state=s, status=status) for s in states),
            "w2s": (model.w2s[0].model_copy(update={"state_rows": rows}),),
        }
    )
    ev = evaluate_return(model, repo)
    assert set(ev.states) == {s.lower() for s in states}
    for jur, res in [("federal", ev.federal), *ev.states.items()]:
        form = ev.packs[jur].forms[res.active_return_form_id]
        result = res.forms[form.form_id]
        lines = comparison_lines(form, result)
        assert len({x["field_id"] for x in lines}) == len(lines)
        if form.form_id == "ny.formit203":
            wages = [x for x in lines if x["line_id"] == "1"]
            assert len({x["label"] for x in wages}) == 2
        if form.form_id == "md.form502":
            assert len([x for x in lines if x["line_id"] == "46"]) == 1
        expected = {x["field_id"]: x["amount"] for x in lines if x["amount"] is not None}
        assert expected
        path = tmp_path / f"{jur}.pdf"
        fill_form_pdf(form, result, path, flatten=flatten)
        assert read_filed_amounts(form, path, ev.tax_year) == expected


def test_filed_rpc_is_read_only_and_checks_active_form(tmp_path: Path) -> None:
    rpc = SwiftFileRpcServer()
    model = _sample_return()
    rpc.handle_request(
        {"method": "return.evaluate", "params": {"return_input": model.model_dump(mode="json")}}
    )
    ev = rpc.current_eval
    assert ev is not None
    params = {"jurisdiction": "federal", "tax_year": 2025, "form_id": "federal.form1040"}
    request = {"method": "eval.comparison_lines", "params": params}
    lines = rpc.handle_request(request)["result"]
    agi = next(x for x in lines if x["line_id"] == "11a")
    assert agi["amount"] == "85,500"
    assert next(x for x in lines if x["line_id"] == "37")["amount"] is None
    assert "error" in rpc.handle_request({**request, "params": {**params, "tax_year": 2024}})
    assert "error" in rpc.handle_request({**request, "params": {**params, "form_id": "ca.form540"}})

    form = ev.packs["federal"].forms["federal.form1040"]
    result = ev.federal.forms[form.form_id]
    filed = tmp_path / "filed.pdf"
    # A separate filed return with a different AGI, in a packet with a cover page.
    copy = replace(result, field_values={agi["field_id"]: Money(-1234_50)})
    fill_form_pdf(form, copy, filed, flatten=True)
    packet = tmp_path / "packet.pdf"
    with pymupdf.open(filed) as doc:  # type: ignore[no-untyped-call]
        doc.new_page(pno=0)
        doc.save(packet)
    imported = rpc.handle_request(
        {"method": "ingest.filed_return", "params": {**params, "path": str(packet)}}
    )
    assert imported["result"] == {agi["field_id"]: "-1,235"}
    assert rpc.current_input == model
    assert rpc.current_eval is ev
    assert rpc.handle_request(request)["result"] == lines
    # The 2025 form also mentions 2024. A prior-year copy must fail the page match.
    wrong_year = tmp_path / "wrong_year.pdf"
    with pymupdf.open(filed) as doc:  # type: ignore[no-untyped-call]
        page = doc[0]
        page.add_redact_annot(page.search_for("2025")[0], text="2024")
        page.apply_redactions()
        doc.save(wrong_year)
    with pytest.raises(ValueError, match="Could not match"):
        read_filed_amounts(form, wrong_year, 2025)
    with pytest.raises(ValueError, match="Could not match"):
        read_filed_amounts(ev.packs["ca"].forms["ca.form540"], packet, 2025)
    with pytest.raises(ValueError, match="No readable amounts"):
        read_filed_amounts(form, form.template_pdf_path, 2025)


def test_read_filed_amounts_trailing_decimal_point(tmp_path: Path) -> None:
    """Whole-dollar amounts printed with a trailing period (e.g. TurboTax) should be read."""
    repo = TaxPackRepository()
    form = repo.load("federal", 2025).forms["federal.form1040"]
    widgets = form.widget_map.widgets
    line_to_field = {f.line_id: f.field_id for f in form.field_map.fields if f.line_id}
    samples = {
        line_to_field["1a"]: ("85,500.", "85,500"),
        line_to_field["1h"]: ("0.", "0"),
        line_to_field["7a"]: ("(3,000.)", "-3,000"),
        line_to_field["11a"]: ("82,500.", "82,500"),
        line_to_field["11b"]: ("82,500.", "82,500"),
    }
    filed = tmp_path / "trailing_dot.pdf"
    with pymupdf.open(form.template_pdf_path) as doc:  # type: ignore[no-untyped-call]
        for field_id, (printed, _) in samples.items():
            box = widgets[field_id]
            page = doc[box.page - 1]
            page.insert_text((box.rect[0] + 4, box.rect[3] - 2), printed, fontsize=9)
        doc.save(filed)
    assert read_filed_amounts(form, filed, 2025) == {
        field_id: expected for field_id, (_, expected) in samples.items()
    }
