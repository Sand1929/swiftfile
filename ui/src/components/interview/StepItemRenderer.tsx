import { useEffect, useState } from "react";
import type { ResolvedStepItem, TaxReturnInput } from "../../types/swiftfile";
import { InlineDocEditor } from "../docEditors/InlineDocEditor";

interface StepItemRendererProps {
  jurisdiction: string;
  item: ResolvedStepItem;
  model: TaxReturnInput;
  onChange: (next: TaxReturnInput) => void;
  defaultShowHelp?: boolean;
}

function DraftNumberInput({
  value,
  integerOnly,
  placeholder,
  onCommit,
}: {
  value: unknown;
  integerOnly?: boolean;
  placeholder?: string;
  onCommit: (next: number | null) => void;
}) {
  const formatVal = (v: unknown) =>
    typeof v === "number" && !Number.isNaN(v) ? String(v) : "";

  const [focused, setFocused] = useState(false);
  const [draft, setDraft] = useState(() => formatVal(value));

  useEffect(() => {
    if (!focused) setDraft(formatVal(value));
  }, [value, focused]);

  return (
    <input
      type="text"
      inputMode={integerOnly ? "numeric" : "decimal"}
      placeholder={placeholder ?? (integerOnly ? "0" : "0.00")}
      value={focused ? draft : formatVal(value)}
      onFocus={() => {
        setFocused(true);
        setDraft(formatVal(value));
      }}
      onChange={(e) => {
        const raw = e.target.value;
        setDraft(raw);
        const trimmed = raw.replace(/,/g, "").trim();
        if (trimmed === "") {
          onCommit(null);
          return;
        }
        const parsed = integerOnly ? Number.parseInt(trimmed, 10) : Number.parseFloat(trimmed);
        if (!Number.isNaN(parsed)) {
          onCommit(parsed);
        }
      }}
      onBlur={() => {
        setFocused(false);
        setDraft(formatVal(value));
      }}
    />
  );
}

