"""Unit and regression tests for AcroForm PDF filling, flattening, merging, and preview."""

from __future__ import annotations

import base64
import struct
import zlib
from pathlib import Path
from typing import Any

import numpy as np
import pymupdf
import pytest

from swiftfile.comparison import read_filed_amounts
from swiftfile.engine.runner import FormEvaluationResult
from swiftfile.export import export_filing_packet, fill_form_pdf
from swiftfile.export.pdf_filler import format_widget_value
from swiftfile.ingest.pdf_layout import preview_page
from swiftfile.model import ResidencyStatus, StateResidency, W2StateRow, dollars
from swiftfile.pipeline import evaluate_return
from swiftfile.rpc import SwiftFileRpcServer
from swiftfile.taxpack import TaxPackRepository, TaxPackVerificationError
from swiftfile.taxpack.loader import sha256_file
from swiftfile.taxpack.models import (
    EntryMode,
    FieldBinding,
    FieldMapArtifact,
    FieldMapEntry,
    FieldMapPage,
    FormKind,
    FormPackManifest,
    LoadedForm,
    ValueType,
    WidgetBinding,
    WidgetMapArtifact,
)
from tests.engine.test_end_to_end_federal_ca import _sample_return


def _decode_png_rgb(png_bytes: bytes) -> tuple[int, int, np.ndarray[Any, Any]]:
    """Decode an 8-bit RGB/RGBA/Grayscale PNG into a (H, W) uint8 luminance array."""
    assert png_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat = bytearray()
    while pos < len(png_bytes):
        length = struct.unpack(">I", png_bytes[pos : pos + 4])[0]
        ctype = png_bytes[pos + 4 : pos + 8]
        chunk = png_bytes[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk[:10])
        elif ctype == b"IDAT":
            idat.extend(chunk)
        elif ctype == b"IEND":
            break
    assert bit_depth == 8
    bpp = {0: 1, 2: 3, 6: 4}[color_type]
    raw = np.frombuffer(zlib.decompress(bytes(idat)), dtype=np.uint8).reshape(
        height, width * bpp + 1
    )
    filters = raw[:, 0]
    data = raw[:, 1:].copy()
    stride = width * bpp

    for y in range(height):
        flt = int(filters[y])
        if flt == 0:
            continue
        row = data[y]
        prev = data[y - 1] if y > 0 else np.zeros(stride, dtype=np.uint8)
        if flt == 2:
            data[y] = (row.astype(np.uint16) + prev.astype(np.uint16)) & 0xFF
        elif flt == 1:
            r_int = row.astype(np.uint16)
            for c in range(bpp):
                r_int[c::bpp] = np.cumsum(r_int[c::bpp]) & 0xFF
            data[y] = r_int.astype(np.uint8)
        elif flt == 3:
            out = row.tolist()
            p_list = prev.tolist()
            for x in range(stride):
                a = out[x - bpp] if x >= bpp else 0
                out[x] = (out[x] + ((a + p_list[x]) >> 1)) & 0xFF
            data[y] = np.array(out, dtype=np.uint8)
        elif flt == 4:
            out = row.tolist()
            p_list = prev.tolist()
            for x in range(stride):
                a = out[x - bpp] if x >= bpp else 0
                b = p_list[x]
                c = p_list[x - bpp] if x >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                out[x] = (out[x] + pr) & 0xFF
            data[y] = np.array(out, dtype=np.uint8)

    pixels = data.reshape(height, width, bpp)
    if bpp == 1:
        luma = pixels[:, :, 0]
    else:
        luma = (
            (
                77 * pixels[:, :, 0].astype(np.uint16)
                + 150 * pixels[:, :, 1].astype(np.uint16)
                + 29 * pixels[:, :, 2].astype(np.uint16)
            )
            >> 8
        ).astype(np.uint8)
    return width, height, luma


def _dark_fraction_in_rect(
    png_bytes: bytes,
    page_w: float,
    page_h: float,
    rect: tuple[float, float, float, float],
    *,
    inset_frac: float = 0.0,
) -> float:
    width, height, luma = _decode_png_rgb(png_bytes)
    rx0, ry0, rx1, ry1 = rect
    if inset_frac > 0:
        dx = (rx1 - rx0) * inset_frac
        dy = (ry1 - ry0) * inset_frac
        rx0, ry0, rx1, ry1 = rx0 + dx, ry0 + dy, rx1 - dx, ry1 - dy
    x0 = max(0, min(width - 1, int(rx0 / page_w * width)))
    x1 = max(x0 + 1, min(width, int(rx1 / page_w * width)))
    y0 = max(0, min(height - 1, int(ry0 / page_h * height)))
    y1 = max(y0 + 1, min(height, int(ry1 / page_h * height)))
    crop = luma[y0:y1, x0:x1]
    return float(np.mean(crop < 180)) if crop.size else 0.0


