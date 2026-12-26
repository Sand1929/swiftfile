import { useEffect, useState } from "react";
import { dialogs, swiftfileApi } from "../ipc/client";
import type { PortalGuidePayload, ReturnEvaluationSummary } from "../types/swiftfile";

interface ReviewAndFileScreenProps {
  evaluation: ReturnEvaluationSummary | null;
}

export function ReviewAndFileScreen({ evaluation }: ReviewAndFileScreenProps) {
  const [portalJur, setPortalJur] = useState<string>("federal");
  const [guide, setGuide] = useState<PortalGuidePayload | null>(null);
  const [checkedLines, setCheckedLines] = useState<Record<string, boolean>>({});
  const [flattenPdf, setFlattenPdf] = useState<boolean>(true);
  const [exportResult, setExportResult] = useState<string | null>(null);
  const [exportError, setExportError] = useState<string | null>(null);

  useEffect(() => {
    if (!evaluation) return;
    let active = true;
    setGuide(null);
    swiftfileApi
      .portalGuide(portalJur)
      .then((result) => { if (active) setGuide(result); })
      .catch(() => { if (active) setGuide(null); });
    return () => { active = false; };
  }, [portalJur, evaluation]);

  const handleExport = async () => {
    setExportError(null);
    setExportResult(null);
    try {
      const outputDir = await dialogs.pickExportDirectory();
      if (!outputDir) return;
      const res = await swiftfileApi.exportFilingPacket(outputDir, flattenPdf);
      const summary = Object.entries(res)
        .map(([j, info]) => `${j.toUpperCase()}: ${info.combined_pdf_path}`)
        .join(" | ");
      setExportResult(`Exported successfully — ${summary}`);
    } catch (err) {
      setExportError(err instanceof Error ? err.message : String(err));
    }
  };

  if (!evaluation) {
    return <div className="card">Complete your return details to review and export.</div>;
  }

  return (
    <div>
      <div className="card">
        <h2>Pre-Filing Diagnostics</h2>
        {evaluation.diagnostics.length === 0 ? (
          <div className="alert success">No errors or warnings detected. Ready to file!</div>
        ) : (
          evaluation.diagnostics.map((d, i) => (
            <div key={i} className={`alert ${d.severity}`}>
              <strong>
                [{d.jurisdiction.toUpperCase()} — {d.severity.toUpperCase()}]
              </strong>{" "}
              {d.message}
            </div>
          ))
        )}
      </div>

      <div className="card">
        <h2>Export Official Filing Packet (Filled PDFs + Offline Guide)</h2>
        <div className="btn-row">
          <button
            className="btn primary"
            type="button"
            disabled={evaluation.has_blocking_errors}
            onClick={handleExport}
          >
            Choose Folder &amp; Export Filled PDFs…
          </button>
        </div>
        <label className="checkbox-row">
          <input
            type="checkbox"
            checked={flattenPdf}
            onChange={(e) => setFlattenPdf(e.target.checked)}
          />
          Flatten PDF form fields (recommended for printing &amp; archiving)
        </label>
        {exportError && (
          <div className="alert error" style={{ marginTop: "0.75rem" }}>
            {exportError}
          </div>
        )}
        {exportResult && (
          <div className="alert success" style={{ marginTop: "0.75rem" }}>
            {exportResult}
          </div>
        )}
      </div>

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
          <h2>Portal Filing Companion (Copy-Paste Guide)</h2>
          <div className="btn-row">
            <button
              className={`btn ${portalJur === "federal" ? "primary" : ""}`}
              type="button"
              onClick={() => setPortalJur("federal")}
            >
              IRS Free File Fillable Forms
            </button>
            {Object.keys(evaluation.states).map((state) => (
              <button
                key={state}
                className={`btn ${portalJur === state ? "primary" : ""}`}
                type="button"
                onClick={() => setPortalJur(state)}
              >
                {state === "ca" ? "California FTB CalFile" : `${state.toUpperCase()} Filing Guide`}
              </button>
            ))}
          </div>
        </div>

        {guide && (
          <div style={{ marginTop: "0.75rem" }}>
            {guide.notes.map((n, i) => (
              <div key={i} className="alert info">
                {n}
              </div>
            ))}
            {guide.forms.map((form) => (
              <div key={form.form_id} style={{ marginTop: "1rem" }}>
                <h3>
                  {form.title}
                  {form.attachment_sequence_no ? ` (Seq ${form.attachment_sequence_no})` : ""}
                </h3>
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Done</th>
                      <th>Line</th>
                      <th>Description</th>
                      <th>Value</th>
                      <th>Copy</th>
                    </tr>
                  </thead>
                  <tbody>
                    {form.lines.map((item) => (
                      <tr key={item.field_id}>
                        <td>
                          <input
                            type="checkbox"
                            checked={Boolean(checkedLines[item.field_id])}
                            onChange={(e) =>
                              setCheckedLines({
                                ...checkedLines,
                                [item.field_id]: e.target.checked,
                              })
                            }
                          />
                        </td>
                        <td className="mono">{item.line_id ?? "—"}</td>
                        <td>{item.label}</td>
                        <td className="mono" style={{ fontWeight: 600 }}>
                          {item.formatted_value}
                        </td>
                        <td>
                          <button
                            className="btn"
                            type="button"
                            onClick={() => navigator.clipboard.writeText(item.formatted_value)}
                          >
                            Copy
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
