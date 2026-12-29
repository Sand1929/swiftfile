import { useEffect, useState } from "react";
import { swiftfileApi } from "../ipc/client";
import type {
  FieldExplanation,
  FormDetailResult,
  ReturnEvaluationSummary,
  TaxReturnInput,
} from "../types/swiftfile";

interface FormsInspectorScreenProps {
  model: TaxReturnInput;
  evaluation: ReturnEvaluationSummary | null;
  onChange: (next: TaxReturnInput) => void;
}

export function FormsInspectorScreen({
  model,
  evaluation,
  onChange,
}: FormsInspectorScreenProps) {
  const [selectedJur, setSelectedJur] = useState<string>("federal");
  const [selectedFormId, setSelectedFormId] = useState<string>("");
  const [formDetail, setFormDetail] = useState<FormDetailResult | null>(null);
  const [explanation, setExplanation] = useState<FieldExplanation | null>(null);
  const [pdfDataUrl, setPdfDataUrl] = useState<string | null>(null);
  const [showPdf, setShowPdf] = useState(false);
  const [scheduleSearch, setScheduleSearch] = useState("");

  const jurSummary =
    selectedJur === "federal" ? evaluation?.federal : evaluation?.states[selectedJur];
  const formsMeta = jurSummary?.forms_meta ?? [];

  useEffect(() => {
    if (formsMeta.length > 0 && !formsMeta.some((f) => f.form_id === selectedFormId)) {
      setSelectedFormId(formsMeta[0].form_id);
    }
  }, [selectedJur, evaluation, formsMeta, selectedFormId]);

  useEffect(() => {
    if (!selectedFormId || !evaluation) return;
    setExplanation(null);
    setPdfDataUrl(null);
    swiftfileApi
      .getForm(selectedJur, selectedFormId)
      .then(setFormDetail)
      .catch(() => setFormDetail(null));
  }, [selectedJur, selectedFormId, evaluation]);

  const handleExplain = async (fieldId: string) => {
    const trace = await swiftfileApi.explainField(selectedJur, fieldId);
    setExplanation(trace);
  };

  const handleLoadPdfPreview = async () => {
    if (!selectedFormId) return;
    setShowPdf(true);
    const res = await swiftfileApi.previewPdf(selectedJur, selectedFormId);
    setPdfDataUrl(`data:application/pdf;base64,${res.pdf_base64}`);
  };

  if (!evaluation) {
    return <div className="card">Run a return evaluation first to inspect populated forms.</div>;
  }

  return (
    <div>
      <div className="card">
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: "0.6rem",
          }}
        >
          <div className="btn-row">
            <button
              className={`btn ${selectedJur === "federal" ? "primary" : ""}`}
              type="button"
              onClick={() => setSelectedJur("federal")}
            >
              Federal ({evaluation.federal.active_form_ids.length})
            </button>
            {Object.keys(evaluation.states).map((st) => (
              <button
                key={st}
                className={`btn ${selectedJur === st ? "primary" : ""}`}
                type="button"
                onClick={() => setSelectedJur(st)}
              >
                {st.toUpperCase()} ({evaluation.states[st].active_form_ids.length})
              </button>
            ))}
          </div>

          <div className="btn-row">
            <select
              value={selectedFormId}
              onChange={(e) => setSelectedFormId(e.target.value)}
            >
              {formsMeta.map((f) => (
                <option key={f.form_id} value={f.form_id}>
                  {f.title} ({f.populated_count} fields)
                </option>
              ))}
            </select>
            <button
              className="btn"
              type="button"
              onClick={() => (showPdf ? setShowPdf(false) : handleLoadPdfPreview())}
            >
              {showPdf ? "Show Line Table" : "Preview Filled PDF"}
            </button>
          </div>
        </div>
      </div>

      {showPdf ? (
        <div className="card">
          <h3>Filled Official PDF Preview — {formDetail?.title}</h3>
          {pdfDataUrl ? (
            <iframe className="pdf-frame" src={pdfDataUrl} title="Filled PDF Preview" />
          ) : (
            <p>Rendering filled AcroForm PDF locally…</p>
          )}
        </div>
      ) : (
        <div className="split-inspector">
          <div className="card">
            <h3>{formDetail?.title ?? "Form"}</h3>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Line</th>
                  <th>Field Label</th>
                  <th>Value</th>
                  <th>Trace</th>
                </tr>
              </thead>
              <tbody>
                {(formDetail?.lines ?? []).map((line) => (
                  <tr key={line.field_id}>
                    <td className="mono">{line.line_id ?? "—"}</td>
                    <td>{line.label}</td>
                    <td className="mono" style={{ fontWeight: 600 }}>
                      {line.formatted_value}
                    </td>
                    <td>
                      <button
                        className="btn"
                        type="button"
                        onClick={() => handleExplain(line.field_id)}
                      >
                        Explain
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <aside className="trace-drawer">
            <h3 style={{ marginTop: 0 }}>Explain This Line</h3>
            {!explanation ? (
              <p style={{ color: "var(--muted)", fontSize: "0.86rem" }}>
                Click <strong>Explain</strong> on any line to view its source W-2/1099 boxes,
                upstream form lines, lookup table hits, and official IRS/FTB instruction quotes.
              </p>
            ) : (
              <div>
                <div style={{ fontWeight: 600 }}>
                  {explanation.line_id ? `Line ${explanation.line_id}: ` : ""}
                  {explanation.label}
                </div>
                <div style={{ fontSize: "0.78rem", color: "var(--muted)", marginBottom: "0.6rem" }}>
                  <span className="mono">{explanation.field_id}</span> ({explanation.mode})
                </div>

                {explanation.source_contributions.length > 0 && (
                  <div style={{ marginBottom: "0.75rem" }}>
                    <strong>Source Documents</strong>
                    <ul style={{ paddingLeft: "1.1rem", margin: "0.3rem 0", fontSize: "0.84rem" }}>
                      {explanation.source_contributions.map((c, i) => (
                        <li key={i}>
                          {c.label}
                          {c.amount_cents !== null && (
                            <span className="mono">
                              {" "}
                              (${(c.amount_cents / 100).toLocaleString()})
                            </span>
                          )}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                {explanation.table_lookups.length > 0 && (
                  <div style={{ marginBottom: "0.75rem" }}>
                    <strong>Lookup Tables Used</strong>
                    {explanation.table_lookups.map((t, i) => (
                      <div key={i} className="evidence-quote mono">
                        {t.table_id} → {JSON.stringify(t.result)}
                      </div>
                    ))}
                  </div>
                )}

                {explanation.upstream_fields.length > 0 && (
                  <div style={{ marginBottom: "0.75rem", fontSize: "0.82rem" }}>
                    <strong>Upstream Fields ({explanation.upstream_fields.length})</strong>
                    <div className="mono" style={{ color: "var(--muted)", marginTop: "0.2rem" }}>
                      {explanation.upstream_fields.join(", ")}
                    </div>
                  </div>
                )}

                {explanation.evidence.length > 0 && (
                  <div>
                    <strong>Official Form / Instruction Citations</strong>
                    {explanation.evidence.map((e, i) => (
                      <div key={i} className="evidence-quote">
                        <div style={{ fontSize: "0.72rem", color: "var(--muted)" }}>
                          {e.kind.toUpperCase()}
                          {e.source_id ? ` — ${e.source_id}` : ""}
                        </div>
                        {e.quote}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </aside>
        </div>
      )}

      <details className="drawer" style={{ marginTop: "1rem" }}>
        <summary>
          Advanced: Manually add or override {selectedJur.toUpperCase()} schedules (
          {(jurSummary?.schedules_meta ?? []).length})
        </summary>
        <p style={{ fontSize: "0.82rem", color: "var(--muted)", margin: "0.5rem 0" }}>
          SwiftFile automatically activates required schedules from your interview answers. Use this
          only if you explicitly need to force-include an optional or uncommon schedule.
        </p>
        <input
          type="text"
          style={{ width: "100%", marginBottom: "0.6rem" }}
          placeholder="Filter schedules (e.g., Schedule E, Form 8606, Form 3853)…"
          value={scheduleSearch}
          onChange={(e) => setScheduleSearch(e.target.value)}
        />
        <div className="grid-2" style={{ maxHeight: 200, overflowY: "auto" }}>
          {(jurSummary?.schedules_meta ?? [])
            .filter(
              (s) =>
                !scheduleSearch.trim() ||
                s.title.toLowerCase().includes(scheduleSearch.toLowerCase()) ||
                s.form_id.toLowerCase().includes(scheduleSearch.toLowerCase())
            )
            .map((sched) => {
              const enabledSet = new Set(model.enabled_schedules ?? []);
              const isRequired = sched.outcome === "required";
              const isChecked = isRequired || enabledSet.has(sched.form_id);
              return (
                <label
                  key={sched.form_id}
                  className="checkbox-row"
                  style={{
                    marginTop: 0,
                    padding: "0.38rem 0.55rem",
                    border: "1px solid var(--border)",
                    borderRadius: 6,
                  }}
                >
                  <input
                    type="checkbox"
                    checked={isChecked}
                    disabled={isRequired}
                    onChange={(e) => {
                      const next = new Set(model.enabled_schedules ?? []);
                      if (e.target.checked) next.add(sched.form_id);
                      else next.delete(sched.form_id);
                      onChange({ ...model, enabled_schedules: Array.from(next).sort() });
                    }}
                  />
                  <span style={{ fontSize: "0.82rem" }}>
                    {sched.title} {isRequired ? "(Required)" : ""}
                  </span>
                </label>
              );
            })}
        </div>
      </details>
    </div>
  );
}
