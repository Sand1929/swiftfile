import { useState } from "react";
import type {
  ReturnEvaluationSummary,
  ScheduleMetaSummary,
  TaxReturnInput,
  UnansweredPrompt,
} from "../types/swiftfile";

interface StateAndQuestionsScreenProps {
  model: TaxReturnInput;
  evaluation: ReturnEvaluationSummary | null;
  onChange: (next: TaxReturnInput) => void;
}

interface LifeEventCard {
  id: string;
  title: string;
  description: string;
  scheduleId?: string;
  topicId?: string;
  jurisdiction: "federal" | "ca";
}

const LIFE_EVENT_CARDS: LifeEventCard[] = [
  {
    id: "itemized",
    title: "Itemized Deductions",
    description: "Mortgage interest, property taxes, charitable gifts (Schedule A)",
    scheduleId: "federal.schedulea",
    jurisdiction: "federal",
  },
  {
    id: "hsa",
    title: "Health Savings Account (HSA)",
    description: "Personal or employer HSA contributions & withdrawals (Form 8889)",
    scheduleId: "federal.form8889",
    jurisdiction: "federal",
  },
  {
    id: "self_employment",
    title: "Self-Employment & Freelance",
    description: "1099-NEC, consulting, or side business income & expenses (Schedule C)",
    scheduleId: "federal.schedulec",
    jurisdiction: "federal",
  },
  {
    id: "childcare",
    title: "Child & Dependent Care",
    description: "Daycare, preschool, or after-school care expenses (Form 2441)",
    scheduleId: "federal.form2441",
    jurisdiction: "federal",
  },
  {
    id: "education",
    title: "College Tuition & Education Credits",
    description: "Form 1098-T tuition, American Opportunity & Lifetime Learning (Form 8863)",
    scheduleId: "federal.form8863",
    jurisdiction: "federal",
  },
  {
    id: "payments",
    title: "Estimated & Extension Payments",
    description: "Quarterly estimated tax payments or prior-year refund applied to 2025",
    topicId: "payments",
    jurisdiction: "federal",
  },
  {
    id: "ca_adjustments",
    title: "California Income Adjustments",
    description: "US Treasury interest, unemployment, HSA differences (Schedule CA)",
    scheduleId: "ca.scheduleca540",
    jurisdiction: "ca",
  },
  {
    id: "ca_contributions",
    title: "California Voluntary Charity Donations",
    description: "Optional donations to California state voluntary contribution funds",
    topicId: "ca_contributions",
    jurisdiction: "ca",
  },
];

