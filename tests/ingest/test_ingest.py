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
from swiftfile.model import (
    W2,
    Form1095A,
    Form1098,
    Form1098E,
    Form1098T,
    Form1099B,
    Form1099DIV,
    Form1099INT,
    Form1099MISC,
    Form1099OID,
    Form1099R,
    Form1099SA,
    FormSSA1099,
)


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


def test_mixed_text_cover_and_scanned_1099int_refuses_empty_draft(tmp_path: Path) -> None:
    pdf = tmp_path / "mixed_scanned_1099int.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p1 = doc.new_page(width=612, height=792)
    p1.insert_text(
        (72, 72),
        "Important Tax Return Document Enclosed: Form 1099-INT Interest Income",
        fontsize=11,
    )
    # Page 2: full-page raster image with no selectable text layer
    p2 = doc.new_page(width=612, height=792)
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 100, 100), False)  # type: ignore[no-untyped-call]
    pix.clear_with(240)  # type: ignore[no-untyped-call]
    p2.insert_image(p2.rect, pixmap=pix)  # type: ignore[no-untyped-call]
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    assert res.is_scanned_pdf is True
    assert not res.candidates
    assert any("Page(s) 2" in w and "scanned image" in w for w in res.warnings)


def test_consolidated_pdf_extracts_1099b_div_int_and_warns_section_1256(tmp_path: Path) -> None:
    pdf = tmp_path / "consolidated.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]

    # Page 1: 1099-DIV + 1099-INT summary totals
    p1 = doc.new_page(width=612, height=792)
    p1_lines = [
        (36, 40, "2025 Consolidated Tax Statement — Example Brokerage LLC"),
        (36, 60, "1099-DIV Dividends and Distributions"),
        (36, 78, "Total Ordinary Dividends 1099-DIV Box 1a   125.50"),
        (36, 96, "Total Qualified Dividends 1099-DIV Box 1b   80.25"),
        (36, 114, "Total Federal Income Tax Withheld 1099-DIV Box 4   0.00"),
        (36, 144, "1099-INT Interest Income"),
        (36, 162, "Total Interest Income 1099-INT Box 1   42.10"),
        (36, 180, "Total Federal Income Tax Withheld 1099-INT Box 4   0.00"),
    ]
    for x, y, txt in p1_lines:
        p1.insert_text((x, y), txt, fontsize=9)

    # Page 2: 1099-B detail table
    p2 = doc.new_page(width=792, height=612)
    p2_lines = [
        (36, 40, "2025 1099-B Proceeds from Broker and Barter Exchange Transactions   OMB No. 1545-0715"),
        (36, 58, "SHORT TERM TRANSACTIONS FOR COVERED TAX LOTS Report on Form 8949, Part I with Box A checked. Basis is provided to the IRS."),
        (36, 76, "1a- Description of property/CUSIP/Symbol"),
        (40, 92, "1c- Date sold   Quantity   1d- Proceeds   1b- Date acquired   1e- Cost basis   Gain or loss(-)"),
        (36, 112, "ORION CLOUD CORP COMMON STOCK / CUSIP: 68621A104 / Symbol: ORCLX"),
        (40, 128, "06/15/25   10.000   2,100.00   01/10/25   1,500.00   600.00   Sale"),
        (36, 148, "Totals :   2,100.00   1,500.00   600.00"),
    ]
    for x, y, txt in p2_lines:
        p2.insert_text((x, y), txt, fontsize=8)

    # Page 3: Unsupported Section 1256 options section with non-zero total
    p3 = doc.new_page(width=612, height=792)
    p3.insert_text((36, 40), "Options - Section 1256 Contracts", fontsize=10)
    p3.insert_text((36, 62), "Total Realized Gain/(Loss)   1,250.00", fontsize=9)

    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    assert not res.is_scanned_pdf
    by_type = {c.doc_type: c for c in res.candidates}
    assert set(by_type) == {"1099_b", "1099_div", "1099_int"}

    f_b = Form1099B.model_validate(by_type["1099_b"].payload)
    assert len(f_b.lots) == 1
    assert f_b.lots[0].proceeds == 2100_00

    f_div = Form1099DIV.model_validate(by_type["1099_div"].payload)
    assert f_div.box1a_ordinary_dividends == 125_50
    assert f_div.box1b_qualified_dividends == 80_25
    assert "box1a_ordinary_dividends" in by_type["1099_div"].review

    f_int = Form1099INT.model_validate(by_type["1099_int"].payload)
    assert f_int.box1_interest_income == 42_10
    assert "box1_interest_income" in by_type["1099_int"].review

    assert any("Section 1256" in w for w in res.warnings)


