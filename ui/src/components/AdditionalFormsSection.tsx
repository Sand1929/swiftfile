import { useEffect, useState } from "react";
import type {
  Form1095A,
  Form1098E,
  Form1098T,
  Form1099MISC,
  Form1099OID,
  Form1099SA,
  FormSSA1099,
  TaxReturnInput,
} from "../types/swiftfile";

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
        value={text}
        onFocus={() => setFocused(true)}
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

interface Props {
  model: TaxReturnInput;
  onChange: (next: TaxReturnInput) => void;
}

export function AdditionalFormsSection({ model, onChange }: Props) {
  const filerId = model.primary_filer.id;
  const miscs = model.form1099_miscs ?? [];
  const oids = model.form1099_oids ?? [];
  const e1098s = model.form1098_es ?? [];
  const t1098s = model.form1098_ts ?? [];
  const sas = model.form1099_sas ?? [];
  const ssas = model.ssa1099s ?? [];
  const m1095s = model.form1095_as ?? [];

  const totalCount =
    miscs.length +
    oids.length +
    e1098s.length +
    t1098s.length +
    sas.length +
    ssas.length +
    m1095s.length;

  const rowStyle = {
    borderTop: "1px solid var(--border)",
    paddingTop: "0.8rem",
    marginTop: "0.8rem",
  };

  return (
    <details className="drawer" open={totalCount > 0}>
      <summary>
        Additional 1099 / 1098 / 1095-A / SSA-1099 Forms ({totalCount})
      </summary>

      <div className="btn-row" style={{ marginTop: "0.75rem", marginBottom: "0.75rem" }}>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1099_miscs: [
                ...miscs,
                {
                  id: `1099misc_${Date.now()}`,
                  recipient_filer_id: filerId,
                  payer_name: "",
                  box1_rents: 0,
                  box2_royalties: 0,
                  box3_other_income: 0,
                  box4_federal_income_tax_withheld: 0,
                  box8_substitute_payments: 0,
                  state_rows: [],
                },
              ],
            })
          }
        >
          + 1099-MISC
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1099_oids: [
                ...oids,
                {
                  id: `1099oid_${Date.now()}`,
                  recipient_filer_id: filerId,
                  payer_name: "",
                  box1_original_issue_discount: 0,
                  box2_other_periodic_interest: 0,
                  box4_federal_income_tax_withheld: 0,
                  box8_oid_on_us_treasury: 0,
                  box11_tax_exempt_oid: 0,
                  state_rows: [],
                },
              ],
            })
          }
        >
          + 1099-OID
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1098_es: [
                ...e1098s,
                {
                  id: `1098e_${Date.now()}`,
                  recipient_filer_id: filerId,
                  lender_name: "",
                  box1_student_loan_interest_received: 0,
                },
              ],
            })
          }
        >
          + 1098-E
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1098_ts: [
                ...t1098s,
                {
                  id: `1098t_${Date.now()}`,
                  recipient_filer_id: filerId,
                  institution_name: "",
                  box1_payments_received: 0,
                  box5_scholarships_or_grants: 0,
                },
              ],
            })
          }
        >
          + 1098-T
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1099_sas: [
                ...sas,
                {
                  id: `1099sa_${Date.now()}`,
                  recipient_filer_id: filerId,
                  trustee_name: "",
                  box1_gross_distribution: 0,
                  box2_earnings_on_excess_contributions: 0,
                  box3_distribution_code: null,
                },
              ],
            })
          }
        >
          + 1099-SA
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              ssa1099s: [
                ...ssas,
                {
                  id: `ssa1099_${Date.now()}`,
                  recipient_filer_id: filerId,
                  box3_benefits_paid: 0,
                  box4_benefits_repaid: 0,
                  box5_net_benefits: 0,
                  box6_voluntary_federal_tax_withheld: 0,
                },
              ],
            })
          }
        >
          + SSA-1099
        </button>
        <button
          className="btn"
          type="button"
          onClick={() =>
            onChange({
              ...model,
              form1095_as: [
                ...m1095s,
                {
                  id: `1095a_${Date.now()}`,
                  recipient_filer_id: filerId,
                  marketplace_id: "",
                  annual_enrollment_premiums: 0,
                  annual_slcsp_premium: 0,
                  annual_advance_ptc: 0,
                },
              ],
            })
          }
        >
          + 1095-A
        </button>
      </div>

      {miscs.map((doc, idx) => {
        const update = (patch: Partial<Form1099MISC>) => {
          const next = [...miscs];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1099_miscs: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1099-MISC</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Payer Name
                <input
                  type="text"
                  value={doc.payer_name}
                  onChange={(e) => update({ payer_name: e.target.value })}
                />
              </label>
              <DollarField
                label="Box 1 — Rents ($)"
                cents={doc.box1_rents}
                onChange={(v) => update({ box1_rents: v })}
              />
              <DollarField
                label="Box 2 — Royalties ($)"
                cents={doc.box2_royalties}
                onChange={(v) => update({ box2_royalties: v })}
              />
              <DollarField
                label="Box 3 — Other Income ($)"
                cents={doc.box3_other_income}
                onChange={(v) => update({ box3_other_income: v })}
              />
              <DollarField
                label="Box 4 — Federal Tax Withheld ($)"
                cents={doc.box4_federal_income_tax_withheld}
                onChange={(v) => update({ box4_federal_income_tax_withheld: v })}
              />
              <DollarField
                label="Box 8 — Substitute Payments ($)"
                cents={doc.box8_substitute_payments}
                onChange={(v) => update({ box8_substitute_payments: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, form1099_miscs: miscs.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1099-MISC
            </button>
          </div>
        );
      })}

      {oids.map((doc, idx) => {
        const update = (patch: Partial<Form1099OID>) => {
          const next = [...oids];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1099_oids: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1099-OID</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Payer Name
                <input
                  type="text"
                  value={doc.payer_name}
                  onChange={(e) => update({ payer_name: e.target.value })}
                />
              </label>
              <DollarField
                label="Box 1 — Original Issue Discount ($)"
                cents={doc.box1_original_issue_discount}
                onChange={(v) => update({ box1_original_issue_discount: v })}
              />
              <DollarField
                label="Box 2 — Other Periodic Interest ($)"
                cents={doc.box2_other_periodic_interest}
                onChange={(v) => update({ box2_other_periodic_interest: v })}
              />
              <DollarField
                label="Box 4 — Federal Tax Withheld ($)"
                cents={doc.box4_federal_income_tax_withheld}
                onChange={(v) => update({ box4_federal_income_tax_withheld: v })}
              />
              <DollarField
                label="Box 8 — OID on U.S. Treasury ($)"
                cents={doc.box8_oid_on_us_treasury}
                onChange={(v) => update({ box8_oid_on_us_treasury: v })}
              />
              <DollarField
                label="Box 11 — Tax-Exempt OID ($)"
                cents={doc.box11_tax_exempt_oid}
                onChange={(v) => update({ box11_tax_exempt_oid: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, form1099_oids: oids.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1099-OID
            </button>
          </div>
        );
      })}

      {e1098s.map((doc, idx) => {
        const update = (patch: Partial<Form1098E>) => {
          const next = [...e1098s];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1098_es: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1098-E — Student Loan Interest</strong>
            <div className="grid-2" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Lender Name
                <input
                  type="text"
                  value={doc.lender_name}
                  onChange={(e) => update({ lender_name: e.target.value })}
                />
              </label>
              <DollarField
                label="Box 1 — Student Loan Interest ($)"
                cents={doc.box1_student_loan_interest_received}
                onChange={(v) => update({ box1_student_loan_interest_received: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, form1098_es: e1098s.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1098-E
            </button>
          </div>
        );
      })}

      {t1098s.map((doc, idx) => {
        const update = (patch: Partial<Form1098T>) => {
          const next = [...t1098s];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1098_ts: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1098-T — Tuition Statement</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Institution Name
                <input
                  type="text"
                  value={doc.institution_name}
                  onChange={(e) => update({ institution_name: e.target.value })}
                />
              </label>
              <DollarField
                label="Box 1 — Payments Received ($)"
                cents={doc.box1_payments_received}
                onChange={(v) => update({ box1_payments_received: v })}
              />
              <DollarField
                label="Box 5 — Scholarships or Grants ($)"
                cents={doc.box5_scholarships_or_grants}
                onChange={(v) => update({ box5_scholarships_or_grants: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, form1098_ts: t1098s.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1098-T
            </button>
          </div>
        );
      })}

      {sas.map((doc, idx) => {
        const update = (patch: Partial<Form1099SA>) => {
          const next = [...sas];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1099_sas: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1099-SA — HSA Distributions</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Trustee Name
                <input
                  type="text"
                  value={doc.trustee_name}
                  onChange={(e) => update({ trustee_name: e.target.value })}
                />
              </label>
              <DollarField
                label="Box 1 — Gross Distribution ($)"
                cents={doc.box1_gross_distribution}
                onChange={(v) => update({ box1_gross_distribution: v })}
              />
              <DollarField
                label="Box 2 — Earnings on Excess ($)"
                cents={doc.box2_earnings_on_excess_contributions}
                onChange={(v) => update({ box2_earnings_on_excess_contributions: v })}
              />
              <label className="field">
                Box 3 — Distribution Code
                <input
                  type="text"
                  maxLength={1}
                  placeholder="1–6"
                  value={doc.box3_distribution_code ?? ""}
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
                onChange({ ...model, form1099_sas: sas.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1099-SA
            </button>
          </div>
        );
      })}

      {ssas.map((doc, idx) => {
        const update = (patch: Partial<FormSSA1099>) => {
          const next = [...ssas];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, ssa1099s: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form SSA-1099 — Social Security Benefits</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <DollarField
                label="Box 3 — Benefits Paid ($)"
                cents={doc.box3_benefits_paid}
                onChange={(v) => update({ box3_benefits_paid: v })}
              />
              <DollarField
                label="Box 4 — Benefits Repaid ($)"
                cents={doc.box4_benefits_repaid}
                onChange={(v) => update({ box4_benefits_repaid: v })}
              />
              <DollarField
                label="Box 5 — Net Benefits ($)"
                cents={doc.box5_net_benefits}
                onChange={(v) => update({ box5_net_benefits: v })}
              />
              <DollarField
                label="Box 6 — Federal Tax Withheld ($)"
                cents={doc.box6_voluntary_federal_tax_withheld}
                onChange={(v) => update({ box6_voluntary_federal_tax_withheld: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, ssa1099s: ssas.filter((x) => x.id !== doc.id) })
              }
            >
              Remove SSA-1099
            </button>
          </div>
        );
      })}

      {m1095s.map((doc, idx) => {
        const update = (patch: Partial<Form1095A>) => {
          const next = [...m1095s];
          next[idx] = { ...doc, ...patch };
          onChange({ ...model, form1095_as: next });
        };
        return (
          <div key={doc.id} style={rowStyle}>
            <strong>Form 1095-A — Health Insurance Marketplace</strong>
            <div className="grid-3" style={{ marginTop: "0.45rem" }}>
              <label className="field">
                Marketplace ID
                <input
                  type="text"
                  value={doc.marketplace_id}
                  onChange={(e) => update({ marketplace_id: e.target.value })}
                />
              </label>
              <DollarField
                label="Line 33A — Enrollment Premiums ($)"
                cents={doc.annual_enrollment_premiums}
                onChange={(v) => update({ annual_enrollment_premiums: v })}
              />
              <DollarField
                label="Line 33B — SLCSP Premium ($)"
                cents={doc.annual_slcsp_premium}
                onChange={(v) => update({ annual_slcsp_premium: v })}
              />
              <DollarField
                label="Line 33C — Advance PTC ($)"
                cents={doc.annual_advance_ptc}
                onChange={(v) => update({ annual_advance_ptc: v })}
              />
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({ ...model, form1095_as: m1095s.filter((x) => x.id !== doc.id) })
              }
            >
              Remove 1095-A
            </button>
          </div>
        );
      })}
    </details>
  );
}