def _make_loaded_form(
    tmp_path: Path,
    pdf_path: Path,
    widgets: dict[str, WidgetBinding],
    fields: tuple[FieldMapEntry, ...],
    *,
    form_id: str = "test.form",
    form_pages: tuple[int, ...] = (),
) -> LoadedForm:
    sha = sha256_file(pdf_path)
    manifest = FormPackManifest(
        form_id=form_id,
        title="Synthetic Test Form",
        document_id="doc",
        kind=FormKind.RETURN,
        form_pages=form_pages,
        template_pdf=pdf_path.name,
        template_pdf_sha256=sha,
    )
    field_map = FieldMapArtifact(
        form_id=form_id,
        document_id="doc",
        pages=(FieldMapPage(page=1, fields=fields),),
    )
    widget_map = WidgetMapArtifact(
        form_id=form_id,
        document_id="doc",
        template_pdf_sha256=sha,
        widgets=widgets,
    )
    rules_path = tmp_path / "field-rules.py"
    rules_path.write_text("", encoding="utf-8")
    return LoadedForm(
        manifest=manifest,
        directory=tmp_path,
        field_map=field_map,
        widget_map=widget_map,
        rules_source="",
        rules_path=rules_path,
        decision_source=None,
        decision_path=None,
        tables={},
        template_pdf_path=pdf_path,
    )


def _eval_result(field_values: dict[str, Any], form_id: str = "test.form") -> FormEvaluationResult:
    return FormEvaluationResult(
        form_id=form_id,
        title="Synthetic Test Form",
        kind=FormKind.RETURN,
        decision=None,
        field_values=field_values,
        traces={},
        semantic_values={},
    )


@pytest.mark.parametrize("flatten", [True, False])
def test_form1040_renders_visible_text_and_checkboxes_on_both_pages(
    tmp_path: Path, flatten: bool
) -> None:
    """Both flattened and unflattened Form 1040 must render visible ink on Pages 1 and 2."""
    repo = TaxPackRepository()
    model = _sample_return().model_copy(
        update={"manual_choices": {"federal.digital_assets_indicator": "no"}}
    )
    ev = evaluate_return(model, repo)
    form = ev.packs["federal"].forms["federal.form1040"]
    res = ev.federal.forms["federal.form1040"]

    out_pdf = tmp_path / f"f1040_{flatten}.pdf"
    filled = fill_form_pdf(form, res, out_pdf, flatten=flatten)
    assert filled.populated_widgets >= 15
    assert not filled.skipped_widgets

    with pymupdf.open(out_pdf) as doc:  # type: ignore[no-untyped-call]
        live_widgets = sum(len(list(p.widgets() or ())) for p in doc)
        assert (live_widgets == 0) if flatten else (live_widgets > 0)
        page1_text = doc[0].get_text("text")
        page2_text = doc[1].get_text("text")
        p1_w, p1_h = float(doc[0].rect.width), float(doc[0].rect.height)
        p2_w, p2_h = float(doc[1].rect.width), float(doc[1].rect.height)
    if flatten:
        assert "Jane" in page1_text
        assert "Doe" in page1_text
        assert "85,000" in page1_text
        assert "85,500" in page1_text
        assert "12,000" in page2_text

    # Render Pages 1 & 2 and verify visible ink inside checked vs unchecked boxes & text fields
    png1 = base64.b64decode(preview_page(out_pdf, 1))
    png2 = base64.b64decode(preview_page(out_pdf, 2))
    widgets = form.widget_map.widgets
    single_chk = widgets["federal.source_documents.f1040.page_1.field_35"]
    mfj_chk = widgets["federal.source_documents.f1040.page_1.field_36"]
    crypto_yes = widgets["federal.source_documents.f1040.page_1.field_44"]
    crypto_no = widgets["federal.source_documents.f1040.page_1.field_45"]
    wages_box = next(
        widgets[f.field_id]
        for f in form.field_map.fields
        if f.line_id == "1a" and f.field_id in widgets
    )
    tax_box = next(
        widgets[f.field_id]
        for f in form.field_map.fields
        if f.line_id == "24" and f.field_id in widgets
    )

    assert _dark_fraction_in_rect(png1, p1_w, p1_h, single_chk.rect, inset_frac=0.18) > 0.05
    assert _dark_fraction_in_rect(png1, p1_w, p1_h, mfj_chk.rect, inset_frac=0.18) < 0.01
    assert _dark_fraction_in_rect(png1, p1_w, p1_h, crypto_no.rect, inset_frac=0.18) > 0.05
    assert _dark_fraction_in_rect(png1, p1_w, p1_h, crypto_yes.rect, inset_frac=0.18) < 0.01
    assert _dark_fraction_in_rect(png1, p1_w, p1_h, wages_box.rect) > 0.01
    assert _dark_fraction_in_rect(png2, p2_w, p2_h, tax_box.rect) > 0.01


