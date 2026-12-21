"""Tests for deterministic digital PDF, CSV, and TXF document ingestion."""

from __future__ import annotations

from pathlib import Path

import pymupdf

from swiftfile.ingest import (
    parse_csv_1099b,
    parse_digital_pdf,
    parse_document_file,
    parse_txf_1099b,
)
from swiftfile.model import W2, Form1099B, Form1099INT


def _make_text_pdf(path: Path, lines: list[str]) -> Path:
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    page = doc.new_page(width=612, height=792)
    y = 72
    for line in lines:
        page.insert_text((72, y), line, fontsize=11)
        y += 18
    doc.save(str(path))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]
    return path


def test_parse_digital_w2_pdf(tmp_path: Path) -> None:
    pdf = _make_text_pdf(
        tmp_path / "w2.pdf",
        [
            "Form W-2 Wage and Tax Statement 2025",
            "b Employer identification number (EIN): 12-3456789",
            "c Employer's name, address, and ZIP code:",
            "Acme Robotics Inc",
            "1 Wages, tips, other compensation 85,000.00",
            "2 Federal income tax withheld 12,345.67",
            "3 Social security wages 85,000.00",
            "4 Social security tax withheld 5,270.00",
            "5 Medicare wages and tips 85,000.00",
            "6 Medicare tax withheld 1,232.50",
            "Box 12a: W 1,500.00",
            "15 State CA   16 State wages 85,000.00   17 State income tax 4,500.00",
        ],
    )
    res = parse_digital_pdf(pdf)
    assert not res.is_scanned_pdf
    assert len(res.candidates) == 1
    cand = res.candidates[0]
    assert cand.doc_type == "w2"
    w2 = W2.model_validate(cand.payload)
    assert w2.employer_name == "Acme Robotics Inc"
    assert w2.employer_ein == "12-3456789"
    assert w2.box1_wages == 85000_00
    assert w2.box2_federal_income_tax_withheld == 12345_67
    assert len(w2.box12_items) == 1
    assert w2.box12_items[0].code == "W"
    assert w2.box12_items[0].amount == 1500_00
    assert len(w2.state_rows) == 1
    assert w2.state_rows[0].state == "CA"
    assert w2.state_rows[0].box17_state_income_tax == 4500_00


def test_parse_digital_1099_int_pdf(tmp_path: Path) -> None:
    pdf = _make_text_pdf(
        tmp_path / "1099int.pdf",
        [
            "Form 1099-INT Interest Income 2025",
            "PAYER'S name, street address:",
            "First Online Bank",
            "1 Interest income 425.50",
            "3 Interest on U.S. Savings Bonds and Treasury obligations 150.00",
            "4 Federal income tax withheld 0.00",
            "8 Tax-exempt interest 75.00",
        ],
    )
    res = parse_document_file(pdf)
    assert len(res.candidates) == 1
    f_int = Form1099INT.model_validate(res.candidates[0].payload)
    assert f_int.payer_name == "First Online Bank"
    assert f_int.box1_interest_income == 425_50
    assert f_int.box3_us_savings_bonds_interest == 150_00
    assert f_int.box8_tax_exempt_interest == 75_00


def test_scanned_pdf_detected_cleanly(tmp_path: Path) -> None:
    pdf = tmp_path / "scanned.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    doc.new_page(width=612, height=792)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    assert res.is_scanned_pdf is True
    assert not res.candidates
    assert any("scanned image" in w for w in res.warnings)


def test_parse_csv_and_txf_1099b(tmp_path: Path) -> None:
    csv_file = tmp_path / "broker.csv"
    csv_file.write_text(
        "Description,Date Acquired,Date Sold,Proceeds,Cost Basis,Wash Sale,Term,Covered\n"
        '10 sh AAPL,2022-01-10,2025-06-15,"$2,100.00","$1,500.00",0.00,Long,Yes\n'
        "5 sh NVDA,2025-02-01,2025-05-01,700.00,800.00,100.00,Short,Yes\n",
        encoding="utf-8",
    )
    csv_res = parse_csv_1099b(csv_file)
    f1099b_csv = Form1099B.model_validate(csv_res.candidates[0].payload)
    assert len(f1099b_csv.lots) == 2
    assert f1099b_csv.lots[0].term == "long"
    assert f1099b_csv.lots[0].proceeds == 2100_00
    assert f1099b_csv.lots[1].adjustment_code == "W"
    assert f1099b_csv.lots[1].adjustment_amount == 100_00

    txf_file = tmp_path / "broker.txf"
    txf_file.write_text(
        "V042\nAFidelity\nD01/31/2026\n^\n"
        "TD\nN323\nC1\nL1\nP100 sh VTI\nD01/15/2020\nD08/20/2025\n$15000.00\n$25000.00\n^\n",
        encoding="utf-8",
    )
    txf_res = parse_txf_1099b(txf_file)
    f1099b_txf = Form1099B.model_validate(txf_res.candidates[0].payload)
    assert len(f1099b_txf.lots) == 1
    assert f1099b_txf.lots[0].description == "100 sh VTI"
    assert f1099b_txf.lots[0].cost_basis == 15000_00
    assert f1099b_txf.lots[0].proceeds == 25000_00
    assert f1099b_txf.lots[0].term == "long"
