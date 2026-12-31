"""Permissive-licensed PDF backend powered by pypdf (BSD-3-Clause) and pypdfium2 (Apache-2.0/BSD).

All coordinates exposed by this module use top-left origin in PDF points relative to the
page CropBox (falling back to MediaBox), matching the coordinate convention frozen in
TaxPack `widget-map.json` files:
- Page geometry (`width`, `height`) reflects the displayed orientation (after `/Rotate`).
- Extracted words, widget rects, vector rectangle drawings, image rects, and text search
  hits use unrotated top-left CropBox-relative coordinates; `page.to_display_rect(rect)`
  transforms them into displayed orientation coordinates.
"""

from __future__ import annotations

import ctypes
import io
import logging
import math
import struct
import zlib
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Self

import numpy as np
import pypdf
import pypdfium2 as pdfium  # type: ignore[import-untyped]
import pypdfium2.raw as pdfium_c  # type: ignore[import-untyped]
from pypdf.generic import (
    ArrayObject,
    DictionaryObject,
    IndirectObject,
    NameObject,
    NullObject,
    NumberObject,
    TextStringObject,
)
from pypdf.generic._appearance_stream import TextStreamAppearance

RectTuple = tuple[float, float, float, float]
WordTuple = tuple[float, float, float, float, str]

_PDFIUM_LOGGER = logging.getLogger("pypdfium2")


def encode_png_rgb(rgb: np.ndarray[Any, Any]) -> bytes:
    """Encode an (H, W, 3) uint8 RGB numpy array to PNG bytes using only stdlib zlib."""
    height, width, channels = rgb.shape
    if channels != 3 or rgb.dtype != np.uint8:
        raise ValueError(f"Expected (H, W, 3) uint8 array, got {rgb.shape} {rgb.dtype}")

    def _chunk(ctype: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

    # Prepend PNG filter byte 0 (None) to each scanline
    scanlines = np.empty((height, width * 3 + 1), dtype=np.uint8)
    scanlines[:, 0] = 0
    scanlines[:, 1:] = rgb.reshape(height, width * 3)
    compressed = zlib.compress(scanlines.tobytes(), level=6)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", compressed)
        + _chunk(b"IEND", b"")
    )


def _unrot_to_display(
    rect: RectTuple, unrot_w: float, unrot_h: float, rotation: int
) -> RectTuple:
    x0, y0, x1, y1 = rect
    rot = rotation % 360
    if rot == 90:
        dx0, dy0, dx1, dy1 = unrot_h - y1, x0, unrot_h - y0, x1
    elif rot == 180:
        dx0, dy0, dx1, dy1 = unrot_w - x1, unrot_h - y1, unrot_w - x0, unrot_h - y0
    elif rot == 270:
        dx0, dy0, dx1, dy1 = y0, unrot_w - x1, y1, unrot_w - x0
    else:
        dx0, dy0, dx1, dy1 = x0, y0, x1, y1
    return (min(dx0, dx1), min(dy0, dy1), max(dx0, dx1), max(dy0, dy1))


def _clamp_rect(rect: RectTuple, width: float, height: float) -> RectTuple | None:
    x0 = max(0.0, min(width, rect[0]))
    y0 = max(0.0, min(height, rect[1]))
    x1 = max(0.0, min(width, rect[2]))
    y1 = max(0.0, min(height, rect[3]))
    if x1 <= x0 or y1 <= y0:
        return None
    return (x0, y0, x1, y1)


def _page_cropbox_pdfium(raw_page: Any) -> tuple[float, float, float, float]:
    vals = [ctypes.c_float() for _ in range(4)]
    if pdfium_c.FPDFPage_GetCropBox(raw_page, *map(ctypes.byref, vals)):
        x0, y0, x1, y1 = (float(v.value) for v in vals)
        if x1 > x0 and y1 > y0:
            return (x0, y0, x1, y1)
    if pdfium_c.FPDFPage_GetMediaBox(raw_page, *map(ctypes.byref, vals)):
        x0, y0, x1, y1 = (float(v.value) for v in vals)
        if x1 > x0 and y1 > y0:
            return (x0, y0, x1, y1)
    w = float(pdfium_c.FPDF_GetPageWidthF(raw_page))
    h = float(pdfium_c.FPDF_GetPageHeightF(raw_page))
    return (0.0, 0.0, w, h)


def _page_cropbox_pypdf(page: pypdf.PageObject) -> tuple[float, float, float, float]:
    box = page.cropbox if page.cropbox is not None else page.mediabox
    return (float(box.left), float(box.bottom), float(box.right), float(box.top))