def test_comb_fields_alignment_truncation_and_flattening(tmp_path: Path) -> None:
    """Comb fields must pad according to /Q (0=left, 1=center, 2=right) and bake cleanly."""
    template = tmp_path / "comb.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page(width=612, height=792)
        specs = [
            ("comb_left", (50, 100, 170, 120), 6, 0),
            ("comb_center", (50, 140, 170, 160), 6, 1),
            ("comb_right", (50, 180, 170, 200), 6, 2),
            ("plain_trunc", (50, 220, 170, 240), 5, 0),
        ]
        for name, rect, max_len, align in specs:
            w = pymupdf.Widget()  # type: ignore[no-untyped-call]
            w.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
            w.field_name = name
            w.rect = pymupdf.Rect(*rect)  # type: ignore[no-untyped-call]
            w.text_maxlen = max_len
            if name.startswith("comb_"):
                w.field_flags = 1 << 24  # Comb flag
            page.add_widget(w)
        # Set /Q alignment explicitly via xref
        align_by_name = {n: a for n, _, _, a in specs}
        for w in page.widgets():
            doc.xref_set_key(w.xref, "Q", str(align_by_name[w.field_name]))
        doc.save(str(template))

    bindings = {
        "f_left": WidgetBinding(
            page=1, widget_index=1, pdf_field_name="comb_left", pdf_field_type="Text",
            rect=(50.0, 100.0, 170.0, 120.0), max_len=6,
        ),
        "f_center": WidgetBinding(
            page=1, widget_index=2, pdf_field_name="comb_center", pdf_field_type="Text",
            rect=(50.0, 140.0, 170.0, 160.0), max_len=6,
        ),
        "f_right": WidgetBinding(
            page=1, widget_index=3, pdf_field_name="comb_right", pdf_field_type="Text",
            rect=(50.0, 180.0, 170.0, 200.0), max_len=6,
        ),
        "f_trunc": WidgetBinding(
            page=1, widget_index=4, pdf_field_name="plain_trunc", pdf_field_type="Text",
            rect=(50.0, 220.0, 170.0, 240.0), max_len=5,
        ),
    }
    fields = tuple(
        FieldMapEntry(
            field_id=fid,
            label=fid,
            value_type=ValueType.TEXT,
            mode=EntryMode.USER_ENTRY,
            binding=FieldBinding.INPUT,
        )
        for fid in bindings
    )
    form = _make_loaded_form(tmp_path, template, bindings, fields)
    res = _eval_result(
        {
            "f_left": "123",
            "f_center": "12",
            "f_right": "45",
            "f_trunc": "ABCDEFGHI",
        }
    )

    unflat = tmp_path / "comb_unflat.pdf"
    fill_form_pdf(form, res, unflat, flatten=False)
    with pymupdf.open(unflat) as doc:  # type: ignore[no-untyped-call]
        vals = {w.field_name: w.field_value for w in doc[0].widgets()}
    assert vals["comb_left"] == "123"
    assert vals["comb_center"] == "  12  "
    assert vals["comb_right"] == "    45"
    assert vals["plain_trunc"] == "ABCDE"

    flat = tmp_path / "comb_flat.pdf"
    fill_form_pdf(form, res, flat, flatten=True)
    with pymupdf.open(flat) as doc:  # type: ignore[no-untyped-call]
        assert list(doc[0].widgets() or ()) == []
        text = doc[0].get_text("text")
    assert "ABCDE" in text
    png_bytes = base64.b64decode(preview_page(flat, 1))
    # Right-aligned "45" should place ink in the right half of the comb rect, not the left half
    assert _dark_fraction_in_rect(png_bytes, 612, 792, (130.0, 180.0, 170.0, 200.0)) > 0.02
    assert _dark_fraction_in_rect(png_bytes, 612, 792, (50.0, 180.0, 100.0, 200.0)) < 0.005


def test_real_ma_form1_comb_fields_flatten_and_compare(tmp_path: Path) -> None:
    """MA Form 1 has 102 right-aligned comb boxes; flattened export must bake & compare cleanly."""
    repo = TaxPackRepository()
    model = _sample_return().model_copy(
        update={
            "state_residencies": (StateResidency(state="MA", status=ResidencyStatus.FULL_YEAR),),
            "w2s": (
                _sample_return().w2s[0].model_copy(
                    update={
                        "state_rows": (
                            W2StateRow(
                                state="MA",
                                box16_state_wages=dollars("85000"),
                                box17_state_income_tax=dollars("4250"),
                            ),
                        )
                    }
                ),
            ),
        }
    )
    ev = evaluate_return(model, repo)
    ma_res = ev.states["ma"]
    ma_form = ev.packs["ma"].forms[ma_res.active_return_form_id]

    out_pdf = tmp_path / "ma1_flat.pdf"
    fill_form_pdf(ma_form, ma_res.forms[ma_form.form_id], out_pdf, flatten=True)
    with pymupdf.open(out_pdf) as doc:  # type: ignore[no-untyped-call]
        assert sum(len(list(p.widgets() or ())) for p in doc) == 0
    amounts = read_filed_amounts(ma_form, out_pdf, 2025)
    assert any(v == "85000" or v == "85,000" for v in amounts.values())


