"""Federal tax computation facts for TY2025."""

from swiftfile.model.facts import Fact, FactId, FactStore
from swiftfile.model.money import Cents
from swiftfile.model.taxpayer import FilingStatus, TaxReturnInput
from swiftfile.rules.federal.ty2025.constants import INCOME_TAX_BRACKETS, TaxBracket


def bracket_tax(taxable_income: Cents, brackets: tuple[TaxBracket, ...]) -> Cents:
    if taxable_income <= 0:
        return Cents(0)

    tax = 0.0
    for index, bracket in enumerate(brackets):
        floor = bracket.floor
        ceiling = brackets[index + 1].floor if index + 1 < len(brackets) else None
        if taxable_income <= floor:
            break
        bracket_ceiling = ceiling if ceiling is not None else taxable_income
        taxable_in_bracket = min(taxable_income, bracket_ceiling) - floor
        tax += taxable_in_bracket * bracket.rate

    return Cents(round(tax))


def ordinary_tax(taxable_income: Cents, filing_status: FilingStatus) -> Cents:
    return bracket_tax(taxable_income, INCOME_TAX_BRACKETS[filing_status])


def derive_tax_facts(model: TaxReturnInput, facts: FactStore) -> None:
    filing_status = model.filing_status or FilingStatus.SINGLE
    taxable = Cents(int(facts.get(FactId("taxable_income")) or 0))
    withholding = Cents(int(facts.get(FactId("federal_withholding")) or 0))

    tax = ordinary_tax(taxable, filing_status)
    refund = Cents(max(0, withholding - tax))
    balance_due = Cents(max(0, tax - withholding))

    facts.set(Fact(id=FactId("ordinary_tax"), value=tax, inputs=(FactId("taxable_income"),), description="Form 1040 line 16, ordinary tax"))
    facts.set(Fact(id=FactId("total_tax"), value=tax, inputs=(FactId("ordinary_tax"),), description="Form 1040 line 24, starter scope"))
    facts.set(Fact(id=FactId("refund"), value=refund, inputs=(FactId("federal_withholding"), FactId("total_tax")), description="Form 1040 line 34"))
    facts.set(Fact(id=FactId("balance_due"), value=balance_due, inputs=(FactId("total_tax"), FactId("federal_withholding")), description="Form 1040 line 37"))