def test_side_by_side_1099_int_and_div_summary_columns(tmp_path: Path) -> None:
    pdf = tmp_path / "side_by_side.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=612, height=792)
    items = [
        (36, 60, "Form 1099-INT 2025 Interest Income"),
        (320, 60, "Form 1099-DIV 2025 Dividends and Distributions"),
        (36, 82, "1 Interest income"),
        (250, 82, "115.25"),
        (320, 82, "1a Total ordinary dividends"),
        (540, 82, "420.80"),
        (36, 102, "3 Interest on U.S. Savings Bonds"),
        (250, 102, "45.00"),
        (320, 102, "1b Qualified dividends"),
        (540, 102, "310.40"),
        (36, 122, "4 Federal income tax withheld"),
        (250, 122, "10.00"),
        (320, 122, "4 Federal income tax withheld"),
        (540, 122, "0.00"),
    ]
    for x, y, txt in items:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    by_type = {c.doc_type: c for c in res.candidates}
    assert set(by_type) == {"1099_int", "1099_div"}
    f_int = Form1099INT.model_validate(by_type["1099_int"].payload)
    assert f_int.box1_interest_income == 115_25
    assert f_int.box3_us_savings_bonds_interest == 45_00
    assert f_int.box4_federal_income_tax_withheld == 10_00
    f_div = Form1099DIV.model_validate(by_type["1099_div"].payload)
    assert f_div.box1a_ordinary_dividends == 420_80
    assert f_div.box1b_qualified_dividends == 310_40
    assert f_div.box4_federal_income_tax_withheld == 0


def test_1099r_irs_box_grid_label_above_value(tmp_path: Path) -> None:
    pdf = tmp_path / "1099r_grid.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=612, height=792)
    items = [
        (36, 40, "Form 1099-R Distributions From Pensions, Annuities, Retirement 2025"),
        (36, 62, "PAYER'S name:"),
        (36, 76, "Example Retirement Trust"),
        (320, 62, "1 Gross distribution"),
        (450, 62, "2a Taxable amount"),
        (340, 82, "12,500.00"),
        (470, 82, "10,000.00"),
        (320, 112, "3 Capital gain"),
        (450, 112, "4 Federal income tax withheld"),
        (470, 132, "1,250.00"),
        (320, 158, "7 Distribution code(s)"),
        (450, 158, "8 Other"),
        (340, 176, "7"),
    ]
    for x, y, txt in items:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    assert len(res.candidates) == 1
    assert res.candidates[0].doc_type == "1099_r"
    f_r = Form1099R.model_validate(res.candidates[0].payload)
    assert f_r.payer_name == "Example Retirement Trust"
    assert f_r.box1_gross_distribution == 12500_00
    assert f_r.box2a_taxable_amount == 10000_00
    assert f_r.box4_federal_income_tax_withheld == 1250_00
    assert f_r.box7_distribution_code == "7"


def test_form_1098_mortgage_interest_pdf(tmp_path: Path) -> None:
    pdf = tmp_path / "form1098.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=612, height=792)
    items = [
        (36, 40, "Form 1098 Mortgage Interest Statement 2025"),
        (36, 62, "RECIPIENT'S/LENDER'S name:"),
        (36, 76, "Pacific Home Lending LLC"),
        (320, 62, "1 Mortgage interest received from payer(s)/borrower(s)"),
        (340, 82, "14,250.75"),
        (320, 112, "5 Mortgage insurance premiums"),
        (460, 112, "6 Points paid"),
        (340, 132, "600.00"),
        (470, 132, "1,200.00"),
        (320, 162, "10 Property taxes"),
        (340, 182, "5,400.00"),
    ]
    for x, y, txt in items:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    res = parse_digital_pdf(pdf)
    assert len(res.candidates) == 1
    assert res.candidates[0].doc_type == "1098"
    f1098 = Form1098.model_validate(res.candidates[0].payload)
    assert f1098.lender_name == "Pacific Home Lending LLC"
    assert f1098.box1_mortgage_interest_received == 14250_75
    assert f1098.box5_mortgage_insurance_premiums == 600_00
    assert f1098.box6_points_paid == 1200_00
    assert f1098.box10_property_taxes == 5400_00