def test_printable_flag_enforced_on_text_and_checkbox_widgets(tmp_path: Path) -> None:
    """Widgets starting with /F 0 (non-printable) must gain the Print bit (/F & 4) when filled."""
    template = tmp_path / "nonprint.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page(width=612, height=792)
        wt = pymupdf.Widget()  # type: ignore[no-untyped-call]
        wt.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        wt.field_name = "t1"
        wt.rect = pymupdf.Rect(50, 100, 200, 120)  # type: ignore[no-untyped-call]
        page.add_widget(wt)

        wc = pymupdf.Widget()  # type: ignore[no-untyped-call]
        wc.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX
        wc.field_name = "c1"
        wc.rect = pymupdf.Rect(50, 140, 66, 156)  # type: ignore[no-untyped-call]
        page.add_widget(wc)

        for w in page.widgets():
            doc.xref_set_key(w.xref, "F", "0")
        doc.save(str(template))

    bindings = {
        "f_text": WidgetBinding(
            page=1, widget_index=1, pdf_field_name="t1", pdf_field_type="Text",
            rect=(50.0, 100.0, 200.0, 120.0),
        ),
        "f_chk": WidgetBinding(
            page=1, widget_index=2, pdf_field_name="c1", pdf_field_type="CheckBox",
            rect=(50.0, 140.0, 66.0, 156.0), on_state="Yes", off_state="Off",
        ),
    }
    fields = (
        FieldMapEntry(
            field_id="f_text", label="t", value_type=ValueType.TEXT,
            mode=EntryMode.USER_ENTRY, binding=FieldBinding.INPUT,
        ),
        FieldMapEntry(
            field_id="f_chk", label="c", value_type=ValueType.BOOLEAN,
            mode=EntryMode.USER_ENTRY, binding=FieldBinding.INPUT,
        ),
    )
    form = _make_loaded_form(tmp_path, template, bindings, fields)
    out = tmp_path / "printable.pdf"
    fill_form_pdf(form, _eval_result({"f_text": "Hello", "f_chk": True}), out, flatten=False)

    with pymupdf.open(out) as doc:  # type: ignore[no-untyped-call]
        for w in doc[0].widgets():
            f_val = doc.xref_get_key(w.xref, "F")
            assert f_val[0] == "int" and (int(f_val[1]) & 4) == 4


