import assert from "node:assert/strict";
import test from "node:test";
import { compareLine, money, parseCents } from "../src/comparison.ts";

test("filed amounts are exact, including negatives and grouped digits", () => {
  assert.equal(parseCents(" $1,234.5 "), 123450n);
  assert.equal(parseCents("($1,234.56)"), -123456n);
  assert.equal(parseCents("−12"), -1200n);
  assert.equal(parseCents("9007199254740993.01"), 900719925474099301n);
  for (const value of ["", "1,23", "2.345", "$", "1e3", "12ABC", "(−5)"]) {
    assert.equal(parseCents(value), null);
  }
});

test("empty, missing, invalid and zero entries stay distinct", () => {
  assert.equal(compareLine({ amount: "0" }, " ").status, "empty");
  assert.equal(compareLine({ amount: null }, "12").status, "missing");
  assert.equal(compareLine({ amount: "0" }, "x").status, "invalid");
  assert.equal(compareLine({ amount: "0.00" }, "0").status, "match");
});

test("differences are SwiftFile minus filed, with signs and cents", () => {
  const higher = compareLine({ amount: "1,000" }, "999.99");
  assert.equal(higher.status, "different");
  assert.equal(money(higher.difference, true), "+$0.01");
  const lower = compareLine({ amount: "-500" }, "$500");
  assert.equal(money(lower.difference, true), "−$1,000");
});
