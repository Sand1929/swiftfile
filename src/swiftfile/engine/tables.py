"""Deterministic LookupTable evaluator matching TaxPack v1 semantics (with exact-key indexing)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date as Date
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

from swiftfile.engine.money import Money
from swiftfile.taxpack.models import (
    KeyMatch,
    KeyRole,
    LookupTable,
    TableEntry,
    TableKeyField,
    ValueType,
)


@dataclass(frozen=True)
class _IndexedTable:
    value_col_index: dict[str, int]
    dim_specs: tuple[tuple[KeyMatch, ValueType, tuple[tuple[int, TableKeyField], ...]], ...]
    exact_dim_indices: tuple[int, ...]
    range_dim_indices: tuple[int, ...]
    buckets: dict[tuple[Any, ...], tuple[TableEntry, ...]]


_TABLE_INDEX_CACHE: dict[int, tuple[LookupTable, _IndexedTable]] = {}


def _build_table_index(table: LookupTable) -> _IndexedTable:
    value_col_index = {vf.name: idx for idx, vf in enumerate(table.value_fields)}
    dim_specs: list[tuple[KeyMatch, ValueType, tuple[tuple[int, TableKeyField], ...]]] = []
    exact_dims: list[int] = []
    range_dims: list[int] = []

    for dim_idx, dim in enumerate(table.key_dimensions):
        fields = tuple(
            (i, kf) for i, kf in enumerate(table.key_fields) if kf.dimension_id == dim.id
        )
        dim_specs.append((dim.match, dim.type, fields))
        if dim.match == KeyMatch.EXACT:
            exact_dims.append(dim_idx)
        else:
            range_dims.append(dim_idx)

    buckets_mut: dict[tuple[Any, ...], list[TableEntry]] = {}
    for entry in table.entries:
        exact_key_parts: list[Any] = []
        valid = True
        for dim_idx in exact_dims:
            _, dim_type, fields = dim_specs[dim_idx]
            if not fields or fields[0][0] >= len(entry.key):
                valid = False
                break
            ev: Any = entry.key[fields[0][0]]
            if dim_type == ValueType.DATE and isinstance(ev, str):
                ev = Date.fromisoformat(ev).toordinal()
            exact_key_parts.append(ev)
        if valid:
            buckets_mut.setdefault(tuple(exact_key_parts), []).append(entry)

    return _IndexedTable(
        value_col_index=value_col_index,
        dim_specs=tuple(dim_specs),
        exact_dim_indices=tuple(exact_dims),
        range_dim_indices=tuple(range_dims),
        buckets={k: tuple(v) for k, v in buckets_mut.items()},
    )


def _get_table_index(table: LookupTable) -> _IndexedTable:
    tid = id(table)
    cached = _TABLE_INDEX_CACHE.get(tid)
    if cached is not None and cached[0] is table:
        return cached[1]
    idx = _build_table_index(table)
    _TABLE_INDEX_CACHE[tid] = (table, idx)
    return idx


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
    fields: Sequence[tuple[int, TableKeyField]],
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
    """Look up a printed cell in a verified LookupTable using exact-key buckets + range checks."""
    if any(k is None for k in keys):
        return None
    if len(keys) != len(table.key_dimensions):
        return None

    indexed = _get_table_index(table)
    if column is None:
        col_index = 0
    else:
        col_index = indexed.value_col_index.get(column, -1)
        if col_index < 0:
            raise KeyError(f"Table {table.id!r} has no value column {column!r}")

    converted: list[Any] = []
    for key, dim in zip(keys, table.key_dimensions, strict=True):
        val = _convert_key(key, dim.type)
        if val is None:
            return None
        converted.append(val)

    exact_lookup = tuple(converted[i] for i in indexed.exact_dim_indices)
    candidates = indexed.buckets.get(exact_lookup)
    if not candidates:
        return None

    for entry in candidates:
        matched = True
        for dim_idx in indexed.range_dim_indices:
            _, dim_type, fields = indexed.dim_specs[dim_idx]
            if not _matches_range(converted[dim_idx], entry.key, fields, dim_type):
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