def test_button_parent_kids_radio_state_and_widget_matching(tmp_path: Path) -> None:
    """Radio/button parent-kid /AS & /V transitions, custom on_state, and rect/index matching."""
    template = tmp_path / "radio.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page(width=612, height=792)
        # Create two checkbox widgets, then wire them under a shared RadioButton parent with /Kids
        for rect in ((50, 100, 66, 116), (100, 100, 116, 116)):
            w = pymupdf.Widget()  # type: ignore[no-untyped-call]
            w.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX
            w.field_name = "tmp"
            w.rect = pymupdf.Rect(*rect)  # type: ignore[no-untyped-call]
            page.add_widget(w)
        # Also add an unnamed-in-binding text widget to exercise widget_index+rect fallback
        wt = pymupdf.Widget()  # type: ignore[no-untyped-call]
        wt.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        wt.field_name = "fallback_text"
        wt.rect = pymupdf.Rect(50, 150, 200, 170)  # type: ignore[no-untyped-call]
        page.add_widget(wt)

        widgets = list(page.widgets())
        kid_a, kid_b = widgets[0].xref, widgets[1].xref
        parent_xref = doc.get_new_xref()
        doc.update_object(
            parent_xref,
            f"<< /FT /Btn /Ff 49152 /T (grp_choice) /V /OptB /Kids [{kid_a} 0 R {kid_b} 0 R] >>",
        )
        for kx, on_st in ((kid_a, "OptA"), (kid_b, "OptB")):
            doc.xref_set_key(kx, "T", "null")
            doc.xref_set_key(kx, "FT", "null")
            doc.xref_set_key(kx, "Parent", f"{parent_xref} 0 R")
            doc.xref_set_key(kx, "AS", "/OptB" if kx == kid_b else "/Off")
            # Keep /AP appearance keys referencing OptA/OptB
            ap = doc.xref_get_key(kx, "AP/N")
            if ap[0] == "dict":
                doc.xref_set_key(kx, "AP/N", ap[1].replace("/Yes", f"/{on_st}"))
        # Register parent in AcroForm /Fields
        cat = doc.pdf_catalog()
        acro = doc.xref_get_key(cat, "AcroForm")
        if acro[0] == "xref":
            acro_x = int(acro[1].split()[0])
            doc.xref_set_key(acro_x, "Fields", f"[{parent_xref} 0 R {widgets[2].xref} 0 R]")
        else:
            doc.xref_set_key(cat, "AcroForm/Fields", f"[{parent_xref} 0 R {widgets[2].xref} 0 R]")
        doc.save(str(template))

    bindings = {
        "opt_a": WidgetBinding(
            page=1, widget_index=1, pdf_field_name="grp_choice", pdf_field_type="RadioButton",
            rect=(50.0, 100.0, 66.0, 116.0), on_state="OptA", off_state="Off", option="a",
        ),
        "opt_b": WidgetBinding(
            page=1, widget_index=2, pdf_field_name="grp_choice", pdf_field_type="RadioButton",
            rect=(100.0, 100.0, 116.0, 116.0), on_state="OptB", off_state="Off", option="b",
        ),
        # pdf_field_name omitted -> exercises widget_index + rect fallback
        "fallback": WidgetBinding(
            page=1, widget_index=3, pdf_field_name=None, pdf_field_type="Text",
            rect=(50.0, 150.0, 200.0, 170.0),
        ),
    }
    fields = (
        FieldMapEntry(
            field_id="opt_a", label="A", value_type=ValueType.CHOICE,
            mode=EntryMode.CHOICE, binding=FieldBinding.CHOICE_OPTION, option="a",
        ),
        FieldMapEntry(
            field_id="opt_b", label="B", value_type=ValueType.CHOICE,
            mode=EntryMode.CHOICE, binding=FieldBinding.CHOICE_OPTION, option="b",
        ),
        FieldMapEntry(
            field_id="fallback", label="F", value_type=ValueType.TEXT,
            mode=EntryMode.USER_ENTRY, binding=FieldBinding.INPUT,
        ),
    )
    form = _make_loaded_form(tmp_path, template, bindings, fields)

    # Select OptA -> OptA ON, sibling OptB OFF, Parent /V == /OptA
    out_a = tmp_path / "radio_a.pdf"
    fill_form_pdf(
        form,
        _eval_result({"opt_a": "a", "opt_b": "a", "fallback": "Acme (US) \\ Co."}),
        out_a,
        flatten=False,
    )
    with pymupdf.open(out_a) as doc:  # type: ignore[no-untyped-call]
        ws = list(doc[0].widgets())
        assert doc.xref_get_key(ws[0].xref, "AS") == ("name", "/OptA")
        assert doc.xref_get_key(ws[1].xref, "AS") == ("name", "/Off")
        px = int(doc.xref_get_key(ws[0].xref, "Parent")[1].split()[0])
        assert doc.xref_get_key(px, "V") == ("name", "/OptA")
        assert ws[2].field_value == "Acme (US) \\ Co."

    # Flattening the selected radio group + PDF-escaped string must render OptA & text, not OptB
    out_a_flat = tmp_path / "radio_a_flat.pdf"
    fill_form_pdf(
        form,
        _eval_result({"opt_a": "a", "opt_b": "a", "fallback": "Acme (US) \\ Co."}),
        out_a_flat,
        flatten=True,
    )
    with pymupdf.open(out_a_flat) as doc:  # type: ignore[no-untyped-call]
        assert list(doc[0].widgets() or ()) == []
        assert "Acme (US) \\ Co." in doc[0].get_text("text")
    png_radio = base64.b64decode(preview_page(out_a_flat, 1))
    assert _dark_fraction_in_rect(png_radio, 612, 792, (50, 100, 66, 116), inset_frac=0.18) > 0.05
    assert _dark_fraction_in_rect(png_radio, 612, 792, (100, 100, 116, 116), inset_frac=0.18) < 0.01

    # Turn only opt_a off while opt_b stays on -> Parent /V must remain /OptB
    out_keep = tmp_path / "radio_keep_b.pdf"
    fill_form_pdf(
        form,
        _eval_result({"opt_a": False}),
        out_keep,
        flatten=False,
    )
    with pymupdf.open(out_keep) as doc:  # type: ignore[no-untyped-call]
        ws = list(doc[0].widgets())
        assert doc.xref_get_key(ws[0].xref, "AS") == ("name", "/Off")
        assert doc.xref_get_key(ws[1].xref, "AS") == ("name", "/OptB")
        px = int(doc.xref_get_key(ws[0].xref, "Parent")[1].split()[0])
        assert doc.xref_get_key(px, "V") == ("name", "/OptB")

    # Turn both off -> Parent /V == /Off
    out_off = tmp_path / "radio_off.pdf"
    fill_form_pdf(
        form,
        _eval_result({"opt_a": False, "opt_b": False}),
        out_off,
        flatten=False,
    )
    with pymupdf.open(out_off) as doc:  # type: ignore[no-untyped-call]
        ws = list(doc[0].widgets())
        assert doc.xref_get_key(ws[0].xref, "AS") == ("name", "/Off")
        assert doc.xref_get_key(ws[1].xref, "AS") == ("name", "/Off")
        px = int(doc.xref_get_key(ws[0].xref, "Parent")[1].split()[0])
        assert doc.xref_get_key(px, "V") == ("name", "/Off")