function PromptControl({
  jur,
  prompt,
  model,
  onSetFact,
  onSetChoice,
}: {
  jur: string;
  prompt: UnansweredPrompt;
  model: TaxReturnInput;
  onSetFact: (jur: string, id: string, value: unknown) => void;
  onSetChoice: (jur: string, id: string, value: string) => void;
}) {
  const [showHelp, setShowHelp] = useState(false);
  const key = `${jur}.${prompt.id}`;
  const curFact = model.manual_facts[key];
  const curChoice = model.manual_choices[key] ?? "";
  const helpText = prompt.help_text || prompt.description;
  const hasDetails = Boolean(helpText || prompt.where_to_find);

  const optionLabel = (opt: string) =>
    prompt.option_labels?.[opt] ?? opt.replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());

  return (
    <div className="question-row">
      <div>
        <span className="question-title">{prompt.question || prompt.label}</span>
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
          {helpText && <div>{helpText}</div>}
          {prompt.where_to_find && (
            <div style={{ marginTop: helpText ? "0.35rem" : 0 }}>
              <strong>Where to find this:</strong> {prompt.where_to_find}
            </div>
          )}
        </div>
      )}

      <div style={{ marginTop: "0.45rem", maxWidth: 420 }}>
        {prompt.control === "yes_no_pills" && prompt.kind === "choice" ? (
          <div className="pill-group">
            {(prompt.options.length > 0 ? prompt.options : ["no", "yes"]).map((opt) => (
              <button
                key={opt}
                type="button"
                className={`pill-btn ${curChoice === opt ? "selected" : ""}`}
                onClick={() => onSetChoice(jur, prompt.id, opt)}
              >
                {optionLabel(opt)}
              </button>
            ))}
          </div>
        ) : prompt.control === "yes_no_pills" ? (
          <div className="pill-group">
            <button
              type="button"
              className={`pill-btn ${curFact === true ? "selected" : ""}`}
              onClick={() => onSetFact(jur, prompt.id, true)}
            >
              Yes
            </button>
            <button
              type="button"
              className={`pill-btn ${curFact === false ? "selected" : ""}`}
              onClick={() => onSetFact(jur, prompt.id, false)}
            >
              No
            </button>
          </div>
        ) : prompt.control === "radio_pills" && prompt.options.length > 0 ? (
          <div className="pill-group">
            {prompt.options.map((opt) => (
              <button
                key={opt}
                type="button"
                className={`pill-btn ${curChoice === opt ? "selected" : ""}`}
                onClick={() => onSetChoice(jur, prompt.id, opt)}
              >
                {optionLabel(opt)}
              </button>
            ))}
          </div>
        ) : prompt.kind === "choice" && prompt.options.length > 0 ? (
          <select
            value={curChoice}
            onChange={(e) => onSetChoice(jur, prompt.id, e.target.value)}
          >
            <option value="">— Select —</option>
            {prompt.options.map((opt) => (
              <option key={opt} value={opt}>
                {optionLabel(opt)}
              </option>
            ))}
          </select>
        ) : prompt.value_type === "boolean" || prompt.kind === "election" ? (
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={Boolean(curFact)}
              onChange={(e) => onSetFact(jur, prompt.id, e.target.checked)}
            />
            Yes
          </label>
        ) : prompt.value_type === "money" ? (
          <input
            type="number"
            step="0.01"
            placeholder="0.00"
            value={typeof curFact === "number" ? String(curFact) : ""}
            onChange={(e) => {
              const v = e.target.value.trim();
              onSetFact(jur, prompt.id, v === "" ? null : Number(v));
            }}
          />
        ) : (
          <input
            type="text"
            placeholder="Enter value"
            value={typeof curFact === "string" ? curFact : ""}
            onChange={(e) => onSetFact(jur, prompt.id, e.target.value || null)}
          />
        )}
      </div>
    </div>
  );
}

