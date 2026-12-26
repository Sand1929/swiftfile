import { useEffect, useRef, useState } from "react";
import { compareLine, money } from "../comparison";
import { dialogs, swiftfileApi } from "../ipc/client";
import type { ComparisonLine, JurisdictionSummary, ReturnEvaluationSummary } from "../types/swiftfile";

type Entries = Record<string, string>;

interface ComparisonScreenProps {
  visible: boolean;
  evaluation: ReturnEvaluationSummary | null;
  failed: boolean;
}

export function ComparisonScreen({ visible, evaluation, failed }: ComparisonScreenProps) {
  const [selected, setSelected] = useState("federal");
  // These drafts live only for the open return, including while editing other screens.
  const [drafts, setDrafts] = useState<Record<string, Entries>>({});
  if (!visible) return null;
  if (!evaluation) {
    return <div className="card">{failed
      ? "Resolve the engine notice before comparing your return."
      : "Calculating your return…"}</div>;
  }

  const active = evaluation.states[selected] ?? evaluation.federal;
  const formId = active.active_return_form_id;
  const key = `${active.tax_year}:${active.jurisdiction}:${formId}`;
  return (
    <div className="comparison">
      <div className="card">
        <h2>Compare your {evaluation.tax_year} filed return</h2>
        <p>
          Compare the main form for each return. Enter amounts or read a matching official PDF.
          Add states in <strong>Profile &amp; Residency</strong>.
        </p>
        <p>
          Filed amounts stay on this device until you open another return or close the app.
          They won’t change your calculations, saved file or filing packet.
        </p>
        {evaluation.has_blocking_errors && (
          <div className="alert warning">
            SwiftFile’s numbers are preliminary. Check the errors in Review &amp; File.
          </div>
        )}
        <div className="btn-row">
          {[evaluation.federal, ...Object.values(evaluation.states)].map(({ jurisdiction }) => (
            <button
              key={jurisdiction}
              type="button"
              className={`btn ${active.jurisdiction === jurisdiction ? "primary" : ""}`}
              aria-pressed={active.jurisdiction === jurisdiction}
              onClick={() => setSelected(jurisdiction)}
            >
              {jurisdiction === "federal" ? "Federal" : jurisdiction.toUpperCase()}
            </button>
          ))}
        </div>
      </div>
      <ComparisonTable
        key={key}
        summary={active}
        entries={drafts[key] ?? {}}
        onChange={(next) => setDrafts((prev) => ({ ...prev, [key]: next }))}
      />
    </div>
  );
}

