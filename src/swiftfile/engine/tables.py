"""Deterministic LookupTable evaluator matching TaxPack v1 semantics."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date as Date
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

from swiftfile.engine.money import Money
from swiftfile.taxpack.models import KeyMatch, KeyRole, LookupTable, TableKeyField, ValueType


def _select_value_column(table: LookupTable, column: str | None) -> int:
    if column is None:
        return 0
    for idx, vf in enumerate(table.value_fields):
        if vf.name == column:
            return idx
    raise KeyError(f"Table {table.id!r} has no value column {column!r}")


def _convert_key(key: object, dim_type: ValueType) -> Any:
    if dim_type == ValueType.MONEY:
        if isinstance(key, Money):
            return int(key.cents.quantize(Decimal(1), rounding=ROUND_HALF_UP))
        if isinstance(key, (int, float, Decimal)) and not isinstance(key, bool) and key == 0:
            return 0
        return None
    if dim_type == ValueType.WHOLE_NUMBER:
        if isinstance(key, Money):
            return None
        if isinstance(key, (int, float, Decimal)) and not isinstance(key, bool):
            return int(key)
        return None
    if dim_type == ValueType.DATE:
        if isinstance(key, Date):
            return key.toordinal()
        if isinstance(key, str):
            return Date.fromisoformat(key).toordinal()
        return None
    if dim_type in {ValueType.CHOICE, ValueType.TEXT, ValueType.RATE}:
        return str(key)
    return key


def _matches_range(
    val: Any,
    entry_key: Sequence[Any],
    fields: list[tuple[int, TableKeyField]],
    dim_type: ValueType,
) -> bool:
    lo_field: tuple[int, TableKeyField] | None = None
    hi_field: tuple[int, TableKeyField] | None = None
    for idx, kf in fields:
        if kf.role == KeyRole.LOWER_BOUND:
            lo_field = (idx, kf)
        elif kf.role == KeyRole.UPPER_BOUND:
            hi_field = (idx, kf)
    if lo_field is None and hi_field is None:
        return False

    if lo_field is not None:
        lo = entry_key[lo_field[0]]
        if dim_type == ValueType.DATE and isinstance(lo, str):
            lo = Date.fromisoformat(lo).toordinal()
        if lo is not None:
            inclusive = True if lo_field[1].inclusive is None else lo_field[1].inclusive
            if inclusive and val < lo:
                return False
            if not inclusive and val <= lo:
                return False

    if hi_field is not None:
        hi = entry_key[hi_field[0]]
        if dim_type == ValueType.DATE and isinstance(hi, str):
            hi = Date.fromisoformat(hi).toordinal()
        if hi is not None:
            inclusive = True if hi_field[1].inclusive is None else hi_field[1].inclusive
            if inclusive and val > hi:
                return False
            if not inclusive and val >= hi:
                return False

    return True


def evaluate_lookup_table(
    table: LookupTable,
    keys: Sequence[object],
    ret_type: str,
    column: str | None = None,
) -> Any:
    """Look up a printed cell in a verified LookupTable using exact and range dimensions."""
    if any(k is None for k in keys):
        return None
    if len(keys) != len(table.key_dimensions):
        return None

    col_index = _select_value_column(table, column)

    converted: list[Any] = []
    for key, dim in zip(keys, table.key_dimensions, strict=True):
        val = _convert_key(key, dim.type)
        if val is None:
            return None
        converted.append(val)

    dim_fields: list[tuple[KeyMatch, ValueType, list[tuple[int, TableKeyField]]]] = []
    for dim in table.key_dimensions:
        fields = [
            (i, kf) for i, kf in enumerate(table.key_fields) if kf.dimension_id == dim.id
        ]
        dim_fields.append((dim.match, dim.type, fields))

    for entry in table.entries:
        matched = True
        for val, (match_kind, dim_type, fields) in zip(converted, dim_fields, strict=True):
            if match_kind == KeyMatch.EXACT:
                if not fields or fields[0][0] >= len(entry.key):
                    matched = False
                    break
                entry_val: Any = entry.key[fields[0][0]]
                if dim_type == ValueType.DATE and isinstance(entry_val, str):
                    entry_val = Date.fromisoformat(entry_val).toordinal()
                if entry_val != val:
                    matched = False
                    break
            else:
                if not _matches_range(val, entry.key, fields, dim_type):
                    matched = False
                    break
        if matched:
            raw = entry.values[col_index]
            if raw is None:
                return None
            if ret_type == "money":
                return Money(Decimal(str(raw)))
            if ret_type == "whole_number":
                return int(raw)
            if ret_type == "rate":
                return Decimal(str(raw))
            if ret_type == "date":
                return Date.fromisoformat(str(raw)) if isinstance(raw, str) else raw
            if ret_type == "boolean":
                return bool(raw)
            return str(raw)

    return None
