"""Unit and regression tests covering PDF ingestion, layout, rendering, and comparison edge cases."""

from __future__ import annotations

import base64
from pathlib import Path

import pymupdf
import pytest

from swiftfile.comparison import _read_box, read_filed_amounts
from swiftfile.export import fill_form_pdf
from swiftfile.ingest import parse_1099b_pdf_detailed, parse_digital_pdf
from swiftfile.ingest.form1099b_parser import _extract_page_visual_rows
from swiftfile.ingest.pdf_layout import checkbox, preview_page, source
from swiftfile.model import W2, Form1099DIV, Form1099INT
from swiftfile.pipeline import evaluate_return
from swiftfile.taxpack import TaxPackRepository
from swiftfile.taxpack.models import WidgetBinding
from tests.engine.test_end_to_end_federal_ca import _sample_return
from tests.export.test_pdf_filler import _dark_fraction_in_rect, _decode_png_rgb
from tests.ingest.test_1099b_pdf import _build_grouped_option_and_stock_pdf
from tests.ingest.test_w2_layout import _form as _draw_w2_grid


def test_preview_page_scaling_rotation_ink_and_errors(tmp_path: Path) -> None:
    """preview_page respects zoom cap, page rotation, ink placement, and error handling."""
    # Standard letter page (612x792) -> zoom = 3 -> 1836x2376, plus distinct page 2
    letter = tmp_path / "letter.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pg.draw_rect((100, 100, 200, 150), fill=(0, 0, 0))
        pg2 = doc.new_page(width=612, height=792)
        pg2.draw_rect((350, 500, 450, 550), fill=(0, 0, 0))
        doc.save(str(letter))

    png_letter = base64.b64decode(preview_page(letter, 1))
    w, h, _ = _decode_png_rgb(png_letter)
    assert abs(w - 1836) <= 2 and abs(h - 2376) <= 2
    assert _dark_fraction_in_rect(png_letter, 612, 792, (100, 100, 200, 150)) > 0.9
    assert _dark_fraction_in_rect(png_letter, 612, 792, (350, 500, 450, 550)) < 0.01
    png_p2 = base64.b64decode(preview_page(letter, 2))
    assert _dark_fraction_in_rect(png_p2, 612, 792, (100, 100, 200, 150)) < 0.01
    assert _dark_fraction_in_rect(png_p2, 612, 792, (350, 500, 450, 550)) > 0.9

    # Oversized page (2000x1000) -> zoom capped at 2600/2000 = 1.3 -> ~2600x1300
    wide = tmp_path / "wide.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        doc.new_page(width=2000, height=1000)
        doc.save(str(wide))
    w_wide, h_wide, _ = _decode_png_rgb(base64.b64decode(preview_page(wide, 1)))
    assert 2595 <= w_wide <= 2605
    assert 1295 <= h_wide <= 1305

    # Rotated page (/Rotate 90) swaps portrait to landscape
    rotated = tmp_path / "rot90.pdf"
    with pymupdf.open(letter) as doc:  # type: ignore[no-untyped-call]
        doc[0].set_rotation(90)
        doc.save(str(rotated))
    w_rot, h_rot, _ = _decode_png_rgb(base64.b64decode(preview_page(rotated, 1)))
    assert w_rot > h_rot
    assert abs(w_rot - 2376) <= 2 and abs(h_rot - 1836) <= 2

    # Out-of-range page and non-PDF file raise ValueError
    with pytest.raises(ValueError, match="Invalid PDF page"):
        preview_page(letter, 0)
    with pytest.raises(ValueError, match="Invalid PDF page"):
        preview_page(letter, 3)
    not_pdf = tmp_path / "image.png"
    not_pdf.write_bytes(png_letter)
    with pytest.raises(ValueError, match="Invalid PDF page"):
        preview_page(not_pdf, 1)


