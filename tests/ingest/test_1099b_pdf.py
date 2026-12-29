"""Tests for offline Form 1099-B / 1099-DA PDF ingestion backed by the BiGRU-ONNX classifier."""

from __future__ import annotations

import json
from pathlib import Path

import pymupdf
import pytest

from swiftfile.ingest import (
    Form1099BRowClassifier,
    parse_1099b_pdf_detailed,
    parse_digital_pdf,
)
from swiftfile.ingest.form1099b_classifier import TableRowInput, default_artifact_dir
from swiftfile.ingest.form1099b_parser import _column_wash_cents
from swiftfile.ingest.form1099b_sections import HEADS, SectionState
from swiftfile.model import Form1099B


def _build_grouped_option_and_stock_pdf(path: Path, *, corrupt_batch_total: bool = False) -> Path:
    doc = pymupdf.open()  # type: ignore[no-untyped-call]

    # Page 1: header + 4 of 5 option batch legs
    p1 = doc.new_page(width=792, height=612)
    rows_p1 = [
        (36, 32, "Page 1 of 2"),
        (36, 48, "Robinhood Securities LLC   Account 111222333"),
        (36, 62, "2025 1099-B*   Proceeds from Broker and Barter Exchange Transactions   OMB No. 1545-0715"),
        (36, 80, "SHORT TERM TRANSACTIONS FOR COVERED TAX LOTS Report on Form 8949, Part I with Box A checked. Basis is provided to the IRS."),
        (36, 96, "1a- Description of property/CUSIP/Symbol"),
        (40, 110, "1c- Date sold   Quantity   1d- Proceeds   1b- Date acquired   1e- Cost basis   1g- Wash   Gain or loss(-)   Additional information"),
        (36, 128, "ACME 03/21/2025 CALL $50.00 / CUSIP: / Symbol:"),
        (150, 142, "5 transactions for 02/20/25. Total proceeds and cost reported to the IRS."),
        (165, 156, "1.000   619.98   02/18/25   540.00   ...   79.98   1 of 5 - Option sale to close-call 25"),
        (165, 168, "2.000   1,239.96   02/18/25   1,080.00   ...   159.96   2 of 5 - Option sale to close-call 25"),
        (165, 180, "1.000   719.97   02/18/25   540.00   ...   179.97   3 of 5 - Option sale to close-call 25"),
        (165, 192, "1.000   749.97   02/18/25   540.00   ...   209.97   4 of 5 - Option sale to close-call 25"),
    ]
    for x, y, txt in rows_p1:
        p1.insert_text((x, y), txt, fontsize=8)

    # Page 2: continuation + leg 5 of 5 + batch total + ordinary stock sale + category total
    p2 = doc.new_page(width=792, height=612)
    bt_proceeds = "4,239.85" if corrupt_batch_total else "4,139.85"
    rows_p2 = [
        (36, 32, "Page 2 of 2"),
        (36, 48, "Robinhood Securities LLC   Account 111222333"),
        (36, 62, "2025 1099-B*   Proceeds from Broker and Barter Exchange Transactions (continued)   OMB No. 1545-0715"),
        (36, 80, "SHORT TERM TRANSACTIONS FOR COVERED TAX LOTS Report on Form 8949, Part I with Box A checked. Basis is provided to the IRS."),
        (36, 96, "1a- Description of property/CUSIP/Symbol"),
        (40, 110, "1c- Date sold   Quantity   1d- Proceeds   1b- Date acquired   1e- Cost basis   1g- Wash   Gain or loss(-)   Additional information"),
        (36, 128, "ACME 03/21/2025 CALL $50.00 / CUSIP: / Symbol: (cont'd)"),
        (165, 142, "1.000   809.97   02/18/25   540.00   ...   269.97   5 of 5 - Option sale to close-call 25"),
        (40, 156, f"02/20/25   6.000   {bt_proceeds}   Various   3,240.00   ...   899.85   Total of 5 transactions"),
        (36, 174, "ORION CLOUD CORP COMMON STOCK / CUSIP: 68621A104 / Symbol: ORCLX"),
        (40, 188, "06/15/25   10.000   2,100.00   01/10/25   1,500.00   ...   600.00   Sale 25"),
        (36, 206, "Totals :   6,239.85   4,740.00   1,499.85"),
    ]
    for x, y, txt in rows_p2:
        p2.insert_text((x, y), txt, fontsize=8)

    doc.save(str(path))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]
    return path


