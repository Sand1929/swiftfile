"""Local PDF coordinates shared by extraction and the import preview."""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.ingest.models import FieldSource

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


def source(page: Any, rect: Rect | None = None) -> FieldSource:
    if rect is None:
        return FieldSource(page.number + 1, None)
    box = pymupdf.Rect(rect) * page.rotation_matrix & page.rect  # type: ignore[no-untyped-call]
    width, height = page.rect.width, page.rect.height
    return FieldSource(
        page.number + 1, (box.x0 / width, box.y0 / height, box.x1 / width, box.y1 / height)
    )


def checkbox(page: Any, rect: Rect) -> bool | None:
    """Inspect inside a drawn square, excluding its outline. Ambiguous ink needs review."""
    x, y, right, bottom = rect
    inset = (right - x) * 0.18
    clip = pymupdf.Rect(x + inset, y + inset, right - inset, bottom - inset)  # type: ignore[no-untyped-call]
    matrix = pymupdf.Matrix(4, 4)  # type: ignore[no-untyped-call]
    pix = page.get_pixmap(
        clip=clip * page.rotation_matrix, colorspace=pymupdf.csGRAY, matrix=matrix
    )
    samples = pix.samples
    if not samples:
        return None
    dark = sum(c < 160 for c in samples) / len(samples)
    if dark < 0.01:
        return False
    return True if 0.06 < dark < 0.9 else None


def preview_page(path: Path, number: int) -> str:
    """Render only the requested page; never write a plaintext preview to disk."""
    with pymupdf.open(path) as doc:  # type: ignore[no-untyped-call]
        if not doc.is_pdf or not 1 <= number <= len(doc):
            raise ValueError("Invalid PDF page")
        page = doc[number - 1]
        zoom = min(3, 2600 / max(page.rect.width, page.rect.height))
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))  # type: ignore[no-untyped-call]
        return base64.b64encode(pix.tobytes("png")).decode("ascii")