@pytest.mark.parametrize("indirect_acroform", [True, False])
def test_strip_dynamic_acroform_actions_xfa_co_javascript(
    tmp_path: Path, indirect_acroform: bool
) -> None:
    """Filled output PDFs must strip /AcroForm/XFA, /AcroForm/CO, and /Names/JavaScript."""
    template = tmp_path / f"dynamic_{indirect_acroform}.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page(width=612, height=792)
        w = pymupdf.Widget()  # type: ignore[no-untyped-call]
        w.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        w.field_name = "f1"
        w.rect = pymupdf.Rect(50, 100, 200, 120)  # type: ignore[no-untyped-call]
        page.add_widget(w)

        cat = doc.pdf_catalog()
        xfa_x = doc.get_new_xref()
        doc.update_object(xfa_x, "<< >>")
        js_x = doc.get_new_xref()
        doc.update_object(js_x, "<< /Names [] >>")

        if indirect_acroform:
            acro_x = doc.get_new_xref()
            doc.update_object(
                acro_x,
                f"<< /Fields [{w.xref} 0 R] /XFA {xfa_x} 0 R /CO [{w.xref} 0 R] >>",
            )
            doc.xref_set_key(cat, "AcroForm", f"{acro_x} 0 R")
            names_x = doc.get_new_xref()
            doc.update_object(names_x, f"<< /JavaScript {js_x} 0 R >>")
            doc.xref_set_key(cat, "Names", f"{names_x} 0 R")
        else:
            doc.xref_set_key(cat, "AcroForm/XFA", f"{xfa_x} 0 R")
            doc.xref_set_key(cat, "AcroForm/CO", f"[{w.xref} 0 R]")
            doc.xref_set_key(cat, "Names", f"<< /JavaScript {js_x} 0 R >>")
        doc.save(str(template))

    bindings = {
        "f1": WidgetBinding(
            page=1, widget_index=1, pdf_field_name="f1", pdf_field_type="Text",
            rect=(50.0, 100.0, 200.0, 120.0),
        ),
    }
    fields = (
        FieldMapEntry(
            field_id="f1", label="f1", value_type=ValueType.TEXT,
            mode=EntryMode.USER_ENTRY, binding=FieldBinding.INPUT,
        ),
    )
    form = _make_loaded_form(tmp_path, template, bindings, fields)
    out = tmp_path / f"stripped_{indirect_acroform}.pdf"
    fill_form_pdf(form, _eval_result({"f1": "Safe"}), out, flatten=False)

    with pymupdf.open(out) as doc:  # type: ignore[no-untyped-call]
        cat = doc.pdf_catalog()
        acro = doc.xref_get_key(cat, "AcroForm")
        if acro[0] == "xref":
            acro_x = int(acro[1].split()[0])
            assert doc.xref_get_key(acro_x, "XFA")[0] == "null"
            assert doc.xref_get_key(acro_x, "CO")[0] == "null"
        elif acro[0] == "dict":
            assert doc.xref_get_key(cat, "AcroForm/XFA")[0] == "null"
            assert doc.xref_get_key(cat, "AcroForm/CO")[0] == "null"
        names = doc.xref_get_key(cat, "Names")
        if names[0] == "xref":
            names_x = int(names[1].split()[0])
            assert doc.xref_get_key(names_x, "JavaScript")[0] == "null"
        elif names[0] == "dict":
            assert doc.xref_get_key(cat, "Names/JavaScript")[0] == "null"


def test_template_sha_mismatch_and_skipped_widgets(tmp_path: Path) -> None:
    """SHA-256 tamper must fail; out-of-range page and unmatched widget must report skipped."""
    template = tmp_path / "tpl.pdf"
    with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
        page = doc.new_page(width=612, height=792)
        w = pymupdf.Widget()  # type: ignore[no-untyped-call]
        w.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
        w.field_name = "real_field"
        w.rect = pymupdf.Rect(50, 100, 200, 120)  # type: ignore[no-untyped-call]
        page.add_widget(w)
        doc.save(str(template))

    bindings = {
        "ok": WidgetBinding(
            page=1, widget_index=1, pdf_field_name="real_field", pdf_field_type="Text",
            rect=(50.0, 100.0, 200.0, 120.0),
        ),
        "missing_widget": WidgetBinding(
            page=1, widget_index=9, pdf_field_name="does_not_exist", pdf_field_type="Text",
            rect=(50.0, 200.0, 200.0, 220.0),
        ),
        "bad_page": WidgetBinding(
            page=3, widget_index=1, pdf_field_name="other", pdf_field_type="Text",
            rect=(50.0, 100.0, 200.0, 120.0),
        ),
    }
    fields = tuple(
        FieldMapEntry(
            field_id=fid, label=fid, value_type=ValueType.TEXT,
            mode=EntryMode.USER_ENTRY, binding=FieldBinding.INPUT,
        )
        for fid in bindings
    )
    form = _make_loaded_form(tmp_path, template, bindings, fields)
    filled = fill_form_pdf(
        form,
        _eval_result({"ok": "1", "missing_widget": "2", "bad_page": "3"}),
        tmp_path / "out.pdf",
        flatten=False,
    )
    assert filled.populated_widgets == 1
    assert set(filled.skipped_widgets) == {"missing_widget", "bad_page"}

    # Tampering the template must trigger TaxPackVerificationError
    template.write_bytes(template.read_bytes() + b"\n% tampered\n")
    with pytest.raises(TaxPackVerificationError, match="SHA-256 mismatch"):
        fill_form_pdf(form, _eval_result({"ok": "1"}), tmp_path / "out2.pdf")


