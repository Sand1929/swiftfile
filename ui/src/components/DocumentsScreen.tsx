import { useState } from "react";
import { dialogs, swiftfileApi } from "../ipc/client";
import type {
  Form1099B,
  Form1099DIV,
  Form1099G,
  Form1099INT,
  IngestionPayload,
  TaxReturnInput,
  W2,
} from "../types/swiftfile";

interface DocumentsScreenProps {
  model: TaxReturnInput;
  onChange: (next: TaxReturnInput) => void;
}

function centsToDollarStr(cents: number): string {
  return (cents / 100).toFixed(2);
}

function dollarStrToCents(raw: string): number {
  const num = Number.parseFloat(raw.replace(/,/g, ""));
  if (Number.isNaN(num)) return 0;
  return Math.round(num * 100);
}

export function DocumentsScreen({ model, onChange }: DocumentsScreenProps) {
  const [importStatus, setImportStatus] = useState<IngestionPayload | null>(null);
  const [importError, setImportError] = useState<string | null>(null);

  const handleImportFile = async () => {
    setImportError(null);
    setImportStatus(null);
    try {
      const selectedPath = await dialogs.pickImportDocumentFile();
      if (!selectedPath) return;
      const res = await swiftfileApi.parseDocumentFile(selectedPath, model.primary_filer.id);
      setImportStatus(res);
    } catch (err) {
      setImportError(err instanceof Error ? err.message : String(err));
    }
  };

  const confirmCandidate = (cand: IngestionPayload["candidates"][number]) => {
    if (cand.doc_type === "w2") {
      onChange({ ...model, w2s: [...model.w2s, cand.payload as unknown as W2] });
    } else if (cand.doc_type === "1099_int") {
      onChange({
        ...model,
        form1099_ints: [...model.form1099_ints, cand.payload as unknown as Form1099INT],
      });
    } else if (cand.doc_type === "1099_div") {
      onChange({
        ...model,
        form1099_divs: [...model.form1099_divs, cand.payload as unknown as Form1099DIV],
      });
    } else if (cand.doc_type === "1099_g") {
      onChange({
        ...model,
        form1099_gs: [...model.form1099_gs, cand.payload as unknown as Form1099G],
      });
    } else if (cand.doc_type === "1099_b") {
      onChange({
        ...model,
        form1099_bs: [...model.form1099_bs, cand.payload as unknown as Form1099B],
      });
    }
    setImportStatus(null);
  };

  const addBlankW2 = () => {
    const w2: W2 = {
      id: `w2_${Date.now()}`,
      filer_id: model.primary_filer.id,
      employer_name: "",
      employer_ein: "00-0000000",
      box1_wages: 0,
      box2_federal_income_tax_withheld: 0,
      box3_social_security_wages: 0,
      box4_social_security_tax_withheld: 0,
      box5_medicare_wages: 0,
      box6_medicare_tax_withheld: 0,
      box10_dependent_care_benefits: 0,
      box12_codes: [],
      box12_items: [],
      box13_statutory_employee: false,
      box13_retirement_plan: false,
      box13_third_party_sick_pay: false,
      box14_items: [],
      state_rows: [{ state: "CA", box16_state_wages: 0, box17_state_income_tax: 0 }],
    };
    onChange({ ...model, w2s: [...model.w2s, w2] });
  };

  const addBlank1099Int = () => {
    const doc: Form1099INT = {
      id: `1099int_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      payer_name: "",
      box1_interest_income: 0,
      box2_early_withdrawal_penalty: 0,
      box3_us_savings_bonds_interest: 0,
      box4_federal_income_tax_withheld: 0,
      box6_foreign_tax_paid: 0,
      box8_tax_exempt_interest: 0,
      state_rows: [],
    };
    onChange({ ...model, form1099_ints: [...model.form1099_ints, doc] });
  };

  const addBlank1099Div = () => {
    const doc: Form1099DIV = {
      id: `1099div_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      payer_name: "",
      box1a_ordinary_dividends: 0,
      box1b_qualified_dividends: 0,
      box2a_capital_gain_distributions: 0,
      box3_nondividend_distributions: 0,
      box4_federal_income_tax_withheld: 0,
      box5_section_199a_dividends: 0,
      box7_foreign_tax_paid: 0,
      box12_exempt_interest_dividends: 0,
      state_rows: [],
    };
    onChange({ ...model, form1099_divs: [...model.form1099_divs, doc] });
  };

  return (
    <div>
      <div className="card">
        <h2>Import Digital W-2 / 1099 (PDF, CSV, or TXF)</h2>
        <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
          Digital payroll/brokerage PDFs and 1099-B CSV/TXF exports are parsed locally with zero
          network calls. Scanned image PDFs are detected automatically for side-by-side manual
          entry.
        </p>
        <div className="btn-row">
          <button className="btn primary" type="button" onClick={handleImportFile}>
            Choose PDF, CSV, or TXF File…
          </button>
        </div>

        {importError && (
          <div className="alert error" style={{ marginTop: "0.75rem" }}>
            {importError}
          </div>
        )}

        {importStatus && (
          <div style={{ marginTop: "0.85rem" }}>
            {importStatus.is_scanned_pdf && (
              <div className="alert warning">
                <strong>Scanned PDF Detected:</strong> {importStatus.warnings.join(" ")}
              </div>
            )}
            {!importStatus.is_scanned_pdf &&
              importStatus.warnings.map((w, i) => (
                <div key={i} className="alert warning">
                  {w}
                </div>
              ))}
            {importStatus.candidates.map((cand, idx) => (
              <div key={idx} className="alert info">
                <strong>Detected {cand.doc_type.toUpperCase()}</strong> — extracted fields:{" "}
                <span className="mono">{cand.extracted_fields.join(", ") || "none"}</span>
                <div style={{ marginTop: "0.5rem" }}>
                  <button
                    className="btn primary"
                    type="button"
                    onClick={() => confirmCandidate(cand)}
                  >
                    Confirm &amp; Add to Return (Review Boxes Below)
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms W-2 ({model.w2s.length})</h2>
          <button className="btn primary" type="button" onClick={addBlankW2}>
            + Add W-2
          </button>
        </div>

        {model.w2s.map((w2, idx) => {
          const caRow = w2.state_rows.find((r) => r.state === "CA") ?? {
            state: "CA",
            box16_state_wages: 0,
            box17_state_income_tax: 0,
          };
          const updateW2 = (patch: Partial<W2>) => {
            const next = [...model.w2s];
            next[idx] = { ...w2, ...patch };
            onChange({ ...model, w2s: next });
          };
          const updateCaRow = (patch: Partial<typeof caRow>) => {
            const others = w2.state_rows.filter((r) => r.state !== "CA");
            updateW2({ state_rows: [...others, { ...caRow, ...patch }] });
          };

          return (
            <div
              key={w2.id}
              style={{
                borderTop: "1px solid var(--border)",
                paddingTop: "0.9rem",
                marginTop: "0.9rem",
              }}
            >
              <div className="grid-2">
                <label className="field">
                  Box c — Employer Name
                  <input
                    type="text"
                    value={w2.employer_name}
                    onChange={(e) => updateW2({ employer_name: e.target.value })}
                  />
                </label>
                <label className="field">
                  Box b — Employer EIN
                  <input
                    type="text"
                    value={w2.employer_ein}
                    onChange={(e) => updateW2({ employer_ein: e.target.value })}
                  />
                </label>
              </div>
              <div className="grid-3" style={{ marginTop: "0.75rem" }}>
                <label className="field">
                  Box 1 — Wages, tips, other comp ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(w2.box1_wages)}
                    onChange={(e) => updateW2({ box1_wages: dollarStrToCents(e.target.value) })}
                  />
                </label>
                <label className="field">
                  Box 2 — Federal tax withheld ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(w2.box2_federal_income_tax_withheld)}
                    onChange={(e) =>
                      updateW2({
                        box2_federal_income_tax_withheld: dollarStrToCents(e.target.value),
                      })
                    }
                  />
                </label>
                <label className="field">
                  Box 10 — Dependent care ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(w2.box10_dependent_care_benefits)}
                    onChange={(e) =>
                      updateW2({
                        box10_dependent_care_benefits: dollarStrToCents(e.target.value),
                      })
                    }
                  />
                </label>
                <label className="field">
                  Box 16 — CA State Wages ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(caRow.box16_state_wages)}
                    onChange={(e) =>
                      updateCaRow({ box16_state_wages: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
                <label className="field">
                  Box 17 — CA State Tax Withheld ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(caRow.box17_state_income_tax)}
                    onChange={(e) =>
                      updateCaRow({ box17_state_income_tax: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.6rem" }}
                onClick={() => onChange({ ...model, w2s: model.w2s.filter((x) => x.id !== w2.id) })}
              >
                Remove W-2
              </button>
            </div>
          );
        })}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1099-INT ({model.form1099_ints.length})</h2>
          <button className="btn" type="button" onClick={addBlank1099Int}>
            + Add 1099-INT
          </button>
        </div>
        {model.form1099_ints.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1099INT>) => {
            const next = [...model.form1099_ints];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1099_ints: next });
          };
          return (
            <div
              key={doc.id}
              style={{
                borderTop: "1px solid var(--border)",
                paddingTop: "0.8rem",
                marginTop: "0.8rem",
              }}
            >
              <div className="grid-3">
                <label className="field">
                  Payer Name
                  <input
                    type="text"
                    value={doc.payer_name}
                    onChange={(e) => updateDoc({ payer_name: e.target.value })}
                  />
                </label>
                <label className="field">
                  Box 1 — Interest Income ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(doc.box1_interest_income)}
                    onChange={(e) =>
                      updateDoc({ box1_interest_income: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
                <label className="field">
                  Box 3 — U.S. Savings Bonds / Treasury ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(doc.box3_us_savings_bonds_interest)}
                    onChange={(e) =>
                      updateDoc({
                        box3_us_savings_bonds_interest: dollarStrToCents(e.target.value),
                      })
                    }
                  />
                </label>
                <label className="field">
                  Box 8 — Tax-Exempt Interest ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(doc.box8_tax_exempt_interest)}
                    onChange={(e) =>
                      updateDoc({ box8_tax_exempt_interest: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({
                    ...model,
                    form1099_ints: model.form1099_ints.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1099-INT
              </button>
            </div>
          );
        })}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1099-DIV ({model.form1099_divs.length})</h2>
          <button className="btn" type="button" onClick={addBlank1099Div}>
            + Add 1099-DIV
          </button>
        </div>
        {model.form1099_divs.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1099DIV>) => {
            const next = [...model.form1099_divs];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1099_divs: next });
          };
          return (
            <div
              key={doc.id}
              style={{
                borderTop: "1px solid var(--border)",
                paddingTop: "0.8rem",
                marginTop: "0.8rem",
              }}
            >
              <div className="grid-3">
                <label className="field">
                  Payer Name
                  <input
                    type="text"
                    value={doc.payer_name}
                    onChange={(e) => updateDoc({ payer_name: e.target.value })}
                  />
                </label>
                <label className="field">
                  Box 1a — Ordinary Dividends ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(doc.box1a_ordinary_dividends)}
                    onChange={(e) =>
                      updateDoc({ box1a_ordinary_dividends: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
                <label className="field">
                  Box 1b — Qualified Dividends ($)
                  <input
                    type="number"
                    step="0.01"
                    value={centsToDollarStr(doc.box1b_qualified_dividends)}
                    onChange={(e) =>
                      updateDoc({ box1b_qualified_dividends: dollarStrToCents(e.target.value) })
                    }
                  />
                </label>
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({
                    ...model,
                    form1099_divs: model.form1099_divs.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1099-DIV
              </button>
            </div>
          );
        })}
      </div>

      {model.form1099_bs.length > 0 && (
        <div className="card">
          <h2>Imported 1099-B Brokerage Statements ({model.form1099_bs.length})</h2>
          {model.form1099_bs.map((b) => (
            <div key={b.id} style={{ marginBottom: "0.75rem" }}>
              <strong>{b.broker_name}</strong> — {b.lots.length} lots imported
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
