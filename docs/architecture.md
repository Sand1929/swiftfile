# SwiftFile Architecture

SwiftFile is a free, local, open-source, deterministic desktop tax preparation application. All parsing, calculation, storage, and PDF export run offline on the user's machine with zero outbound network calls at runtime.

---

## 1. Design Principles

- **Deterministic & Auditable:** Given the same `TaxReturnInput` and verified TaxPacks, evaluation produces identical results. Money uses exact integer cents (`Money` / `Decimal`), never binary floats, and every computed line retains a provenance trace back to source boxes, lookup tables, and official form instructions.
- **Offline-First & Private:** Enforced by Tauri's strict Content Security Policy (`connect-src 'none'`) and a network-free Python engine.
- **TaxPack-Driven Rules & Interview:** Jurisdiction- and year-specific tax rules, intake bindings, lookup tables, PDF widget maps, and guided interview flows live inside SHA-256-verified **TaxPack** bundles (`taxpacks/<jurisdiction>-<year>/`), keeping runtime code jurisdiction-agnostic.

---

## 2. System Overview

SwiftFile is a **Tauri** desktop app (**Rust** shell + **React / TypeScript / Vite** UI) supervising a bundled **Python** engine sidecar over newline-delimited **JSON-RPC 2.0** (`stdin`/`stdout`, no open TCP ports).

```text
Tauri Shell (src-tauri/)
  └── React UI (ui/src/) — Profile, Documents, Guided Interview, Forms & Trace, Review & File
        │ invoke("rpc_call") -> JSON-RPC 2.0 over stdin/stdout
        ▼
Python Engine Sidecar (src/swiftfile/)
  ├── storage/     Encrypted .swiftfile container (Argon2id + AES-256-GCM)
  ├── ingest/      Local digital PDF, CSV, and TXF parsers + offline ONNX brokerage reader
  ├── model/       TaxReturnInput (persisted source of truth)
  ├── taxpack/     SHA-256 TaxPack loader and Pydantic artifact schemas
  ├── engine/      Declarative intake evaluator + sandboxed restricted-Python DSL runner
  ├── flow/        TaxPack v2 interview condition evaluator, planner, and static auditor
  ├── trace/       Calculation provenance DAG and citation records
  ├── validation/  Pre-filing diagnostics and invariants
  └── export/      Official AcroForm PDF filler and portal copy-paste guides
```

---

## 3. Repository Layout

```text
swiftfile/
├── src/swiftfile/       # Python runtime engine & JSON-RPC server
├── ui/src/              # React + TypeScript frontend
│   ├── components/
│   │   ├── docEditors/  # Reusable inline editors (1098, 1098-E, 1098-T, 1099-SA, 1095-A)
│   │   ├── interview/   # Hub + Guided Mode + Topic Walkthrough renderer
│   │   └── ...          # Profile, Documents, W-2/Brokerage review, Forms, Review, Compare
│   ├── ipc/             # Typed Tauri RPC and native dialog bindings
│   └── types/           # TypeScript mirror of TaxReturnInput and evaluation payloads
├── src-tauri/           # Rust Tauri shell, sidecar supervisor, CSP, OS file dialogs
├── taxpacks/            # Bundled SHA-256-verified TaxPacks (federal, ca, ny, ma, md, va)
├── scripts/             # TaxPack fetcher and PyInstaller sidecar bundler
└── tests/               # Engine, flow, ingest, storage, and export test suites
```

---

## 4. Data & Evaluation Pipeline

1. **Persisted Input (`src/swiftfile/model/`):**
   - `TaxReturnInput` is the sole persisted taxpayer state: filers, filing status, address, dependents, `state_residencies`, source documents (`W2`, `1099-INT/DIV/B/NEC/R/G/MISC/OID/SA`, `SSA-1099`, `1098`, `1098-E`, `1098-T`, `1095-A`), manual overrides (`manual_facts`, `manual_choices`, `elections`, `manual_rows`), and interview progress (`interview_answers`, `topic_states`). Derived calculations are never stored as truth.
2. **Declarative Intake (`src/swiftfile/engine/intake.py`):**
   - Evaluates each TaxPack's `intake-bindings.json` and optional sandboxed `input-rules.py` to compile `TaxReturnInput` (and evaluated Federal outputs for state packs) into canonical inputs with `SourceContribution` provenance, then overlays explicit user answers.
3. **Sandboxed Rules Execution (`src/swiftfile/engine/runner.py`):**
   - Verifies TaxPack SHA-256 digests (`taxpack/loader.py`) and AST-validates restricted-Python rule modules before executing in a locked-down namespace.
   - Evaluates Federal first, then each resident state with an installed TaxPack.
   - Selects the active return family (`@decision_rule(..., kind="filing")`), evaluates schedule applicability (`kind="schedule"`) so schedules activate automatically from taxpayer facts, and demand-evaluates all active form fields with memoization, cycle detection, and full provenance traces (`FieldTraceNode`).
