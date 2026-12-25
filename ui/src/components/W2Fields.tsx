import { useState } from "react";
import type { FieldReview, W2, W2StateRow } from "../types/swiftfile";
import { GuardedInput } from "./GuardedInput";

const amounts = [
  ["box1_wages", "1 · Wages, tips, other compensation"],
  ["box2_federal_income_tax_withheld", "2 · Federal income tax withheld"],
  ["box3_social_security_wages", "3 · Social Security wages"],
  ["box4_social_security_tax_withheld", "4 · Social Security tax withheld"],
  ["box5_medicare_wages", "5 · Medicare wages and tips"],
  ["box6_medicare_tax_withheld", "6 · Medicare tax withheld"],
  ["box10_dependent_care_benefits", "10 · Dependent care benefits"],
] as const;

const checks = [
  ["box13_statutory_employee", "Statutory employee"],
  ["box13_retirement_plan", "Retirement plan"],
  ["box13_third_party_sick_pay", "Third-party sick pay"],
] as const;

const stateAmounts = [
  ["box16_state_wages", "16 · State wages"],
  ["box17_state_income_tax", "17 · State income tax"],
  ["box18_local_wages", "18 · Local wages"],
  ["box19_local_income_tax", "19 · Local income tax"],
] as const;

const moneyPattern = String.raw`(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d{0,2})?`;

function MoneyField({ value, change, required = true }: {
  value?: number | null;
  change: (amount: number) => void;
  required?: boolean;
}) {
  const [draft, setDraft] = useState<string | null>(null);
  const formatted = value == null ? "" : (value / 100).toFixed(2);
  return (
    <input type="text" inputMode="decimal" pattern={moneyPattern} required={required}
      placeholder={required ? "Enter amount" : "Blank"} maxLength={16}
      value={draft ?? formatted}
      onFocus={(e) => e.target.select()}
      onChange={(e) => {
        const input = e.currentTarget;
        setDraft(input.value);
        const amount = Math.round(Number(input.value.replaceAll(",", "")) * 100);
        input.setCustomValidity(Number.isFinite(amount) && !Number.isSafeInteger(amount)
          ? "Amount is too large." : "");
        if (input.validity.valid) change(amount);
      }}
      onBlur={(e) => {
        if (e.currentTarget.validity.valid || !e.currentTarget.form) {
          e.currentTarget.setCustomValidity("");
          setDraft(null);
        }
      }}
    />
  );
}

interface Props {
  value: Partial<W2>;
  change: (patch: Partial<W2>) => void;
  review?: Record<string, FieldReview>;
  select?: (key: string) => void;
}

