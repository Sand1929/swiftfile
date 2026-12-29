import assert from "node:assert/strict";
import test from "node:test";
import {
  filterReviewItems,
  formatCents,
  reasonLabel,
  rowLabelText,
  summarizeReviewItems,
} from "../src/brokerageReview.ts";

const SAMPLE_ITEMS = [
  {
    row_id: "p001:r0010",
    row_label: "option_close",
    form_type: "1099-B",
    description: "ACME 03/21/2025 CALL $50.00",
    date_acquired: "2025-02-18",
    date_sold: "2025-02-20",
    proceeds: 61998,
    cost_basis: 54000,
    basis_is_unknown: false,
    wash_sale: 1500,
    term: "short",
    basis_reported_to_irs: true,
    form8949_box: "A",
    review_reasons: ["option_row_never_auto_filing"],
    source: { page: 1, bbox: [0.1, 0.2, 0.9, 0.22] },
  },
  {
    row_id: "p003:r0005",
    row_label: "ordinary_sale",
    form_type: "1099-DA",
    description: "BTC / 4H95J0R2X",
    date_acquired: "2025-01-08",
    date_sold: "2025-05-12",
    proceeds: 242952,
    cost_basis: null,
    basis_is_unknown: true,
    wash_sale: 0,
    term: "short",
    basis_reported_to_irs: false,
    form8949_box: "H",
    review_reasons: ["cost_basis_unknown", "basis_status_noncovered", "digital_asset_review_required"],
    source: { page: 3, bbox: [0.1, 0.4, 0.9, 0.42] },
  },
];

test("formatCents renders exact currency without floating point drift", () => {
  assert.equal(formatCents(0), "$0.00");
  assert.equal(formatCents(242952), "$2,429.52");
  assert.equal(formatCents(-1505), "−$15.05");
  assert.equal(formatCents(null, "Unknown"), "Unknown");
});

test("reasonLabel and rowLabelText produce readable labels", () => {
  assert.equal(reasonLabel("option_row_never_auto_filing"), "Option (manual review)");
  assert.equal(reasonLabel("cost_basis_unknown"), "Unknown cost basis");
  assert.equal(reasonLabel("custom_reason"), "custom reason");
  assert.equal(rowLabelText("option_close"), "Option close");
  assert.equal(rowLabelText("expiration"), "Expiration");
});

test("summarizeReviewItems counts options, unknown basis, 1099-DA, and reason totals", () => {
  const summary = summarizeReviewItems(SAMPLE_ITEMS);
  assert.equal(summary.total, 2);
  assert.equal(summary.options, 1);
  assert.equal(summary.unknownBasis, 1);
  assert.equal(summary.digitalAssets, 1);
  assert.equal(summary.reasons.length, 4);
});

test("filterReviewItems filters by text query and reason code", () => {
  assert.equal(filterReviewItems(SAMPLE_ITEMS, "btc", "").length, 1);
  assert.equal(filterReviewItems(SAMPLE_ITEMS, "box h", "").length, 1);
  assert.equal(filterReviewItems(SAMPLE_ITEMS, "p.1", "").length, 1);
  assert.equal(filterReviewItems(SAMPLE_ITEMS, "", "option_row_never_auto_filing").length, 1);
  assert.equal(filterReviewItems(SAMPLE_ITEMS, "acme", "cost_basis_unknown").length, 0);
});