@pytest.mark.parametrize("rotation", [0, 90, 180, 270])
def test_checkbox_and_source_across_all_page_rotations(tmp_path: Path, rotation: int) -> None:
    """checkbox() ink classification and source() bbox normalization hold for 0/90/180/270°."""
    pdf = tmp_path / f"chk_{rotation}.pdf"
    checked_rect = (100.0, 100.0, 120.0, 120.0)
    unchecked_rect = (200.0, 100.0, 220.0, 120.0)
    solid_rect = (300.0, 100.0, 320.0, 120.0)
    speck_rect = (400.0, 100.0, 420.0, 120.0)

    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        for r in (checked_rect, unchecked_rect, solid_rect, speck_rect):
            pg.draw_rect(r)
        # X mark inside checked_rect
        pg.draw_line((102, 102), (118, 118), width=1.8)
        pg.draw_line((118, 102), (102, 118), width=1.8)
        # Solid black fill inside solid_rect -> dark >= 0.9 -> ambiguous (None)
        pg.draw_rect(solid_rect, fill=(0, 0, 0))
        # Tiny faint speck inside speck_rect -> 0.01 <= dark <= 0.06 -> ambiguous (None)
        pg.draw_rect((409.0, 109.0, 411.0, 111.0), color=None, fill=(0, 0, 0))
        pg.set_rotation(rotation)
        doc.save(str(pdf))

    png_bytes = base64.b64decode(preview_page(pdf, 1))
    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        pg = doc[0]
        assert checkbox(pg, checked_rect) is True
        assert checkbox(pg, unchecked_rect) is False
        assert checkbox(pg, solid_rect) is None
        assert checkbox(pg, speck_rect) is None
        assert source(pg, None).bbox is None
        assert source(pg, (-20.0, -20.0, 900.0, 900.0)).bbox == (0.0, 0.0, 1.0, 1.0)

        src_checked = source(pg, checked_rect)
        src_unchecked = source(pg, unchecked_rect)
        assert src_checked.page == 1 and src_checked.bbox is not None
        assert src_unchecked.bbox is not None
        for coord in (*src_checked.bbox, *src_unchecked.bbox):
            assert 0.0 <= coord <= 1.0

        # Verify source() normalized bbox actually aligns with rendered ink on the rotated PNG!
        assert _dark_fraction_in_rect(png_bytes, 1.0, 1.0, src_checked.bbox, inset_frac=0.18) > 0.06
        assert _dark_fraction_in_rect(png_bytes, 1.0, 1.0, src_unchecked.bbox, inset_frac=0.18) < 0.01


def test_acroform_only_w2_pdf_not_misclassified_as_scanned(tmp_path: Path) -> None:
    """Fillable W-2 PDF with zero static text must parse via widgets (including Box 13 checkboxes)."""
    pdf = tmp_path / "acro_only_w2.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        widgets = [
            ("W2.EIN", "12-3456789", 80, pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT),
            ("W2.EmployerName", "Widget Systems LLC", 110, pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT),
            ("W2.Box1", "75000.00", 140, pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT),
            ("W2.Box2", "9000.00", 170, pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT),
            ("W2.Box13StatutoryEmployee", "Off", 200, pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX),
            ("W2.Box13RetirementPlan", "Yes", 230, pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX),
            ("W2.Box13ThirdPartySickPay", "Yes", 260, pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX),
        ]
        for name, val, y, ftype in widgets:
            w = pymupdf.Widget()  # type: ignore[no-untyped-call]
            w.field_type = ftype
            w.field_name = name
            w.field_value = val
            w.rect = pymupdf.Rect(50, y, 220, y + 18)  # type: ignore[no-untyped-call]
            pg.add_widget(w)
        doc.save(str(pdf))

    res = parse_digital_pdf(pdf)
    assert res.is_scanned_pdf is False
    assert len(res.candidates) == 1
    w2 = W2.model_validate(res.candidates[0].payload)
    assert w2.employer_ein == "12-3456789"
    assert w2.employer_name == "Widget Systems LLC"
    assert w2.box1_wages == 75000_00
    assert w2.box2_federal_income_tax_withheld == 9000_00
    assert w2.box13_statutory_employee is False
    assert w2.box13_retirement_plan is True
    assert w2.box13_third_party_sick_pay is True


