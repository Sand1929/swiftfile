import { useCallback, useEffect, useRef, useState } from "react";
import { ComparisonScreen } from "./components/ComparisonScreen";
import { DocumentsScreen } from "./components/DocumentsScreen";
import { FormsInspectorScreen } from "./components/FormsInspectorScreen";
import { InterviewScreen, type TopicDeepLink } from "./components/interview/InterviewScreen";
import { ProfileScreen } from "./components/ProfileScreen";
import { ReviewAndFileScreen } from "./components/ReviewAndFileScreen";
import { SummaryBanner } from "./components/SummaryBanner";
import { dialogs, swiftfileApi } from "./ipc/client";
import type { ReturnEvaluationSummary, TaxReturnInput } from "./types/swiftfile";

type NavSection = "profile" | "documents" | "questions" | "forms" | "review" | "compare";

const BLANK_RETURN: TaxReturnInput = {
  tax_year: 2025,
  filing_status: "single",
  primary_filer: {
    id: "filer_1",
    first_name: "",
    middle_initial: null,
    last_name: "",
    suffix: null,
    date_of_birth: "1990-01-01",
    tin: { value: "000-00-0000", type: "ssn" },
    is_blind: false,
    can_be_claimed_as_dependent: false,
    occupation: null,
  },
  spouse: null,
  address: null,
  dependents: [],
  state_residencies: [],
  w2s: [],
  form1099_ints: [],
  form1099_divs: [],
  form1099_bs: [],
  form1099_necs: [],
  form1099_rs: [],
  form1099_gs: [],
  form1098s: [],
  form1098_es: [],
  form1098_ts: [],
  form1099_miscs: [],
  form1099_oids: [],
  form1099_sas: [],
  ssa1099s: [],
  form1095_as: [],
  elections: {},
  enabled_schedules: [],
  manual_facts: {},
  manual_choices: {},
  manual_rows: {},
  interview_answers: {},
  topic_states: {},
};

const SAMPLE_RETURN: TaxReturnInput = {
  tax_year: 2025,
  filing_status: "single",
  primary_filer: {
    id: "filer_1",
    first_name: "Jane",
    middle_initial: null,
    last_name: "Doe",
    suffix: null,
    date_of_birth: "1990-05-10",
    tin: { value: "123-45-6789", type: "ssn" },
    is_blind: false,
    can_be_claimed_as_dependent: false,
    occupation: null,
  },
  spouse: null,
  address: {
    line1: "123 Market St",
    line2: null,
    city: "San Francisco",
    state: "CA",
    postal_code: "94105",
  },
  dependents: [],
  state_residencies: [{ state: "CA", status: "full_year" }],
  w2s: [
    {
      id: "w2_1",
      filer_id: "filer_1",
      employer_name: "Acme Corp",
      employer_ein: "12-3456789",
      box1_wages: 8500000,
      box2_federal_income_tax_withheld: 1200000,
      box3_social_security_wages: 8500000,
      box4_social_security_tax_withheld: 527000,
      box5_medicare_wages: 8500000,
      box6_medicare_tax_withheld: 123250,
      box10_dependent_care_benefits: 0,
      box12_codes: [],
      box12_items: [],
      box13_statutory_employee: false,
      box13_retirement_plan: false,
      box13_third_party_sick_pay: false,
      box14_items: [],
      state_rows: [{ state: "CA", box16_state_wages: 8500000, box17_state_income_tax: 450000 }],
    },
  ],
  form1099_ints: [],
  form1099_divs: [],
  form1099_bs: [],
  form1099_necs: [],
  form1099_rs: [],
  form1099_gs: [],
  form1098s: [],
  form1098_es: [],
  form1098_ts: [],
  form1099_miscs: [],
  form1099_oids: [],
  form1099_sas: [],
  ssa1099s: [],
  form1095_as: [],
  elections: {},
  enabled_schedules: [],
  manual_facts: { "ca.had_full_year_health_care_coverage": true },
  manual_choices: {},
  manual_rows: {},
  interview_answers: {},
  topic_states: {},
};

function isBlankReturn(input: TaxReturnInput): boolean {
  return (
    !input.primary_filer.first_name &&
    !input.primary_filer.last_name &&
    input.address === null &&
    input.w2s.length === 0 &&
    input.form1099_ints.length === 0 &&
    input.form1099_divs.length === 0 &&
    input.form1099_bs.length === 0 &&
    input.form1099_necs.length === 0 &&
    input.form1099_rs.length === 0 &&
    input.form1099_gs.length === 0
  );
}

