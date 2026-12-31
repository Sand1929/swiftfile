import type { JurisdictionSummary, MoneyValue, ReturnEvaluationSummary } from "../types/swiftfile";

interface SummaryBannerProps {
  taxYear: number;
  evaluation: ReturnEvaluationSummary | null;
  evaluating: boolean;
  isSample: boolean;
  onNewReturn: () => void;
  onLoadSample: () => void;
  onOpenModal: (mode: "open" | "save") => void;
}

function getCents(semantics: Record<string, unknown>, keys: string[]): number | null {
  for (const key of keys) {
    const raw = semantics[key];
    if (raw && typeof raw === "object" && "cents" in raw) {
      return (raw as MoneyValue).cents;
    }
  }
  return null;
}

function formatMoney(cents: number): string {
  const abs = Math.abs(cents) / 100;
  return `${cents < 0 ? "-" : ""}$${abs.toLocaleString("en-US", {
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  })}`;
}

function StateMetric({ summary }: { summary: JurisdictionSummary }) {
  const values = summary.semantic_values;
  const refund = getCents(values, [
    "refund_or_no_amount_due", "ca.form540nr.refund_or_no_amount_due",
    "refund_or_no_amount_due_540_2ez", "return.refund_amount", "refund_amount",
    "form_505_refund_amount", "form_515_refund_amount", "total_refund_after_nys_529_deposit",
    "it203_total_refund_after_nys_529_deposit", "your_refund", "nonresident_refund_amount",
  ]);
  const owed = getCents(values, [
    "total_amount_due", "ca.form540nr.total_amount_due", "nonresident_total_amount_due",
    "form_515_total_amount_due", "amount_you_owe", "amount_you_owe_540_2ez",
    "ca.form540nr.amount_you_owe", "it203_amount_you_owe", "part_year_resident_amount_you_owe",
    "nonresident_amount_you_owe", "return.tax_due", "tax_due",
  ]);
  const tax = getCents(values, ["total_tax", "ca.form540nr.total_tax", "return.total_tax", "tax"]);
  const state = summary.jurisdiction.toUpperCase();
  if (refund !== null && refund > 0) {
    return <div className="metric-chip refund">{state} Refund <strong>{formatMoney(refund)}</strong></div>;
  }
  if (owed !== null && owed > 0) {
    return <div className="metric-chip owe">{state} Owed <strong>{formatMoney(owed)}</strong></div>;
  }
  return tax !== null ? (
    <div className="metric-chip">{state} Tax <strong>{formatMoney(tax)}</strong></div>
  ) : null;
}

export function SummaryBanner({
  taxYear,
  evaluation,
  evaluating,
  isSample,
  onNewReturn,
  onLoadSample,
  onOpenModal,
}: SummaryBannerProps) {
  const fedSem = evaluation?.federal.semantic_values ?? {};
  const fedTax = getCents(fedSem, ["total_tax", "tax_amount"]);
  const fedOverpaid = getCents(fedSem, ["overpaid_amount", "refund_amount"]);
  const fedOwed = getCents(fedSem, ["amount_you_owe"]);

  return (
    <header className="summary-banner">
      <div className="brand">
        <span className="brand-logo">
          <img src="/logo.svg" alt="SwiftFile logo" />
        </span>
        <h1>SwiftFile</h1>
        <span className="badge">TY {taxYear}</span>
        <span className="badge">100% Local &amp; Offline</span>
        {isSample && <span className="badge sample">Sample Return</span>}
        {evaluating && <span className="badge">Calculating…</span>}
      </div>

      <div className="metrics-row">
        {fedOverpaid !== null && fedOverpaid > 0 ? (
          <div className="metric-chip refund">
            Federal Refund <strong>{formatMoney(fedOverpaid)}</strong>
          </div>
        ) : fedOwed !== null && fedOwed > 0 ? (
          <div className="metric-chip owe">
            Federal Owed <strong>{formatMoney(fedOwed)}</strong>
          </div>
        ) : fedTax !== null ? (
          <div className="metric-chip">
            Federal Tax <strong>{formatMoney(fedTax)}</strong>
          </div>
        ) : null}

        {Object.values(evaluation?.states ?? {}).map((state) => (
          <StateMetric key={state.jurisdiction} summary={state} />
        ))}

        <button className="btn" type="button" onClick={onNewReturn}>
          New Return
        </button>
        {!isSample && (
          <button className="btn" type="button" onClick={onLoadSample}>
            Try Sample
          </button>
        )}
        <button className="btn" type="button" onClick={() => onOpenModal("open")}>
          Open .swiftfile
        </button>
        <button className="btn primary" type="button" onClick={() => onOpenModal("save")}>
          Save Encrypted
        </button>
      </div>
    </header>
  );
}
