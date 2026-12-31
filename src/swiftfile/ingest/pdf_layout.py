"""Local PDF coordinates shared by extraction and the import preview."""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from swiftfile.ingest.models import FieldSource
from swiftfile.pdf_backend import PdfPage, open_pdf

Rect = tuple[float, float, float, float]


@dataclass(frozen=True)
class Word:
    x: float
    y: float
    right: float
    bottom: float
    text: str

    @property
    def cy(self) -> float:
        return (self.y + self.bottom) / 2

    @property
    def height(self) -> float:
        return self.bottom - self.y


def words_in(words: list[Word], rect: Rect) -> list[Word]:
    left, top, right, bottom = rect
    return [w for w in words if left <= (w.x + w.right) / 2 < right and top <= w.cy < bottom]


def rows(words: list[Word]) -> list[list[Word]]:
    """Reassemble lines even when labels and values use separate PDF text streams."""
    lines: list[list[Word]] = []
    for w in sorted(words, key=lambda item: item.cy):
        if not lines or w.cy - lines[-1][0].cy > max(w.height, lines[-1][0].height) * 0.5:
            lines.append([])
        lines[-1].append(w)
    return [sorted(line, key=lambda w: w.x) for line in lines]


def source(page: PdfPage, rect: Rect | None = None) -> FieldSource:
    if rect is None:
        return FieldSource(page.number + 1, None)
    box = page.to_display_rect(rect)
    if box is None:
        return FieldSource(page.number + 1, None)
    width, height = page.width, page.height
    return FieldSource(
        page.number + 1, (box[0] / width, box[1] / height, box[2] / width, box[3] / height)
    )


def checkbox(page: PdfPage, rect: Rect) -> bool | None:
    """Inspect inside a drawn square, excluding its outline. Ambiguous ink needs review."""
    x, y, right, bottom = rect
    inset = (right - x) * 0.18
    arr = page.render_gray_crop((x + inset, y + inset, right - inset, bottom - inset), scale=4.0)
    if arr.size == 0:
        return None
    dark = float(np.mean(arr < 160))
    if dark < 0.01:
        return False
    return True if 0.06 < dark < 0.9 else None


def preview_page(path: Path, number: int) -> str:
    """Render only the requested page; never write a plaintext preview to disk."""
    with open_pdf(path) as doc:
        if not doc.is_pdf or doc.needs_pass or not 1 <= number <= len(doc):
            raise ValueError("Invalid PDF page")
        page = doc[number - 1]
        zoom = min(3.0, 2600.0 / max(page.width, page.height))
        return base64.b64encode(page.render_png(zoom)).decode("ascii")