function ComparisonTable({ summary, entries, onChange }: {
  summary: JurisdictionSummary;
  entries: Entries;
  onChange: (next: Entries) => void;
}) {
  const [lines, setLines] = useState<ComparisonLine[] | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState("all");
  const [editing, setEditing] = useState<string | null>(null);
  const [confirmClear, setConfirmClear] = useState(false);
  const request = useRef(0);
  const formId = summary.active_return_form_id;
  const title = summary.forms_meta.find((f) => f.form_id === formId)?.title;
  const number = formId.split(".").at(-1)?.replace(/^form/, "").toUpperCase();

  useEffect(() => {
    const id = ++request.current;
    setLines(null);
    setError("");
    setBusy(false);
    swiftfileApi.comparisonLines(summary).then((result) => {
      if (id === request.current) setLines(result);
    }).catch(() => {
      if (id === request.current) setError("Unable to load the calculated lines for this return.");
    });
    return () => { request.current++; };
  }, [summary]);

  const rows = (lines ?? []).map((line) => compareLine(line, entries[line.field_id] ?? ""));
  const matches = rows.filter((r) => r.status === "match").length;
  const differences = rows.filter((r) => r.status === "different" || r.status === "missing").length;
  const invalid = rows.filter((r) => r.status === "invalid").length;
  const unchecked = rows.filter(
    (r) => r.status === "empty" && r.output !== null && r.output !== 0n
  ).length;
  const hasEntries = matches + differences + invalid > 0;
  const search = query.trim().toLowerCase();
  const shown = rows.filter(({ line, status, output }) => {
    if (line.field_id === editing) return true;
    if (filter === "review" && (status === "empty" || status === "match")) return false;
    if (filter === "unchecked" && (status !== "empty" || output === null || output === 0n)) return false;
    return !search || line.line_id?.toLowerCase() === search ||
      (!/^\d/.test(search) && line.label.toLowerCase().includes(search));
  });

  const resetView = () => {
    setQuery("");
    setFilter("all");
    setError("");
    setConfirmClear(false);
  };

  const importPdf = async () => {
    const id = request.current;
    setBusy(true);
    setError("");
    try {
      const path = await dialogs.pickFiledReturn();
      if (!path || id !== request.current) return;
      const amounts = await swiftfileApi.readFiledReturn(summary, path);
      if (id !== request.current) return;
      onChange(amounts);
      resetView();
    } catch (err) {
      if (id === request.current) setError(String(err));
    } finally {
      if (id === request.current) setBusy(false);
    }
  };

  return (
    <div className="card">
      <div className="comparison-tools">
        <h3>
          {title && !/\d/.test(title) && number && `Form ${number} · `}
          {title ?? formId}
        </h3>
        {hasEntries ? (
          <div className="btn-row">
            {confirmClear && (
              <button className="btn" type="button" onClick={() => setConfirmClear(false)}>Cancel</button>
            )}
            <button className="btn danger" type="button" onClick={() => {
              if (!confirmClear) return setConfirmClear(true);
              onChange({});
              resetView();
            }}>
              {confirmClear ? "Clear this form?" : "Clear filed amounts"}
            </button>
          </div>
        ) : (
          <button className="btn primary" type="button" disabled={!lines?.length || busy}
            onClick={importPdf}>
            {busy ? "Reading…" : "Read filed PDF…"}
          </button>
        )}
      </div>
      <p>
        Check each amount against your copy. Scans and custom layouts may require manual entry.
        Leave unverified lines empty. Enter 0 to compare a zero.
      </p>
      {error && <div role="alert" className="alert error">{error}</div>}
      {!lines && !error && <p>Loading lines…</p>}
      {lines && (
        <>
          <div className="comparison-tools comparison-filters">
            <strong role="status">
              {matches} matched · {differences} different
              {invalid > 0 && ` · ${invalid} invalid`}
              {unchecked > 0 && ` · ${unchecked} unchecked`}
            </strong>
            <div className="btn-row">
              <input type="text" placeholder="Find line or description" aria-label="Find line or description"
                value={query} onChange={(e) => setQuery(e.target.value)} />
              <select aria-label="Show lines" value={filter} onChange={(e) => setFilter(e.target.value)}>
                <option value="all">All amounts</option>
                <option value="unchecked">Unchecked nonzero ({unchecked})</option>
                <option value="review">Differences &amp; errors</option>
              </select>
            </div>
          </div>
          <p>Difference = SwiftFile minus filed. Use Forms &amp; Line Trace to investigate a line.</p>
          <table className="data-table">
            <thead>
              <tr><th>Line</th><th>Description</th><th>Filed ($)</th><th>SwiftFile</th><th>Difference</th></tr>
            </thead>
            <tbody>
              {shown.map(({ line, entry, status, difference, output }) => (
                <tr key={line.field_id} className={status}>
                  <td><strong>{line.line_id ?? "—"}</strong><small>p. {line.page}</small></td>
                  <td>{line.label}</td>
                  <td>
                    <input
                      type="text"
                      inputMode="decimal"
                      autoComplete="off"
                      aria-label={`Filed amount, page ${line.page}, line ${line.line_id ?? ""}: ${line.label}`}
                      aria-invalid={status === "invalid"}
                      value={entry}
                      disabled={busy}
                      onFocus={() => setEditing(line.field_id)}
                      onBlur={() => setEditing(null)}
                      onChange={(e) => onChange({ ...entries, [line.field_id]: e.target.value })}
                    />
                  </td>
                  <td className="mono">{output === null ? "Blank" : money(output)}</td>
                  <td>{status === "invalid" ? "Use 1,234.56 or −50"
                    : status === "missing" ? "Blank in SwiftFile"
                    : status === "match" ? "Match"
                    : difference !== null ? money(difference, true) : "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {!shown.length && <p>No lines to show. Try another filter or search.</p>}
        </>
      )}
    </div>
  );
}