def test_bundled_onnx_artifact_loads_and_verifies_checksum() -> None:
    clf = Form1099BRowClassifier()
    assert not clf.used_fallback
    assert clf.model_version == "compact_bigru_onnx@0.3.0"
    assert clf.has_sections


def test_parse_1099b_pdf_cross_page_options_and_stock(tmp_path: Path) -> None:
    pdf = _build_grouped_option_and_stock_pdf(tmp_path / "grouped.pdf")
    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        detailed = parse_1099b_pdf_detailed(doc)

    assert not detailed.used_fallback
    assert len(detailed.rejected_groups) == 0
    assert len(detailed.editable_lots) == 1
    assert len(detailed.review_only_lots) == 5
    assert all(not r.eligible_for_auto_filing for r in detailed.review_only_lots)
    assert all(r.row_label == "option_close" for r in detailed.review_only_lots)
    assert sum(r.proceeds_cents or 0 for r in detailed.review_only_lots) == 4139_85
    assert detailed.editable_lots[0].proceeds_cents == 2100_00
    assert detailed.editable_lots[0].cost_basis_cents == 1500_00
    assert detailed.editable_lots[0].form8949_box == "A"
    assert detailed.editable_lots[0].section_row_ids

    # End-to-end parse_digital_pdf() returns strict valid Form1099B payload (options stay out of auto-filing)
    ingest_res = parse_digital_pdf(pdf)
    assert not ingest_res.is_scanned_pdf
    assert len(ingest_res.candidates) == 1
    cand = ingest_res.candidates[0]
    assert cand.doc_type == "1099_b"
    f1099b = Form1099B.model_validate(cand.payload)
    assert len(f1099b.lots) == 1
    assert f1099b.lots[0].proceeds == 2100_00
    assert f1099b.lots[0].cost_basis == 1500_00
    assert "lots.0" in cand.review
    assert cand.review["lots.0"].sources[0].page == 2
    assert any("option transaction row(s)" in w for w in cand.warnings)


def test_corrupted_batch_total_rejected(tmp_path: Path) -> None:
    pdf = _build_grouped_option_and_stock_pdf(tmp_path / "corrupt.pdf", corrupt_batch_total=True)
    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        detailed = parse_1099b_pdf_detailed(doc)

    assert len(detailed.rejected_groups) == 1
    assert detailed.rejected_groups[0].reason_code == "batch_reconciliation_failed"
    assert len(detailed.review_only_lots) == 0
    assert len(detailed.editable_lots) == 1


def test_mixed_1099int_and_1099b_page_ignores_int_rows(tmp_path: Path) -> None:
    pdf = tmp_path / "mixed.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=612, height=792)
    lines = [
        (36, 40, "SECTION 2 — FORM 1099-INT: INTEREST INCOME (2025)"),
        (36, 56, "1099-INT Detail by Security   CUSIP   Date   Interest (Box 1)   U.S. Treas. (Box 3)"),
        (36, 72, "U.S. Treasury Bill Matured   912797JX4   09/18/2025   $0.00   $512.40   $0.00"),
        (36, 88, "Total Form 1099-INT   $0.00   $512.40   $0.00"),
        (36, 120, "SECTION 4 — FORM 1099-B: PROCEEDS FROM BROKER TRANSACTIONS (2025) OMB No. 1545-0715"),
        (36, 136, "Part A: Short-Term Covered Transactions (Form 8949, Part I, Box A)"),
        (36, 152, "Quantity & Security (1a)   CUSIP   Acq. (1b)   Sold (1c)   Proceeds (1d)   Cost Basis (1e)"),
        (36, 168, "10.000 shs Example Corp   594918104   01/15/2025   08/20/2025   $4,350.00   $2,560.00"),
        (36, 184, "Subtotal — Short-Term Covered (Box A)   $4,350.00   $2,560.00"),
    ]
    for x, y, txt in lines:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    with pymupdf.open(pdf) as opened:  # type: ignore[no-untyped-call]
        res = parse_1099b_pdf_detailed(opened)
    assert len(res.editable_lots) == 1
    assert len(res.review_only_lots) == 0
    assert res.editable_lots[0].proceeds_cents == 4350_00


