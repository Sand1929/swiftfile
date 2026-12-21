"""Federal income facts for TY2025."""

from swiftfile.model.facts import Fact, FactId, FactStore
from swiftfile.model.money import Cents
from swiftfile.model.taxpayer import TaxReturnInput


def wages(model: TaxReturnInput) -> Cents:
    return Cents(sum(w2.box1_wages for w2 in model.w2s))


def federal_withholding(model: TaxReturnInput) -> Cents:
    return Cents(
        sum(w2.box2_federal_income_tax_withheld for w2 in model.w2s)
        + sum(form.box4_federal_income_tax_withheld for form in model.form1099_ints)
        + sum(form.box4_federal_income_tax_withheld for form in model.form1099_gs)
    )


def interest_income(model: TaxReturnInput) -> Cents:
    return Cents(
        sum(form.box1_interest_income for form in model.form1099_ints)
        + sum(form.box3_us_savings_bonds_interest for form in model.form1099_ints)
    )


def unemployment_income(model: TaxReturnInput) -> Cents:
    return Cents(sum(form.box1_unemployment_compensation for form in model.form1099_gs))


def total_income(model: TaxReturnInput) -> Cents:
    return Cents(wages(model) + interest_income(model) + unemployment_income(model))


def derive_income_facts(model: TaxReturnInput, facts: FactStore) -> None:
    income_wages = wages(model)
    income_interest = interest_income(model)
    income_unemployment = unemployment_income(model)
    income_total = total_income(model)
    withholding = federal_withholding(model)

    facts.set(Fact(id=FactId("wages"), value=income_wages, description="Form 1040 line 1a"))
    facts.set(Fact(id=FactId("has_w2_income"), value=income_wages > 0))
    facts.set(Fact(id=FactId("interest_income"), value=income_interest, description="Form 1040 line 2b"))
    facts.set(Fact(id=FactId("unemployment_income"), value=income_unemployment, description="Schedule 1 line 7"))
    facts.set(
        Fact(
            id=FactId("total_income"),
            value=income_total,
            inputs=(FactId("wages"), FactId("interest_income"), FactId("unemployment_income")),
            description="Form 1040 line 9, starter scope",
        )
    )
    facts.set(Fact(id=FactId("federal_withholding"), value=withholding, description="Form 1040 line 25"))