def test_mixed_digital_and_scanned_page_warns_and_small_logo_ignored(tmp_path: Path) -> None:
    """Valid page 1 + full-page scan on page 2 keeps candidate & warns; tiny logo does not warn."""
    # Case 1: full-page raster image on page 2
    mixed = tmp_path / "mixed_valid_and_scan.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        p1 = doc.new_page(width=612, height=792)
        p1.insert_text(
            (72, 72),
            "Form 1099-INT Interest Income 2025\n"
            "PAYER'S name:\nNorth Bank\n"
            "1 Interest income 312.40\n",
            fontsize=11,
        )
        p2 = doc.new_page(width=612, height=792)
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 100, 100), False)  # type: ignore[no-untyped-call]
        pix.clear_with(230)  # type: ignore[no-untyped-call]
        p2.insert_image(p2.rect, pixmap=pix)
        doc.save(str(mixed))

    res = parse_digital_pdf(mixed)
    assert res.is_scanned_pdf is False
    assert len(res.candidates) == 1
    assert Form1099INT.model_validate(res.candidates[0].payload).box1_interest_income == 312_40
    assert any("Page(s) 2" in w and "scanned images" in w for w in res.warnings)

    # Case 2: small decorative logo (< 50% area) on blank page 2 -> no scanned-page warning
    logo_pdf = tmp_path / "small_logo.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        p1 = doc.new_page(width=612, height=792)
        p1.insert_text(
            (72, 72),
            "Form 1099-INT Interest Income 2025\n"
            "PAYER'S name:\nNorth Bank\n"
            "1 Interest income 312.40\n",
            fontsize=11,
        )
        p2 = doc.new_page(width=612, height=792)
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 40, 40), False)  # type: ignore[no-untyped-call]
        pix.clear_with(200)  # type: ignore[no-untyped-call]
        p2.insert_image(pymupdf.Rect(20, 20, 60, 60), pixmap=pix)  # type: ignore[no-untyped-call]
        doc.save(str(logo_pdf))

    res_logo = parse_digital_pdf(logo_pdf)
    assert res_logo.is_scanned_pdf is False
    assert len(res_logo.candidates) == 1
    assert not any("scanned" in w for w in res_logo.warnings)

    # Case 3: two tiled 30%-area raster images on page 2 (total 60% >= 50%) -> warns scanned
    tiled_pdf = tmp_path / "tiled_scan.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        p1 = doc.new_page(width=612, height=792)
        p1.insert_text(
            (72, 72),
            "Form 1099-INT Interest Income 2025\n"
            "PAYER'S name:\nNorth Bank\n"
            "1 Interest income 312.40\n",
            fontsize=11,
        )
        p2 = doc.new_page(width=612, height=792)
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 100, 100), False)  # type: ignore[no-untyped-call]
        pix.clear_with(220)  # type: ignore[no-untyped-call]
        p2.insert_image(pymupdf.Rect(0, 0, 612, 250), pixmap=pix)  # type: ignore[no-untyped-call]
        p2.insert_image(pymupdf.Rect(0, 260, 612, 510), pixmap=pix)  # type: ignore[no-untyped-call]
        doc.save(str(tiled_pdf))

    res_tiled = parse_digital_pdf(tiled_pdf)
    assert res_tiled.is_scanned_pdf is False
    assert len(res_tiled.candidates) == 1
    assert any("Page(s) 2" in w and "scanned images" in w for w in res_tiled.warnings)


