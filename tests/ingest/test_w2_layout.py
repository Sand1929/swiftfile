"""Synthetic W-2s: print all labels before the data, in a different reading order."""

import base64
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.ingest import parse_digital_pdf
from swiftfile.model import W2
from swiftfile.rpc.server import SwiftFileRpcServer


def _form(
    page: Any,
    *,
    offset: int = 0,
    scale: float = 1,
    employee: str = "Pat Example",
    withholding: str = "1234.56",
    missing: bool = False,
) -> None:
    def put(x: int, y: int, text: str, size: int = 7) -> None:
        page.insert_text((x * scale, offset + y * scale), text, fontsize=size * scale)

    put(42, 68, "b Employer identification number")
    put(42, 92, "c Employer's name, address, and ZIP code")
    put(42, 164, "d Control number")
    put(42, 188, "e Employee's first name")
    for i, label in enumerate(
        (
            "Wages, tips, other compensation",
            "Federal income tax withheld",
            "Social security wages",
            "Social security tax withheld",
            "Medicare wages and tips",
            "Medicare tax withheld",
        )
    ):
        put(339 + 122 * (i % 2), 68 + 24 * (i // 2), f"{i + 1} {label}")
    put(458, 164, "10 Dependent care benefits")
    put(458, 188, "12a See instructions for box 12")
    put(458, 212, "12b")
    put(335, 212, "13 Statutory     Retirement     Third-party")
    put(335, 236, "14 Other")
    for x, label in (
        (38, "15 State"),
        (197, "16 State wages"),
        (284, "17 State income tax"),
        (363, "18 Local wages"),
        (449, "19 Local income tax"),
        (529, "20 Locality"),
    ):
        put(x, 296, label)
    put(36, 358, "Form W-2 Wage and Tax Statement", 12)
    put(270, 358, "2025", 16)
    for x in (349, 385, 421):
        page.draw_rect((x * scale, offset + 216 * scale, (x + 10) * scale, offset + 226 * scale))
    page.draw_line(
        (386 * scale, offset + 217 * scale), (394 * scale, offset + 225 * scale), width=1.5 * scale
    )
    for y, state, wage, tax in ((312, "CA", "35000.25", "401.23"), (330, "NY", "2500.00", "0.00")):
        put(38, y, state, 10)
        put(70, y, "ID-12345", 10)
        put(196, y, wage, 10)
        put(282, y, tax, 10)
    put(362, 312, "1200.00", 10)
    put(450, 312, "12.00", 10)
    put(531, 312, "Town", 10)
    put(333, 250, "SDI: 123.45", 8)
    put(467, 202, "DD", 10)
    put(490, 202, "3,456.78", 10)
    put(467, 226, "D", 10)
    put(490, 226, "100.00", 10)
    put(39, 207, employee, 10)
    put(39, 111, "Example Labs Inc", 10)
    put(39, 130, "123 Any Street", 10)
    put(37, 81, "12-3456789", 10)
    values = ("37500.25", withholding, "40,000.00", "2480.00", "40000.00", "580.00")
    for i in reversed(range(6)):
        if missing and i == 0:
            continue
        put(333 + 122 * (i % 2), 81 + 24 * (i // 2), values[i], 10)


def test_grid_reconciliation_and_preview(tmp_path: Path) -> None:
    path = tmp_path / "copies.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        for scale in (1.0, 0.75, 0.93):
            doc.new_page().insert_text((40, 50), "Instructions for Form W-2. See Box 1.")
            _form(doc.new_page(), offset=17, scale=scale)
        doc.save(str(path))
    result = parse_digital_pdf(path, filer_id="spouse")
    assert len(result.candidates) == 1
    candidate = result.candidates[0]
    assert candidate.tax_year == 2025
    assert not result.warnings
    assert candidate.review["box10_dependent_care_benefits"].status == "blank"
    assert "box10_dependent_care_benefits" not in candidate.payload
    assert candidate.review["box1_wages"].status == "verified"
    assert [s.page for s in candidate.review["box1_wages"].sources] == [2, 4, 6]
    w2 = W2.model_validate(candidate.payload)
    assert w2.filer_id == "spouse"
    assert w2.employer_name == "Example Labs Inc"
    assert w2.employer_ein == "12-3456789"
    assert w2.box1_wages == 37500_25
    assert w2.box2_federal_income_tax_withheld == 1234_56
    assert w2.box3_social_security_wages == 40000_00
    assert w2.box4_social_security_tax_withheld == 2480_00
    assert w2.box5_medicare_wages == 40000_00
    assert w2.box6_medicare_tax_withheld == 580_00
    assert [(i.code, i.amount) for i in w2.box12_items] == [("DD", 3456_78), ("D", 100_00)]
    assert w2.box13_retirement_plan
    assert not w2.box13_statutory_employee and not w2.box13_third_party_sick_pay
    assert [(i.label, i.amount) for i in w2.box14_items] == [("SDI", 123_45)]
    assert len(w2.state_rows) == 2
    ca, ny = w2.state_rows
    assert ca.state == "CA" and ca.employer_state_id == "ID-12345"
    assert (ca.box16_state_wages, ca.box17_state_income_tax) == (35000_25, 401_23)
    assert (ca.box18_local_wages, ca.box19_local_income_tax, ca.box20_locality_name) == (
        1200_00,
        12_00,
        "Town",
    )
    assert (ny.state, ny.box16_state_wages, ny.box17_state_income_tax) == ("NY", 2500_00, 0)

    rpc = SwiftFileRpcServer()
    params = {"path": str(path), "page": 2}
    response = rpc.handle_request({"method": "ingest.parse_file", "params": params})["result"]
    assert "Pat Example" not in str(response)
    source = response["candidates"][0]["review"]["box1_wages"]["sources"][0]
    left, top, right, bottom = source["bbox"]
    assert 0 <= left < 350 / 595 < right <= 1
    assert 0 <= top < 95 / 842 < bottom <= 1
    preview = rpc.handle_request({"method": "ingest.preview_page", "params": params})
    assert base64.b64decode(preview["result"]).startswith(b"\x89PNG")
    params["page"] = 0
    assert "error" in rpc.handle_request({"method": "ingest.preview_page", "params": params})
    assert rpc.current_input is None


def test_conflicting_copies_and_separate_employee(tmp_path: Path) -> None:
    path = tmp_path / "forms.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page()
        _form(page)
        _form(page, offset=400, withholding="1250.00")
        _form(doc.new_page(), employee="Other Filer")
        doc.save(str(path))
    first, second = parse_digital_pdf(path).candidates
    assert first.review["box2_federal_income_tax_withheld"].status == "conflict"
    assert first.review["box1_wages"].status == "verified"
    assert any("Conflicting" in warning for warning in first.warnings)
    assert second.review["box1_wages"].status == "extracted"


def test_state_copies_preserve_distinct_rows(tmp_path: Path) -> None:
    path = tmp_path / "states.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        for state in ("CA", "NY", "CA"):
            doc.new_page().insert_text(
                (30, 50),
                "Form W-2 2025\nEIN: 12-3456789\nBox c: Example Labs Inc\n"
                "Box 1: 40000.00\nBox 2: 4000.00\nBox 3: 40000.00\n"
                "Box 4: 2480.00\nBox 5: 40000.00\nBox 6: 580.00\n"
                f"15 State {state} 16 State wages 20000.00 17 State income tax 300.00",
            )
        doc.save(str(path))
    (candidate,) = parse_digital_pdf(path).candidates
    assert [row["state"] for row in candidate.payload["state_rows"]] == ["CA", "NY"]
    assert candidate.review["state_rows"].status == "extracted"


def test_missing_value_is_not_zero(tmp_path: Path) -> None:
    path = tmp_path / "missing.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        _form(doc.new_page(), missing=True, withholding="0.00")
        doc.save(str(path))
    (candidate,) = parse_digital_pdf(path).candidates
    assert "box1_wages" not in candidate.payload
    assert candidate.review["box1_wages"].status == "missing"
    assert candidate.payload["box2_federal_income_tax_withheld"] == 0
    assert candidate.review["box2_federal_income_tax_withheld"].status == "extracted"
    assert any("Incomplete" in w for w in candidate.warnings)


def test_widget_and_inline_validation(tmp_path: Path) -> None:
    path = tmp_path / "fields.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page()
        page.insert_text(
            (50, 50),
            "Form W-2 2024\nEmployer's name:\nd Control number\nBox 2: 15000.00\nBox 12a: ZZ 99.00",
        )
        widget = pymupdf.Widget()  # type: ignore[no-untyped-call]
        widget.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT  # type: ignore[attr-defined]
        widget.field_name = "W2.Box1"
        widget.field_value = "12345.67"
        widget.rect = pymupdf.Rect(50, 200, 200, 220)  # type: ignore[no-untyped-call]
        page.add_widget(widget)
        doc.save(str(path))
    (candidate,) = parse_digital_pdf(path).candidates
    assert candidate.tax_year == 2024
    assert candidate.payload["box1_wages"] == 12345_67
    assert candidate.payload["box2_federal_income_tax_withheld"] == 15000_00
    assert "employer_name" not in candidate.payload
    assert any("exceeds" in w for w in candidate.warnings)
    assert any("Unrecognized" in w for w in candidate.warnings)
