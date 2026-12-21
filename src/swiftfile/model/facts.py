"""Derived fact identifiers and values.

The input model stores what the taxpayer entered. The fact store is for derived
values produced by tax rules and consumed by calculations, validation, and flow.
"""

from typing import NewType

from swiftfile.model.base import SwiftFileModel

FactId = NewType("FactId", str)
FactValue = bool | int | str | None


class Fact(SwiftFileModel):
    id: FactId
    value: FactValue
    inputs: tuple[FactId, ...] = ()
    description: str | None = None


class FactStore:
    def __init__(self, facts: tuple[Fact, ...] = ()) -> None:
        self._facts: dict[FactId, Fact] = {fact.id: fact for fact in facts}

    def set(self, fact: Fact) -> None:
        self._facts[fact.id] = fact

    def get(self, fact_id: FactId) -> FactValue:
        return self._facts[fact_id].value

    def maybe_get(self, fact_id: FactId) -> FactValue:
        fact = self._facts.get(fact_id)
        return fact.value if fact else None

    def has(self, fact_id: FactId) -> bool:
        return fact_id in self._facts

    def all(self) -> tuple[Fact, ...]:
        return tuple(self._facts.values())