def test_w2_inline_search_for_bbox_and_rotated_grid_with_decoy_rects(tmp_path: Path) -> None:
    """Inline W-2 locates unique lines via search_for(); rotated W-2 grid ignores decoy rects."""
    # Inline search_for(): unique line gets bbox; duplicate line gets bbox=None
    inline_pdf = tmp_path / "inline_w2.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pg.insert_text(
            (60, 80),
            "Form W-2 2025\n"
            "EIN: 12-3456789\n"
            "Box c: Solo Labs\n"
            "Box 1: 50000.00\n"
            "Box 2: 6000.00\n"
            "Box 2: 6000.00\n",
            fontsize=10,
        )
        doc.save(str(inline_pdf))

    res_inline = parse_digital_pdf(inline_pdf)
    cand = res_inline.candidates[0]
    box1_src = cand.review["box1_wages"].sources[0]
    assert box1_src.page == 1 and box1_src.bbox is not None
    assert 0.0 <= box1_src.bbox[0] < box1_src.bbox[2] <= 1.0
    # Identical duplicate "Box 2: 6000.00" has len(hits) == 2 -> bbox is None
    assert cand.review["box2_federal_income_tax_withheld"].sources[0].bbox is None

    # Rotated 90° inline W-2: search_for() + source() must align with rendered rotated PNG ink
    rot_inline = tmp_path / "rot_inline_w2.pdf"
    with pymupdf.open(inline_pdf) as doc:  # type: ignore[no-untyped-call]
        doc[0].set_rotation(90)
        doc.save(str(rot_inline))
    rot_inline_src = parse_digital_pdf(rot_inline).candidates[0].review["box1_wages"].sources[0]
    assert rot_inline_src.bbox is not None
    png_rot_inline = base64.b64decode(preview_page(rot_inline, 1))
    assert _dark_fraction_in_rect(png_rot_inline, 1.0, 1.0, rot_inline_src.bbox) > 0.05

    # Rotated W-2 grid (/Rotate 90) with extra non-square border rects around Box 13
    rot_w2 = tmp_path / "rot_w2.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        _draw_w2_grid(pg)
        # Add non-square decoy rectangle inside Box 13 area; must be ignored by _checks()
        pg.draw_rect((335, 214, 445, 228))
        pg.set_rotation(90)
        doc.save(str(rot_w2))

    res_rot = parse_digital_pdf(rot_w2)
    assert len(res_rot.candidates) == 1
    w2 = W2.model_validate(res_rot.candidates[0].payload)
    assert w2.box1_wages == 37500_25
    assert w2.box13_retirement_plan is True
    assert w2.box13_statutory_employee is False
    assert w2.box13_third_party_sick_pay is False
    # Verify normalized bbox matches displayed rotated page
    png_rot = base64.b64decode(preview_page(rot_w2, 1))
    ret_src = res_rot.candidates[0].review["box13_retirement_plan"].sources[0]
    assert ret_src.bbox is not None
    assert _dark_fraction_in_rect(png_rot, 1.0, 1.0, ret_src.bbox, inset_frac=0.18) > 0.06


@pytest.mark.parametrize("text_rot", [90, 180, 270])
def test_visual_rows_handles_rotated_text_directions(tmp_path: Path, text_rot: int) -> None:
    """_extract_page_visual_rows must reassemble words when text stream direction is rotated."""
    pdf = tmp_path / f"dir_{text_rot}.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pg.insert_text((300, 400), "Proceeds 1,234.56", fontsize=10, rotate=text_rot)
        doc.save(str(pdf))

    with pymupdf.open(pdf) as doc:  # type: ignore[no-untyped-call]
        vis = _extract_page_visual_rows(doc[0])
    assert len(vis) == 1
    assert vis[0]["raw_text"] == "Proceeds 1,234.56"


@pytest.mark.parametrize("rotation", [180, 270])
def test_1099b_rotated_180_and_270_display_bboxes(tmp_path: Path, rotation: int) -> None:
    """1099-B PDFs rotated 180° and 270° parse identically with valid display bounding boxes."""
    base_pdf = _build_grouped_option_and_stock_pdf(tmp_path / f"base_{rotation}.pdf")
    rot_pdf = tmp_path / f"rot_{rotation}.pdf"
    with pymupdf.open(base_pdf) as doc:  # type: ignore[no-untyped-call]
        for pg in doc:
            pg.set_rotation(rotation)
        doc.save(str(rot_pdf))

    with pymupdf.open(rot_pdf) as doc:  # type: ignore[no-untyped-call]
        res = parse_1099b_pdf_detailed(doc)
        assert len(res.editable_lots) == 1
        assert len(res.review_only_lots) == 5
        lot = res.editable_lots[0]
        assert lot.proceeds_cents == 2100_00
        assert lot.source.bbox is not None
        pg = doc[lot.source.page - 1]
        x0, y0, x1, y1 = lot.source.bbox
        clip = pymupdf.Rect(  # type: ignore[no-untyped-call]
            x0 * pg.rect.width, y0 * pg.rect.height, x1 * pg.rect.width, y1 * pg.rect.height
        )
        words = [
            w[4]
            for w in pg.get_text("words")
            if (pymupdf.Rect(w[:4]) * pg.rotation_matrix).intersects(clip)  # type: ignore[no-untyped-call]
        ]
        assert "06/15/25" in words and "2,100.00" in words


