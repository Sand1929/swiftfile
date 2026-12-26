from datetime import date

import pytest
from pydantic import ValidationError

from swiftfile.model import W2, Filer, FilingStatus, TaxReturnInput, Tin, TinType, dollars


def test_tax_return_input_accepts_basic_w2() -> None:
    filer = Filer(
        id="primary",
        first_name="Ada",
        last_name="Lovelace",
        date_of_birth=date(1990, 1, 1),
        tin=Tin(value="123-45-6789", type=TinType.SSN),
    )
    w2 = W2(
        id="w2-1",
        filer_id="primary",
        employer_name="Analytical Engines Inc",
        employer_ein="12-3456789",
        box1_wages=dollars("50000"),
        box2_federal_income_tax_withheld=dollars("5000"),
    )

    tax_return = TaxReturnInput(tax_year=2025, primary_filer=filer, w2s=(w2,))

    assert tax_return.primary_filer.tin.normalized == "123456789"
    assert tax_return.w2s[0].box1_wages == 5_000_000


def test_mfj_requires_spouse() -> None:
    filer = Filer(
        id="primary",
        first_name="Ada",
        last_name="Lovelace",
        date_of_birth=date(1990, 1, 1),
        tin=Tin(value="123456789", type=TinType.SSN),
    )

    with pytest.raises(ValidationError):
        TaxReturnInput(
            tax_year=2025,
            primary_filer=filer,
            filing_status=FilingStatus.MARRIED_FILING_JOINTLY,
        )
