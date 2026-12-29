import { useEffect, useState } from "react";
import { dialogs, swiftfileApi } from "../../ipc/client";
import type {
  Form1095A,
  Form1098,
  Form1098E,
  Form1098T,
  Form1099SA,
  InlineDocEditorKind,
  TaxReturnInput,
} from "../../types/swiftfile";

function centsToDollarStr(cents: number): string {
  return (cents / 100).toFixed(2);
}

function dollarStrToCents(raw: string): number {
  const num = Number.parseFloat(raw.replace(/,/g, ""));
  if (Number.isNaN(num)) return 0;
  return Math.round(num * 100);
}

function DollarField({
  label,
  cents,
  onChange,
}: {
  label: string;
  cents: number;
  onChange: (next: number) => void;
}) {
  const [text, setText] = useState(centsToDollarStr(cents));
  const [focused, setFocused] = useState(false);

  useEffect(() => {
    if (!focused) setText(centsToDollarStr(cents));
  }, [cents, focused]);

  return (
    <label className="field">
      {label}
      <input
        type="text"
        inputMode="decimal"
        value={text}
        onFocus={() => {
          setFocused(true);
          if (cents === 0) setText("");
        }}
        onChange={(e) => {
          setText(e.target.value);
          onChange(dollarStrToCents(e.target.value));
        }}
        onBlur={() => {
          setFocused(false);
          setText(centsToDollarStr(cents));
        }}
      />
    </label>
  );
}

const DOC_META: Record<InlineDocEditorKind, { defaultTitle: string; addLabel: string }> = {
  "1098": { defaultTitle: "Form 1098 — Mortgage Interest", addLabel: "+ Add Form 1098" },
  "1098_e": { defaultTitle: "Form 1098-E — Student Loan Interest", addLabel: "+ Add Form 1098-E" },
  "1098_t": { defaultTitle: "Form 1098-T — Tuition Statement", addLabel: "+ Add Form 1098-T" },
  "1099_sa": { defaultTitle: "Form 1099-SA — HSA Distributions", addLabel: "+ Add Form 1099-SA" },
  "1095_a": { defaultTitle: "Form 1095-A — Health Insurance Marketplace", addLabel: "+ Add Form 1095-A" },
};

interface InlineDocEditorProps {
  doc: InlineDocEditorKind;
  title?: string | null;
  helpText?: string | null;
  allowPdfImport?: boolean;
  model: TaxReturnInput;
  onChange: (next: TaxReturnInput) => void;
}