def test_fillable_acroform_1099_summary_widgets_extracted(tmp_path: Path) -> None:
    """Fillable 1099-INT and 1099-DIV PDFs with values in AcroForm widgets must be extracted."""
    pdf = tmp_path / "fillable_1099.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        p1 = doc.new_page(width=612, height=792)
        p1.insert_text((36, 40), "Form 1099-INT Interest Income 2025", fontsize=10)
        p1.insert_text((36, 62), "PAYER'S name:\nFillable Bank", fontsize=9)
        p1.insert_text((320, 62), "1 Interest income", fontsize=8)
        p1.insert_text((450, 62), "4 Federal income tax withheld", fontsize=8)

        w1 = pymupdf.Widget()  # type: ignore[no-untyped-call]
        w1.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        w1.field_name = "int_box1"
        w1.field_value = "425"  # Integer-only widget string (exercises _WIDGET_MONEY_RE)
        w1.rect = pymupdf.Rect(325, 72, 410, 88)  # type: ignore[no-untyped-call]
        p1.add_widget(w1)

        w4 = pymupdf.Widget()  # type: ignore[no-untyped-call]
        w4.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        w4.field_name = "int_box4"
        w4.field_value = "42.50"
        w4.rect = pymupdf.Rect(455, 72, 540, 88)  # type: ignore[no-untyped-call]
        p1.add_widget(w4)

        # Checkbox widgets ("Yes"/"Off") must be ignored by _augment_rows_with_widgets
        w_chk = pymupdf.Widget()  # type: ignore[no-untyped-call]
        w_chk.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX
        w_chk.field_name = "fatca_chk"
        w_chk.field_value = "Yes"
        w_chk.rect = pymupdf.Rect(325, 95, 340, 110)  # type: ignore[no-untyped-call]
        p1.add_widget(w_chk)

        p2 = doc.new_page(width=612, height=792)
        p2.insert_text((36, 40), "Form 1099-DIV Dividends and Distributions 2025", fontsize=10)
        p2.insert_text((320, 62), "1a Total ordinary dividends", fontsize=8)
        p2.insert_text((460, 62), "1b Qualified dividends", fontsize=8)

        wd1 = pymupdf.Widget()  # type: ignore[no-untyped-call]
        wd1.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        wd1.field_name = "div_1a"
        wd1.field_value = "1,250.75"
        wd1.rect = pymupdf.Rect(325, 72, 420, 88)  # type: ignore[no-untyped-call]
        p2.add_widget(wd1)

        wd2 = pymupdf.Widget()  # type: ignore[no-untyped-call]
        wd2.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        wd2.field_name = "div_1b"
        wd2.field_value = "900"
        wd2.rect = pymupdf.Rect(465, 72, 550, 88)  # type: ignore[no-untyped-call]
        p2.add_widget(wd2)

        doc.save(str(pdf))

    res = parse_digital_pdf(pdf)
    by_type = {c.doc_type: c for c in res.candidates}
    assert set(by_type) == {"1099_int", "1099_div"}
    f_int = Form1099INT.model_validate(by_type["1099_int"].payload)
    assert f_int.box1_interest_income == 425_00
    assert f_int.box4_federal_income_tax_withheld == 42_50
    f_div = Form1099DIV.model_validate(by_type["1099_div"].payload)
    assert f_div.box1a_ordinary_dividends == 1250_75
    assert f_div.box1b_qualified_dividends == 900_00