export function StateAndQuestionsScreen({
  model,
  evaluation,
  onChange,
}: StateAndQuestionsScreenProps) {
  const [openTopics, setOpenTopics] = useState<Record<string, boolean>>({});
  const [wantDirectDeposit, setWantDirectDeposit] = useState<boolean>(
    Boolean(model.manual_facts["federal.direct_deposit_routing_number"])
  );
  const [rareSearch, setRareSearch] = useState("");
  const [scheduleSearch, setScheduleSearch] = useState("");
  const [drawerJur, setDrawerJur] = useState("federal");

  const hasCa = Boolean(evaluation?.states.ca);
  const enabledSchedules = new Set(model.enabled_schedules ?? []);

  const setScopedFact = (jur: string, id: string, value: unknown) => {
    onChange({
      ...model,
      manual_facts: { ...model.manual_facts, [`${jur}.${id}`]: value },
    });
  };

  const setScopedChoice = (jur: string, id: string, value: string) => {
    onChange({
      ...model,
      manual_choices: { ...model.manual_choices, [`${jur}.${id}`]: value },
    });
  };

  const toggleSchedule = (formId: string, enable: boolean) => {
    const next = new Set(model.enabled_schedules ?? []);
    if (enable) next.add(formId);
    else next.delete(formId);
    onChange({ ...model, enabled_schedules: Array.from(next).sort() });
  };

  const fedPrompts = evaluation?.federal.unanswered_prompts ?? [];
  const caPrompts = evaluation?.states.ca?.unanswered_prompts ?? [];

  const hasAnyRefund = Boolean(evaluation?.federal.has_refund || evaluation?.states.ca?.has_refund);

  // Direct curated values for core questions (so answered core items stay visible & editable!)
  const cryptoVal = model.manual_choices["federal.digital_assets_indicator"] ?? "";
  const caHealthVal = model.manual_facts["ca.had_full_year_health_care_coverage"];
  const caUseTaxVal = model.manual_facts["ca.use_tax.has_reportable_unpaid_purchases"];
  const caZeroUseTaxReason = model.manual_choices["ca.zero_use_tax_reason"] ?? "";
  const caCounty = (model.manual_facts["ca.principal_residence.county"] as string) ?? "";

  const fedRouting = (model.manual_facts["federal.direct_deposit_routing_number"] as string) ?? "";
  const fedAccount = (model.manual_facts["federal.direct_deposit_account_number"] as string) ?? "";
  const fedAcctType = model.manual_choices["federal.direct_deposit_account_type"] ?? "";

  const setBankDetails = (routing: string, account: string, acctType: string) => {
    const nextFacts: Record<string, unknown> = {
      ...model.manual_facts,
      "federal.direct_deposit_routing_number": routing || null,
      "federal.direct_deposit_account_number": account || null,
    };
    const nextChoices: Record<string, string> = {
      ...model.manual_choices,
    };
    if (acctType) {
      nextChoices["federal.direct_deposit_account_type"] = acctType;
    }
    if (hasCa) {
      nextFacts["ca.direct_deposit.routing_number.account_1"] = routing || null;
      nextFacts["ca.direct_deposit.account_number.account_1"] = account || null;
      if (acctType) {
        nextChoices["ca.direct_deposit.account_type.account_1"] = acctType;
      }
    }
    onChange({ ...model, manual_facts: nextFacts, manual_choices: nextChoices });
  };

  // Determine which life-event cards are visible & active
  const visibleCards = LIFE_EVENT_CARDS.filter((c) => c.jurisdiction === "federal" || hasCa);
  const allSchedulesById = new Map<string, ScheduleMetaSummary>();
  for (const s of [
    ...(evaluation?.federal.schedules_meta ?? []),
    ...(evaluation?.states.ca?.schedules_meta ?? []),
  ]) {
    allSchedulesById.set(s.form_id, s);
  }

  // Strict allowlist: only render prompts in "Questions for Your Selected Topics"
  // when they belong to an explicitly opened topic card OR an active non-primary schedule.
  const activeSchedulesByJur: Record<string, Set<string>> = {
    federal: new Set(
      (evaluation?.federal.active_form_ids ?? []).filter(
        (fid) => fid !== evaluation?.federal.active_return_form_id
      )
    ),
    ca: new Set(
      (evaluation?.states.ca?.active_form_ids ?? []).filter(
        (fid) => fid !== evaluation?.states.ca?.active_return_form_id
      )
    ),
  };

  const activeTopicPrompts: { jur: string; prompt: UnansweredPrompt }[] = [];
  for (const [jur, list] of [
    ["federal", fedPrompts] as const,
    ["ca", caPrompts] as const,
  ]) {
    const activeScheds = activeSchedulesByJur[jur] ?? new Set<string>();
    for (const p of list) {
      if (p.tier !== "common") continue;
      const openedViaCard =
        ((p.topic_id === "payments" || p.topic_id === "ca_payments") &&
          Boolean(openTopics.payments)) ||
        (p.topic_id === "ca_contributions" && Boolean(openTopics.ca_contributions)) ||
        Boolean(openTopics[p.topic_id]);
      const belongsToActiveSchedule = p.form_ids.some((fid) => activeScheds.has(fid));
      if (openedViaCard || belongsToActiveSchedule) {
        activeTopicPrompts.push({ jur, prompt: p });
      }
    }
  }

  // Rare prompts for the collapsed drawer
  const activeDrawerJur = evaluation?.states[drawerJur] ?? evaluation?.federal;
  const curated = activeDrawerJur?.jurisdiction === "federal" || activeDrawerJur?.jurisdiction === "ca";
  const rarePrompts = (activeDrawerJur?.unanswered_prompts ?? []).filter(
    (p) =>
      (!curated || p.tier === "rare") &&
      (!rareSearch.trim() ||
        p.question.toLowerCase().includes(rareSearch.toLowerCase()) ||
        p.id.toLowerCase().includes(rareSearch.toLowerCase()))
  );
  const allSchedulesList = (activeDrawerJur?.schedules_meta ?? []).filter(
    (s) =>
      !scheduleSearch.trim() ||
      s.title.toLowerCase().includes(scheduleSearch.toLowerCase()) ||
      s.form_id.toLowerCase().includes(scheduleSearch.toLowerCase())
  );

  return (
    <div>
      {/* 1. Core Plain-English Questions */}
      <div className="card">
        <h2>Quick Questions for Your {model.tax_year} Return</h2>
        <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
          Just the essentials every filer needs to confirm. Everything else stays out of your way
          unless it applies to you.
        </p>

        {/* Crypto / Digital Assets */}
        <div className="question-row">
          <div className="question-title">
            Did you receive, sell, exchange, or dispose of any cryptocurrency, NFTs, or other
            digital assets in {model.tax_year}?
          </div>
          <div className="question-help">
            Required Yes/No question on every Form 1040. Simply buying with USD, holding, or
            transferring between your own wallets is <strong>No</strong>.
          </div>
          <div className="pill-group">
            <button
              type="button"
              className={`pill-btn ${cryptoVal === "no" ? "selected" : ""}`}
              onClick={() => setScopedChoice("federal", "digital_assets_indicator", "no")}
            >
              No
            </button>
            <button
              type="button"
              className={`pill-btn ${cryptoVal === "yes" ? "selected" : ""}`}
              onClick={() => setScopedChoice("federal", "digital_assets_indicator", "yes")}
            >
              Yes
            </button>
          </div>
        </div>

        {/* California Core Questions */}
        {hasCa && (
          <>
            <div className="question-row">
              <div className="question-title">
                Did everyone in your household have qualifying health insurance for all of{" "}
                {model.tax_year}?
              </div>
              <div className="question-help">
                California Form 540 Line 92. Answer <strong>Yes</strong> if you had employer,
                Covered CA, Medi-Cal, or Medicare coverage all 12 months.
              </div>
              <div className="pill-group">
                <button
                  type="button"
                  className={`pill-btn ${caHealthVal === true ? "selected" : ""}`}
                  onClick={() => setScopedFact("ca", "had_full_year_health_care_coverage", true)}
                >
                  Yes, all year
                </button>
                <button
                  type="button"
                  className={`pill-btn ${caHealthVal === false ? "selected" : ""}`}
                  onClick={() => setScopedFact("ca", "had_full_year_health_care_coverage", false)}
                >
                  No / Part of year
                </button>
              </div>
            </div>

            <div className="question-row">
              <div className="question-title">
                Do you owe California Use Tax on untaxed out-of-state purchases?
              </div>
              <div className="question-help">
                Most online retailers already collect CA sales tax. Answer <strong>No</strong>{" "}
                unless you bought items from out-of-state sellers without paying sales tax (Form 540
                Line 91).
              </div>
              <div className="pill-group">
                <button
                  type="button"
                  className={`pill-btn ${caUseTaxVal === false ? "selected" : ""}`}
                  onClick={() => {
                    onChange({
                      ...model,
                      manual_facts: {
                        ...model.manual_facts,
                        "ca.use_tax.has_reportable_unpaid_purchases": false,
                      },
                      manual_choices: {
                        ...model.manual_choices,
                        "ca.zero_use_tax_reason": caZeroUseTaxReason || "no_use_tax_owed",
                      },
                    });
                  }}
                >
                  No, I owe $0
                </button>
                <button
                  type="button"
                  className={`pill-btn ${caUseTaxVal === true ? "selected" : ""}`}
                  onClick={() =>
                    setScopedFact("ca", "use_tax.has_reportable_unpaid_purchases", true)
                  }
                >
                  Yes, I owe Use Tax
                </button>
              </div>
            </div>

            <div className="question-row">
              <div className="question-title">Which California county do you live in?</div>
              <div style={{ maxWidth: 320, marginTop: "0.45rem" }}>
                <input
                  type="text"
                  placeholder="e.g., San Francisco, Santa Clara, Los Angeles"
                  value={caCounty}
                  onChange={(e) =>
                    setScopedFact("ca", "principal_residence.county", e.target.value || null)
                  }
                />
              </div>
            </div>
          </>
        )}

        {/* Refund Direct Deposit (auto-shown only when refund > $0!) */}
        {hasAnyRefund && (
          <div className="question-row">
            <div className="question-title">How would you like to receive your tax refund?</div>
            <div className="pill-group">
              <button
                type="button"
                className={`pill-btn ${!wantDirectDeposit ? "selected" : ""}`}
                onClick={() => {
                  setWantDirectDeposit(false);
                  setBankDetails("", "", "");
                }}
              >
                Paper check by mail
              </button>
              <button
                type="button"
                className={`pill-btn ${wantDirectDeposit ? "selected" : ""}`}
                onClick={() => setWantDirectDeposit(true)}
              >
                Direct deposit (fastest)
              </button>
            </div>
            {wantDirectDeposit && (
              <div className="grid-3" style={{ marginTop: "0.75rem" }}>
                <label className="field">
                  Routing Number (9 digits)
                  <input
                    type="text"
                    maxLength={9}
                    placeholder="121000358"
                    value={fedRouting}
                    onChange={(e) =>
                      setBankDetails(e.target.value.replace(/\D/g, ""), fedAccount, fedAcctType)
                    }
                  />
                </label>
                <label className="field">
                  Account Number
                  <input
                    type="text"
                    maxLength={17}
                    placeholder="Account number"
                    value={fedAccount}
                    onChange={(e) =>
                      setBankDetails(fedRouting, e.target.value.replace(/\s/g, ""), fedAcctType)
                    }
                  />
                </label>
                <label className="field">
                  Account Type
                  <div className="pill-group" style={{ marginTop: "0.2rem" }}>
                    <button
                      type="button"
                      className={`pill-btn ${fedAcctType === "checking" ? "selected" : ""}`}
                      onClick={() => setBankDetails(fedRouting, fedAccount, "checking")}
                    >
                      Checking
                    </button>
                    <button
                      type="button"
                      className={`pill-btn ${fedAcctType === "savings" ? "selected" : ""}`}
                      onClick={() => setBankDetails(fedRouting, fedAccount, "savings")}
                    >
                      Savings
                    </button>
                  </div>
                </label>
              </div>
            )}
          </div>
        )}
      </div>

      {/* 2. Life-Event Topic Cards */}
      <div className="card">
        <h2>Did any of these apply to you in {model.tax_year}?</h2>
        <p style={{ marginTop: 0, color: "var(--muted)", fontSize: "0.86rem" }}>
          Select any topic that applies—only those follow-up questions will open below.
        </p>

        <div className="topic-grid">
          {visibleCards.map((card) => {
            const sched = card.scheduleId ? allSchedulesById.get(card.scheduleId) : undefined;
            const isRequired = sched?.outcome === "required";
            const isActive = card.scheduleId
              ? isRequired || enabledSchedules.has(card.scheduleId)
              : Boolean(card.topicId && openTopics[card.topicId]);

            return (
              <button
                key={card.id}
                type="button"
                className={`topic-tile ${isActive ? "active" : ""}`}
                onClick={() => {
                  if (card.scheduleId) {
                    if (!isRequired) toggleSchedule(card.scheduleId, !isActive);
                  } else if (card.topicId) {
                    setOpenTopics((prev) => ({
                      ...prev,
                      [card.topicId!]: !prev[card.topicId!],
                    }));
                  }
                }}
              >
                <div className="topic-tile-header">
                  <span>{card.title}</span>
                  {isRequired ? (
                    <span className="topic-pill required">Required</span>
                  ) : isActive ? (
                    <span className="topic-pill">Added ✓</span>
                  ) : null}
                </div>
                <div className="topic-tile-desc">{card.description}</div>
              </button>
            );
          })}
        </div>
      </div>

      {/* 3. Focused Follow-up Questions for Selected Topics & Active Schedules */}
      {activeTopicPrompts.length > 0 && (
        <div className="card">
          <h2>Questions for Your Selected Topics ({activeTopicPrompts.length})</h2>
          {activeTopicPrompts.slice(0, 40).map(({ jur, prompt }) => (
            <PromptControl
              key={`${jur}.${prompt.id}`}
              jur={jur}
              prompt={prompt}
              model={model}
              onSetFact={setScopedFact}
              onSetChoice={setScopedChoice}
            />
          ))}
          {activeTopicPrompts.length > 40 && (
            <p style={{ fontSize: "0.82rem", color: "var(--muted)", marginTop: "0.75rem" }}>
              Showing first 40 questions for your selected topics.
            </p>
          )}
        </div>
      )}

      {/* 4. Collapsed Power-User / Less Common Drawers */}
      <details className="drawer">
        <summary>
          Additional federal and state questions &amp; schedules
        </summary>

        <div className="btn-row" style={{ marginTop: "0.85rem", marginBottom: "0.85rem" }}>
          <button
            className={`btn ${drawerJur === "federal" ? "primary" : ""}`}
            type="button"
            onClick={() => setDrawerJur("federal")}
          >
            Federal
          </button>
          {Object.keys(evaluation?.states ?? {}).map((state) => (
            <button
              key={state}
              className={`btn ${drawerJur === state ? "primary" : ""}`}
              type="button"
              onClick={() => setDrawerJur(state)}
            >
              {state.toUpperCase()}
            </button>
          ))}
        </div>

        <h3 style={{ fontSize: "0.92rem", marginBottom: "0.5rem" }}>
          Add Any Schedule ({allSchedulesList.length})
        </h3>
        <input
          type="text"
          style={{ width: "100%", marginBottom: "0.6rem" }}
          placeholder="Search all schedules (e.g., 8962, 8880, Schedule E, Form 3853)…"
          value={scheduleSearch}
          onChange={(e) => setScheduleSearch(e.target.value)}
        />
        <div className="grid-2" style={{ maxHeight: 190, overflowY: "auto", marginBottom: "1rem" }}>
          {allSchedulesList.map((sched) => {
            const isRequired = sched.outcome === "required";
            const isChecked = isRequired || enabledSchedules.has(sched.form_id);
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
                  onChange={(e) => toggleSchedule(sched.form_id, e.target.checked)}
                />
                <span style={{ fontSize: "0.82rem" }}>
                  {sched.title} {isRequired ? "(Required)" : ""}
                </span>
              </label>
            );
          })}
        </div>

        <h3 style={{ fontSize: "0.92rem", marginBottom: "0.5rem" }}>
          {curated ? "Less Common Form Fields" : "State Form Fields"} ({rarePrompts.length})
        </h3>
        <input
          type="text"
          style={{ width: "100%", marginBottom: "0.65rem" }}
          placeholder="Search rare situations (combat zone, IP PIN, fiscal year, third-party designee)…"
          value={rareSearch}
          onChange={(e) => setRareSearch(e.target.value)}
        />
        {rarePrompts.slice(0, 25).map((p) => (
          <PromptControl
            key={p.id}
            jur={activeDrawerJur?.jurisdiction ?? "federal"}
            prompt={p}
            model={model}
            onSetFact={setScopedFact}
            onSetChoice={setScopedChoice}
          />
        ))}
        {rarePrompts.length > 25 && (
          <p style={{ fontSize: "0.8rem", color: "var(--muted)" }}>
            Showing first 25 of {rarePrompts.length} uncommon fields—use search above to find a
            specific item.
          </p>
        )}
      </details>
    </div>
  );
}
