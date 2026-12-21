"""Unit tests for strict Money arithmetic, AST sandbox enforcement, and lookup tables."""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path

import pytest

from swiftfile.engine import (
    DSLTypeError,
    Money,
    SandboxViolationError,
    TaxPackEvaluator,
    dsl_dollars,
    evaluate_lookup_table,
    validate_dsl_ast,
)
from swiftfile.engine.money import dsl_round_dollars, dsl_whole_number
from swiftfile.taxpack import KeyMatch, KeyRole, LookupTable, ValueType, load_taxpack
from swiftfile.taxpack.models import TableEntry, TableKeyDimension, TableKeyField, TableValueField
from tests.taxpack.test_loader import create_synthetic_taxpack


def test_money_dimensional_safety() -> None:
    a = dsl_dollars(100)
    b = dsl_dollars(25)
    assert (a + b) == dsl_dollars(125)
    assert (a - b) == dsl_dollars(75)
    assert (a + 0) == a
    assert (a * Decimal("0.22")) == dsl_dollars(22)
    assert (a / b) == Decimal(4)
    assert dsl_round_dollars(Money(Decimal(12349))) == dsl_dollars(123)
    assert dsl_round_dollars(Money(Decimal(12350))) == dsl_dollars(124)

    with pytest.raises(DSLTypeError):
        _ = a + 5
    with pytest.raises(DSLTypeError):
        _ = a * b
    with pytest.raises(DSLTypeError):
        _ = 10 / a
    with pytest.raises(DSLTypeError):
        dsl_whole_number(a)


@pytest.mark.parametrize(
    "bad_source",
    [
        "import os\n",
        "from pathlib import Path\n",
        "def f(ctx):\n    return open('/etc/passwd')\n",
        "def f(ctx):\n    return eval('1+1')\n",
        "def f(ctx):\n    return ctx.__class__\n",
        "x = 123\n",
    ],
)
def test_sandbox_rejects_disallowed_constructs(bad_source: str) -> None:
    with pytest.raises(SandboxViolationError):
        validate_dsl_ast(bad_source)


def test_lookup_table_range_inclusivity() -> None:
    table = LookupTable(
        id="test.brackets",
        title="Brackets",
        key_dimensions=(
            TableKeyDimension(
                id="status", variable_id="r.status", match=KeyMatch.EXACT, type=ValueType.CHOICE
            ),
            TableKeyDimension(
                id="income", variable_id="r.income", match=KeyMatch.RANGE, type=ValueType.MONEY
            ),
        ),
        key_fields=(
            TableKeyField(name="status", dimension_id="status", role=KeyRole.EXACT),
            TableKeyField(
                name="lo", dimension_id="income", role=KeyRole.LOWER_BOUND, inclusive=True
            ),
            TableKeyField(
                name="hi", dimension_id="income", role=KeyRole.UPPER_BOUND, inclusive=False
            ),
        ),
        value_fields=(TableValueField(name="tax", type=ValueType.MONEY),),
        entries=(
            TableEntry(key=("single", 0, 5000000), values=(500000,)),
            TableEntry(key=("single", 5000000, None), values=(1000000,)),
        ),
    )

    assert evaluate_lookup_table(table, ["single", dsl_dollars(49999)], "money") == dsl_dollars(5000)
    # Boundary $50,000 is exclusive on row 1, inclusive on row 2
    assert evaluate_lookup_table(table, ["single", dsl_dollars(50000)], "money") == dsl_dollars(10000)


def test_synthetic_taxpack_eval_and_trace(tmp_path: Path) -> None:
    pack_dir = create_synthetic_taxpack(tmp_path)
    pack = load_taxpack(pack_dir)
    evaluator = TaxPackEvaluator(pack)

    res = evaluator.evaluate(
        facts={"legacy_wages": dsl_dollars(60000)},  # tests retired alias normalization
        choices={"filing_status": "single"},
    )
    assert res.filing_decision is not None
    assert res.filing_decision.outcome == "must_file"
    assert res.get_semantic("total_tax") == dsl_dollars(10000)

    trace = res.explain_field("federal.doc.page_1.field_2")
    assert trace is not None
    assert trace.upstream_fields == ("federal.doc.page_1.field_1",)
    assert len(trace.table_lookups) == 1
    assert trace.table_lookups[0].table_id == "federal.form1040.simple_tax"
    assert trace.evidence[0].kind == "table"