export function App() {
  const [section, setSection] = useState<NavSection>("profile");
  const [deepLink, setDeepLink] = useState<TopicDeepLink | null>(null);
  const clearDeepLink = useCallback(() => setDeepLink(null), []);
  const handleOpenTopic = useCallback((jur: string, topicId?: string) => {
    setDeepLink({ jur, topicId });
    setSection("questions");
  }, []);
  const [model, setModel] = useState<TaxReturnInput>(BLANK_RETURN);
  const [isSample, setIsSample] = useState(false);
  const [confirmNewReturn, setConfirmNewReturn] = useState(false);
  const [result, setResult] = useState<{
    input: TaxReturnInput;
    summary: ReturnEvaluationSummary;
  } | null>(null);
  const evaluation = result?.summary ?? null;
  const [returnSession, setReturnSession] = useState(0);
  const [evaluating, setEvaluating] = useState(false);
  const [engineError, setEngineError] = useState<string | null>(null);

  const [fileModal, setFileModal] = useState<"open" | "save" | null>(null);
  const [filePath, setFilePath] = useState("");
  const [passphrase, setPassphrase] = useState("");
  const [fileStatus, setFileStatus] = useState<string | null>(null);
  const evalSeqRef = useRef(0);
  const hasMountedEvalRef = useRef(false);

  const resetToBlankReturn = useCallback(() => {
    setReturnSession((s) => s + 1);
    setModel(BLANK_RETURN);
    setIsSample(false);
    setConfirmNewReturn(false);
    setSection("profile");
  }, []);

  const handleLoadSample = useCallback(() => {
    setReturnSession((s) => s + 1);
    setModel(SAMPLE_RETURN);
    setIsSample(true);
    setConfirmNewReturn(false);
  }, []);

  const handleNewReturnClick = useCallback(() => {
    if (isSample || isBlankReturn(model)) {
      resetToBlankReturn();
    } else {
      setConfirmNewReturn(true);
    }
  }, [isSample, model, resetToBlankReturn]);

  useEffect(() => {
    const seq = ++evalSeqRef.current;
    const delayMs = hasMountedEvalRef.current ? 450 : 0;
    hasMountedEvalRef.current = true;

    const timer = window.setTimeout(async () => {
      setEvaluating(true);
      try {
        const res = await swiftfileApi.evaluateReturn(model);
        if (evalSeqRef.current === seq) {
          setResult({ input: model, summary: res });
          setEngineError(null);
        }
      } catch (err) {
        if (evalSeqRef.current === seq) {
          setEngineError(err instanceof Error ? err.message : String(err));
        }
      } finally {
        if (evalSeqRef.current === seq) {
          setEvaluating(false);
        }
      }
    }, delayMs);

    return () => {
      window.clearTimeout(timer);
    };
  }, [model]);

  const handleOpenFileModal = async (mode: "open" | "save") => {
    setFileStatus(null);
    setPassphrase("");
    try {
      const picked =
        mode === "open"
          ? await dialogs.pickOpenReturnFile()
          : await dialogs.pickSaveReturnFile(model.tax_year);
      if (!picked) return;
      setFilePath(picked);
      setFileModal(mode);
    } catch (err) {
      setEngineError(err instanceof Error ? err.message : String(err));
    }
  };

  const handleFileSubmit = async () => {
    setFileStatus(null);
    try {
      if (fileModal === "save") {
        await swiftfileApi.saveReturn(filePath, passphrase, model);
        setFileStatus("Saved encrypted .swiftfile return.");
      } else if (fileModal === "open") {
        const opened = await swiftfileApi.openReturn(filePath, passphrase);
        setReturnSession((session) => session + 1);
        setModel(opened.return_input);
        setIsSample(false);
        setResult({ input: opened.return_input, summary: opened.evaluation });
        setEngineError(null);
        setFileModal(null);
      }
    } catch (err) {
      setFileStatus(err instanceof Error ? err.message : String(err));
    }
  };

  return (
    <div className="app-shell">
      <SummaryBanner
        taxYear={model.tax_year}
        evaluation={evaluation}
        evaluating={evaluating}
        isSample={isSample}
        onNewReturn={handleNewReturnClick}
        onLoadSample={handleLoadSample}
        onOpenModal={(mode) => {
          void handleOpenFileModal(mode);
        }}
      />

      <div className="workspace">
        <nav className="sidebar">
          <button
            className={`nav-btn ${section === "profile" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("profile")}
          >
            1. Profile &amp; Residency
          </button>
          <button
            className={`nav-btn ${section === "documents" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("documents")}
          >
            2. W-2 &amp; 1099 Documents
          </button>
          <button
            className={`nav-btn ${section === "questions" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("questions")}
          >
            3. Deductions &amp; Questions
          </button>
          <button
            className={`nav-btn ${section === "forms" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("forms")}
          >
            4. Forms &amp; Line Trace
          </button>
          <button
            className={`nav-btn ${section === "review" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("review")}
          >
            5. Review &amp; File
          </button>
          <button
            className={`nav-btn ${section === "compare" ? "active" : ""}`}
            type="button"
            onClick={() => setSection("compare")}
          >
            Compare Filed Return
          </button>
          <details className="license-info">
            <summary>About, Privacy &amp; License</summary>
            <p>
              <strong>Independent software:</strong> SwiftFile is not affiliated with, endorsed by,
              or an official product of the IRS, any state tax agency, or any government entity. It
              does not provide tax or legal advice.
            </p>
            <p>
              <strong>Privacy:</strong> Runs 100% locally with zero network requests and zero data
              collection. Privacy policy:
            </p>
            <code>https://swiftfiletax.org/privacy</code>
            <p>SwiftFile © 2026 Sand1929</p>
            <p>
              You may redistribute and modify SwiftFile under the GNU Affero General Public
              License, version 3 only. SwiftFile comes without warranty.
            </p>
            <p>
              See LICENSE in the source tree or the app’s Resources folder for the full terms.
              Source and notices are available at:
            </p>
            <code>https://github.com/Sand1929/swiftfile/releases</code>
          </details>
        </nav>

        <main className="content">
          {engineError && (
            <div className="alert error">
              <strong>Engine Notice:</strong> {engineError}
            </div>
          )}

          {isSample && (
            <div className="alert warning sample-banner">
              <div>
                <strong>Sample Return Loaded:</strong> You are viewing example data (Jane Doe,
                $85,000 W-2). Do not file with sample information.
              </div>
              <button className="btn" type="button" onClick={resetToBlankReturn}>
                Start Blank Return
              </button>
            </div>
          )}

          {!isSample && section === "profile" && isBlankReturn(model) && (
            <div className="card quickstart-card">
              <div className="quickstart-row">
                <div>
                  <h2 style={{ marginBottom: "0.25rem" }}>Start Your {model.tax_year} Return</h2>
                  <p style={{ margin: 0, color: "var(--muted)", fontSize: "0.9rem" }}>
                    Enter your profile below, open an existing encrypted <code>.swiftfile</code>{" "}
                    return, or load a sample return to explore how SwiftFile calculates forms.
                  </p>
                </div>
                <div className="btn-row">
                  <button
                    className="btn"
                    type="button"
                    onClick={() => void handleOpenFileModal("open")}
                  >
                    Open .swiftfile
                  </button>
                  <button className="btn" type="button" onClick={handleLoadSample}>
                    Load Sample Return
                  </button>
                </div>
              </div>
            </div>
          )}

          {section === "profile" && <ProfileScreen model={model} onChange={setModel} />}
          {section === "documents" && <DocumentsScreen model={model} onChange={setModel} />}
          {section === "questions" && (
            <InterviewScreen
              model={model}
              evaluation={evaluation}
              isStale={result?.input !== model || evaluating}
              deepLink={deepLink}
              onClearDeepLink={clearDeepLink}
              onChange={setModel}
              onContinueToReview={() => setSection("review")}
            />
          )}
          {section === "forms" && (
            <FormsInspectorScreen model={model} evaluation={evaluation} onChange={setModel} />
          )}
          {section === "review" && (
            <ReviewAndFileScreen
              evaluation={evaluation}
              onOpenProfile={() => setSection("profile")}
              onOpenTopic={handleOpenTopic}
            />
          )}
          <ComparisonScreen
            key={returnSession}
            visible={section === "compare"}
            evaluation={result?.input === model ? evaluation : null}
            failed={Boolean(engineError)}
          />

          <footer className="disclaimer-footer">
            SwiftFile is independent open-source tax preparation software and is not affiliated
            with, endorsed by, or an official product of the IRS, any state revenue agency, or any
            government entity. It does not provide tax, legal, or accounting advice; verify all
            generated forms before filing. All calculations run offline with zero data collection.
          </footer>
        </main>
      </div>

      {confirmNewReturn && (
        <div className="modal-backdrop">
          <div className="modal-box">
            <h3 style={{ marginTop: 0 }}>Start a New Blank Return?</h3>
            <p style={{ color: "var(--muted)", fontSize: "0.9rem" }}>
              Unsaved entries in your current return will be cleared. Save your encrypted{" "}
              <code>.swiftfile</code> first if you want to keep your work.
            </p>
            <div className="btn-row" style={{ justifyContent: "flex-end" }}>
              <button className="btn" type="button" onClick={() => setConfirmNewReturn(false)}>
                Cancel
              </button>
              <button className="btn primary" type="button" onClick={resetToBlankReturn}>
                Start Blank Return
              </button>
            </div>
          </div>
        </div>
      )}

      {fileModal && (
        <div className="modal-backdrop">
          <div className="modal-box">
            <h3 style={{ marginTop: 0 }}>
              {fileModal === "save" ? "Save Encrypted .swiftfile Return" : "Open .swiftfile Return"}
            </h3>
            <p className="mono" style={{ fontSize: "0.78rem", color: "var(--muted)", wordBreak: "break-all" }}>
              {filePath}
            </p>
            <label className="field" style={{ marginBottom: "0.75rem" }}>
              Passphrase (Argon2id + AES-256-GCM)
              <input
                type="password"
                autoFocus
                value={passphrase}
                onChange={(e) => setPassphrase(e.target.value)}
              />
            </label>
            {fileStatus && <div className="alert info">{fileStatus}</div>}
            <div className="btn-row" style={{ justifyContent: "flex-end" }}>
              <button className="btn" type="button" onClick={() => setFileModal(null)}>
                Cancel
              </button>
              <button className="btn primary" type="button" onClick={handleFileSubmit}>
                {fileModal === "save" ? "Encrypt & Save" : "Unlock & Open"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
