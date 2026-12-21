from datetime import date

from swiftfile.model import Filer, FilingStatus, TaxReturnInput, Tin, TinType, W2, dollars
from swiftfile.model.facts import FactId
from swiftfile.rules.federal.ty2025 import derive_federal_facts
from swiftfile.rules.federal.ty2025.tax import ordinary_tax


def filer(*, dependent: bool = False) -> Filer:
    return Filer(
        id="primary",
        first_name="Ada",
        last_name="Lovelace",
        date_of_birth=date(1990, 1, 1),
        tin=Tin(value="123456789", type=TinType.SSN),
        can_be_claimed_as_dependent=dependent,
    )


def test_ordinary_tax_single_two_brackets() -> None:
    assert ordinary_tax(dollars(30_000), FilingStatus.SINGLE) == dollars("3361.50")


def test_derive_federal_facts_for_basic_w2_return() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=filer(),
        w2s=(
            W2(
                id="w2-1",
                filer_id="primary",
                employer_name="Analytical Engines Inc",
                employer_ein="123456789",
                box1_wages=dollars(60_000),
                box2_federal_income_tax_withheld=dollars(6_000),
            ),
        ),
    )

    facts = derive_federal_facts(model)

    assert facts.get(FactId("wages")) == dollars(60_000)
    assert facts.get(FactId("standard_deduction")) == dollars(15_750)
    assert facts.get(FactId("taxable_income")) == dollars(44_250)
    assert facts.get(FactId("total_tax")) == dollars("5071.50")
    assert facts.get(FactId("refund")) == dollars("928.50")


def test_dependent_filer_standard_deduction_limit() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=filer(dependent=True),
        w2s=(
            W2(
                id="w2-1",
                filer_id="primary",
                employer_name="Analytical Engines Inc",
                employer_ein="123456789",
                box1_wages=dollars(1_000),
            ),
        ),
    )

    facts = derive_federal_facts(model)

    assert facts.get(FactId("standard_deduction")) == dollars(1_450)