def test_comparison_rejects_encrypted_non_pdf_and_duplicate_copies(tmp_path: Path) -> None:
    """read_filed_amounts rejects password-locked PDFs, non-PDF files, and duplicate copies."""
    repo = TaxPackRepository()
    ev = evaluate_return(_sample_return(), repo)
    form = ev.packs["federal"].forms["federal.form1040"]
    res = ev.federal.forms["federal.form1040"]

    filled = tmp_path / "f1040.pdf"
    fill_form_pdf(form, res, filled, flatten=True)

    # 1. Password-protected PDF
    locked = tmp_path / "locked.pdf"
    with pymupdf.open(filled) as doc:  # type: ignore[no-untyped-call]
        doc.save(
            str(locked),
            encryption=pymupdf.mupdf.PDF_ENCRYPT_AES_256,
            user_pw="secret",
            owner_pw="owner",
        )
    with pytest.raises(ValueError, match="unlocked PDF"):
        read_filed_amounts(form, locked, 2025)

    # 2. Non-PDF file (PNG)
    png_path = tmp_path / "not_a_pdf.png"
    png_path.write_bytes(base64.b64decode(preview_page(filled, 1)))
    with pytest.raises(ValueError, match="unlocked PDF"):
        read_filed_amounts(form, png_path, 2025)

    # 3. Duplicate copies of the same return in one PDF
    dup = tmp_path / "duplicate.pdf"
    with pymupdf.open() as out_doc, pymupdf.open(filled) as src:  # type: ignore[no-untyped-call]
        out_doc.insert_pdf(src)
        out_doc.insert_pdf(src)
        out_doc.save(str(dup))
    with pytest.raises(ValueError, match="Multiple copies found"):
        read_filed_amounts(form, dup, 2025)


def test_comparison_read_box_comb_and_currency_formats() -> None:
    """_read_box handles comb cells, rejects uneven spacing, and normalizes currency/minus signs."""
    box = WidgetBinding(
        page=1, widget_index=1, pdf_field_name="c", pdf_field_type="Text",
        rect=(100.0, 200.0, 160.0, 220.0), max_len=6,
    )
    # Valid evenly spaced 1-char comb cells (pitch = 10.0)
    comb_words = [
        (131.0, 205.0, 139.0, 215.0, "4"),
        (141.0, 205.0, 149.0, 215.0, "5"),
        (151.0, 205.0, 159.0, 215.0, "6"),
    ]
    assert _read_box(box, comb_words) == "456"

    # Irregular spacing (> 2pt off pitch) must return None
    bad_pitch = [
        (101.0, 205.0, 109.0, 215.0, "4"),
        (115.0, 205.0, 123.0, 215.0, "5"),
    ]
    assert _read_box(box, bad_pitch) is None

    # Multiple words without max_len must return None
    plain_box = WidgetBinding(
        page=1, widget_index=1, pdf_field_name="p", pdf_field_type="Text",
        rect=(100.0, 200.0, 200.0, 220.0),
    )
    assert _read_box(plain_box, [(105.0, 205.0, 120.0, 215.0, "1"), (130.0, 205.0, 145.0, 215.0, "2")]) is None

    # Unicode minus, dollar sign, and parentheses
    assert _read_box(plain_box, [(105.0, 205.0, 160.0, 215.0, "−1,234")]) == "-1,234"
    assert _read_box(plain_box, [(105.0, 205.0, 160.0, 215.0, "$1,234.50")]) == "1,234.50"
    assert _read_box(plain_box, [(105.0, 205.0, 160.0, 215.0, "(987)")]) == "-987"


