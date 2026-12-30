import { useEffect, useMemo, useState } from "react";
import type {
  JurisdictionInterviewPlan,
  ResolvedTopic,
  ReturnEvaluationSummary,
  TaxReturnInput,
  TopicStatus,
} from "../../types/swiftfile";
import { StepItemRenderer } from "./StepItemRenderer";

export interface TopicDeepLink {
  jur: string;
  topicId?: string; // omitted -> jump to essentials / hub
}

interface InterviewScreenProps {
  model: TaxReturnInput;
  evaluation: ReturnEvaluationSummary | null;
  isStale?: boolean;
  deepLink?: TopicDeepLink | null;
  onClearDeepLink?: () => void;
  onChange: (next: TaxReturnInput) => void;
  onContinueToReview: () => void;
}

type ViewMode =
  | { kind: "hub" }
  | { kind: "topic"; jur: string; topicId: string; stepIdx: number }
  | { kind: "guided_essentials" }
  | { kind: "guided_checklist"; selectedKeys: string[] }
  | {
      kind: "guided_queue";
      phase: "recommended" | "selected";
      queue: { jur: string; topicId: string }[];
      topicIdx: number;
      stepIdx: number;
    }
  | { kind: "guided_done" };

function jurLabel(jur: string): string {
  return jur === "federal" ? "Federal" : jur.toUpperCase();
}

function statusPillLabel(status: ResolvedTopic["status"]): string | null {
  if (status === "completed") return "Done ✓";
  if (status === "in_progress") return "In Progress";
  if (status === "recommended") return "Recommended";
  if (status === "skipped") return "Skipped";
  return null;
}