def test_additional_information_return_pdfs(tmp_path: Path) -> None:
    # 1099-MISC (box-grid layout)
    misc_pdf = _make_text_pdf(
        tmp_path / "1099misc.pdf",
        [
            "Form 1099-MISC Miscellaneous Information 2025",
            "PAYER'S name: Acme Publishing LLC",
            "1 Rents 0.00",
            "2 Royalties 1,850.25",
            "3 Other income 250.00",
            "4 Federal income tax withheld 120.00",
            "8 Substitute payments 45.10",
        ],
    )
    misc_res = parse_digital_pdf(misc_pdf)
    assert [c.doc_type for c in misc_res.candidates] == ["1099_misc"]
    f_misc = Form1099MISC.model_validate(misc_res.candidates[0].payload)
    assert f_misc.box2_royalties == 1850_25
    assert f_misc.box3_other_income == 250_00
    assert f_misc.box4_federal_income_tax_withheld == 120_00
    assert f_misc.box8_substitute_payments == 45_10

    # 1099-OID
    oid_pdf = _make_text_pdf(
        tmp_path / "1099oid.pdf",
        [
            "Form 1099-OID Original Issue Discount 2025",
            "PAYER'S name: Treasury Direct",
            "1 Original issue discount for 2025 320.40",
            "2 Other periodic interest 15.00",
            "8 Original issue discount on U.S. Treasury obligations 320.40",
            "11 Tax-exempt OID 0.00",
        ],
    )
    oid_res = parse_digital_pdf(oid_pdf)
    assert [c.doc_type for c in oid_res.candidates] == ["1099_oid"]
    f_oid = Form1099OID.model_validate(oid_res.candidates[0].payload)
    assert f_oid.box1_original_issue_discount == 320_40
    assert f_oid.box2_other_periodic_interest == 15_00
    assert f_oid.box8_oid_on_us_treasury == 320_40

    # 1098-E
    e_pdf = _make_text_pdf(
        tmp_path / "1098e.pdf",
        [
            "Form 1098-E Student Loan Interest Statement 2025",
            "RECIPIENT'S/LENDER'S name: Great Lakes Servicing",
            "1 Student loan interest received by lender 1,920.00",
        ],
    )
    e_res = parse_digital_pdf(e_pdf)
    assert [c.doc_type for c in e_res.candidates] == ["1098_e"]
    f_e = Form1098E.model_validate(e_res.candidates[0].payload)
    assert f_e.lender_name == "Great Lakes Servicing"
    assert f_e.box1_student_loan_interest_received == 1920_00

    # 1098-T
    t_pdf = _make_text_pdf(
        tmp_path / "1098t.pdf",
        [
            "Form 1098-T Tuition Statement 2025",
            "FILER'S name: State University",
            "1 Payments received for qualified tuition and related expenses 14,500.00",
            "5 Scholarships or grants 3,200.00",
        ],
    )
    t_res = parse_digital_pdf(t_pdf)
    assert [c.doc_type for c in t_res.candidates] == ["1098_t"]
    f_t = Form1098T.model_validate(t_res.candidates[0].payload)
    assert f_t.institution_name == "State University"
    assert f_t.box1_payments_received == 14500_00
    assert f_t.box5_scholarships_or_grants == 3200_00

    # 1099-SA
    sa_pdf = _make_text_pdf(
        tmp_path / "1099sa.pdf",
        [
            "Form 1099-SA Distributions From an HSA, Archer MSA, or Medicare Advantage MSA 2025",
            "TRUSTEE'S/PAYER'S name: Fidelity HSA",
            "1 Gross distribution 2,150.00",
            "2 Earnings on excess contributions 0.00",
            "3 Distribution code 1",
        ],
    )
    sa_res = parse_digital_pdf(sa_pdf)
    assert [c.doc_type for c in sa_res.candidates] == ["1099_sa"]
    f_sa = Form1099SA.model_validate(sa_res.candidates[0].payload)
    assert f_sa.trustee_name == "Fidelity HSA"
    assert f_sa.box1_gross_distribution == 2150_00
    assert f_sa.box3_distribution_code == "1"

    # SSA-1099
    ssa_pdf = _make_text_pdf(
        tmp_path / "ssa1099.pdf",
        [
            "Form SSA-1099 Social Security Benefit Statement 2025",
            "Box 3 Benefits Paid in 2025 28,400.00",
            "Box 4 Benefits Repaid to SSA in 2025 0.00",
            "Box 5 Net Benefits for 2025 28,400.00",
            "Box 6 Voluntary Federal Income Tax Withheld 2,840.00",
        ],
    )
    ssa_res = parse_digital_pdf(ssa_pdf)
    assert [c.doc_type for c in ssa_res.candidates] == ["ssa_1099"]
    f_ssa = FormSSA1099.model_validate(ssa_res.candidates[0].payload)
    assert f_ssa.box3_benefits_paid == 28400_00
    assert f_ssa.box5_net_benefits == 28400_00
    assert f_ssa.box6_voluntary_federal_tax_withheld == 2840_00

    # 1095-A
    a1095_pdf = _make_text_pdf(
        tmp_path / "1095a.pdf",
        [
            "Form 1095-A Health Insurance Marketplace Statement 2025",
            "1 Marketplace identifier: CA-MARKET-01",
            "33 Annual Totals   7,200.00   8,400.00   4,800.00",
        ],
    )
    a1095_res = parse_digital_pdf(a1095_pdf)
    assert [c.doc_type for c in a1095_res.candidates] == ["1095_a"]
    f_1095a = Form1095A.model_validate(a1095_res.candidates[0].payload)
    assert f_1095a.marketplace_id == "CA-MARKET-01"
    assert f_1095a.annual_enrollment_premiums == 7200_00
    assert f_1095a.annual_slcsp_premium == 8400_00
    assert f_1095a.annual_advance_ptc == 4800_00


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