def test_cropped_pdf_and_unicode_filename_ingestion_and_preview(tmp_path: Path) -> None:
    """Cropped pages (CropBox != MediaBox) and non-ASCII filenames align text, bbox, and preview."""
    cropped = tmp_path / "1099 résumé.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pg.insert_text(
            (100, 120),
            "Form 1099-INT Interest Income 2025\n"
            "PAYER'S name:\nCropped Bank\n"
            "1 Interest income 777.25",
            fontsize=10,
        )
        pg.set_cropbox(pymupdf.Rect(50, 50, 562, 742))  # type: ignore[no-untyped-call]
        doc.save(str(cropped))

    res = parse_digital_pdf(cropped)
    assert len(res.candidates) == 1
    cand = res.candidates[0]
    f_int = Form1099INT.model_validate(cand.payload)
    assert f_int.payer_name == "Cropped Bank"
    assert f_int.box1_interest_income == 777_25

    src = cand.review["box1_interest_income"].sources[0]
    assert src.page == 1 and src.bbox is not None
    png = base64.b64decode(preview_page(cropped, 1))
    w, h, _ = _decode_png_rgb(png)
    # CropBox is 512x692 -> zoom = 3 -> 1536x2076
    assert abs(w - 1536) <= 2 and abs(h - 2076) <= 2
    assert _dark_fraction_in_rect(png, 1.0, 1.0, src.bbox) > 0.02


def test_rotated_side_by_side_1099_summary_columns(tmp_path: Path) -> None:
    """Side-by-side 1099-INT + 1099-DIV columns on a 180°-rotated page extract cleanly."""
    pdf = tmp_path / "rot_side_by_side.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        p = doc.new_page(width=612, height=792)
        items = [
            (36, 60, "Form 1099-INT 2025 Interest Income"),
            (320, 60, "Form 1099-DIV 2025 Dividends and Distributions"),
            (36, 82, "1 Interest income"),
            (250, 82, "115.25"),
            (320, 82, "1a Total ordinary dividends"),
            (540, 82, "420.80"),
            (320, 102, "1b Qualified dividends"),
            (540, 102, "310.40"),
        ]
        for x, y, txt in items:
            p.insert_text((x, y), txt, fontsize=8)
        p.set_rotation(180)
        doc.save(str(pdf))

    res = parse_digital_pdf(pdf)
    by_type = {c.doc_type: c for c in res.candidates}
    assert set(by_type) == {"1099_int", "1099_div"}
    assert Form1099INT.model_validate(by_type["1099_int"].payload).box1_interest_income == 115_25
    f_div = Form1099DIV.model_validate(by_type["1099_div"].payload)
    assert f_div.box1a_ordinary_dividends == 420_80
    assert f_div.box1b_qualified_dividends == 310_40
    for c in by_type.values():
        for rev in c.review.values():
            assert rev.sources and rev.sources[0].bbox is not None
            assert all(0.0 <= coord <= 1.0 for coord in rev.sources[0].bbox)


def test_form_xobject_text_and_scanned_image_detection(tmp_path: Path) -> None:
    """Text and raster images embedded inside PDF Form XObjects must be extracted & detected."""
    src_txt = tmp_path / "src_txt.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pg.insert_text(
            (72, 72),
            "Form 1099-INT Interest Income 2025\n"
            "PAYER'S name:\nXObj Bank\n"
            "1 Interest income 510.25",
            fontsize=10,
        )
        doc.save(str(src_txt))

    src_img = tmp_path / "src_img.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        pg = doc.new_page(width=612, height=792)
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 100, 100), False)  # type: ignore[no-untyped-call]
        pix.clear_with(210)  # type: ignore[no-untyped-call]
        pg.insert_image(pg.rect, pixmap=pix)
        doc.save(str(src_img))

    xobj_pdf = tmp_path / "xobj_embedded.pdf"
    with (
        pymupdf.open() as out,  # type: ignore[no-untyped-call]
        pymupdf.open(src_txt) as s1,  # type: ignore[no-untyped-call]
        pymupdf.open(src_img) as s2,  # type: ignore[no-untyped-call]
    ):
        p1 = out.new_page(width=612, height=792)
        p1.show_pdf_page(p1.rect, s1, 0)
        p2 = out.new_page(width=612, height=792)
        p2.show_pdf_page(p2.rect, s2, 0)
        out.save(str(xobj_pdf))

    res = parse_digital_pdf(xobj_pdf)
    assert res.is_scanned_pdf is False
    assert len(res.candidates) == 1
    f_int = Form1099INT.model_validate(res.candidates[0].payload)
    assert f_int.payer_name == "XObj Bank"
    assert f_int.box1_interest_income == 510_25
    assert any("Page(s) 2" in w and "scanned images" in w for w in res.warnings)