export function InterviewScreen({
  model,
  evaluation,
  isStale = false,
  deepLink = null,
  onClearDeepLink,
  onChange,
  onContinueToReview,
}: InterviewScreenProps) {
  const [mode, setMode] = useState<ViewMode>({ kind: "hub" });
  const [activeJurTab, setActiveJurTab] = useState<string>("federal");
  const [search, setSearch] = useState("");

  useEffect(() => {
    if (!deepLink) return;
    setActiveJurTab(deepLink.jur);
    if (deepLink.topicId) {
      setMode({ kind: "topic", jur: deepLink.jur, topicId: deepLink.topicId, stepIdx: 0 });
    } else {
      setMode({ kind: "hub" });
    }
    onClearDeepLink?.();
  }, [deepLink, onClearDeepLink]);

  const plans = useMemo<JurisdictionInterviewPlan[]>(() => {
    if (!evaluation) return [];
    const list: JurisdictionInterviewPlan[] = [];
    if (evaluation.federal.interview_plan) {
      list.push(evaluation.federal.interview_plan);
    }
    for (const st of Object.keys(evaluation.states).sort()) {
      const p = evaluation.states[st]?.interview_plan;
      if (p) list.push(p);
    }
    return list;
  }, [evaluation]);

  const allTopics = useMemo<ResolvedTopic[]>(
    () => plans.flatMap((p) => p.topics),
    [plans]
  );

  const findTopic = (jur: string, topicId: string): ResolvedTopic | undefined =>
    allTopics.find((t) => t.jurisdiction === jur && t.id === topicId);

  const setTopicState = (jur: string, topicId: string, state: TopicStatus) => {
    onChange({
      ...model,
      topic_states: { ...(model.topic_states ?? {}), [`${jur}.${topicId}`]: state },
    });
  };

  if (!evaluation || plans.length === 0) {
    return (
      <div className="card">
        <h2>Deductions, Credits &amp; Questions</h2>
        <p style={{ color: "var(--muted)" }}>Loading your personalized interview plan…</p>
      </div>
    );
  }

  const effectiveJurTab = plans.some((p) => p.jurisdiction === activeJurTab)
    ? activeJurTab
    : "federal";
  const currentTabPlan = plans.find((p) => p.jurisdiction === effectiveJurTab) ?? plans[0];

  const recommendedTopics = allTopics.filter((t) => t.status === "recommended");
  const allEssentials = plans.flatMap((p) =>
    p.essentials.map((step) => ({ jur: p.jurisdiction, step }))
  );
  const allRequiredFormGroups = plans.flatMap((p) =>
    (p.required_unanswered ?? []).map((group) => ({ jur: p.jurisdiction, group }))
  );
  const allRemaining = plans.flatMap((p) =>
    p.remaining_unanswered.map((group) => ({ jur: p.jurisdiction, group }))
  );

  const startGuidedMode = () => {
    setMode({ kind: "guided_essentials" });
  };

  const advanceAfterEssentials = () => {
    if (recommendedTopics.length > 0) {
      setMode({
        kind: "guided_queue",
        phase: "recommended",
        queue: recommendedTopics.map((t) => ({ jur: t.jurisdiction, topicId: t.id })),
        topicIdx: 0,
        stepIdx: 0,
      });
    } else {
      setMode({ kind: "guided_checklist", selectedKeys: [] });
    }
  };

  // --- MODE: FOCUSED TOPIC WALKTHROUGH (SPOKE OR GUIDED QUEUE) -------------
  if (mode.kind === "topic" || mode.kind === "guided_queue") {
    const isGuided = mode.kind === "guided_queue";
    const ref = isGuided ? mode.queue[mode.topicIdx] : { jur: mode.jur, topicId: mode.topicId };
    const topic = ref ? findTopic(ref.jur, ref.topicId) : undefined;

    if (!topic) {
      setMode({ kind: "hub" });
      return null;
    }

    const stepCount = topic.steps.length;
    const clampedIdx = Math.min(mode.stepIdx, Math.max(0, stepCount - 1));
    const currentStep = topic.steps[clampedIdx];

    const moveToNextTopicOrFinish = (markStatus?: TopicStatus) => {
      if (markStatus) {
        setTopicState(topic.jurisdiction, topic.id, markStatus);
      }
      if (!isGuided) {
        setMode({ kind: "hub" });
        return;
      }
      if (mode.topicIdx + 1 < mode.queue.length) {
        setMode({
          ...mode,
          topicIdx: mode.topicIdx + 1,
          stepIdx: 0,
        });
      } else if (mode.phase === "recommended") {
        setMode({ kind: "guided_checklist", selectedKeys: [] });
      } else {
        setMode({ kind: "guided_done" });
      }
    };

    const handleBack = () => {
      if (clampedIdx > 0) {
        setMode({ ...mode, stepIdx: clampedIdx - 1 });
        return;
      }
      if (!isGuided) {
        setMode({ kind: "hub" });
        return;
      }
      if (mode.topicIdx > 0) {
        const prevRef = mode.queue[mode.topicIdx - 1];
        const prevTopic = findTopic(prevRef.jur, prevRef.topicId);
        setMode({
          ...mode,
          topicIdx: mode.topicIdx - 1,
          stepIdx: Math.max(0, (prevTopic?.steps.length ?? 1) - 1),
        });
      } else if (mode.phase === "recommended") {
        setMode({ kind: "guided_essentials" });
      } else {
        setMode({
          kind: "guided_checklist",
          selectedKeys: mode.queue.map((q) => `${q.jur}.${q.topicId}`),
        });
      }
    };

    const handleContinue = () => {
      if (clampedIdx + 1 < stepCount) {
        setMode({ ...mode, stepIdx: clampedIdx + 1 });
      } else {
        moveToNextTopicOrFinish("completed");
      }
    };

    return (
      <div>
        <div className="wizard-topbar">
          <button
            className="btn"
            type="button"
            onClick={() => setMode({ kind: "hub" })}
          >
            ← Back to all topics
          </button>
          <div className="wizard-meta">
            <span className="jur-badge">{jurLabel(topic.jurisdiction)}</span>
            {isGuided && (
              <span className="step-counter">
                Guided {mode.phase === "recommended" ? "Recommended" : "Selected"} · Topic{" "}
                {mode.topicIdx + 1} of {mode.queue.length}
              </span>
            )}
            <span className="step-counter">
              Step {clampedIdx + 1} of {stepCount}
            </span>
          </div>
        </div>

        <div className="card">
          <div className="wizard-header">
            <div>
              <h2 style={{ marginBottom: "0.25rem" }}>{topic.title}</h2>
              {topic.description && (
                <p style={{ margin: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
                  {topic.description}
                </p>
              )}
            </div>
            {topic.summary_metrics.length > 0 && (
              <div className="summary-metrics-row">
                {topic.summary_metrics.map((m) => (
                  <span key={m.label} className="metric-pill">
                    {m.label}: <strong>{m.formatted_value}</strong>
                  </span>
                ))}
              </div>
            )}
          </div>

          {topic.recommended_reason && (
            <div className="alert info" style={{ marginTop: "0.85rem" }}>
              <strong>Why we suggested this:</strong> {topic.recommended_reason}
            </div>
          )}

          <div className="step-container">
            <h3 style={{ marginBottom: currentStep.subtitle ? "0.2rem" : "0.6rem" }}>
              {currentStep.title}
            </h3>
            {currentStep.subtitle && (
              <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
                {currentStep.subtitle}
              </p>
            )}

            {currentStep.items.map((item, idx) => (
              <StepItemRenderer
                key={item.id ?? `${item.kind}_${item.doc ?? idx}`}
                jurisdiction={topic.jurisdiction}
                item={item}
                model={model}
                onChange={onChange}
              />
            ))}
          </div>

          <div className="wizard-footer">
            <div className="btn-row">
              <button className="btn" type="button" onClick={handleBack}>
                ← Back
              </button>
              <button
                className="btn"
                type="button"
                onClick={() => moveToNextTopicOrFinish("skipped")}
              >
                Doesn&apos;t apply (Skip)
              </button>
            </div>
            <button
              className="btn primary"
              type="button"
              disabled={isStale}
              onClick={handleContinue}
            >
              {isStale
                ? "Updating…"
                : clampedIdx + 1 < stepCount
                  ? "Continue →"
                  : isGuided
                    ? "Save & Next Topic →"
                    : "Mark Done & Return ✓"}
            </button>
          </div>
        </div>
      </div>
    );
  }

  // --- MODE: GUIDED ESSENTIALS ---------------------------------------------
  if (mode.kind === "guided_essentials") {
    return (
      <div>
        <div className="wizard-topbar">
          <button className="btn" type="button" onClick={() => setMode({ kind: "hub" })}>
            ← Exit Guided Mode
          </button>
          <span className="step-counter">Guided Walkthrough · Part 1: Quick Essentials</span>
        </div>

        <div className="card">
          <h2>Quick Essentials for Your {model.tax_year} Return</h2>
          <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
            Let&apos;s confirm the few required items for every filer first.
          </p>

          {allEssentials.map(({ jur, step }) => (
            <div key={`${jur}.${step.id}`} className="essential-group">
              <div className="essential-group-title">
                <span className="jur-badge">{jurLabel(jur)}</span>
                <strong>{step.title}</strong>
              </div>
              {step.subtitle && (
                <p style={{ margin: "0.2rem 0 0.4rem", color: "var(--muted)", fontSize: "0.84rem" }}>
                  {step.subtitle}
                </p>
              )}
              {step.items.map((item, idx) => (
                <StepItemRenderer
                  key={item.id ?? `${item.kind}_${idx}`}
                  jurisdiction={jur}
                  item={item}
                  model={model}
                  onChange={onChange}
                />
              ))}
            </div>
          ))}

          {allRequiredFormGroups.map(({ jur, group }) => (
            <div key={`${jur}.${group.form_id}`} className="essential-group">
              <div className="essential-group-title">
                <span className="jur-badge">{jurLabel(jur)}</span>
                <strong>{group.form_title}</strong>
              </div>
              {group.items.map((item, idx) => (
                <StepItemRenderer
                  key={item.id ?? `${item.kind}_${idx}`}
                  jurisdiction={jur}
                  item={item}
                  model={model}
                  onChange={onChange}
                  defaultShowHelp
                />
              ))}
            </div>
          ))}

          <div className="wizard-footer">
            <button className="btn" type="button" onClick={() => setMode({ kind: "hub" })}>
              Back to Hub
            </button>
            <button className="btn primary" type="button" onClick={advanceAfterEssentials}>
              Continue →
            </button>
          </div>
        </div>
      </div>
    );
  }

  // --- MODE: GUIDED 1-SCREEN CATEGORY CHECKLIST ----------------------------
  if (mode.kind === "guided_checklist") {
    const selectedSet = new Set(mode.selectedKeys);
    const toggleKey = (k: string) => {
      const next = new Set(selectedSet);
      if (next.has(k)) next.delete(k);
      else next.add(k);
      setMode({ kind: "guided_checklist", selectedKeys: Array.from(next) });
    };

    const remainingTopics = allTopics.filter(
      (t) => t.status !== "completed" && t.status !== "recommended"
    );

    const launchSelected = () => {
      const queue = remainingTopics
        .filter((t) => selectedSet.has(`${t.jurisdiction}.${t.id}`))
        .map((t) => ({ jur: t.jurisdiction, topicId: t.id }));
      if (queue.length === 0) {
        setMode({ kind: "guided_done" });
      } else {
        setMode({
          kind: "guided_queue",
          phase: "selected",
          queue,
          topicIdx: 0,
          stepIdx: 0,
        });
      }
    };

    return (
      <div>
        <div className="wizard-topbar">
          <button className="btn" type="button" onClick={() => setMode({ kind: "hub" })}>
            ← Exit Guided Mode
          </button>
          <span className="step-counter">Guided Walkthrough · Select What Applies</span>
        </div>

        <div className="card">
          <h2>Did any of these apply to you in {model.tax_year}?</h2>
          <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
            Check only what applies to you—we&apos;ll walk through those topics one by one and skip
            everything else.
          </p>

          {plans.map((plan) => {
            const planTopics = remainingTopics.filter((t) => t.jurisdiction === plan.jurisdiction);
            if (planTopics.length === 0) return null;
            return (
              <div key={plan.jurisdiction} style={{ marginTop: "1rem" }}>
                <h3 style={{ fontSize: "0.95rem", marginBottom: "0.5rem" }}>
                  {jurLabel(plan.jurisdiction)} Topics
                </h3>
                <div className="topic-grid">
                  {planTopics.map((topic) => {
                    const key = `${topic.jurisdiction}.${topic.id}`;
                    const checked = selectedSet.has(key);
                    return (
                      <button
                        key={key}
                        type="button"
                        className={`topic-tile ${checked ? "active" : ""}`}
                        onClick={() => toggleKey(key)}
                      >
                        <div className="topic-tile-header">
                          <span>{topic.title}</span>
                          {checked && <span className="topic-pill">Selected ✓</span>}
                        </div>
                        <div className="topic-tile-desc">{topic.description}</div>
                      </button>
                    );
                  })}
                </div>
              </div>
            );
          })}

          <div className="wizard-footer">
            <button
              className="btn"
              type="button"
              onClick={() => setMode({ kind: "guided_essentials" })}
            >
              ← Back
            </button>
            <div className="btn-row">
              <button
                className="btn"
                type="button"
                onClick={() => setMode({ kind: "guided_done" })}
              >
                None of these — Skip
              </button>
              <button className="btn primary" type="button" onClick={launchSelected}>
                {selectedSet.size > 0
                  ? `Walk through ${selectedSet.size} selected →`
                  : "Continue →"}
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // --- MODE: GUIDED DONE ---------------------------------------------------
  if (mode.kind === "guided_done") {
    return (
      <div>
        <div className="card">
          <h2>You&apos;re all caught up on questions!</h2>
          <p style={{ color: "var(--muted)", fontSize: "0.9rem" }}>
            SwiftFile has updated your Federal
            {Object.keys(evaluation.states).length > 0
              ? ` and ${Object.keys(evaluation.states)
                  .map((s) => s.toUpperCase())
                  .join(", ")}`
              : ""}{" "}
            forms automatically based on your answers.
          </p>

          {allRemaining.length > 0 && (
            <div className="alert info" style={{ marginTop: "0.75rem" }}>
              <strong>Optional Follow-Up Fields ({allRemaining.reduce((n, r) => n + r.group.items.length, 0)}):</strong>{" "}
              Some active forms have additional optional inputs available below if needed.
            </div>
          )}

          {allRemaining.map(({ jur, group }) => (
            <details key={`${jur}.${group.form_id}`} className="drawer" style={{ marginTop: "0.75rem" }}>
              <summary>
                [{jurLabel(jur)}] {group.form_title} ({group.items.length})
              </summary>
              {group.items.map((item) => (
                <StepItemRenderer
                  key={`${jur}.${item.id}`}
                  jurisdiction={jur}
                  item={item}
                  model={model}
                  onChange={onChange}
                />
              ))}
            </details>
          ))}

          <div className="wizard-footer">
            <button className="btn" type="button" onClick={() => setMode({ kind: "hub" })}>
              ← Back to Topic Hub
            </button>
            <button className="btn primary" type="button" onClick={onContinueToReview}>
              Continue to Review &amp; File →
            </button>
          </div>
        </div>
      </div>
    );
  }

  // --- MODE: HUB (DEFAULT) -------------------------------------------------
  const query = search.trim().toLowerCase();
  const searchMatches = query
    ? allTopics.filter(
        (t) =>
          t.title.toLowerCase().includes(query) ||
          t.description.toLowerCase().includes(query) ||
          t.keywords.some((kw) => kw.toLowerCase().includes(query))
      )
    : [];

  const renderTopicCard = (topic: ResolvedTopic, showJurBadge = false) => {
    const pill = statusPillLabel(topic.status);
    const pillClass =
      topic.status === "completed"
        ? "topic-pill required"
        : topic.status === "recommended"
          ? "topic-pill recommended"
          : topic.status === "skipped"
            ? "topic-pill muted"
            : "topic-pill";

    return (
      <button
        key={`${topic.jurisdiction}.${topic.id}`}
        type="button"
        className={`topic-tile ${
          topic.status === "completed" || topic.status === "in_progress" ? "active" : ""
        }`}
        onClick={() =>
          setMode({ kind: "topic", jur: topic.jurisdiction, topicId: topic.id, stepIdx: 0 })
        }
      >
        <div className="topic-tile-header">
          <span>
            {showJurBadge && (
              <span className="jur-badge" style={{ marginRight: "0.4rem" }}>
                {jurLabel(topic.jurisdiction)}
              </span>
            )}
            {topic.title}
          </span>
          {pill && <span className={pillClass}>{pill}</span>}
        </div>
        <div className="topic-tile-desc">{topic.description}</div>
        {topic.recommended_reason && topic.status === "recommended" && (
          <div className="topic-recommend-reason">{topic.recommended_reason}</div>
        )}
        {topic.summary_metrics.length > 0 && (
          <div className="summary-metrics-row" style={{ marginTop: "0.35rem" }}>
            {topic.summary_metrics.map((m) => (
              <span key={m.label} className="metric-pill">
                {m.label}: <strong>{m.formatted_value}</strong>
              </span>
            ))}
          </div>
        )}
      </button>
    );
  };

  return (
    <div>
      {/* Hero / Mode Bar + Search */}
      <div className="card">
        <div className="interview-hero">
          <div>
            <h2 style={{ marginBottom: "0.25rem" }}>Deductions, Credits &amp; Questions</h2>
            <p style={{ margin: 0, color: "var(--muted)", fontSize: "0.88rem" }}>
              Pick any topic that applies to you—or let SwiftFile walk you through step by step.
              Required schedules are selected and filled automatically.
            </p>
          </div>
          <button className="btn primary" type="button" onClick={startGuidedMode}>
            Walk me through everything →
          </button>
        </div>

        <div style={{ marginTop: "0.85rem" }}>
          <input
            type="text"
            placeholder="Search by life event or topic (e.g., IRA, Roth, rent, childcare, overtime, tips, tuition, solar)…"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>

        {query && (
          <div style={{ marginTop: "0.85rem" }}>
            {searchMatches.length === 0 ? (
              <p style={{ color: "var(--muted)", fontSize: "0.86rem", margin: 0 }}>
                No curated topics matched &ldquo;{search}&rdquo;. Try another keyword, or use Forms
                Mode to manually inspect or add a specialized schedule.
              </p>
            ) : (
              <div className="topic-grid">
                {searchMatches.map((t) => renderTopicCard(t, true))}
              </div>
            )}
          </div>
        )}
      </div>

      {!query && (
        <>
          {/* 1. Essentials */}
          {allEssentials.length > 0 && (
            <div className="card">
              <h2>Quick Essentials for {model.tax_year}</h2>
              <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
                Just the universal items required for your Federal
                {plans.length > 1
                  ? ` and ${plans
                      .filter((p) => p.jurisdiction !== "federal")
                      .map((p) => p.jurisdiction.toUpperCase())
                      .join(", ")}`
                  : ""}{" "}
                return.
              </p>
              {allEssentials.map(({ jur, step }) => (
                <div key={`${jur}.${step.id}`} className="essential-group">
                  <div className="essential-group-title">
                    <span className="jur-badge">{jurLabel(jur)}</span>
                    <strong>{step.title}</strong>
                  </div>
                  {step.items.map((item, idx) => (
                    <StepItemRenderer
                      key={item.id ?? `${item.kind}_${idx}`}
                      jurisdiction={jur}
                      item={item}
                      model={model}
                      onChange={onChange}
                    />
                  ))}
                </div>
              ))}
            </div>
          )}

          {/* 1b. Required Questions for Active Forms */}
          {allRequiredFormGroups.length > 0 && (
            <div className="card">
              <h2>Required Questions for Your Active Forms</h2>
              <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
                These required questions apply based on the schedules currently active on your return.
              </p>
              {allRequiredFormGroups.map(({ jur, group }) => (
                <div key={`${jur}.${group.form_id}`} className="essential-group">
                  <div className="essential-group-title">
                    <span className="jur-badge">{jurLabel(jur)}</span>
                    <strong>{group.form_title}</strong>
                  </div>
                  {group.items.map((item, idx) => (
                    <StepItemRenderer
                      key={item.id ?? `${item.kind}_${idx}`}
                      jurisdiction={jur}
                      item={item}
                      model={model}
                      onChange={onChange}
                    />
                  ))}
                </div>
              ))}
            </div>
          )}

          {/* 2. Recommended for You */}
          {recommendedTopics.length > 0 && (
            <div className="card recommended-card">
              <h2>Recommended for You ({recommendedTopics.length})</h2>
              <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
                Based on your profile and W-2 / 1099 / 1098 documents, these topics likely apply to
                your return.
              </p>
              <div className="topic-grid">
                {recommendedTopics.map((t) => renderTopicCard(t, true))}
              </div>
            </div>
          )}

          {/* 3. Categorized Topic Hub (Federal + each active State) */}
          <div className="card">
            <div className="hub-tabs-header">
              <h2 style={{ margin: 0 }}>Browse All Topics</h2>
              <div className="btn-row">
                {plans.map((p) => (
                  <button
                    key={p.jurisdiction}
                    type="button"
                    className={`btn ${effectiveJurTab === p.jurisdiction ? "primary" : ""}`}
                    onClick={() => setActiveJurTab(p.jurisdiction)}
                  >
                    {jurLabel(p.jurisdiction)} ({p.topics.length})
                  </button>
                ))}
              </div>
            </div>

            {currentTabPlan.categories.map((cat) => {
              const catTopics = currentTabPlan.topics.filter((t) => t.category_id === cat.id);
              if (catTopics.length === 0) return null;
              return (
                <div key={cat.id} className="category-section">
                  <h3 style={{ marginBottom: "0.15rem", fontSize: "0.96rem" }}>{cat.title}</h3>
                  {cat.description && (
                    <p style={{ margin: "0 0 0.55rem", fontSize: "0.82rem", color: "var(--muted)" }}>
                      {cat.description}
                    </p>
                  )}
                  <div className="topic-grid">{catTopics.map((t) => renderTopicCard(t))}</div>
                </div>
              );
            })}
          </div>

          {/* 4. Remaining Active-Form Questions (Catch-All for Uncurated Lines) */}
          {allRemaining.length > 0 && (
            <details className="drawer">
              <summary>
                Additional optional form fields (
                {allRemaining.reduce((sum, r) => sum + r.group.items.length, 0)})
              </summary>
              <p style={{ fontSize: "0.83rem", color: "var(--muted)", marginTop: "0.5rem" }}>
                Less common fields on your active forms. Leave blank unless they apply to you.
              </p>
              {allRemaining.map(({ jur, group }) => (
                <details
                  key={`${jur}.${group.form_id}`}
                  className="drawer"
                  style={{ marginTop: "0.6rem" }}
                >
                  <summary>
                    [{jurLabel(jur)}] {group.form_title} ({group.items.length})
                  </summary>
                  {group.items.map((item) => (
                    <StepItemRenderer
                      key={`${jur}.${item.id}`}
                      jurisdiction={jur}
                      item={item}
                      model={model}
                      onChange={onChange}
                    />
                  ))}
                </details>
              ))}
            </details>
          )}
        </>
      )}
    </div>
  );
}