def test_export_filing_packet_unflattened_and_preview_pdf_rpc(tmp_path: Path) -> None:
    """Verify flatten=False keeps live widgets, flatten=True bakes them, and preview_pdf RPC works."""
    repo = TaxPackRepository()
    model = _sample_return()
    ev = evaluate_return(model, repo)

    pkt_unflat = export_filing_packet(
        ev.packs["federal"], ev.federal, tmp_path / "unflat", flatten=False
    )
    pkt_flat = export_filing_packet(
        ev.packs["federal"], ev.federal, tmp_path / "flat", flatten=True
    )

    with pymupdf.open(pkt_unflat.combined_pdf_path) as doc:  # type: ignore[no-untyped-call]
        unflat_pages = len(doc)
        unflat_vals = [
            str(w.field_value)
            for p in doc
            for w in (p.widgets() or ())
            if w.field_value
        ]
        unflat_widgets = sum(len(list(p.widgets() or ())) for p in doc)
    with pymupdf.open(pkt_flat.combined_pdf_path) as doc:  # type: ignore[no-untyped-call]
        flat_pages = len(doc)
        flat_widgets = sum(len(list(p.widgets() or ())) for p in doc)
        flat_text = "\n".join(p.get_text("text") for p in doc)

    assert unflat_pages == flat_pages
    assert unflat_widgets > 0
    # Unflattened merged packet must retain populated widget values from BOTH Form 1040 & Form 8889
    assert "Jane" in unflat_vals
    assert "85,500" in unflat_vals
    assert "Jane A Doe" in unflat_vals
    assert "1,000" in unflat_vals
    assert flat_widgets == 0
    assert "85,500" in flat_text
    assert "1,000" in flat_text
    # Merged Page 3 (Form 8889) must also visually render its populated HSA amount
    png_p3 = base64.b64decode(preview_page(pkt_flat.combined_pdf_path, 3))
    f8889_box = ev.packs["federal"].forms["federal.form8889"].widget_map.widgets[
        "federal.source_documents.f8889.page_1.field_12"
    ]
    assert _dark_fraction_in_rect(png_p3, 612, 792, f8889_box.rect) > 0.01

    # Verify form_pages subsetting excludes instruction pages (Form 8880 has 2 pages, form_pages=[1])
    model_8880 = model.model_copy(update={"enabled_schedules": ("federal.form8880",)})
    ev_8880 = evaluate_return(model_8880, repo)
    pkt_8880 = export_filing_packet(ev_8880.packs["federal"], ev_8880.federal, tmp_path / "f8880")
    f8880_art = next(a for a in pkt_8880.individual_forms if a.form_id == "federal.form8880")
    with pymupdf.open(f8880_art.pdf_path) as indiv_doc:  # type: ignore[no-untyped-call]
        assert len(indiv_doc) == 2
    expected_combined_pages = sum(
        len(ev_8880.packs["federal"].forms[a.form_id].manifest.form_pages)
        for a in pkt_8880.individual_forms
    )
    with pymupdf.open(pkt_8880.combined_pdf_path) as comb_doc:  # type: ignore[no-untyped-call]
        assert len(comb_doc) == expected_combined_pages

    # Verify export.preview_pdf RPC produces a valid flattened PDF containing populated text
    rpc = SwiftFileRpcServer(repo)
    rpc.handle_request(
        {"method": "return.evaluate", "params": {"return_input": model.model_dump(mode="json")}}
    )
    resp = rpc.handle_request(
        {
            "method": "export.preview_pdf",
            "params": {"jurisdiction": "federal", "form_id": "federal.form1040"},
        }
    )
    pdf_bytes = base64.b64decode(resp["result"]["pdf_base64"])
    assert pdf_bytes.startswith(b"%PDF-")
    preview_file = tmp_path / "rpc_preview.pdf"
    preview_file.write_bytes(pdf_bytes)
    with pymupdf.open(preview_file) as doc:  # type: ignore[no-untyped-call]
        assert sum(len(list(p.widgets() or ())) for p in doc) == 0
        assert "85,500" in doc[0].get_text("text")
    assert base64.b64decode(preview_page(preview_file, 1)).startswith(b"\x89PNG")


