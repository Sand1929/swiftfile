"""Compiled input bundle produced by the Document-to-Fact compiler."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from swiftfile.engine.money import Money
from swiftfile.trace.models import SourceContribution


@dataclass
class CompiledInputs:
    """Canonical facts, choices, elections, rows, and provenance contributions for one jurisdiction."""

    jurisdiction: str
    facts: dict[str, Any] = field(default_factory=dict)
    choices: dict[str, Any] = field(default_factory=dict)
    elections: dict[str, bool] = field(default_factory=dict)
    row_inputs: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    contributions: dict[str, list[SourceContribution]] = field(default_factory=dict)

    def add_money(self, fact_id: str, cents: int, contribution: SourceContribution) -> None:
        if cents == 0:
            return
        existing = self.facts.get(fact_id)
        current_cents = existing.to_int_cents() if isinstance(existing, Money) else 0
        self.facts[fact_id] = Money(current_cents + cents)
        self.contributions.setdefault(fact_id, []).append(contribution)

    def set_fact(
        self,
        fact_id: str,
        value: Any,
        contribution: SourceContribution | None = None,
    ) -> None:
        self.facts[fact_id] = value
        if contribution is not None:
            self.contributions.setdefault(fact_id, []).append(contribution)
