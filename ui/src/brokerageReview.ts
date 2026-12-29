import type { ReviewDispositionItem } from "./types/swiftfile";

const REASON_LABELS: Record<string, string> = {
  option_row_never_auto_filing: "Option (manual review)",
  cost_basis_unknown: "Unknown cost basis",
  basis_status_noncovered: "Basis not reported to IRS",
  basis_status_unknown: "Basis reporting unconfirmed",
  holding_period_undetermined: "Undetermined holding period",
  digital_asset_review_required: "1099-DA digital asset",
  form_unconfirmed: "Form type unconfirmed",
  covered_box_unconfirmed: "Form 8949 box unconfirmed",
  incomplete_sale: "Missing date or proceeds",
  acquisition_date_unknown: "Acquisition date missing",
  ambiguous_wash_adjustment: "Check wash sale",
  total_mismatch: "Printed total mismatch",
};

const ROW_LABELS: Record<string, string> = {
  option_close: "Option close",
  expiration: "Expiration",
  ordinary_sale: "Sale",
};

export function formatCents(cents: number | null | undefined, fallback = "—"): string {
  if (cents == null || !Number.isFinite(cents)) return fallback;
  const rounded = Math.trunc(cents);
  const neg = rounded < 0;
  const abs = Math.abs(rounded);
  const dollars = Math.floor(abs / 100);
  const rem = String(abs % 100).padStart(2, "0");
  return `${neg ? "−" : ""}$${dollars.toLocaleString("en-US")}.${rem}`;
}

export function reasonLabel(code: string): string {
  return REASON_LABELS[code] ?? code.replaceAll("_", " ");
}

export function rowLabelText(label: string): string {
  return ROW_LABELS[label] ?? label.replaceAll("_", " ");
}

export interface ReviewSummary {
  total: number;
  options: number;
  unknownBasis: number;
  digitalAssets: number;
  reasons: { code: string; count: number }[];
}

export function summarizeReviewItems(items: readonly ReviewDispositionItem[]): ReviewSummary {
  const counts = new Map<string, number>();
  let options = 0;
  let unknownBasis = 0;
  let digitalAssets = 0;
  for (const item of items) {
    if (item.row_label === "option_close" || item.row_label === "expiration") options += 1;
    if (item.basis_is_unknown || item.cost_basis == null) unknownBasis += 1;
    if (item.form_type === "1099-DA") digitalAssets += 1;
    for (const reason of item.review_reasons) {
      counts.set(reason, (counts.get(reason) ?? 0) + 1);
    }
  }
  const reasons = [...counts.entries()]
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .map(([code, count]) => ({ code, count }));
  return { total: items.length, options, unknownBasis, digitalAssets, reasons };
}

export function filterReviewItems(
  items: readonly ReviewDispositionItem[],
  query: string,
  reasonFilter: string,
): ReviewDispositionItem[] {
  const q = query.trim().toLowerCase();
  return items.filter((item) => {
    if (reasonFilter && !item.review_reasons.includes(reasonFilter)) return false;
    if (!q) return true;
    const haystack = [
      item.description,
      item.row_label,
      item.form_type,
      item.form8949_box ? `box ${item.form8949_box}` : "",
      item.term,
      item.date_sold ?? "",
      item.date_acquired ?? "",
      `p.${item.source.page}`,
      `page ${item.source.page}`,
    ]
      .join(" ")
      .toLowerCase();
    return haystack.includes(q);
  });
}