export function InlineDocEditor({
  doc,
  title,
  helpText,
  allowPdfImport = true,
  model,
  onChange,
}: InlineDocEditorProps) {
  const [importNotice, setImportNotice] = useState<string | null>(null);
  const [importError, setImportError] = useState<string | null>(null);
  const filerId = model.primary_filer.id;
  const meta = DOC_META[doc];

  const handleImportPdf = async () => {
    setImportNotice(null);
    setImportError(null);
    try {
      const selected = await dialogs.pickImportDocumentFile();
      if (!selected) return;
      const res = await swiftfileApi.parseDocumentFile(selected, filerId);
      const matching = res.candidates.filter((c) => c.doc_type === doc);
      if (matching.length === 0) {
        setImportError(
          `No ${meta.defaultTitle} records were detected in that file. You can enter the boxes manually below or import via Screen 2.`
        );
        return;
      }
      if (doc === "1098") {
        onChange({
          ...model,
          form1098s: [...model.form1098s, ...matching.map((c) => c.payload as unknown as Form1098)],
        });
      } else if (doc === "1098_e") {
        onChange({
          ...model,
          form1098_es: [
            ...(model.form1098_es ?? []),
            ...matching.map((c) => c.payload as unknown as Form1098E),
          ],
        });
      } else if (doc === "1098_t") {
        onChange({
          ...model,
          form1098_ts: [
            ...(model.form1098_ts ?? []),
            ...matching.map((c) => c.payload as unknown as Form1098T),
          ],
        });
      } else if (doc === "1099_sa") {
        onChange({
          ...model,
          form1099_sas: [
            ...(model.form1099_sas ?? []),
            ...matching.map((c) => c.payload as unknown as Form1099SA),
          ],
        });
      } else if (doc === "1095_a") {
        onChange({
          ...model,
          form1095_as: [
            ...(model.form1095_as ?? []),
            ...matching.map((c) => c.payload as unknown as Form1095A),
          ],
        });
      }
      setImportNotice(`Imported ${matching.length} form(s). Review the amounts below.`);
    } catch (err) {
      setImportError(err instanceof Error ? err.message : String(err));
    }
  };

  const addBlank = () => {
    if (doc === "1098") {
      onChange({
        ...model,
        form1098s: [
          ...model.form1098s,
          {
            id: `1098_${Date.now()}`,
            recipient_filer_id: filerId,
            lender_name: "",
            box1_mortgage_interest_received: 0,
            box5_mortgage_insurance_premiums: 0,
            box6_points_paid: 0,
            box10_property_taxes: 0,
          },
        ],
      });
    } else if (doc === "1098_e") {
      onChange({
        ...model,
        form1098_es: [
          ...(model.form1098_es ?? []),
          {
            id: `1098e_${Date.now()}`,
            recipient_filer_id: filerId,
            lender_name: "",
            box1_student_loan_interest_received: 0,
          },
        ],
      });
    } else if (doc === "1098_t") {
      onChange({
        ...model,
        form1098_ts: [
          ...(model.form1098_ts ?? []),
          {
            id: `1098t_${Date.now()}`,
            recipient_filer_id: filerId,
            institution_name: "",
            box1_payments_received: 0,
            box5_scholarships_or_grants: 0,
          },
        ],
      });
    } else if (doc === "1099_sa") {
      onChange({
        ...model,
        form1099_sas: [
          ...(model.form1099_sas ?? []),
          {
            id: `1099sa_${Date.now()}`,
            recipient_filer_id: filerId,
            trustee_name: "",
            box1_gross_distribution: 0,
            box2_earnings_on_excess_contributions: 0,
            box3_distribution_code: null,
          },
        ],
      });
    } else if (doc === "1095_a") {
      onChange({
        ...model,
        form1095_as: [
          ...(model.form1095_as ?? []),
          {
            id: `1095a_${Date.now()}`,
            recipient_filer_id: filerId,
            marketplace_id: "",
            annual_enrollment_premiums: 0,
            annual_slcsp_premium: 0,
            annual_advance_ptc: 0,
          },
        ],
      });
    }
  };

  const f1098s = model.form1098s ?? [];
  const f1098es = model.form1098_es ?? [];
  const f1098ts = model.form1098_ts ?? [];
  const f1099sas = model.form1099_sas ?? [];
  const f1095as = model.form1095_as ?? [];

  const currentCount =
    doc === "1098"
      ? f1098s.length
      : doc === "1098_e"
        ? f1098es.length
        : doc === "1098_t"
          ? f1098ts.length
          : doc === "1099_sa"
            ? f1099sas.length
            : f1095as.length;

  return (
    <div className="inline-doc-box">
      <div className="inline-doc-header">
        <div>
          <div className="question-title">{title || meta.defaultTitle}</div>
          {helpText && (
            <div style={{ fontSize: "0.82rem", color: "var(--muted)", marginTop: "0.15rem" }}>
              {helpText}
            </div>
          )}
        </div>
        <div className="btn-row">
          <button className="btn" type="button" onClick={addBlank}>
            {meta.addLabel}
          </button>
          {allowPdfImport && (
            <button className="btn" type="button" onClick={() => void handleImportPdf()}>
              Import PDF…
            </button>
          )}
        </div>
      </div>

      {importNotice && (
        <div className="alert success" style={{ marginTop: "0.6rem" }}>
          {importNotice}
        </div>
      )}
      {importError && (
        <div className="alert warning" style={{ marginTop: "0.6rem" }}>
          {importError}
        </div>
      )}

      {currentCount === 0 && (
        <p style={{ fontSize: "0.84rem", color: "var(--muted)", margin: "0.65rem 0 0" }}>
          No forms added yet. Click <strong>{meta.addLabel}</strong> if you received one, or continue
          if not applicable.
        </p>
      )}

      {doc === "1098" &&
        f1098s.map((item, idx) => {
          const update = (patch: Partial<Form1098>) => {
            const next = [...f1098s];
            next[idx] = { ...item, ...patch };
            onChange({ ...model, form1098s: next });
          };
          return (
            <div key={item.id} className="inline-doc-entry">
              <div className="grid-3">
                <label className="field">
                  Lender Name
                  <input
                    type="text"
                    value={item.lender_name}
                    onChange={(e) => update({ lender_name: e.target.value })}
                  />
                </label>
                <DollarField
                  label="Box 1 — Mortgage Interest ($)"
                  cents={item.box1_mortgage_interest_received}
                  onChange={(v) => update({ box1_mortgage_interest_received: v })}
                />
                <DollarField
                  label="Box 6 — Points Paid ($)"
                  cents={item.box6_points_paid}
                  onChange={(v) => update({ box6_points_paid: v })}
                />
                <DollarField
                  label="Box 10 — Property Taxes ($)"
                  cents={item.box10_property_taxes}
                  onChange={(v) => update({ box10_property_taxes: v })}
                />
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({ ...model, form1098s: f1098s.filter((x) => x.id !== item.id) })
                }
              >
                Remove 1098
              </button>
            </div>
          );
        })}

      {doc === "1098_e" &&
        f1098es.map((item, idx) => {
          const update = (patch: Partial<Form1098E>) => {
            const next = [...f1098es];
            next[idx] = { ...item, ...patch };
            onChange({ ...model, form1098_es: next });
          };
          return (
            <div key={item.id} className="inline-doc-entry">
              <div className="grid-2">
                <label className="field">
                  Lender / Servicer Name
                  <input
                    type="text"
                    value={item.lender_name}
                    onChange={(e) => update({ lender_name: e.target.value })}
                  />
                </label>
                <DollarField
                  label="Box 1 — Student Loan Interest ($)"
                  cents={item.box1_student_loan_interest_received}
                  onChange={(v) => update({ box1_student_loan_interest_received: v })}
                />
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({ ...model, form1098_es: f1098es.filter((x) => x.id !== item.id) })
                }
              >
                Remove 1098-E
              </button>
            </div>
          );
        })}

      {doc === "1098_t" &&
        f1098ts.map((item, idx) => {
          const update = (patch: Partial<Form1098T>) => {
            const next = [...f1098ts];
            next[idx] = { ...item, ...patch };
            onChange({ ...model, form1098_ts: next });
          };
          return (
            <div key={item.id} className="inline-doc-entry">
              <div className="grid-3">
                <label className="field">
                  School / Institution Name
                  <input
                    type="text"
                    value={item.institution_name}
                    onChange={(e) => update({ institution_name: e.target.value })}
                  />
                </label>
                <DollarField
                  label="Box 1 — Payments Received ($)"
                  cents={item.box1_payments_received}
                  onChange={(v) => update({ box1_payments_received: v })}
                />
                <DollarField
                  label="Box 5 — Scholarships or Grants ($)"
                  cents={item.box5_scholarships_or_grants}
                  onChange={(v) => update({ box5_scholarships_or_grants: v })}
                />
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({ ...model, form1098_ts: f1098ts.filter((x) => x.id !== item.id) })
                }
              >
                Remove 1098-T
              </button>
            </div>
          );
        })}

      {doc === "1099_sa" &&
        f1099sas.map((item, idx) => {
          const update = (patch: Partial<Form1099SA>) => {
            const next = [...f1099sas];
            next[idx] = { ...item, ...patch };
            onChange({ ...model, form1099_sas: next });
          };
          return (
            <div key={item.id} className="inline-doc-entry">
              <div className="grid-3">
                <label className="field">
                  HSA Trustee Name
                  <input
                    type="text"
                    value={item.trustee_name}
                    onChange={(e) => update({ trustee_name: e.target.value })}
                  />
                </label>
                <DollarField
                  label="Box 1 — Gross Distribution ($)"
                  cents={item.box1_gross_distribution}
                  onChange={(v) => update({ box1_gross_distribution: v })}
                />
                <DollarField
                  label="Box 2 — Earnings on Excess ($)"
                  cents={item.box2_earnings_on_excess_contributions}
                  onChange={(v) => update({ box2_earnings_on_excess_contributions: v })}
                />
                <label className="field">
                  Box 3 — Distribution Code
                  <input
                    type="text"
                    maxLength={1}
                    placeholder="1–6"
                    value={item.box3_distribution_code ?? ""}
                    onChange={(e) =>
                      update({ box3_distribution_code: e.target.value.trim() || null })
                    }
                  />
                </label>
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({ ...model, form1099_sas: f1099sas.filter((x) => x.id !== item.id) })
                }
              >
                Remove 1099-SA
              </button>
            </div>
          );
        })}

      {doc === "1095_a" &&
        f1095as.map((item, idx) => {
          const update = (patch: Partial<Form1095A>) => {
            const next = [...f1095as];
            next[idx] = { ...item, ...patch };
            onChange({ ...model, form1095_as: next });
          };
          return (
            <div key={item.id} className="inline-doc-entry">
              <div className="grid-3">
                <label className="field">
                  Marketplace ID
                  <input
                    type="text"
                    value={item.marketplace_id}
                    onChange={(e) => update({ marketplace_id: e.target.value })}
                  />
                </label>
                <DollarField
                  label="Line 33A — Annual Enrollment Premiums ($)"
                  cents={item.annual_enrollment_premiums}
                  onChange={(v) => update({ annual_enrollment_premiums: v })}
                />
                <DollarField
                  label="Line 33B — Annual SLCSP Premium ($)"
                  cents={item.annual_slcsp_premium}
                  onChange={(v) => update({ annual_slcsp_premium: v })}
                />
                <DollarField
                  label="Line 33C — Annual Advance PTC ($)"
                  cents={item.annual_advance_ptc}
                  onChange={(v) => update({ annual_advance_ptc: v })}
                />
              </div>
              <button
                className="btn danger"
                type="button"
                style={{ marginTop: "0.5rem" }}
                onClick={() =>
                  onChange({ ...model, form1095_as: f1095as.filter((x) => x.id !== item.id) })
                }
              >
                Remove 1095-A
              </button>
            </div>
          );
        })}
    </div>
  );
}
