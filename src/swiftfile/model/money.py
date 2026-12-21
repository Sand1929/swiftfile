"""Money helpers.

All monetary amounts are represented as integer cents. This avoids floating-point
rounding surprises and keeps persisted inputs deterministic.
"""

from typing import Annotated, NewType

from pydantic import Field

Cents = NewType("Cents", int)
NonNegativeCents = Annotated[Cents, Field(ge=0)]


def dollars(amount: int | float | str) -> Cents:
    """Convert a dollar amount to integer cents.

    Intended for constants, tests, and fixtures. User-entered data should generally
    arrive already normalized to cents by the input layer.
    """
    return Cents(round(float(amount) * 100))


ZERO_CENTS = Cents(0)
