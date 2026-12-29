import { useEffect, useState } from "react";
import { dialogs, swiftfileApi } from "../ipc/client";
import { AdditionalFormsSection } from "./AdditionalFormsSection";
import { BrokerageReview } from "./BrokerageReview";
import { W2Fields } from "./W2Fields";
import { W2Review } from "./W2Review";
import type {
  Form1095A,
  Form1098,
  Form1098E,
  Form1098T,
  Form1099B,
  Form1099DIV,
  Form1099G,
  Form1099INT,
  Form1099MISC,
  Form1099NEC,
  Form1099OID,
  Form1099R,
  Form1099SA,
  FormSSA1099,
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

function DollarInput({
  cents,
  onCentsChange,
}: {
  cents: number;
  onCentsChange: (nextCents: number) => void;
}) {
  const [focused, setFocused] = useState(false);
  const [draft, setDraft] = useState(() => centsToDollarStr(cents));

  useEffect(() => {
    if (!focused) {
      setDraft(centsToDollarStr(cents));
    }
  }, [cents, focused]);

  return (
    <input
      type="text"
      inputMode="decimal"
      value={focused ? draft : centsToDollarStr(cents)}
      onFocus={() => {
        setFocused(true);
        setDraft(cents === 0 ? "" : centsToDollarStr(cents));
      }}
      onBlur={() => {
        setFocused(false);
        const parsed = dollarStrToCents(draft);
        onCentsChange(parsed);
        setDraft(centsToDollarStr(parsed));
      }}
      onChange={(e) => {
        const nextText = e.target.value;
        setDraft(nextText);
        onCentsChange(dollarStrToCents(nextText));
      }}
    />
  );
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

  const dismissCandidate = (cand: IngestionPayload["candidates"][number]) => {
    if (!importStatus) return;
    const candidates = importStatus.candidates.filter((c) => c !== cand);
    setImportStatus(candidates.length ? { ...importStatus, candidates } : null);
  };

  const confirmCandidate = (cand: IngestionPayload["candidates"][number]) => {
    if (cand.doc_type === "1099_int") {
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
    } else if (cand.doc_type === "1099_nec") {
      onChange({
        ...model,
        form1099_necs: [...model.form1099_necs, cand.payload as unknown as Form1099NEC],
      });
    } else if (cand.doc_type === "1099_r") {
      onChange({
        ...model,
        form1099_rs: [...model.form1099_rs, cand.payload as unknown as Form1099R],
      });
    } else if (cand.doc_type === "1098") {
      onChange({
        ...model,
        form1098s: [...model.form1098s, cand.payload as unknown as Form1098],
      });
    } else if (cand.doc_type === "1098_e") {
      onChange({
        ...model,
        form1098_es: [...(model.form1098_es ?? []), cand.payload as unknown as Form1098E],
      });
    } else if (cand.doc_type === "1098_t") {
      onChange({
        ...model,
        form1098_ts: [...(model.form1098_ts ?? []), cand.payload as unknown as Form1098T],
      });
    } else if (cand.doc_type === "1099_misc") {
      onChange({
        ...model,
        form1099_miscs: [...(model.form1099_miscs ?? []), cand.payload as unknown as Form1099MISC],
      });
    } else if (cand.doc_type === "1099_oid") {
      onChange({
        ...model,
        form1099_oids: [...(model.form1099_oids ?? []), cand.payload as unknown as Form1099OID],
      });
    } else if (cand.doc_type === "1099_sa") {
      onChange({
        ...model,
        form1099_sas: [...(model.form1099_sas ?? []), cand.payload as unknown as Form1099SA],
      });
    } else if (cand.doc_type === "ssa_1099") {
      onChange({
        ...model,
        ssa1099s: [...(model.ssa1099s ?? []), cand.payload as unknown as FormSSA1099],
      });
    } else if (cand.doc_type === "1095_a") {
      onChange({
        ...model,
        form1095_as: [...(model.form1095_as ?? []), cand.payload as unknown as Form1095A],
      });
    } else if (cand.doc_type === "1099_b") {
      onChange({
        ...model,
        form1099_bs: [...model.form1099_bs, cand.payload as unknown as Form1099B],
      });
    }
    dismissCandidate(cand);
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
      box5_medicare_wages: null,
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

  const addBlank1099Nec = () => {
    const doc: Form1099NEC = {
      id: `1099nec_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      payer_name: "",
      payer_tin: null,
      box1_nonemployee_compensation: 0,
      box4_federal_income_tax_withheld: 0,
      state_rows: [],
    };
    onChange({ ...model, form1099_necs: [...model.form1099_necs, doc] });
  };

  const addBlank1099R = () => {
    const doc: Form1099R = {
      id: `1099r_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      payer_name: "",
      box1_gross_distribution: 0,
      box2a_taxable_amount: null,
      box4_federal_income_tax_withheld: 0,
      box7_distribution_code: null,
      ira_sep_simple: false,
      state_rows: [],
    };
    onChange({ ...model, form1099_rs: [...model.form1099_rs, doc] });
  };

  const addBlank1099G = () => {
    const doc: Form1099G = {
      id: `1099g_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      payer_name: "",
      box1_unemployment_compensation: 0,
      box2_state_local_income_tax_refunds: 0,
      box4_federal_income_tax_withheld: 0,
      state_rows: [],
    };
    onChange({ ...model, form1099_gs: [...model.form1099_gs, doc] });
  };

  const addBlank1098 = () => {
    const doc: Form1098 = {
      id: `1098_${Date.now()}`,
      recipient_filer_id: model.primary_filer.id,
      lender_name: "",
      box1_mortgage_interest_received: 0,
      box5_mortgage_insurance_premiums: 0,
      box6_points_paid: 0,
      box10_property_taxes: 0,
    };
    onChange({ ...model, form1098s: [...model.form1098s, doc] });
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
              (() => {
                const shownInCards = new Set(
                  importStatus.candidates
                    .filter((c) => c.doc_type === "w2" || c.doc_type === "1099_b")
                    .flatMap((c) => c.warnings),
                );
                return importStatus.warnings
                  .filter((w) => !shownInCards.has(w))
                  .map((w, i) => (
                    <div key={i} className="alert warning">
                      {w}
                    </div>
                  ));
              })()}
            {importStatus.candidates.map((cand, idx) =>
              cand.doc_type === "w2" ? (
                <W2Review
                  key={String(cand.payload.id)}
                  candidate={cand}
                  path={importStatus.source_path}
                  model={model}
                  dismiss={() => dismissCandidate(cand)}
                  confirm={(w2) => {
                    onChange({ ...model, w2s: [...model.w2s, w2] });
                    dismissCandidate(cand);
                  }}
                />
              ) : cand.doc_type === "1099_b" ? (
                <BrokerageReview
                  key={String(cand.payload.id ?? `1099b_${idx}`)}
                  candidate={cand}
                  path={importStatus.source_path}
                  fileKind={importStatus.file_kind}
                  dismiss={() => dismissCandidate(cand)}
                  confirm={(form1099b) => {
                    onChange({ ...model, form1099_bs: [...model.form1099_bs, form1099b] });
                    dismissCandidate(cand);
                  }}
                />
              ) : (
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
              ),
            )}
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
          const updateW2 = (patch: Partial<W2>) => {
            const next = [...model.w2s];
            next[idx] = { ...w2, ...patch };
            onChange({ ...model, w2s: next });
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
              <W2Fields value={w2} change={updateW2} />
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
                  <DollarInput
                    cents={doc.box1_interest_income}
                    onCentsChange={(v) => updateDoc({ box1_interest_income: v })}
                  />
                </label>
                <label className="field">
                  Box 3 — U.S. Savings Bonds / Treasury ($)
                  <DollarInput
                    cents={doc.box3_us_savings_bonds_interest}
                    onCentsChange={(v) => updateDoc({ box3_us_savings_bonds_interest: v })}
                  />
                </label>
                <label className="field">
                  Box 8 — Tax-Exempt Interest ($)
                  <DollarInput
                    cents={doc.box8_tax_exempt_interest}
                    onCentsChange={(v) => updateDoc({ box8_tax_exempt_interest: v })}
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
                  <DollarInput
                    cents={doc.box1a_ordinary_dividends}
                    onCentsChange={(v) => updateDoc({ box1a_ordinary_dividends: v })}
                  />
                </label>
                <label className="field">
                  Box 1b — Qualified Dividends ($)
                  <DollarInput
                    cents={doc.box1b_qualified_dividends}
                    onCentsChange={(v) => updateDoc({ box1b_qualified_dividends: v })}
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

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1099-NEC ({model.form1099_necs.length})</h2>
          <button className="btn" type="button" onClick={addBlank1099Nec}>
            + Add 1099-NEC
          </button>
        </div>
        {model.form1099_necs.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1099NEC>) => {
            const next = [...model.form1099_necs];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1099_necs: next });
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
                  Box 1 — Nonemployee Compensation ($)
                  <DollarInput
                    cents={doc.box1_nonemployee_compensation}
                    onCentsChange={(v) => updateDoc({ box1_nonemployee_compensation: v })}
                  />
                </label>
                <label className="field">
                  Box 4 — Federal Tax Withheld ($)
                  <DollarInput
                    cents={doc.box4_federal_income_tax_withheld}
                    onCentsChange={(v) => updateDoc({ box4_federal_income_tax_withheld: v })}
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
                    form1099_necs: model.form1099_necs.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1099-NEC
              </button>
            </div>
          );
        })}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1099-R ({model.form1099_rs.length})</h2>
          <button className="btn" type="button" onClick={addBlank1099R}>
            + Add 1099-R
          </button>
        </div>
        {model.form1099_rs.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1099R>) => {
            const next = [...model.form1099_rs];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1099_rs: next });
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
                  Box 1 — Gross Distribution ($)
                  <DollarInput
                    cents={doc.box1_gross_distribution}
                    onCentsChange={(v) => updateDoc({ box1_gross_distribution: v })}
                  />
                </label>
                <label className="field">
                  Box 2a — Taxable Amount ($)
                  <input
                    type="text"
                    placeholder="Blank if undetermined"
                    value={
                      doc.box2a_taxable_amount != null
                        ? centsToDollarStr(doc.box2a_taxable_amount)
                        : ""
                    }
                    onChange={(e) => {
                      const raw = e.target.value.trim();
                      updateDoc({
                        box2a_taxable_amount: raw === "" ? null : dollarStrToCents(raw),
                      });
                    }}
                  />
                </label>
                <label className="field">
                  Box 4 — Federal Tax Withheld ($)
                  <DollarInput
                    cents={doc.box4_federal_income_tax_withheld}
                    onCentsChange={(v) => updateDoc({ box4_federal_income_tax_withheld: v })}
                  />
                </label>
                <label className="field">
                  Box 7 — Distribution Code
                  <input
                    type="text"
                    maxLength={2}
                    placeholder="e.g. 7, 1, G"
                    value={doc.box7_distribution_code ?? ""}
                    onChange={(e) => {
                      const val = e.target.value.trim().toUpperCase();
                      updateDoc({ box7_distribution_code: val || null });
                    }}
                  />
                </label>
                <label className="checkbox-row" style={{ alignSelf: "end", paddingBottom: "0.4rem" }}>
                  <input
                    type="checkbox"
                    checked={Boolean(doc.ira_sep_simple)}
                    onChange={(e) => updateDoc({ ira_sep_simple: e.target.checked })}
                  />
                  IRA / SEP / SIMPLE
                </label>
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({
                    ...model,
                    form1099_rs: model.form1099_rs.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1099-R
              </button>
            </div>
          );
        })}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1099-G ({model.form1099_gs.length})</h2>
          <button className="btn" type="button" onClick={addBlank1099G}>
            + Add 1099-G
          </button>
        </div>
        {model.form1099_gs.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1099G>) => {
            const next = [...model.form1099_gs];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1099_gs: next });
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
                  Government Payer
                  <input
                    type="text"
                    value={doc.payer_name}
                    onChange={(e) => updateDoc({ payer_name: e.target.value })}
                  />
                </label>
                <label className="field">
                  Box 1 — Unemployment Compensation ($)
                  <DollarInput
                    cents={doc.box1_unemployment_compensation}
                    onCentsChange={(v) => updateDoc({ box1_unemployment_compensation: v })}
                  />
                </label>
                <label className="field">
                  Box 2 — State/Local Tax Refunds ($)
                  <DollarInput
                    cents={doc.box2_state_local_income_tax_refunds}
                    onCentsChange={(v) => updateDoc({ box2_state_local_income_tax_refunds: v })}
                  />
                </label>
                <label className="field">
                  Box 4 — Federal Tax Withheld ($)
                  <DollarInput
                    cents={doc.box4_federal_income_tax_withheld}
                    onCentsChange={(v) => updateDoc({ box4_federal_income_tax_withheld: v })}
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
                    form1099_gs: model.form1099_gs.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1099-G
              </button>
            </div>
          );
        })}
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h2>Forms 1098 — Mortgage Interest ({model.form1098s.length})</h2>
          <button className="btn" type="button" onClick={addBlank1098}>
            + Add 1098
          </button>
        </div>
        {model.form1098s.map((doc, idx) => {
          const updateDoc = (patch: Partial<Form1098>) => {
            const next = [...model.form1098s];
            next[idx] = { ...doc, ...patch };
            onChange({ ...model, form1098s: next });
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
                  Lender Name
                  <input
                    type="text"
                    value={doc.lender_name}
                    onChange={(e) => updateDoc({ lender_name: e.target.value })}
                  />
                </label>
                <label className="field">
                  Box 1 — Mortgage Interest ($)
                  <DollarInput
                    cents={doc.box1_mortgage_interest_received}
                    onCentsChange={(v) => updateDoc({ box1_mortgage_interest_received: v })}
                  />
                </label>
                <label className="field">
                  Box 5 — Mortgage Insurance ($)
                  <DollarInput
                    cents={doc.box5_mortgage_insurance_premiums}
                    onCentsChange={(v) => updateDoc({ box5_mortgage_insurance_premiums: v })}
                  />
                </label>
                <label className="field">
                  Box 6 — Points Paid ($)
                  <DollarInput
                    cents={doc.box6_points_paid}
                    onCentsChange={(v) => updateDoc({ box6_points_paid: v })}
                  />
                </label>
                <label className="field">
                  Box 10 — Property Taxes ($)
                  <DollarInput
                    cents={doc.box10_property_taxes}
                    onCentsChange={(v) => updateDoc({ box10_property_taxes: v })}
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
                    form1098s: model.form1098s.filter((x) => x.id !== doc.id),
                  })
                }
              >
                Remove 1098
              </button>
            </div>
          );
        })}
      </div>

      <AdditionalFormsSection model={model} onChange={onChange} />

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