def test_1099da_unknown_basis_preserved_as_none(tmp_path: Path) -> None:
    pdf = tmp_path / "da.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=612, height=792)
    lines = [
        (36, 40, "2025 Form 1099-DA Digital Asset Proceeds from Broker Transactions"),
        (36, 56, "Short Term Transactions Without Cost Basis Available (Box H — Basis NOT provided to IRS)"),
        (36, 72, "1b-Name / 1a-Code for digital asset"),
        (36, 88, "1e-Date sold or disposed   1c-Number of units   1f-Proceeds   1d-Date acquired   1g-Cost or other basis"),
        (36, 104, "BTC / 4H95J0R2X"),
        (36, 120, "05/12/25   0.02500000   2,429.52   01/08/25   Unknown   Unknown"),
        (36, 136, "Total:   2,429.52   Unknown"),
    ]
    for x, y, txt in lines:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    with pymupdf.open(pdf) as opened:  # type: ignore[no-untyped-call]
        res = parse_1099b_pdf_detailed(opened)
    assert len(res.editable_lots) == 0
    assert len(res.review_only_lots) == 1
    lot = res.review_only_lots[0]
    assert lot.basis_is_unknown is True
    assert lot.cost_basis_cents is None
    assert lot.proceeds_cents == 2429_52
    assert any("unknown cost basis" in w for w in res.warnings)


def test_deterministic_fallback_when_artifact_absent_or_tampered(tmp_path: Path) -> None:
    pdf = _build_grouped_option_and_stock_pdf(tmp_path / "fb.pdf")

    # Missing directory -> fallback
    fb_missing = Form1099BRowClassifier(artifact_dir=tmp_path / "missing_dir")
    assert fb_missing.used_fallback

    # Tampered checksum -> fallback
    tamper_dir = tmp_path / "tampered"
    tamper_dir.mkdir()
    src = default_artifact_dir()
    (tamper_dir / "row_classifier.onnx").write_bytes((src / "row_classifier.onnx").read_bytes())
    (tamper_dir / "vocab.json").write_bytes((src / "vocab.json").read_bytes())
    bad_rec = json.loads((src / "release_record.json").read_text(encoding="utf-8"))
    bad_rec["artifact"]["files"]["row_classifier.onnx"]["sha256"] = "0" * 64
    (tamper_dir / "release_record.json").write_text(json.dumps(bad_rec), encoding="utf-8")
    fb_tamper = Form1099BRowClassifier(artifact_dir=tamper_dir, verify_checksum=True)
    assert fb_tamper.used_fallback

    # Fallback still parses the cross-page grouped option + stock PDF offline!
    with pymupdf.open(pdf) as opened:  # type: ignore[no-untyped-call]
        res = parse_1099b_pdf_detailed(opened, classifier=fb_missing)
    assert res.used_fallback
    assert len(res.editable_lots) == 1
    assert len(res.review_only_lots) == 5
    assert len(res.rejected_groups) == 0


def test_section_evidence_must_be_consistent_and_local() -> None:
    state = SectionState()
    keep = dict.fromkeys(HEADS, "keep")
    start = dict(keep, boundary="start", form="1099-B", term="long", proceeds="net")
    covered = dict(keep, boundary="continue", basis="reported", box="D")
    state.advance(1, "term", "", "other", False, start)
    state.advance(1, "basis", "Form 8949 Part II D", "other", False, covered)
    trade = state.advance(2, "sale", "", "ordinary_sale", True, keep)
    assert (trade.term, trade.basis, trade.box, trade.proceeds) == ("long", "reported", "D", "net")
    assert trade.evidence == ("term", "basis")
    assert not state.advance(4, "gap", "", "ordinary_sale", True, keep).box
    for text in ("Box A", "Box D or Box E", "D"):
        state.advance(4, "term", "", "other", False, start)
        assert state.advance(4, "basis", text, "other", False, covered).conflict
    state.advance(4, "term", "", "other", False, dict(start, term="short"))
    assert state.advance(4, "basis", "Box D", "other", False, covered).conflict