export function W2Fields({ value, change, review, select }: Props) {
  const items12 = value.box12_items ?? [];
  const items14 = value.box14_items ?? [];
  const states = value.state_rows ?? [];
  const focus = (key: string) => () => select?.(key);

  function status(key: string, optional = false) {
    const field = review?.[key];
    if (!field) return null;
    const mustCheck = field.status === "conflict" || (field.status === "missing" && optional);
    return (
      <div className={`source-status ${field.status}`}>
        <button type="button" onClick={focus(key)} title="Show source on the PDF">
          Source: {field.status === "verified" ? "copies agree" : field.status}
        </button>
        {mustCheck && (
          <label><input type="checkbox" required /> I checked this on the PDF</label>
        )}
      </div>
    );
  }

  function updateRow(index: number, patch: Partial<W2StateRow>) {
    change({ state_rows: states.map((row, i) => i === index ? { ...row, ...patch } : row) });
  }

  return (
    <div className="w2-fields">
      <div className="grid-2">
        <div onFocus={focus("employer_name")}>
          <label className="field">c · Employer name
            <input type="text" required pattern=".*\S.*" value={value.employer_name ?? ""}
              onChange={(e) => change({ employer_name: e.target.value })} />
          </label>
          {status("employer_name")}
        </div>
        <div onFocus={focus("employer_ein")}>
          <label className="field">b · Employer EIN
            {review ? (
              <input type="text" required pattern="(?!00)\d{2}-?\d{7}" placeholder="12-3456789"
                value={value.employer_ein ?? ""}
                onChange={(e) => change({ employer_ein: e.target.value })} />
            ) : (
              <GuardedInput value={value.employer_ein ?? ""}
                isValid={(s) => /^\d{2}-?\d{7}$/.test(s)} hint="Format: XX-XXXXXXX"
                onValidChange={(employer_ein) => change({ employer_ein })} />
            )}
          </label>
          {status("employer_ein")}
        </div>
      </div>
      <div className="grid-3">
        {amounts.map(([key, title]) => (
          <div key={key} onFocus={focus(key)}>
            <label className="field">{title} ($)
              <MoneyField value={value[key]} required={key !== "box10_dependent_care_benefits"}
                change={(v) => change({ [key]: v })} />
            </label>
            {status(key, key === "box10_dependent_care_benefits")}
          </div>
        ))}
      </div>
      <section onFocus={focus("box12_items")}>
        <strong>12 · Codes and amounts</strong>
        {status("box12_items", true)}
        {items12.map((item, i) => (
          <div className="w2-item" key={i}>
            <label className="field">Code
              <input type="text" required maxLength={2} pattern="[A-Z]{1,2}" value={item.code}
                onChange={(e) => change({ box12_items: items12.map((x, j) =>
                  i === j ? { ...x, code: e.target.value.toUpperCase() } : x) })} />
            </label>
            <label className="field">Amount ($)
              <MoneyField value={item.amount} change={(amount) => change({
                box12_items: items12.map((x, j) => i === j ? { ...x, amount } : x),
              })} />
            </label>
            <button className="btn" type="button" onClick={() =>
              change({ box12_items: items12.filter((_, j) => i !== j) })}>Remove</button>
          </div>
        ))}
        <button type="button" className="help-toggle" onClick={() =>
          change({ box12_items: [...items12, { code: "", amount: 0 }] })}>+ Add code</button>
      </section>
      <section>
        <strong>13 · Checkboxes</strong>
        {checks.map(([key, label]) => (
          <div key={key} onFocus={focus(key)}>
            <label className="checkbox-row">
              <input type="checkbox" checked={value[key] ?? false}
                onChange={(e) => change({ [key]: e.target.checked })} /> {label}
            </label>
            {status(key, true)}
          </div>
        ))}
      </section>
      <section onFocus={focus("box14_items")}>
        <strong>14 · Other</strong>
        {status("box14_items", true)}
        {items14.map((item, i) => (
          <div className="w2-item" key={i}>
            <label className="field">Label
              <input type="text" required value={item.label} onChange={(e) => change({
                box14_items: items14.map((x, j) => i === j ? { ...x, label: e.target.value } : x),
              })} />
            </label>
            <label className="field">Amount ($)
              <MoneyField value={item.amount} change={(amount) => change({
                box14_items: items14.map((x, j) => i === j ? { ...x, amount } : x),
              })} />
            </label>
            <button className="btn" type="button" onClick={() =>
              change({ box14_items: items14.filter((_, j) => i !== j) })}>Remove</button>
          </div>
        ))}
        <button type="button" className="help-toggle" onClick={() =>
          change({ box14_items: [...items14, { label: "", amount: 0 }] })}>+ Add item</button>
      </section>
      <section onFocus={focus("state_rows")}>
        <strong>15–20 · State and local taxes</strong>
        {status("state_rows", true)}
        {states.map((row, i) => (
          <div className="grid-3 w2-state" key={i}>
            <label className="field">15 · State
              {review ? (
                <input type="text" required pattern="[A-Z]{2}" maxLength={2} value={row.state}
                  onChange={(e) => updateRow(i, { state: e.target.value.toUpperCase() })} />
              ) : (
                <GuardedInput value={row.state} maxLength={2} transform={(s) => s.toUpperCase()}
                  isValid={(s) => /^[A-Z]{2}$/.test(s)} hint="Two-letter state code"
                  onValidChange={(state) => updateRow(i, { state })} />
              )}
            </label>
            <label className="field">15 · Employer state ID
              <input type="text" value={row.employer_state_id ?? ""}
                onChange={(e) => updateRow(i, { employer_state_id: e.target.value })} />
            </label>
            {stateAmounts.map(([key, title], index) => (
              <label key={key} className="field">{title} ($)
                <MoneyField value={row[key]} required={index < 2}
                  change={(v) => updateRow(i, { [key]: v })} />
              </label>
            ))}
            <label className="field">20 · Locality
              <input type="text" value={row.box20_locality_name ?? ""}
                onChange={(e) => updateRow(i, { box20_locality_name: e.target.value })} />
            </label>
            <button className="btn" type="button" onClick={() =>
              change({ state_rows: states.filter((_, j) => i !== j) })}>Remove row</button>
          </div>
        ))}
        <button type="button" className="help-toggle" onClick={() => change({
          state_rows: [...states, { state: review ? "" : "CA", box16_state_wages: 0, box17_state_income_tax: 0 }],
        })}>+ Add state row</button>
      </section>
    </div>
  );
}
