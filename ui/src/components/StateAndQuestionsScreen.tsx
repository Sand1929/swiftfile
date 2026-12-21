import { useState } from "react";
import type {
  ReturnEvaluationSummary,
  TaxReturnInput,
  UnansweredPrompt,
} from "../types/swiftfile";

interface StateAndQuestionsScreenProps {
  model: TaxReturnInput;
  evaluation: ReturnEvaluationSummary | null;
  onChange: (next: TaxReturnInput) => void;
}

export function StateAndQuestionsScreen({
  model,
  evaluation,
  onChange,
}: StateAndQuestionsScreenProps) {
  const [filter, setFilter] = useState("");
  const [selectedJur, setSelectedJur] = useState<"federal" | "ca">("ca");

  const hasCa = Boolean(evaluation?.states.ca);
  const caHealthCoverage = Boolean(model.manual_facts["ca.had_full_year_health_care_coverage"]);

  const setScopedFact = (jur: string, id: string, value: unknown) => {
    const key = `${jur}.${id}`;
    onChange({
      ...model,
      manual_facts: { ...model.manual_facts, [key]: value },
    });
  };

  const setScopedChoice = (jur: string, id: string, value: string) => {
    const key = `${jur}.${id}`;
    onChange({
      ...model,
      manual_choices: { ...model.manual_choices, [key]: value },
    });
  };

  const activeJurisdiction =
    selectedJur === "ca" && evaluation?.states.ca ? evaluation.states.ca : evaluation?.federal;

  const prompts: UnansweredPrompt[] = (activeJurisdiction?.unanswered_prompts ?? []).filter(
    (p) =>
      !filter.trim() ||
      p.label.toLowerCase().includes(filter.toLowerCase()) ||
      p.id.toLowerCase().includes(filter.toLowerCase())
  );

  return (
    <div>
      {hasCa && (
        <div className="card">
          <h2>California-Specific Questions</h2>
          <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
            Your household info and Federal AGI are automatically bridged from Form 1040. Confirm
            California-specific items below:
          </p>
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={caHealthCoverage}
              onChange={(e) =>
                setScopedFact("ca", "had_full_year_health_care_coverage", e.target.checked)
              }
            />
            <strong>
              My household had full-year minimum essential health care coverage (Form 540 Line 92)
            </strong>
          </label>
        </div>
      )}

      <div className="card">
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: "0.5rem",
          }}
        >
          <h2>Additional Form Questions (Schema-Driven)</h2>
          <div className="btn-row">
            <button
              className={`btn ${selectedJur === "federal" ? "primary" : ""}`}
              type="button"
              onClick={() => setSelectedJur("federal")}
            >
              Federal ({evaluation?.federal.unanswered_prompts.length ?? 0})
            </button>
            {hasCa && (
              <button
                className={`btn ${selectedJur === "ca" ? "primary" : ""}`}
                type="button"
                onClick={() => setSelectedJur("ca")}
              >
                California ({evaluation?.states.ca?.unanswered_prompts.length ?? 0})
              </button>
            )}
          </div>
        </div>

        <p style={{ color: "var(--muted)", fontSize: "0.86rem" }}>
          Generated directly from active TaxPack rules and <code>registry.json</code>. Leave
          inapplicable items blank.
        </p>

        <input
          type="text"
          style={{ width: "100%", marginBottom: "0.9rem" }}
          placeholder="Search additional questions (e.g., estimated, renter, IRA, crypto)…"
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
        />

        <div style={{ display: "flex", flexDirection: "column", gap: "0.75rem" }}>
          {prompts.slice(0, 30).map((p) => {
            const jur = activeJurisdiction?.jurisdiction ?? "federal";
            const factKey = `${jur}.${p.id}`;
            const curFact = model.manual_facts[factKey];
            const curChoice = model.manual_choices[factKey] ?? "";

            return (
              <div
                key={p.id}
                style={{
                  borderBottom: "1px solid var(--border)",
                  paddingBottom: "0.65rem",
                }}
              >
                <div style={{ fontWeight: 500, fontSize: "0.9rem" }}>{p.label}</div>
                <div style={{ fontSize: "0.76rem", color: "var(--muted)" }}>
                  <span className="mono">{p.id}</span>
                  {p.form_ids.length > 0 && ` • ${p.form_ids.join(", ")}`}
                </div>
                {p.description && (
                  <div style={{ fontSize: "0.8rem", color: "var(--muted)", marginTop: "0.2rem" }}>
                    {p.description}
                  </div>
                )}

                <div style={{ marginTop: "0.4rem", maxWidth: 340 }}>
                  {p.kind === "choice" && p.options.length > 0 ? (
                    <select
                      value={curChoice}
                      onChange={(e) => setScopedChoice(jur, p.id, e.target.value)}
                    >
                      <option value="">— Select —</option>
                      {p.options.map((opt) => (
                        <option key={opt} value={opt}>
                          {opt}
                        </option>
                      ))}
                    </select>
                  ) : p.value_type === "boolean" || p.kind === "election" ? (
                    <label className="checkbox-row">
                      <input
                        type="checkbox"
                        checked={Boolean(curFact)}
                        onChange={(e) => setScopedFact(jur, p.id, e.target.checked)}
                      />
                      Yes
                    </label>
                  ) : p.value_type === "money" ? (
                    <input
                      type="number"
                      step="0.01"
                      placeholder="Amount ($)"
                      value={typeof curFact === "number" ? String(curFact) : ""}
                      onChange={(e) => {
                        const v = e.target.value.trim();
                        setScopedFact(jur, p.id, v === "" ? null : Number(v));
                      }}
                    />
                  ) : (
                    <input
                      type="text"
                      placeholder={`Enter ${p.value_type}`}
                      value={typeof curFact === "string" ? curFact : ""}
                      onChange={(e) => setScopedFact(jur, p.id, e.target.value || null)}
                    />
                  )}
                </div>
              </div>
            );
          })}
          {prompts.length > 30 && (
            <div style={{ fontSize: "0.82rem", color: "var(--muted)" }}>
              Showing first 30 of {prompts.length} unanswered prompts. Use search to narrow down.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