4. **Validation (`src/swiftfile/validation/`):**
   - Runs pre-filing checks on every evaluation, blocking export on hard errors (missing identity/address/filing status, invalid dates, rule cycles, negative total tax) and surfacing warnings (e.g., refund-filing recommendations and required statements).

---

## 5. Guided Interview (`src/swiftfile/flow/`, `ui/src/components/interview/`)

Each TaxPack ships a verified `interview.json` (schema v2) defining plain-English **Essentials**, **Categories**, and **Life-Event Topics** with ordered, branching steps:

- **Stateful Plan Rendering:** `build_interview_plan()` evaluates declarative `show_when` and `auto_suggested_when` conditions against profile data, source documents, compiled intake values, and evaluated form semantics—returning a `JurisdictionInterviewPlan` with live values, `auto_filled` provenance badges, and computed summary metrics.
- **Hub + Guided Mode:** Step 3 opens to a searchable Topic Hub (Essentials, document-triggered *Recommended for You* cards, and Federal/State category tabs) with a **"Walk me through everything"** linear walkthrough and inline reusable editors for `1098`, `1098-E`, `1098-T`, `1099-SA`, and `1095-A` synced 1:1 with Screen 2.
- **Completeness & Forms Mode:** Uncurated active-form inputs surface automatically under optional follow-up fields, and manual schedule overrides stay tucked inside Forms Mode alongside line-by-line provenance ("Explain This Line") and live PDF previews.
- **Audit Gate (`src/swiftfile/flow/audit.py`):** Validates control/type alignment, condition reachability, copy quality, and topic-level schedule auto-activation (`python3 -m swiftfile.flow.audit`).

---

## 6. Document Ingestion (`src/swiftfile/ingest/`)

- **Manual Entry:** Box-mirrored editors for W-2, 1099s, 1098s, SSA-1099, and 1095-A.
- **Local Digital PDF Extraction:** PDFium (`pypdfium2`) and `pypdf` read local PDFs (no OCR in v1; scanned PDFs without usable text or form fields prompt for manual entry).
  - **W-2 PDFs:** Extracted via named form fields, the standard W-2 grid anchored on Boxes 1–3, or labeled text lines. Copies are compared by employer, employee, control number, year, and federal amounts; state copies can contribute additional rows. Field status and normalized page coordinates travel with the draft only ("Verified" means matching copies, not independent tax verification).
  - **Brokerage PDFs:** A checksum-verified BiGRU runs offline with ONNX Runtime to classify masked table rows and detect section boundaries, form, term, basis reporting, Form 8949 box, and proceeds treatment. The local reader resolves printed amounts in integer cents, checks totals, and retains source coordinates. Model-assisted stock drafts require a corroborated A or D category; options, digital assets, missing basis, and conflicts require review. A deterministic reader remains available if the model cannot load. Training and datasets live in `swiftfile-parser`.
- **CSV / TXF Brokerage Imports (`csv_txf.py`):** Imports 1099-B / Form 8949 lots and supports Category A/D summary entry.
- **Mandatory Review:** W-2 review pairs an in-memory PDFium page image beside editable fields (copy switching, zoom, box highlight) and blocks on missing required fields, conflicts, or year mismatches.

---

## 7. Export, Sidecar IPC & Encrypted Storage

- **Filing Outputs (`src/swiftfile/export/`):**
  - **Filled AcroForm PDFs (`pdf_filler.py`):** Deterministically fills frozen `template.pdf` widgets via `widget-map.json` (handling whole-dollar rounding, split boxes, SSN/EIN/date formatting, and checkbox `on_state`s) into individual forms and attachment-ordered combined packets, with optional flattening.
  - **Portal Filing Guide (`portal_guide.py`):** In-app and standalone offline HTML copy-paste checklist for IRS Free File Fillable Forms, state portals (e.g., CA CalFile), and paper filing.
  - **Filed Return Comparison (`comparison.py`):** Compares evaluated return lines against an uploaded filed PDF return.
- **Sidecar IPC (`src/swiftfile/rpc/server.py`, `src-tauri/src/sidecar.rs`):**
  - Release builds bundle the Python engine via PyInstaller (`bundle.externalBin`); dev mode (`cargo tauri dev`) spawns `python3 -m swiftfile.rpc` from `SWIFTFILE_PYTHON` / `.venv`.
  - Core JSON-RPC methods: `system.info`, `return.{metadata,open,save,evaluate}`, `ingest.{parse_file,preview_page,filed_return}`, `eval.{summary,comparison_lines,get_form,explain_field}`, and `export.{preview_pdf,portal_guide,filing_packet}`.
  - Native OS dialogs (`@tauri-apps/plugin-dialog`) mediate all file access.
- **Encrypted Storage (`src/swiftfile/storage/`):**
  - `.swiftfile` files store a zero-PII header (`SWFT` magic, version, Argon2id KDF params, AES-GCM nonce, `tax_year`, `updated_at`) as AAD authenticating an AES-256-GCM encrypted, compressed JSON payload of `TaxReturnInput` + carryover summary. Writes are atomic (`temp -> fsync -> rename`), and PII is never logged.