def test_all_six_jurisdictions_flatten_unicode_and_checkbox_ink(tmp_path: Path) -> None:
    """Every bundled jurisdiction flattens Unicode names and checkbox appearances cleanly."""
    repo = TaxPackRepository()
    states = ("CA", "MA", "MD", "NY", "VA")
    base = _sample_return()
    model = base.model_copy(
        update={
            "primary_filer": base.primary_filer.model_copy(update={"first_name": "Zoë"}),
            "state_residencies": tuple(
                StateResidency(state=s, status=ResidencyStatus.FULL_YEAR) for s in states
            ),
            "w2s": (
                base.w2s[0].model_copy(
                    update={
                        "state_rows": tuple(
                            W2StateRow(
                                state=s,
                                box16_state_wages=dollars("85000"),
                                box17_state_income_tax=dollars("4000"),
                            )
                            for s in states
                        )
                    }
                ),
            ),
            "manual_choices": {"federal.digital_assets_indicator": "no"},
            "manual_facts": {**base.manual_facts, "md.physical_address_county": "Montgomery County"},
        }
    )
    ev = evaluate_return(model, repo)

    for jur in ("federal", "ca", "ma", "md", "ny", "va"):
        jres = ev.federal if jur == "federal" else ev.states[jur]
        form = ev.packs[jur].forms[jres.active_return_form_id]
        fres = jres.forms[form.form_id]
        out = tmp_path / f"{jur}_résumé.pdf"
        fill_form_pdf(form, fres, out, flatten=True)

        with pymupdf.open(out) as doc:  # type: ignore[no-untyped-call]
            assert sum(len(list(p.widgets() or ())) for p in doc) == 0
            p1_w, p1_h = float(doc[0].rect.width), float(doc[0].rect.height)
            p1_txt = doc[0].get_text("text")
        assert "ZOË" in p1_txt.upper()

        png = base64.b64decode(preview_page(out, 1))
        fields_by_id = form.fields_by_id()
        checked_dark: list[float] = []
        unchecked_dark: list[float] = []
        for fid, b in form.widget_map.widgets.items():
            if b.page != 1 or b.pdf_field_type != "CheckBox":
                continue
            val = fres.field_values.get(b.source_field_id or fid, fres.field_values.get(fid))
            rend = format_widget_value(val, b, meta=fields_by_id.get(fid))
            dark = _dark_fraction_in_rect(png, p1_w, p1_h, b.rect, inset_frac=0.18)
            if rend and rend not in ("Off", b.off_state or "Off"):
                checked_dark.append(dark)
            elif val is None or rend in ("Off", b.off_state or "Off"):
                unchecked_dark.append(dark)
        if jur != "va":
            assert checked_dark and all(d > 0.05 for d in checked_dark), (jur, checked_dark)
        assert unchecked_dark and min(unchecked_dark) < 0.01


def test_combobox_widget_fills_and_flattens_on_ny_it2105(tmp_path: Path) -> None:
    """Real ComboBox widget on NY IT-2105 must round-trip unflattened and bake text when flattened."""
    repo = TaxPackRepository()
    form = repo.load("ny", 2025).forms["ny.formit2105"]
    combo_fid = "ny.source_documents.it2105_2025_fill_in.page_1.field_10"
    fres = FormEvaluationResult(
        form_id=form.form_id,
        title=form.manifest.title,
        kind=FormKind.SCHEDULE,
        decision=None,
        field_values={combo_fid: "D9"},
        traces={},
        semantic_values={},
    )
    unflat = tmp_path / "it2105_unflat.pdf"
    flat = tmp_path / "it2105_flat.pdf"
    fill_form_pdf(form, fres, unflat, flatten=False)
    fill_form_pdf(form, fres, flat, flatten=True)

    with pymupdf.open(unflat) as doc:  # type: ignore[no-untyped-call]
        vals = [w.field_value for w in doc[0].widgets() if w.field_name == combo_fid]
    assert vals == ["D9"]

    with pymupdf.open(flat) as doc:  # type: ignore[no-untyped-call]
        assert sum(len(list(p.widgets() or ())) for p in doc) == 0
        p1_w, p1_h = float(doc[0].rect.width), float(doc[0].rect.height)
        assert "D9" in doc[0].get_text("text")
    png = base64.b64decode(preview_page(flat, 1))
    combo_rect = form.widget_map.widgets[combo_fid].rect
    assert _dark_fraction_in_rect(png, p1_w, p1_h, combo_rect) > 0.01