def test_section_model_bypasses_legacy_reader_and_checks_totals(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def forbid_legacy(*args: object) -> None:
        pytest.fail("Model inference must not use the legacy heading detector")

    monkeypatch.setattr("swiftfile.ingest.form1099b_parser._update_section", forbid_legacy)
    pdf = _build_grouped_option_and_stock_pdf(tmp_path / "totals.pdf")
    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        page = doc[1]
        (amount,) = page.search_for("6,239.85")
        page.add_redact_annot(amount)
        page.apply_redactions()
        page.insert_text((amount.x0, 206), "7,239.85", fontsize=8)
        result = parse_1099b_pdf_detailed(doc)
    assert not result.editable_lots
    assert any("total_mismatch" in r.review_reasons for r in result.review_only_lots)
    assert any(not c.passed for c in result.reconciliation_checks)


def test_unflagged_wash_requires_column_alignment_and_printed_gain() -> None:
    row = TableRowInput(
        row_id="sale", page_num=1, row_index_on_page=5,
        raw_text="120.00 140.00 0.00 15.00 (5.00)", masked_text="",
        x0=0.1, x1=0.9, y0=0.1, y1=0.11,
        is_page_start=False, is_page_end=False, section_caption="",
        form_type="1099-B", holding_period="short_term", basis_reported="covered",
        form8949_box="A", token_x_centers=[0.40, 0.48, 0.56, 0.64, 0.72],
    )
    assert _column_wash_cents(row, 0.63, 12000, 14000) == 1500
    assert _column_wash_cents(row, None, 12000, 14000) == 0
    row.raw_text = "120.00 140.00 0.00 15.00 (6.00)"
    assert _column_wash_cents(row, 0.63, 12000, 14000) is None
    # Brokers that print raw gain/loss (proceeds - basis) before wash adjustment
    row.raw_text = "120.00 140.00 0.00 15.00 (20.00)"
    assert _column_wash_cents(row, 0.63, 12000, 14000) == 1500


def test_rotated_page_source_bbox_matches_displayed_page(tmp_path: Path) -> None:
    pdf = _build_grouped_option_and_stock_pdf(tmp_path / "rotated.pdf")
    rotated = tmp_path / "rotated90.pdf"
    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        for page in doc:
            page.set_rotation(90)
        doc.save(str(rotated))

    with pymupdf.open(rotated) as doc:  # type: ignore[no-untyped-call]
        detailed = parse_1099b_pdf_detailed(doc)
        assert len(detailed.editable_lots) == 1
        assert len(detailed.review_only_lots) == 5
        cand = detailed.to_candidate()
        assert len(cand.review_items) == 5
        assert all(item["row_label"] == "option_close" for item in cand.review_items)
        lot = detailed.editable_lots[0]
        assert lot.source.bbox is not None
        page = doc[lot.source.page - 1]
        x0, y0, x1, y1 = lot.source.bbox
        clip = pymupdf.Rect(  # type: ignore[no-untyped-call]
            x0 * page.rect.width,
            y0 * page.rect.height,
            x1 * page.rect.width,
            y1 * page.rect.height,
        )
        words_in_clip = [
            w[4]
            for w in page.get_text("words")
            if (pymupdf.Rect(w[:4]) * page.rotation_matrix).intersects(clip)  # type: ignore[no-untyped-call]
        ]
        assert "06/15/25" in words_in_clip
        assert "2,100.00" in words_in_clip


def test_blank_basis_with_distant_withholding_not_coerced_to_zero(tmp_path: Path) -> None:
    pdf = tmp_path / "blank_basis_wh.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    p = doc.new_page(width=792, height=612)
    lines = [
        (36, 40, "2025 Form 1099-B Proceeds from Broker and Barter Exchange Transactions"),
        (36, 56, "NONCOVERED SECURITIES WITH UNDETERMINED TERM (Box 5 Noncovered security)"),
        (36, 72, "Description (Box 1a)"),
        (180, 72, "Date acquired"),
        (250, 72, "Date sold"),
        (320, 72, "Proceeds"),
        (400, 72, "Cost or other basis"),
        (680, 72, "Federal tax withheld"),
        (36, 92, "ACME 01/17/25 CALL $50.00 / CUSIP: 000000100"),
        (200, 108, "1.000   01/17/25"),
        (320, 108, "500.00"),
        (690, 108, "0.00"),
        (36, 128, "Total Noncovered Securities"),
        (320, 128, "500.00"),
        (690, 128, "0.00"),
    ]
    for x, y, txt in lines:
        p.insert_text((x, y), txt, fontsize=8)
    doc.save(str(pdf))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    with pymupdf.open(pdf) as opened:  # type: ignore[no-untyped-call]
        res = parse_1099b_pdf_detailed(opened)
    assert not res.editable_lots
    assert len(res.review_only_lots) == 1
    lot = res.review_only_lots[0]
    assert lot.proceeds_cents == 500_00
    assert lot.basis_is_unknown is True
    assert lot.cost_basis_cents is None
    cand = res.to_candidate()
    assert len(cand.review_items) == 1
    assert cand.review_items[0]["basis_is_unknown"] is True
    assert cand.review_items[0]["cost_basis"] is None
