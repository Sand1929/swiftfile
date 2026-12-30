"""Provenance, citation, and unanswered-prompt models for TaxPack evaluation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class SourceContribution:
    """Traces a compiled fact back to a user source document box (e.g. W-2 Box 1)."""

    doc_type: str
    doc_id: str
    label: str
    amount_cents: int | None = None
    value: Any = None


@dataclass(frozen=True)
class EvidenceCitation:
    """Official form text, instruction section quote, or table citation returned by a rule."""

    kind: str  # "embedded" | "instruction" | "table"
    quote: str
    source_id: str | None = None


@dataclass(frozen=True)
class TableLookupTrace:
    """Records a lookup table hit during evaluation of a field rule."""

    table_id: str
    keys: tuple[Any, ...]
    column: str | None
    result: Any


@dataclass(frozen=True)
class FieldTraceNode:
    """Complete provenance record for one evaluated PDF field."""

    field_id: str
    form_id: str
    line_id: str | None
    label: str | None
    value_type: str
    mode: str
    provides: str | None
    populated: bool
    value: Any
    upstream_fields: tuple[str, ...] = ()
    upstream_semantics: tuple[str, ...] = ()
    facts_read: tuple[str, ...] = ()
    choices_read: tuple[str, ...] = ()
    elections_read: tuple[str, ...] = ()
    source_contributions: tuple[SourceContribution, ...] = ()
    table_lookups: tuple[TableLookupTrace, ...] = ()
    evidence: tuple[EvidenceCitation, ...] = ()
    requirements: tuple[str, ...] = ()


@dataclass(frozen=True)
class UnansweredPrompt:
    """An input read by an active form/schedule that was not yet supplied."""

    id: str
    kind: str  # "fact" | "choice" | "election"
    value_type: str
    label: str
    description: str | None = None
    options: tuple[str, ...] = ()
    form_ids: tuple[str, ...] = ()
    line_id: str | None = None
    required: bool = False


@dataclass
class TraceRecorder:
    """Per-field mutable trace accumulator used during rule execution."""

    upstream_fields: list[str] = field(default_factory=list)
    upstream_semantics: list[str] = field(default_factory=list)
    facts_read: list[str] = field(default_factory=list)
    choices_read: list[str] = field(default_factory=list)
    elections_read: list[str] = field(default_factory=list)
    table_lookups: list[TableLookupTrace] = field(default_factory=list)
    requirements: list[str] = field(default_factory=list)