def _pdf_rect_to_tl(
    rect: tuple[float, float, float, float],
    cropbox: tuple[float, float, float, float],
) -> RectTuple:
    px0, py0, px1, py1 = rect
    cx0, _, _, cy1 = cropbox
    x0, x1 = px0 - cx0, px1 - cx0
    y0, y1 = cy1 - py1, cy1 - py0
    return (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


def _resolve_field_name(annot: DictionaryObject) -> str:
    parts: list[str] = []
    cur: Any = annot
    seen: set[int] = set()
    while isinstance(cur, DictionaryObject) and id(cur) not in seen:
        seen.add(id(cur))
        t_val = cur.get("/T")
        if t_val is not None:
            resolved_t = t_val.get_object() if isinstance(t_val, IndirectObject) else t_val
            if not isinstance(resolved_t, NullObject):
                parts.append(str(resolved_t))
        parent = cur.get("/Parent")
        cur = parent.get_object() if isinstance(parent, IndirectObject) else parent
    parts.reverse()
    return ".".join(parts)


def _resolve_inherited_attr(annot: DictionaryObject, key: str) -> Any:
    cur: Any = annot
    seen: set[int] = set()
    while isinstance(cur, DictionaryObject) and id(cur) not in seen:
        seen.add(id(cur))
        if key in cur:
            val = cur[key]
            resolved = val.get_object() if isinstance(val, IndirectObject) else val
            if not isinstance(resolved, NullObject):
                return resolved
        parent = cur.get("/Parent")
        cur = parent.get_object() if isinstance(parent, IndirectObject) else parent
    return None


def _resolve_widget_value(annot: DictionaryObject, ft: str) -> str:
    if ft == "/Btn":
        as_val = annot.get("/AS")
        if as_val is not None:
            resolved_as = as_val.get_object() if isinstance(as_val, IndirectObject) else as_val
            if not isinstance(resolved_as, NullObject):
                return str(resolved_as).lstrip("/")
    v_val = _resolve_inherited_attr(annot, "/V")
    if v_val is None:
        return ""
    if isinstance(v_val, NameObject):
        return str(v_val).lstrip("/")
    return str(v_val)


def _widget_type_string(annot: DictionaryObject) -> str:
    ft_obj = _resolve_inherited_attr(annot, "/FT")
    ft = str(ft_obj) if ft_obj is not None else ""
    ff_obj = _resolve_inherited_attr(annot, "/Ff")
    ff = int(ff_obj) if isinstance(ff_obj, (int, NumberObject)) else 0
    if ft == "/Tx":
        return "Text"
    if ft == "/Btn":
        if ff & (1 << 16):
            return "PushButton"
        if ff & (1 << 15):
            return "RadioButton"
        return "CheckBox"
    if ft == "/Ch":
        return "ComboBox" if (ff & (1 << 17)) else "ListBox"
    if ft == "/Sig":
        return "Signature"
    return "Unknown"


@dataclass(frozen=True)
class PdfWidgetInfo:
    """Read-only snapshot of an AcroForm widget annotation on a page."""

    field_name: str
    field_value: str
    field_type: str
    rect: RectTuple


def _matrix_mul(
    m1: tuple[float, float, float, float, float, float],
    m2: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]:
    a1, b1, c1, d1, e1, f1 = m1
    a2, b2, c2, d2, e2, f2 = m2
    return (
        a1 * a2 + b1 * c2,
        a1 * b2 + b1 * d2,
        c1 * a2 + d1 * c2,
        c1 * b2 + d1 * d2,
        e1 * a2 + f1 * c2 + e2,
        e1 * b2 + f1 * d2 + f2,
    )


def _apply_matrix(
    x: float, y: float, m: tuple[float, float, float, float, float, float]
) -> tuple[float, float]:
    a, b, c, d, e, f = m
    return (a * x + c * y + e, b * x + d * y + f)


def _transform_bounds(
    bounds: tuple[float, float, float, float],
    m: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float]:
    l, b, r, t = bounds
    pts = [
        _apply_matrix(l, b, m),
        _apply_matrix(r, b, m),
        _apply_matrix(r, t, m),
        _apply_matrix(l, t, m),
    ]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def _obj_matrix(obj: Any) -> tuple[float, float, float, float, float, float]:
    mat = pdfium_c.FS_MATRIX()
    if pdfium_c.FPDFPageObj_GetMatrix(obj, ctypes.byref(mat)):
        return (
            float(mat.a),
            float(mat.b),
            float(mat.c),
            float(mat.d),
            float(mat.e),
            float(mat.f),
        )
    return (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def _extract_rect_from_path(
    obj: Any,
    parent_mat: tuple[float, float, float, float, float, float],
    cropbox: tuple[float, float, float, float],
) -> list[RectTuple]:
    """Extract axis-aligned closed 4-corner rectangles from a PDFium path object."""
    n_segs = int(pdfium_c.FPDFPath_CountSegments(obj))
    if n_segs < 4:
        return []
    mat = _matrix_mul(_obj_matrix(obj), parent_mat)
    subpaths: list[tuple[list[tuple[float, float]], bool]] = []
    cur_pts: list[tuple[float, float]] = []
    cur_closed = False
    cur_has_bezier = False

    for i in range(n_segs):
        seg = pdfium_c.FPDFPath_GetPathSegment(obj, i)
        stype = int(pdfium_c.FPDFPathSegment_GetType(seg))
        sx, sy = ctypes.c_float(), ctypes.c_float()
        pdfium_c.FPDFPathSegment_GetPoint(seg, ctypes.byref(sx), ctypes.byref(sy))
        pt = _apply_matrix(float(sx.value), float(sy.value), mat)
        is_close = bool(pdfium_c.FPDFPathSegment_GetClose(seg))

        if stype == pdfium_c.FPDF_SEGMENT_MOVETO:
            if cur_pts and not cur_has_bezier:
                subpaths.append((cur_pts, cur_closed))
            cur_pts = [pt]
            cur_closed = is_close
            cur_has_bezier = False
        elif stype == pdfium_c.FPDF_SEGMENT_LINETO:
            cur_pts.append(pt)
            if is_close:
                cur_closed = True
        else:
            cur_has_bezier = True

    if cur_pts and not cur_has_bezier:
        subpaths.append((cur_pts, cur_closed))

    rects: list[RectTuple] = []
    for pts, closed in subpaths:
        # Remove closing duplicate point if present
        if len(pts) >= 2 and math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) < 0.05:
            pts = pts[:-1]
            closed = True
        if not closed or len(pts) != 4:
            continue
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        if max_x - min_x <= 0.1 or max_y - min_y <= 0.1:
            continue
        # Verify all 4 corners lie on the bounding box corners (axis-aligned rectangle)
        corners = {(min_x, min_y), (max_x, min_y), (max_x, max_y), (min_x, max_y)}
        matched = 0
        for cx, cy in corners:
            if any(abs(px - cx) < 0.25 and abs(py - cy) < 0.25 for px, py in pts):
                matched += 1
        if matched == 4:
            rects.append(_pdf_rect_to_tl((min_x, min_y, max_x, max_y), cropbox))
    return rects


class PdfPage:
    """Read-only PDF page wrapper backed by PDFium (+ lazy pypdf widget metadata)."""

    def __init__(self, doc: PdfDocument, index: int) -> None:
        self._doc = doc
        self.number = index
        self._raw_page: Any = None
        self._textpage: Any = None
        self._cropbox: tuple[float, float, float, float] | None = None
        self._rotation: int | None = None
        self._words_cache: list[WordTuple] | None = None
        self._dom_dir_cache: tuple[int, int] | None = None
        self._widgets_cache: list[PdfWidgetInfo] | None = None

    def _ensure_page(self) -> Any:
        if self._raw_page is None:
            pdf = self._doc._ensure_pdfium()
            self._raw_page = pdf[self.number]
            self._cropbox = _page_cropbox_pdfium(self._raw_page.raw)
            self._rotation = int(self._raw_page.get_rotation()) % 360
        return self._raw_page

    def _ensure_textpage(self) -> Any:
        if self._textpage is None:
            page = self._ensure_page()
            self._textpage = page.get_textpage()
        return self._textpage

    @property
    def cropbox(self) -> tuple[float, float, float, float]:
        self._ensure_page()
        assert self._cropbox is not None
        return self._cropbox

    @property
    def rotation(self) -> int:
        self._ensure_page()
        assert self._rotation is not None
        return self._rotation

    @property
    def unrot_width(self) -> float:
        x0, _, x1, _ = self.cropbox
        return x1 - x0

    @property
    def unrot_height(self) -> float:
        _, y0, _, y1 = self.cropbox
        return y1 - y0

    @property
    def width(self) -> float:
        return self.unrot_height if self.rotation in (90, 270) else self.unrot_width

    @property
    def height(self) -> float:
        return self.unrot_width if self.rotation in (90, 270) else self.unrot_height

    @property
    def area(self) -> float:
        return self.width * self.height

    def to_display_rect(self, rect: RectTuple) -> RectTuple | None:
        disp = _unrot_to_display(rect, self.unrot_width, self.unrot_height, self.rotation)
        return _clamp_rect(disp, self.width, self.height)

    def get_text(self) -> str:
        tp = self._ensure_textpage()
        return str(tp.get_text_bounded())

    def _extract_words_and_dir(self) -> tuple[list[WordTuple], tuple[int, int]]:
        if self._words_cache is not None and self._dom_dir_cache is not None:
            return self._words_cache, self._dom_dir_cache

        tp = self._ensure_textpage()
        cb = self.cropbox
        n_chars = int(pdfium_c.FPDFText_CountChars(tp.raw))
        words: list[WordTuple] = []
        dir_counts: dict[tuple[int, int], int] = {}

        cur_chars: list[str] = []
        cur_box: list[float] | None = None
        prev_box: RectTuple | None = None
        prev_dir: tuple[int, int] | None = None

        def flush() -> None:
            nonlocal cur_chars, cur_box, prev_box, prev_dir
            if cur_chars and cur_box is not None:
                words.append((cur_box[0], cur_box[1], cur_box[2], cur_box[3], "".join(cur_chars)))
            cur_chars = []
            cur_box = None
            prev_box = None
            prev_dir = None

        rect_c = pdfium_c.FS_RECTF()
        for i in range(n_chars):
            u = int(pdfium_c.FPDFText_GetUnicode(tp.raw, i))
            if u == 0:
                flush()
                continue
            ch = chr(u)
            if ch.isspace() or u in (0x00A0, 0x200B, 0xFEFF):
                flush()
                continue
            if not pdfium_c.FPDFText_GetLooseCharBox(tp.raw, i, ctypes.byref(rect_c)):
                continue
            if rect_c.left == rect_c.right == rect_c.bottom == rect_c.top == 0.0:
                continue

            cbox = _pdf_rect_to_tl(
                (float(rect_c.left), float(rect_c.bottom), float(rect_c.right), float(rect_c.top)),
                cb,
            )
            ang = float(pdfium_c.FPDFText_GetCharAngle(tp.raw, i))
            cdir = (round(math.cos(ang)), round(math.sin(ang)))
            if cdir not in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                cdir = (1, 0)
            dir_counts[cdir] = dir_counts.get(cdir, 0) + 1

            if prev_box is not None and prev_dir is not None:
                if cdir != prev_dir:
                    flush()
                else:
                    pw = max(prev_box[2] - prev_box[0], 1.0)
                    ph = max(prev_box[3] - prev_box[1], 1.0)
                    cw = max(cbox[2] - cbox[0], 1.0)
                    ch_h = max(cbox[3] - cbox[1], 1.0)
                    if cdir == (1, 0):
                        ref_h = max(ph, ch_h)
                        dy = abs((cbox[1] + cbox[3]) / 2 - (prev_box[1] + prev_box[3]) / 2)
                        gap = cbox[0] - prev_box[2]
                        if dy > 0.55 * ref_h or gap > 0.22 * ref_h or gap < -0.5 * ref_h:
                            flush()
                    elif cdir == (-1, 0):
                        ref_h = max(ph, ch_h)
                        dy = abs((cbox[1] + cbox[3]) / 2 - (prev_box[1] + prev_box[3]) / 2)
                        gap = prev_box[0] - cbox[2]
                        if dy > 0.55 * ref_h or gap > 0.22 * ref_h or gap < -0.5 * ref_h:
                            flush()
                    elif cdir == (0, -1):
                        ref_w = max(pw, cw)
                        dx = abs((cbox[0] + cbox[2]) / 2 - (prev_box[0] + prev_box[2]) / 2)
                        gap = prev_box[1] - cbox[3]
                        if dx > 0.55 * ref_w or gap > 0.22 * ref_w or gap < -0.5 * ref_w:
                            flush()
                    else:  # (0, 1)
                        ref_w = max(pw, cw)
                        dx = abs((cbox[0] + cbox[2]) / 2 - (prev_box[0] + prev_box[2]) / 2)
                        gap = cbox[1] - prev_box[3]
                        if dx > 0.55 * ref_w or gap > 0.22 * ref_w or gap < -0.5 * ref_w:
                            flush()

            cur_chars.append(ch)
            if cur_box is None:
                cur_box = [cbox[0], cbox[1], cbox[2], cbox[3]]
            else:
                cur_box[0] = min(cur_box[0], cbox[0])
                cur_box[1] = min(cur_box[1], cbox[1])
                cur_box[2] = max(cur_box[2], cbox[2])
                cur_box[3] = max(cur_box[3], cbox[3])
            prev_box = cbox
            prev_dir = cdir

        flush()
        dom_dir = max(dir_counts, key=lambda k: dir_counts[k]) if dir_counts else (1, 0)
        self._words_cache = words
        self._dom_dir_cache = dom_dir
        return words, dom_dir

    def get_words(self) -> list[WordTuple]:
        words, _ = self._extract_words_and_dir()
        return words

    def get_dominant_text_dir(self) -> tuple[int, int]:
        _, dom_dir = self._extract_words_and_dir()
        return dom_dir

    def search_for(self, query: str) -> list[RectTuple]:
        if not query:
            return []
        tp = self._ensure_textpage()
        cb = self.cropbox
        utf16 = (query + "\x00").encode("utf-16-le")
        buf = (ctypes.c_ushort * (len(utf16) // 2)).from_buffer_copy(utf16)
        handle = pdfium_c.FPDFText_FindStart(tp.raw, buf, 0, 0)
        if not handle:
            return []
        hits: list[RectTuple] = []
        try:
            l_c, t_c, r_c, b_c = (
                ctypes.c_double(),
                ctypes.c_double(),
                ctypes.c_double(),
                ctypes.c_double(),
            )
            while pdfium_c.FPDFText_FindNext(handle):
                start = int(pdfium_c.FPDFText_GetSchResultIndex(handle))
                count = int(pdfium_c.FPDFText_GetSchCount(handle))
                n_rects = int(pdfium_c.FPDFText_CountRects(tp.raw, start, count))
                if n_rects <= 0:
                    continue
                x0 = y0 = float("inf")
                x1 = y1 = float("-inf")
                for ri in range(n_rects):
                    if pdfium_c.FPDFText_GetRect(
                        tp.raw, ri, ctypes.byref(l_c), ctypes.byref(t_c), ctypes.byref(r_c), ctypes.byref(b_c)
                    ):
                        r_tl = _pdf_rect_to_tl((l_c.value, b_c.value, r_c.value, t_c.value), cb)
                        x0 = min(x0, r_tl[0])
                        y0 = min(y0, r_tl[1])
                        x1 = max(x1, r_tl[2])
                        y1 = max(y1, r_tl[3])
                if x1 > x0 and y1 > y0:
                    hits.append((x0, y0, x1, y1))
        finally:
            pdfium_c.FPDFText_FindClose(handle)
        return hits

    def get_widgets(self) -> list[PdfWidgetInfo]:
        if self._widgets_cache is not None:
            return self._widgets_cache
        reader = self._doc._ensure_pypdf()
        if reader is None or self.number >= len(reader.pages):
            self._widgets_cache = []
            return self._widgets_cache
        pypdf_page = reader.pages[self.number]
        cb = _page_cropbox_pypdf(pypdf_page)
        widgets: list[PdfWidgetInfo] = []
        for ref in pypdf_page.get("/Annots") or []:
            annot = ref.get_object() if isinstance(ref, IndirectObject) else ref
            if not isinstance(annot, DictionaryObject):
                continue
            if str(annot.get("/Subtype", "")) != "/Widget":
                continue
            rect_arr = annot.get("/Rect")
            if not isinstance(rect_arr, ArrayObject) or len(rect_arr) != 4:
                continue
            raw_rect = (
                float(rect_arr[0]),
                float(rect_arr[1]),
                float(rect_arr[2]),
                float(rect_arr[3]),
            )
            rect_tl = _pdf_rect_to_tl(raw_rect, cb)
            ft_obj = _resolve_inherited_attr(annot, "/FT")
            ft = str(ft_obj) if ft_obj is not None else ""
            widgets.append(
                PdfWidgetInfo(
                    field_name=_resolve_field_name(annot),
                    field_value=_resolve_widget_value(annot, ft),
                    field_type=_widget_type_string(annot),
                    rect=rect_tl,
                )
            )
        self._widgets_cache = widgets
        return widgets

    def _walk_objects(
        self,
        *,
        want_images: bool = False,
        want_rects: bool = False,
    ) -> tuple[list[RectTuple], list[RectTuple]]:
        page = self._ensure_page()
        cb = self.cropbox
        images: list[RectTuple] = []
        rects: list[RectTuple] = []
        identity = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)

        def visit_obj(obj: Any, parent_mat: tuple[float, float, float, float, float, float]) -> None:
            otype = int(pdfium_c.FPDFPageObj_GetType(obj))
            if otype == pdfium_c.FPDF_PAGEOBJ_IMAGE and want_images:
                l_c, b_c, r_c, t_c = (
                    ctypes.c_float(),
                    ctypes.c_float(),
                    ctypes.c_float(),
                    ctypes.c_float(),
                )
                if pdfium_c.FPDFPageObj_GetBounds(
                    obj, ctypes.byref(l_c), ctypes.byref(b_c), ctypes.byref(r_c), ctypes.byref(t_c)
                ):
                    tb = _transform_bounds(
                        (float(l_c.value), float(b_c.value), float(r_c.value), float(t_c.value)),
                        parent_mat,
                    )
                    images.append(_pdf_rect_to_tl(tb, cb))
            elif otype == pdfium_c.FPDF_PAGEOBJ_PATH and want_rects:
                rects.extend(_extract_rect_from_path(obj, parent_mat, cb))
            elif otype == pdfium_c.FPDF_PAGEOBJ_FORM:
                fmat = _matrix_mul(_obj_matrix(obj), parent_mat)
                n_sub = int(pdfium_c.FPDFFormObj_CountObjects(obj))
                for si in range(n_sub):
                    sub = pdfium_c.FPDFFormObj_GetObject(obj, si)
                    visit_obj(sub, fmat)

        n_obj = int(pdfium_c.FPDFPage_CountObjects(page.raw))
        for idx in range(n_obj):
            visit_obj(pdfium_c.FPDFPage_GetObject(page.raw, idx), identity)
        return images, rects

    def get_image_rects(self) -> list[RectTuple]:
        images, _ = self._walk_objects(want_images=True)
        return images

    def get_rect_drawings(self) -> list[RectTuple]:
        _, rects = self._walk_objects(want_rects=True)
        return rects

    def render_gray_crop(self, unrot_rect: RectTuple, scale: float = 4.0) -> np.ndarray[Any, Any]:
        page = self._ensure_page()
        self._doc._ensure_forms_init()
        disp = self.to_display_rect(unrot_rect)
        if disp is None:
            return np.empty((0, 0), dtype=np.uint8)
        dx0, dy0, dx1, dy1 = disp
        w_disp, h_disp = self.width, self.height
        crop = (
            max(0.0, dx0),
            max(0.0, h_disp - dy1),
            max(0.0, w_disp - dx1),
            max(0.0, dy0),
        )
        bmp = page.render(scale=scale, crop=crop, grayscale=True, draw_annots=True, may_draw_forms=True)
        try:
            arr: np.ndarray[Any, Any] = bmp.to_numpy().copy()
        finally:
            bmp.close()
        return arr

    def render_png(self, scale: float) -> bytes:
        page = self._ensure_page()
        self._doc._ensure_forms_init()
        bmp = page.render(scale=scale, draw_annots=True, may_draw_forms=True)
        try:
            arr = bmp.to_numpy().copy()
        finally:
            bmp.close()
        # PDFium returns BGRX/BGRA (4 channels) or BGR (3 channels); convert to RGB uint8
        rgb = arr[:, :, 2::-1].copy() if arr.ndim == 3 and arr.shape[2] >= 3 else np.repeat(arr[:, :, None], 3, axis=2)
        return encode_png_rgb(rgb)

    def close(self) -> None:
        if self._textpage is not None:
            self._textpage.close()
            self._textpage = None
        if self._raw_page is not None:
            self._raw_page.close()
            self._raw_page = None


class PdfDocument:
    """Context-managed read-only PDF document backed by PDFium + lazy pypdf."""

    def __init__(self, path: Path, *, flatten_in_memory: bool = False) -> None:
        self.path = path
        self._flatten_in_memory = flatten_in_memory
        self._pdf: Any = None
        self._forms_inited = False
        self._pypdf_reader: pypdf.PdfReader | None = None
        self._pypdf_loaded = False
        self._pages: dict[int, PdfPage] = {}
        self.is_pdf = False
        self.needs_pass = False
        self._page_count = 0

        try:
            self._pdf = pdfium.PdfDocument(str(path))
            self.is_pdf = True
            self._page_count = len(self._pdf)
            if self._flatten_in_memory and self.is_form_pdf:
                for i in range(self._page_count):
                    pg = self._pdf[i]
                    try:
                        pdfium_c.FPDFPage_Flatten(pg.raw, pdfium_c.FLAT_NORMALDISPLAY)
                    finally:
                        pg.close()
                buf = io.BytesIO()
                self._pdf.save(buf)
                self._pdf.close()
                self._pdf = pdfium.PdfDocument(buf.getvalue())
                self._page_count = len(self._pdf)
            elif not self._flatten_in_memory:
                self._ensure_forms_init()
        except pdfium.PdfiumError as exc:
            err_code = int(pdfium_c.FPDF_GetLastError())
            if err_code == pdfium_c.FPDF_ERR_PASSWORD or "password" in str(exc).lower():
                self.is_pdf = True
                self.needs_pass = True
            else:
                self.is_pdf = False
                self.needs_pass = False

    def _ensure_pdfium(self) -> Any:
        if self._pdf is None:
            raise ValueError(f"PDF document is not open or not readable: {self.path}")
        return self._pdf

    def _ensure_forms_init(self) -> None:
        if self._pdf is not None and not self._forms_inited and not self._flatten_in_memory:
            prev_level = _PDFIUM_LOGGER.level
            _PDFIUM_LOGGER.setLevel(logging.ERROR)
            try:
                self._pdf.init_forms()
            finally:
                _PDFIUM_LOGGER.setLevel(prev_level)
            self._forms_inited = True

    def _ensure_pypdf(self) -> pypdf.PdfReader | None:
        if not self._pypdf_loaded:
            self._pypdf_loaded = True
            if self.is_pdf and not self.needs_pass:
                try:
                    self._pypdf_reader = pypdf.PdfReader(str(self.path))
                except Exception:  # noqa: BLE001
                    self._pypdf_reader = None
        return self._pypdf_reader

    @property
    def is_form_pdf(self) -> bool:
        reader = self._ensure_pypdf()
        if reader is None:
            return False
        root = reader.trailer.get("/Root")
        root_obj = root.get_object() if isinstance(root, IndirectObject) else root
        if isinstance(root_obj, DictionaryObject) and "/AcroForm" in root_obj:
            acro = root_obj["/AcroForm"].get_object()
            if isinstance(acro, DictionaryObject):
                fields = acro.get("/Fields")
                if isinstance(fields, IndirectObject):
                    fields = fields.get_object()
                if isinstance(fields, ArrayObject) and len(fields) > 0:
                    return True
        for pg in reader.pages:
            for ref in pg.get("/Annots") or []:
                annot = ref.get_object() if isinstance(ref, IndirectObject) else ref
                if isinstance(annot, DictionaryObject) and str(annot.get("/Subtype", "")) == "/Widget":
                    return True
        return False

    def __len__(self) -> int:
        return self._page_count

    def __getitem__(self, idx: int) -> PdfPage:
        if idx < 0:
            idx += self._page_count
        if not (0 <= idx < self._page_count):
            raise IndexError(f"Page index out of range: {idx}")
        if idx not in self._pages:
            self._pages[idx] = PdfPage(self, idx)
        return self._pages[idx]

    def __iter__(self) -> Any:
        for i in range(self._page_count):
            yield self[i]

    def close(self) -> None:
        for page in self._pages.values():
            page.close()
        self._pages.clear()
        if self._pdf is not None:
            self._pdf.close()
            self._pdf = None

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


def open_pdf(path: Path, *, flatten_in_memory: bool = False) -> PdfDocument:
    """Open a PDF for read-only inspection, text extraction, or rendering."""
    return PdfDocument(path, flatten_in_memory=flatten_in_memory)


# ---------------------------------------------------------------------------
# AcroForm Filling, Dynamic Action Stripping, Flattening, and Merging
# ---------------------------------------------------------------------------


@dataclass
class EditableWidget:
    """Mutable reference to an AcroForm widget inside a pypdf PdfWriter page."""

    annot: DictionaryObject
    page: pypdf.PageObject
    field_name: str
    field_type: str
    rect: RectTuple
    field_flags: int
    align_q: int


def _clean_null_annot_keys(writer: pypdf.PdfWriter) -> None:
    """Remove `/Parent null` and `/AP null` placeholders left by PDF normalizers."""
    for page in writer.pages:
        for ref in page.get("/Annots") or []:
            obj = ref.get_object() if isinstance(ref, IndirectObject) else ref
            if not isinstance(obj, DictionaryObject):
                continue
            for key in ("/Parent", "/AP"):
                if key in obj:
                    raw = obj[key]
                    resolved = raw.get_object() if isinstance(raw, IndirectObject) else raw
                    if isinstance(resolved, NullObject):
                        del obj[key]


def collect_page_widgets(page: pypdf.PageObject) -> tuple[EditableWidget, ...]:
    """Return all AcroForm widget annotations on a pypdf page in annotation order."""
    cb = _page_cropbox_pypdf(page)
    out: list[EditableWidget] = []
    for ref in page.get("/Annots") or []:
        annot = ref.get_object() if isinstance(ref, IndirectObject) else ref
        if not isinstance(annot, DictionaryObject):
            continue
        if str(annot.get("/Subtype", "")) != "/Widget":
            continue
        rect_arr = annot.get("/Rect")
        if not isinstance(rect_arr, ArrayObject) or len(rect_arr) != 4:
            continue
        raw_rect = (
            float(rect_arr[0]),
            float(rect_arr[1]),
            float(rect_arr[2]),
            float(rect_arr[3]),
        )
        ff_obj = _resolve_inherited_attr(annot, "/Ff")
        q_obj = _resolve_inherited_attr(annot, "/Q")
        out.append(
            EditableWidget(
                annot=annot,
                page=page,
                field_name=_resolve_field_name(annot),
                field_type=_widget_type_string(annot),
                rect=_pdf_rect_to_tl(raw_rect, cb),
                field_flags=int(ff_obj) if isinstance(ff_obj, (int, NumberObject)) else 0,
                align_q=int(q_obj) if isinstance(q_obj, (int, NumberObject)) else 0,
            )
        )
    return tuple(out)


def ensure_widget_printable(annot: DictionaryObject) -> None:
    """Ensure the PDF annotation `/F` Print bit (bit 2, value 4) is set."""
    f_raw = annot.get("/F")
    f_val = f_raw.get_object() if isinstance(f_raw, IndirectObject) else f_raw
    f_int = int(f_val) if isinstance(f_val, (int, NumberObject)) else 0
    if not (f_int & 4):
        annot[NameObject("/F")] = NumberObject(f_int | 4)


def set_button_widget_state(
    annot: DictionaryObject, state_name: str, off_state: str = "Off"
) -> None:
    """Set CheckBox/RadioButton `/AS` and `/V` directly, updating parent & sibling `/Kids`."""
    is_off = state_name in {"Off", off_state}
    pdf_name = NameObject("/Off" if is_off else f"/{state_name}")
    annot[NameObject("/AS")] = pdf_name

    t_val = annot.get("/T")
    t_resolved = t_val.get_object() if isinstance(t_val, IndirectObject) else t_val
    has_own_t = t_val is not None and not isinstance(t_resolved, NullObject)

    parent_raw = annot.get("/Parent")
    parent = parent_raw.get_object() if isinstance(parent_raw, IndirectObject) else parent_raw
    if not has_own_t and isinstance(parent, DictionaryObject):
        kids_raw = parent.get("/Kids")
        kids = kids_raw.get_object() if isinstance(kids_raw, IndirectObject) else kids_raw
        if not is_off:
            parent[NameObject("/V")] = pdf_name
            if "/V" in annot and not isinstance(annot["/V"].get_object(), NullObject):
                annot[NameObject("/V")] = pdf_name
            if isinstance(kids, ArrayObject):
                for kid_ref in kids:
                    kid = kid_ref.get_object() if isinstance(kid_ref, IndirectObject) else kid_ref
                    if not isinstance(kid, DictionaryObject) or kid is annot:
                        continue
                    kt = kid.get("/T")
                    kt_res = kt.get_object() if isinstance(kt, IndirectObject) else kt
                    if kt is None or isinstance(kt_res, NullObject):
                        kid[NameObject("/AS")] = NameObject("/Off")
                        if "/V" in kid and not isinstance(kid["/V"].get_object(), NullObject):
                            kid[NameObject("/V")] = NameObject("/Off")
        else:
            if "/V" in annot and not isinstance(annot["/V"].get_object(), NullObject):
                annot[NameObject("/V")] = NameObject("/Off")
            any_sibling_on = False
            if isinstance(kids, ArrayObject):
                for kid_ref in kids:
                    kid = kid_ref.get_object() if isinstance(kid_ref, IndirectObject) else kid_ref
                    if not isinstance(kid, DictionaryObject):
                        continue
                    kt = kid.get("/T")
                    kt_res = kt.get_object() if isinstance(kt, IndirectObject) else kt
                    if kt is not None and not isinstance(kt_res, NullObject):
                        continue
                    as_raw = kid.get("/AS")
                    as_res = as_raw.get_object() if isinstance(as_raw, IndirectObject) else as_raw
                    if isinstance(as_res, NameObject) and str(as_res) != "/Off":
                        any_sibling_on = True
                        break
            if not any_sibling_on:
                parent[NameObject("/V")] = NameObject("/Off")
    else:
        annot[NameObject("/V")] = pdf_name


def set_text_widget_value(
    writer: pypdf.PdfWriter,
    widget: EditableWidget,
    value: str,
) -> None:
    """Set `/V` on a Text/ComboBox widget and generate its `/AP/N` appearance stream."""
    annot = widget.annot
    annot[NameObject("/V")] = TextStringObject(value)

    # Also update parent `/V` if this is a child widget without its own `/T`
    t_val = annot.get("/T")
    t_res = t_val.get_object() if isinstance(t_val, IndirectObject) else t_val
    parent_raw = annot.get("/Parent")
    parent = parent_raw.get_object() if isinstance(parent_raw, IndirectObject) else parent_raw
    if (t_val is None or isinstance(t_res, NullObject)) and isinstance(parent, DictionaryObject):
        parent[NameObject("/V")] = TextStringObject(value)

    # Generate `/AP/N` stream using pypdf's TextStreamAppearance (handles comb, /DA, /Q, Unicode).
    # For comb fields with auto-size (`0 Tf`), supply an explicit font size so pypdf enters its
    # comb cell-layout branch instead of auto-sizing as a single un-combed string.
    user_font_size: float = -1
    if widget.field_flags & (1 << 24):
        da_obj = _resolve_inherited_attr(annot, "/DA")
        da_str = str(da_obj) if da_obj is not None else ""
        if " 0 Tf" in da_str or " 0.0 Tf" in da_str or " 0.00 Tf" in da_str or " Tf" not in da_str:
            box_h = max(widget.rect[3] - widget.rect[1], 8.0)
            user_font_size = round(min(12.0, max(6.0, box_h * 0.65)), 1)

    acro_raw = writer.root_object.get("/AcroForm")
    acro = acro_raw.get_object() if isinstance(acro_raw, IndirectObject) else acro_raw
    acro_dict = acro if isinstance(acro, DictionaryObject) else DictionaryObject()
    appearance = TextStreamAppearance.from_text_annotation(
        writer=writer,
        page=widget.page,
        flatten=False,
        acro_form=acro_dict,
        field=annot,
        annotation=annot,
        user_font_name="",
        user_font_size=user_font_size,
    )
    ap_ref = writer._add_object(appearance)
    ap_dict = annot.get("/AP")
    ap_obj = ap_dict.get_object() if isinstance(ap_dict, IndirectObject) else ap_dict
    if not isinstance(ap_obj, DictionaryObject):
        ap_obj = DictionaryObject()
        annot[NameObject("/AP")] = ap_obj
    ap_obj[NameObject("/N")] = ap_ref


def strip_dynamic_acroform_actions(writer: pypdf.PdfWriter) -> None:
    """Remove `/AcroForm/XFA`, `/AcroForm/CO`, and `/Names/JavaScript` from catalog."""
    root = writer.root_object
    acro_raw = root.get("/AcroForm")
    acro = acro_raw.get_object() if isinstance(acro_raw, IndirectObject) else acro_raw
    if isinstance(acro, DictionaryObject):
        for key in ("/XFA", "/CO"):
            if key in acro:
                del acro[key]

    names_raw = root.get("/Names")
    names = names_raw.get_object() if isinstance(names_raw, IndirectObject) else names_raw
    if isinstance(names, DictionaryObject) and "/JavaScript" in names:
        del names["/JavaScript"]


def create_writer_from_template(template_path: Path) -> pypdf.PdfWriter:
    """Load a template PDF into a pypdf PdfWriter with normalized null keys cleaned."""
    reader = pypdf.PdfReader(str(template_path))
    writer = pypdf.PdfWriter()
    writer.append(reader)
    _clean_null_annot_keys(writer)
    return writer


def save_writer(writer: pypdf.PdfWriter, output_path: Path, *, flatten: bool = False) -> None:
    """Write a pypdf PdfWriter to disk, optionally baking widgets via PDFium FPDFPage_Flatten."""
    if not flatten:
        with output_path.open("wb") as handle:
            writer.write(handle)
        return

    buf = io.BytesIO()
    writer.write(buf)
    pdf = pdfium.PdfDocument(buf.getvalue())
    try:
        for i in range(len(pdf)):
            page = pdf[i]
            try:
                pdfium_c.FPDFPage_Flatten(page.raw, pdfium_c.FLAT_PRINT)
            finally:
                page.close()
        pdf.save(str(output_path))
    finally:
        pdf.close()


def merge_pdfs(
    sources: Sequence[tuple[Path, tuple[int, ...] | None]],
    output_path: Path,
    *,
    flatten: bool = True,
) -> None:
    """Merge selected 1-based pages from multiple PDFs into `output_path`."""
    if flatten:
        dest = pdfium.PdfDocument.new()
        try:
            for src_path, form_pages in sources:
                src = pdfium.PdfDocument(str(src_path))
                try:
                    page_indices = (
                        [p - 1 for p in form_pages if 0 <= p - 1 < len(src)]
                        if form_pages
                        else list(range(len(src)))
                    )
                    for idx in page_indices:
                        page = src[idx]
                        try:
                            pdfium_c.FPDFPage_Flatten(page.raw, pdfium_c.FLAT_PRINT)
                        finally:
                            page.close()
                    if page_indices:
                        dest.import_pages(src, pages=page_indices)
                finally:
                    src.close()
            dest.save(str(output_path))
        finally:
            dest.close()
        return

    writer = pypdf.PdfWriter()
    for src_path, form_pages in sources:
        reader = pypdf.PdfReader(str(src_path))
        pages_to_append: list[int] | None = (
            [p - 1 for p in form_pages if 0 <= p - 1 < len(reader.pages)]
            if form_pages
            else None
        )
        writer.append(reader, pages=pages_to_append)
    with output_path.open("wb") as handle:
        writer.write(handle)
