"""Data models for deterministic digital document ingestion (v1, no OCR)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

SupportedDocType = Literal[
    "w2",
    "1099_int",
    "1099_div",
    "1099_b",
    "1099_nec",
    "1099_g",
    "1099_r",
    "1099_misc",
    "1099_oid",
    "1099_sa",
    "ssa_1099",
    "1098",
    "1098_e",
    "1098_t",
    "1095_a",
    "unknown",
]


@dataclass(frozen=True)
class FieldSource:
    page: int  # 1-based
    bbox: tuple[float, float, float, float] | None  # fractions of the displayed page


FieldStatus = Literal["verified", "extracted", "blank", "missing", "conflict"]


@dataclass(frozen=True)
class FieldReview:
    status: FieldStatus
    sources: tuple[FieldSource, ...]


@dataclass(frozen=True)
class ParsedDocumentCandidate:
    """A candidate source document parsed from a user file awaiting side-by-side confirmation."""

    doc_type: SupportedDocType
    payload: dict[str, Any]
    extracted_fields: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    review: dict[str, FieldReview] = field(default_factory=dict)
    tax_year: int | None = None
    review_items: tuple[dict[str, Any], ...] = ()


@dataclass(frozen=True)
class IngestionResult:
    source_path: str
    file_kind: Literal["pdf", "csv", "txf", "unknown"]
    is_scanned_pdf: bool
    candidates: tuple[ParsedDocumentCandidate, ...] = ()
    warnings: tuple[str, ...] = ()
