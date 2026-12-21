"""Exact cent-based Money type and DSL numeric/type primitives."""

from __future__ import annotations

from datetime import date as Date
from decimal import (
    ROUND_CEILING,
    ROUND_DOWN,
    ROUND_FLOOR,
    ROUND_HALF_UP,
    Decimal,
    InvalidOperation,
)


class DSLTypeError(TypeError):
    """Strict DSL dimensional or type violation."""


class Money:
    """Exact monetary amount stored in Decimal cents so money cannot silently mix with numbers."""

    __slots__ = ("cents",)

    def __init__(self, cents: int | Decimal) -> None:
        self.cents: Decimal = cents if isinstance(cents, Decimal) else Decimal(cents)

    def to_int_cents(self) -> int:
        return int(self.cents.quantize(Decimal(1), rounding=ROUND_HALF_UP))

    def to_dollars_decimal(self) -> Decimal:
        return self.cents / Decimal(100)

    def __repr__(self) -> str:
        return f"Money({self.cents}c)"

    @staticmethod
    def _is_zero(other: object) -> bool:
        return (
            isinstance(other, (int, float, Decimal))
            and not isinstance(other, bool)
            and other == 0
        )

    def _as_money(self, other: object) -> Money:
        if isinstance(other, Money):
            return other
        if self._is_zero(other):
            return Money(Decimal(0))
        raise DSLTypeError(
            f"cannot mix money with plain number {other!r}; use dollars()/cents()"
        )

    def __add__(self, other: object) -> Money:
        return Money(self.cents + self._as_money(other).cents)

    def __radd__(self, other: object) -> Money:
        return Money(self._as_money(other).cents + self.cents)

    def __sub__(self, other: object) -> Money:
        return Money(self.cents - self._as_money(other).cents)

    def __rsub__(self, other: object) -> Money:
        return Money(self._as_money(other).cents - self.cents)

    def __neg__(self) -> Money:
        return Money(-self.cents)

    def __pos__(self) -> Money:
        return self

    def __abs__(self) -> Money:
        return Money(abs(self.cents))

    def __mul__(self, other: object) -> Money:
        if isinstance(other, Money):
            raise DSLTypeError("multiplying two money amounts is dimensionally invalid")
        if isinstance(other, (int, float, Decimal)) and not isinstance(other, bool):
            return Money(self.cents * Decimal(str(other)))
        return NotImplemented

    def __rmul__(self, other: object) -> Money:
        return self.__mul__(other)

    def __truediv__(self, other: object) -> Money | Decimal:
        if isinstance(other, Money):
            if other.cents == 0:
                raise ZeroDivisionError("division by zero money amount")
            return self.cents / other.cents
        if isinstance(other, (int, float, Decimal)) and not isinstance(other, bool):
            divisor = Decimal(str(other))
            if divisor == 0:
                raise ZeroDivisionError("division by zero")
            return Money(self.cents / divisor)
        return NotImplemented

    def __rtruediv__(self, other: object) -> Money:
        raise DSLTypeError("cannot divide a plain number by money")

    def __floordiv__(self, other: object) -> Money | int:
        if isinstance(other, Money):
            if other.cents == 0:
                raise ZeroDivisionError("division by zero money amount")
            return int(self.cents // other.cents)
        if isinstance(other, (int, float, Decimal)) and not isinstance(other, bool):
            divisor = Decimal(str(other))
            if divisor == 0:
                raise ZeroDivisionError("division by zero")
            return Money(self.cents // divisor)
        return NotImplemented

    def __rfloordiv__(self, other: object) -> Money:
        raise DSLTypeError("cannot divide a plain number by money")

    def __mod__(self, other: object) -> Money:
        other_m = self._as_money(other)
        if other_m.cents == 0:
            raise ZeroDivisionError("modulo by zero")
        return Money(self.cents % other_m.cents)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Money):
            return self.cents == other.cents
        if self._is_zero(other):
            return self.cents == 0
        return False

    def __lt__(self, other: object) -> bool:
        if other is None:
            raise TypeError("'<' not supported between instances of 'Money' and 'NoneType'")
        return self.cents < self._as_money(other).cents

    def __le__(self, other: object) -> bool:
        if other is None:
            raise TypeError("'<=' not supported between instances of 'Money' and 'NoneType'")
        return self.cents <= self._as_money(other).cents

    def __gt__(self, other: object) -> bool:
        if other is None:
            raise TypeError("'>' not supported between instances of 'Money' and 'NoneType'")
        return self.cents > self._as_money(other).cents

    def __ge__(self, other: object) -> bool:
        if other is None:
            raise TypeError("'>=' not supported between instances of 'Money' and 'NoneType'")
        return self.cents >= self._as_money(other).cents

    def __bool__(self) -> bool:
        return self.cents != 0


def _to_decimal(val: object, fn_name: str) -> Decimal:
    if isinstance(val, Money):
        raise DSLTypeError(f"{fn_name}() requires a plain number, not money ({val!r})")
    if isinstance(val, bool) or not isinstance(val, (int, float, Decimal)):
        raise DSLTypeError(f"{fn_name}() requires a numeric value, not {type(val).__name__}")
    try:
        return val if isinstance(val, Decimal) else Decimal(str(val))
    except InvalidOperation as exc:
        raise DSLTypeError(f"{fn_name}() received invalid numeric value {val!r}") from exc


def dsl_dollars(val: object) -> Money:
    return Money(_to_decimal(val, "dollars") * Decimal(100))


def dsl_cents(val: object) -> Money:
    return Money(_to_decimal(val, "cents"))


def dsl_whole_number(val: object) -> int:
    if isinstance(val, Money):
        raise DSLTypeError(
            "whole_number() cannot take a money amount directly (money is stored in integer cents); "
            "divide by dollars(1) first"
        )
    if isinstance(val, bool) or not isinstance(val, (int, float, Decimal)):
        raise DSLTypeError(f"whole_number() requires a numeric value, not {type(val).__name__}")
    return int(val)


def dsl_round_dollars(val: object) -> Money | int:
    if isinstance(val, Money):
        rounded = (val.cents / Decimal(100)).quantize(Decimal(1), rounding=ROUND_HALF_UP) * Decimal(
            100
        )
        return Money(rounded)
    if isinstance(val, (int, float, Decimal)) and not isinstance(val, bool):
        return int(Decimal(str(val)).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    raise DSLTypeError(f"round_dollars() requires money or number, not {type(val).__name__}")


def dsl_round_up_dollars(val: object) -> Money:
    if not isinstance(val, Money):
        raise DSLTypeError(f"round_up_dollars() requires money, not {type(val).__name__}")
    rounded = (val.cents / Decimal(100)).quantize(Decimal(1), rounding=ROUND_CEILING) * Decimal(
        100
    )
    return Money(rounded)


def dsl_round_down_dollars(val: object) -> Money:
    if not isinstance(val, Money):
        raise DSLTypeError(f"round_down_dollars() requires money, not {type(val).__name__}")
    rounded = (val.cents / Decimal(100)).quantize(Decimal(1), rounding=ROUND_FLOOR) * Decimal(100)
    return Money(rounded)


def dsl_round_cents(val: object) -> Money:
    if not isinstance(val, Money):
        raise DSLTypeError(f"round_cents() requires money, not {type(val).__name__}")
    return Money(val.cents.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def dsl_truncate_cents(val: object) -> Money:
    if not isinstance(val, Money):
        raise DSLTypeError(f"truncate_cents() requires money, not {type(val).__name__}")
    return Money(val.cents.quantize(Decimal(1), rounding=ROUND_DOWN))


def dsl_round_rate(val: object, decimals: object = 4) -> Decimal:
    if isinstance(val, Money):
        raise DSLTypeError(
            "round_rate() requires a dimensionless rate or number, not money; "
            "divide money by money first or use round_dollars()"
        )
    if isinstance(decimals, bool) or not isinstance(decimals, int) or not 0 <= decimals <= 10:
        raise DSLTypeError(
            f"round_rate() decimals must be an integer between 0 and 10, not {decimals!r}"
        )
    quantum = Decimal(1) if decimals == 0 else Decimal(1).scaleb(-decimals)
    return _to_decimal(val, "round_rate").quantize(quantum, rounding=ROUND_HALF_UP)


def dsl_date(val: object) -> Date:
    if isinstance(val, Date):
        return val
    if isinstance(val, str):
        return Date.fromisoformat(val)
    raise DSLTypeError(f"date() requires ISO date string or date, not {type(val).__name__}")


def dsl_text(val: object) -> str:
    return str(val)


def dsl_boolean(val: object) -> bool:
    return bool(val)


def dsl_digit(val: object, position: int, width: int) -> str:
    number = abs(dsl_whole_number(val))
    padded = str(number).zfill(int(width))
    idx = int(position) - 1
    if 0 <= idx < len(padded):
        return padded[idx]
    return "0"