export function StepItemRenderer({
  jurisdiction,
  item,
  model,
  onChange,
  defaultShowHelp = false,
}: StepItemRendererProps) {
  const [showHelp, setShowHelp] = useState(defaultShowHelp);

  if (item.kind === "callout") {
    const cls = item.tone === "warning" ? "warning" : item.tone === "tip" ? "success" : "info";
    return (
      <div className={`alert ${cls}`} style={{ marginTop: "0.65rem" }}>
        <strong>{item.title}</strong>
        {item.body && <div style={{ marginTop: "0.2rem" }}>{item.body}</div>}
      </div>
    );
  }

  if (item.kind === "doc_editor" && item.doc) {
    return (
      <div className="question-row">
        <InlineDocEditor
          doc={item.doc}
          title={item.title}
          helpText={item.help_text}
          allowPdfImport={item.allow_pdf_import}
          model={model}
          onChange={onChange}
        />
      </div>
    );
  }

  const id = item.id ?? "";
  const scopedKey = `${jurisdiction}.${id}`;
  const storage = item.storage ?? "manual_facts";

  // Read live value from model first so local edits feel instantaneous before 450ms eval settles
  const liveValue = (() => {
    if (storage === "interview_answers") {
      if (scopedKey in (model.interview_answers ?? {})) return model.interview_answers[scopedKey];
      return item.value;
    }
    if (storage === "manual_choices") {
      if (scopedKey in model.manual_choices) return model.manual_choices[scopedKey];
      return item.value ?? "";
    }
    if (storage === "elections") {
      if (scopedKey in model.elections) return model.elections[scopedKey];
      if (id in model.elections) return model.elections[id];
      return item.value;
    }
    if (scopedKey in model.manual_facts) return model.manual_facts[scopedKey];
    return item.value;
  })();

  const setValue = (nextVal: unknown) => {
    if (storage === "interview_answers") {
      onChange({
        ...model,
        interview_answers: { ...(model.interview_answers ?? {}), [scopedKey]: nextVal },
      });
      return;
    }
    if (storage === "manual_choices") {
      const nextChoices = { ...model.manual_choices };
      if (!nextVal) {
        delete nextChoices[scopedKey];
      } else {
        nextChoices[scopedKey] = String(nextVal);
      }
      onChange({ ...model, manual_choices: nextChoices });
      return;
    }
    if (storage === "elections") {
      onChange({
        ...model,
        elections: { ...model.elections, [scopedKey]: Boolean(nextVal) },
      });
      return;
    }
    const nextFacts = { ...model.manual_facts };
    if (nextVal === null || nextVal === undefined) {
      delete nextFacts[scopedKey];
    } else {
      nextFacts[scopedKey] = nextVal;
    }
    onChange({ ...model, manual_facts: nextFacts });
  };

  const options = item.options ?? [];
  const optionLabel = (opt: string) =>
    item.option_labels?.[opt] ?? opt.replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());

  const hasDetails = Boolean(item.help_text || item.where_to_find);
  const control = item.control ?? "text";

  return (
    <div className="question-row">
      <div className="question-header-line">
        <span className="question-title">
          {item.question || id}
          {item.required && <span className="required-star"> *</span>}
        </span>
        {item.status === "auto_filled" && (
          <>
            <span className="autofill-badge">
              Auto-filled{item.auto_filled_source ? ` from ${item.auto_filled_source}` : ""}
            </span>
            {item.confirm_auto_filled && (
              <button
                type="button"
                className="autofill-confirm-btn"
                onClick={() => setValue(liveValue)}
              >
                Looks right ✓
              </button>
            )}
          </>
        )}
        {item.status === "answered" && item.confirm_auto_filled && (
          <span className="confirmed-badge">Confirmed ✓</span>
        )}
        {hasDetails && (
          <button
            type="button"
            className="help-toggle"
            onClick={() => setShowHelp((prev) => !prev)}
          >
            {showHelp ? "Hide details" : "Learn more"}
          </button>
        )}
      </div>

      {showHelp && hasDetails && (
        <div className="question-help">
          {item.help_text && <div>{item.help_text}</div>}
          {item.where_to_find && (
            <div style={{ marginTop: item.help_text ? "0.35rem" : 0 }}>
              <strong>Where to find this:</strong> {item.where_to_find}
            </div>
          )}
        </div>
      )}

      <div style={{ marginTop: "0.45rem", maxWidth: control === "multi_select" || control === "radio_pills" ? 640 : 420 }}>
        {control === "yes_no_pills" && (storage === "manual_choices" || options.length > 0) ? (
          <div className="pill-group">
            {(options.length > 0 ? options : ["no", "yes"]).map((opt) => (
              <button
                key={opt}
                type="button"
                className={`pill-btn ${liveValue === opt ? "selected" : ""}`}
                onClick={() => setValue(opt)}
              >
                {optionLabel(opt)}
              </button>
            ))}
          </div>
        ) : control === "yes_no_pills" ? (
          <div className="pill-group">
            <button
              type="button"
              className={`pill-btn ${liveValue === true ? "selected" : ""}`}
              onClick={() => setValue(true)}
            >
              Yes
            </button>
            <button
              type="button"
              className={`pill-btn ${liveValue === false ? "selected" : ""}`}
              onClick={() => setValue(false)}
            >
              No
            </button>
          </div>
        ) : control === "radio_pills" && options.length > 0 ? (
          <div className="pill-group">
            {options.map((opt) => (
              <button
                key={opt}
                type="button"
                className={`pill-btn ${liveValue === opt ? "selected" : ""}`}
                onClick={() => setValue(opt)}
              >
                {optionLabel(opt)}
              </button>
            ))}
          </div>
        ) : control === "multi_select" && options.length > 0 ? (
          <div className="pill-group">
            {options.map((opt) => {
              const selectedArr = Array.isArray(liveValue) ? (liveValue as string[]) : [];
              const isSelected = selectedArr.includes(opt);
              return (
                <button
                  key={opt}
                  type="button"
                  className={`pill-btn ${isSelected ? "selected" : ""}`}
                  onClick={() => {
                    if (opt === "none") {
                      setValue(isSelected ? [] : ["none"]);
                      return;
                    }
                    const withoutNone = selectedArr.filter((x) => x !== "none");
                    const next = isSelected
                      ? withoutNone.filter((x) => x !== opt)
                      : [...withoutNone, opt];
                    setValue(next);
                  }}
                >
                  {isSelected ? "✓ " : ""}
                  {optionLabel(opt)}
                </button>
              );
            })}
          </div>
        ) : control === "select" && options.length > 0 ? (
          <select
            value={typeof liveValue === "string" ? liveValue : ""}
            onChange={(e) => setValue(e.target.value)}
          >
            <option value="">— Select —</option>
            {options.map((opt) => (
              <option key={opt} value={opt}>
                {optionLabel(opt)}
              </option>
            ))}
          </select>
        ) : control === "checkbox" || item.value_type === "boolean" || storage === "elections" ? (
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={Boolean(liveValue)}
              onChange={(e) => setValue(e.target.checked)}
            />
            Yes
          </label>
        ) : control === "money" || item.value_type === "money" ? (
          <div className="money-input-wrap">
            <span className="money-prefix">$</span>
            <DraftNumberInput
              value={liveValue}
              placeholder={item.placeholder ?? "0.00"}
              onCommit={(v) => setValue(v)}
            />
          </div>
        ) : control === "whole_number" || item.value_type === "whole_number" ? (
          <DraftNumberInput
            value={liveValue}
            integerOnly
            placeholder={item.placeholder ?? "0"}
            onCommit={(v) => setValue(v)}
          />
        ) : control === "date" || item.value_type === "date" ? (
          <input
            type="date"
            value={typeof liveValue === "string" ? liveValue : ""}
            onChange={(e) => setValue(e.target.value || null)}
          />
        ) : (
          <input
            type="text"
            placeholder={item.placeholder ?? "Enter value"}
            value={typeof liveValue === "string" ? liveValue : ""}
            onChange={(e) => setValue(e.target.value || null)}
          />
        )}
      </div>
    </div>
  );
}
