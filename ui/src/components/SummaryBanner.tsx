import type { MoneyValue, ReturnEvaluationSummary } from "../types/swiftfile";

interface SummaryBannerProps {
  taxYear: number;
  evaluation: ReturnEvaluationSummary | null;
  evaluating: boolean;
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

export function SummaryBanner({
  taxYear,
  evaluation,
  evaluating,
  onOpenModal,
}: SummaryBannerProps) {
  const fedSem = evaluation?.federal.semantic_values ?? {};
  const fedTax = getCents(fedSem, ["total_tax", "tax_amount"]);
  const fedOverpaid = getCents(fedSem, ["overpaid_amount", "refund_amount"]);
  const fedOwed = getCents(fedSem, ["amount_you_owe"]);

  const caSem = evaluation?.states.ca?.semantic_values ?? null;
  const caTax = caSem ? getCents(caSem, ["total_tax", "tax"]) : null;
  const caRefund = caSem ? getCents(caSem, ["refund_or_no_amount_due", "overpaid_tax"]) : null;
  const caOwed = caSem ? getCents(caSem, ["amount_you_owe", "tax_due"]) : null;

  return (
    <header className="summary-banner">
      <div className="brand">
        <span className="brand-logo">
          <img src="/logo.svg" alt="SwiftFile logo" />
        </span>
        <h1>SwiftFile</h1>
        <span className="badge">TY {taxYear}</span>
        <span className="badge">100% Local &amp; Offline</span>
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

        {caSem &&
          (caRefund !== null && caRefund > 0 ? (
            <div className="metric-chip refund">
              CA Refund <strong>{formatMoney(caRefund)}</strong>
            </div>
          ) : caOwed !== null && caOwed > 0 ? (
            <div className="metric-chip owe">
              CA Owed <strong>{formatMoney(caOwed)}</strong>
            </div>
          ) : caTax !== null ? (
            <div className="metric-chip">
              CA Tax <strong>{formatMoney(caTax)}</strong>
            </div>
          ) : null)}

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
