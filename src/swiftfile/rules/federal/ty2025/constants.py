"""Tax year 2025 federal constants.

Amounts are stored as integer cents.
"""

from dataclasses import dataclass

from swiftfile.model.money import Cents, dollars
from swiftfile.model.taxpayer import FilingStatus

TAX_YEAR = 2025

STANDARD_DEDUCTION: dict[FilingStatus, Cents] = {
    FilingStatus.SINGLE: dollars(15_750),
    FilingStatus.MARRIED_FILING_JOINTLY: dollars(31_500),
    FilingStatus.MARRIED_FILING_SEPARATELY: dollars(15_750),
    FilingStatus.HEAD_OF_HOUSEHOLD: dollars(23_625),
    FilingStatus.QUALIFYING_SURVIVING_SPOUSE: dollars(31_500),
}

ADDITIONAL_STANDARD_DEDUCTION: dict[FilingStatus, Cents] = {
    FilingStatus.SINGLE: dollars(2_000),
    FilingStatus.HEAD_OF_HOUSEHOLD: dollars(2_000),
    FilingStatus.MARRIED_FILING_JOINTLY: dollars(1_600),
    FilingStatus.MARRIED_FILING_SEPARATELY: dollars(1_600),
    FilingStatus.QUALIFYING_SURVIVING_SPOUSE: dollars(1_600),
}

DEPENDENT_FILER_MIN_DEDUCTION = dollars(1_350)
DEPENDENT_FILER_EARNED_INCOME_ADDON = dollars(450)


@dataclass(frozen=True)
class TaxBracket:
    rate: float
    floor: Cents


INCOME_TAX_BRACKETS: dict[FilingStatus, tuple[TaxBracket, ...]] = {
    FilingStatus.SINGLE: (
        TaxBracket(0.10, dollars(0)),
        TaxBracket(0.12, dollars(11_925)),
        TaxBracket(0.22, dollars(48_475)),
        TaxBracket(0.24, dollars(103_350)),
        TaxBracket(0.32, dollars(197_300)),
        TaxBracket(0.35, dollars(250_525)),
        TaxBracket(0.37, dollars(626_350)),
    ),
    FilingStatus.MARRIED_FILING_JOINTLY: (
        TaxBracket(0.10, dollars(0)),
        TaxBracket(0.12, dollars(23_850)),
        TaxBracket(0.22, dollars(96_950)),
        TaxBracket(0.24, dollars(206_700)),
        TaxBracket(0.32, dollars(394_600)),
        TaxBracket(0.35, dollars(501_050)),
        TaxBracket(0.37, dollars(751_600)),
    ),
    FilingStatus.MARRIED_FILING_SEPARATELY: (
        TaxBracket(0.10, dollars(0)),
        TaxBracket(0.12, dollars(11_925)),
        TaxBracket(0.22, dollars(48_475)),
        TaxBracket(0.24, dollars(103_350)),
        TaxBracket(0.32, dollars(197_300)),
        TaxBracket(0.35, dollars(250_525)),
        TaxBracket(0.37, dollars(375_800)),
    ),
    FilingStatus.HEAD_OF_HOUSEHOLD: (
        TaxBracket(0.10, dollars(0)),
        TaxBracket(0.12, dollars(17_000)),
        TaxBracket(0.22, dollars(64_850)),
        TaxBracket(0.24, dollars(103_350)),
        TaxBracket(0.32, dollars(197_300)),
        TaxBracket(0.35, dollars(250_500)),
        TaxBracket(0.37, dollars(626_350)),
    ),
    FilingStatus.QUALIFYING_SURVIVING_SPOUSE: (
        TaxBracket(0.10, dollars(0)),
        TaxBracket(0.12, dollars(23_850)),
        TaxBracket(0.22, dollars(96_950)),
        TaxBracket(0.24, dollars(206_700)),
        TaxBracket(0.32, dollars(394_600)),
        TaxBracket(0.35, dollars(501_050)),
        TaxBracket(0.37, dollars(751_600)),
    ),
}
