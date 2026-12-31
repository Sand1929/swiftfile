import { useEffect, useState } from "react";
import { dialogs, swiftfileApi } from "../ipc/client";
import type {
  DiagnosticItem,
  JurisdictionInterviewPlan,
  PortalGuidePayload,
  ResolvedTopic,
  ReturnEvaluationSummary,
} from "../types/swiftfile";

interface ReviewAndFileScreenProps {
  evaluation: ReturnEvaluationSummary | null;
  onOpenProfile?: () => void;
  onOpenTopic?: (jur: string, topicId?: string) => void;
}

const PROFILE_DIAG_CODES = new Set([
  "missing_filing_status",
  "missing_address",
  "dependent_born_after_tax_year",
]);

export function ReviewAndFileScreen({
  evaluation,
  onOpenProfile,
  onOpenTopic,
}: ReviewAndFileScreenProps) {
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

  const allPlans: JurisdictionInterviewPlan[] = [
    ...(evaluation.federal.interview_plan ? [evaluation.federal.interview_plan] : []),
    ...Object.keys(evaluation.states)
      .sort()
      .map((st) => evaluation.states[st]?.interview_plan)
      .filter((p): p is JurisdictionInterviewPlan => Boolean(p)),
  ];

  const incompleteEssentials = allPlans.flatMap((p) =>
    p.essentials
      .filter((step) => !step.complete)
      .map((step) => ({ jur: p.jurisdiction, step }))
  );

  const unansweredRequiredForms = allPlans.flatMap((p) =>
    (p.required_unanswered ?? [])
      .map((group) => ({
        jur: p.jurisdiction,
        group,
        unansweredCount: group.items.filter((it) => it.status === "unanswered").length,
      }))
      .filter((entry) => entry.unansweredCount > 0)
  );

  const incompleteStartedTopics: ResolvedTopic[] = allPlans.flatMap((p) =>
    p.topics.filter(
      (t) =>
        t.status === "in_progress" &&
        t.steps.some((st) => st.items.some((it) => it.required && it.status === "unanswered"))
    )
  );

  const recommendedUnstarted: ResolvedTopic[] = allPlans.flatMap((p) =>
    p.topics.filter((t) => t.status === "recommended")
  );

  const INTERVIEW_DIAG_CODES = new Set([
    "missing_required_essential",
    "missing_required_form_input",
  ]);

  const findTopicForDiagnostic = (d: DiagnosticItem): ResolvedTopic | null => {
    if (!d.form_id) return null;
    const plan = allPlans.find((p) => p.jurisdiction === d.jurisdiction);
    if (!plan) return null;
    return plan.topics.find((t) => t.related_form_ids.includes(d.form_id!)) ?? null;
  };

  const hasChecklistReminders =
    incompleteEssentials.length > 0 ||
    unansweredRequiredForms.length > 0 ||
    incompleteStartedTopics.length > 0 ||
    recommendedUnstarted.length > 0;

  return (
    <div>
      {hasChecklistReminders && (
        <div className="card">
          <h2>Interview Checklist Reminders</h2>
          {incompleteEssentials.length > 0 && (
            <div style={{ marginBottom: "0.75rem" }}>
              <div style={{ fontSize: "0.86rem", fontWeight: 600, marginBottom: "0.4rem" }}>
                Unfinished Required Essentials ({incompleteEssentials.length})
              </div>
              {incompleteEssentials.map(({ jur, step }) => (
                <div key={`${jur}.${step.id}`} className="review-checklist-row">
                  <span>
                    <span className="jur-badge" style={{ marginRight: "0.4rem" }}>
                      {jur === "federal" ? "Federal" : jur.toUpperCase()}
                    </span>
                    {step.title}
                  </span>
                  {onOpenTopic && (
                    <button
                      type="button"
                      className="btn"
                      onClick={() => onOpenTopic(jur)}
                    >
                      Answer now →
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}

          {unansweredRequiredForms.length > 0 && (
            <div style={{ marginBottom: "0.75rem" }}>
              <div style={{ fontSize: "0.86rem", fontWeight: 600, marginBottom: "0.4rem" }}>
                Unanswered Required Form Questions ({unansweredRequiredForms.length})
              </div>
              {unansweredRequiredForms.map(({ jur, group, unansweredCount }) => (
                <div key={`${jur}.${group.form_id}`} className="review-checklist-row">
                  <span>
                    <span className="jur-badge" style={{ marginRight: "0.4rem" }}>
                      {jur === "federal" ? "Federal" : jur.toUpperCase()}
                    </span>
                    {group.form_title} ({unansweredCount} remaining)
                  </span>
                  {onOpenTopic && (
                    <button
                      type="button"
                      className="btn"
                      onClick={() => onOpenTopic(jur)}
                    >
                      Answer now →
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}

          {incompleteStartedTopics.length > 0 && (
            <div style={{ marginBottom: recommendedUnstarted.length > 0 ? "0.75rem" : 0 }}>
              <div style={{ fontSize: "0.86rem", fontWeight: 600, marginBottom: "0.4rem" }}>
                Started Topics Missing Required Answers ({incompleteStartedTopics.length})
              </div>
              {incompleteStartedTopics.map((topic) => (
                <div key={`${topic.jurisdiction}.${topic.id}`} className="review-checklist-row">
                  <span>
                    <span className="jur-badge" style={{ marginRight: "0.4rem" }}>
                      {topic.jurisdiction === "federal"
                        ? "Federal"
                        : topic.jurisdiction.toUpperCase()}
                    </span>
                    <strong>{topic.title}</strong>
                  </span>
                  {onOpenTopic && (
                    <button
                      type="button"
                      className="btn"
                      onClick={() => onOpenTopic(topic.jurisdiction, topic.id)}
                    >
                      Finish topic →
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}

          {recommendedUnstarted.length > 0 && (
            <div>
              <div style={{ fontSize: "0.86rem", fontWeight: 600, marginBottom: "0.4rem" }}>
                Recommended Topics Not Reviewed Yet ({recommendedUnstarted.length})
              </div>
              {recommendedUnstarted.map((topic) => (
                <div key={`${topic.jurisdiction}.${topic.id}`} className="review-checklist-row">
                  <div>
                    <span className="jur-badge" style={{ marginRight: "0.4rem" }}>
                      {topic.jurisdiction === "federal"
                        ? "Federal"
                        : topic.jurisdiction.toUpperCase()}
                    </span>
                    <strong>{topic.title}</strong>
                    {topic.recommended_reason && (
                      <div style={{ fontSize: "0.78rem", color: "var(--muted)" }}>
                        {topic.recommended_reason}
                      </div>
                    )}
                  </div>
                  {onOpenTopic && (
                    <button
                      type="button"
                      className="btn"
                      onClick={() => onOpenTopic(topic.jurisdiction, topic.id)}
                    >
                      Review topic →
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      <div className="card">
        <h2>Pre-Filing Diagnostics</h2>
        {evaluation.diagnostics.length === 0 ? (
          <div className="alert success">No errors or warnings detected. Ready to file!</div>
        ) : (
          evaluation.diagnostics.map((d, i) => {
            const matchedTopic = findTopicForDiagnostic(d);
            const isProfileDiag = PROFILE_DIAG_CODES.has(d.code);
            const isInterviewDiag = INTERVIEW_DIAG_CODES.has(d.code);
            return (
              <div key={i} className={`alert ${d.severity} diag-row`}>
                <div>
                  <strong>
                    [{d.jurisdiction.toUpperCase()} — {d.severity.toUpperCase()}]
                  </strong>{" "}
                  {d.message}
                </div>
                {isProfileDiag && onOpenProfile && (
                  <button type="button" className="btn" onClick={onOpenProfile}>
                    Fix in Profile →
                  </button>
                )}
                {!isProfileDiag && isInterviewDiag && onOpenTopic && (
                  <button
                    type="button"
                    className="btn"
                    onClick={() => onOpenTopic(d.jurisdiction)}
                  >
                    Answer now →
                  </button>
                )}
                {!isProfileDiag && !isInterviewDiag && matchedTopic && onOpenTopic && (
                  <button
                    type="button"
                    className="btn"
                    onClick={() => onOpenTopic(matchedTopic.jurisdiction, matchedTopic.id)}
                  >
                    Open {matchedTopic.title} →
                  </button>
                )}
              </div>
            );
          })
        )}
      </div>

      <div className="card">
        <h2>Export Filing Packet (Filled PDFs + Offline Guide)</h2>
        <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
          Review every generated form and calculation before printing, mailing, or transcribing to a
          government filing portal. SwiftFile is independent software and is not affiliated with the
          IRS or any state tax agency.
        </p>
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
