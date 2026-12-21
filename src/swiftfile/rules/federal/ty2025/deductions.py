"""Federal deduction facts for TY2025."""

from swiftfile.model.facts import Fact, FactId, FactStore
from swiftfile.model.money import Cents
from swiftfile.model.taxpayer import FilingStatus, TaxReturnInput
from swiftfile.rules.federal.ty2025.constants import (
    ADDITIONAL_STANDARD_DEDUCTION,
    DEPENDENT_FILER_EARNED_INCOME_ADDON,
    DEPENDENT_FILER_MIN_DEDUCTION,
    STANDARD_DEDUCTION,
)


def additional_standard_deduction_items(model: TaxReturnInput) -> int:
    count = 0
    if model.primary_filer.is_blind:
        count += 1
    if model.filing_status == FilingStatus.MARRIED_FILING_JOINTLY and model.spouse is not None:
        if model.spouse.is_blind:
            count += 1
    return count


def standard_deduction(model: TaxReturnInput, earned_income: Cents) -> Cents:
    filing_status = model.filing_status or FilingStatus.SINGLE
    base = STANDARD_DEDUCTION[filing_status]
    additional = Cents(ADDITIONAL_STANDARD_DEDUCTION[filing_status] * additional_standard_deduction_items(model))

    if not model.primary_filer.can_be_claimed_as_dependent:
        return Cents(base + additional)

    limited_base = min(
        base,
        max(DEPENDENT_FILER_MIN_DEDUCTION, Cents(earned_income + DEPENDENT_FILER_EARNED_INCOME_ADDON)),
    )
    return Cents(limited_base + additional)


def taxable_income(agi: Cents, total_deductions: Cents) -> Cents:
    return Cents(max(0, agi - total_deductions))


def derive_deduction_facts(model: TaxReturnInput, facts: FactStore) -> None:
    total_income_value = Cents(int(facts.get(FactId("total_income")) or 0))
    wages_value = Cents(int(facts.get(FactId("wages")) or 0))

    # Starter scope has no adjustments yet, so AGI equals total income.
    agi = total_income_value
    deduction = standard_deduction(model, wages_value)
    taxable = taxable_income(agi, deduction)

    facts.set(Fact(id=FactId("agi"), value=agi, inputs=(FactId("total_income"),), description="Form 1040 line 11"))
    facts.set(Fact(id=FactId("standard_deduction"), value=deduction, description="Form 1040 line 12"))
    facts.set(Fact(id=FactId("total_deductions"), value=deduction, inputs=(FactId("standard_deduction"),), description="Form 1040 line 14"))
    facts.set(
        Fact(
            id=FactId("taxable_income"),
            value=taxable,
            inputs=(FactId("agi"), FactId("total_deductions")),
            description="Form 1040 line 15",
        )
    )
