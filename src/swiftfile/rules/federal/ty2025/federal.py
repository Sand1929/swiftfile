"""Starter federal fact derivation for TY2025."""

from swiftfile.model.facts import FactStore
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.rules.federal.ty2025.deductions import derive_deduction_facts
from swiftfile.rules.federal.ty2025.income import derive_income_facts
from swiftfile.rules.federal.ty2025.tax import derive_tax_facts


def derive_federal_facts(model: TaxReturnInput) -> FactStore:
    facts = FactStore()
    derive_income_facts(model, facts)
    derive_deduction_facts(model, facts)
    derive_tax_facts(model, facts)
    return facts
