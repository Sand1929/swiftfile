# SwiftFile Architecture

SwiftFile is a free, local, open-source, deterministic desktop tax preparation application.

It follows a clean **compiler + runtime** split across two repositories:

- **`swiftfile-utilities` (build-time compiler & verifier):** Ingests official government PDFs and instructions, extracts AcroForm widget maps and lookup tables, generates restricted-Python tax rules and applicability decisions, and verifies them against Catala statutory models and PolicyEngine-US. Publishes versioned **TaxPack** release artifacts per `(jurisdiction, tax_year)`.
- **`swiftfile` (this repository — local runtime desktop app):** Bundles verified TaxPacks with zero LLM or cloud dependencies. Collects taxpayer inputs and source documents (W-2, 1099s, etc.), compiles them to canonical tax facts, executes TaxPack rules deterministically with full provenance tracing, and exports filled official PDFs and portal filing guides for IRS and state filing portals.

See [`docs/taxpack-spec.md`](taxpack-spec.md) for the normative artifact contract between the two repositories.

---

## 1. Design Principles

1. **Deterministic & Auditable:** Given the same `ReturnDocument` and pinned TaxPacks, computation produces bit-for-bit identical results. Money is represented in exact cents (`int` / exact `Decimal`), never binary floating-point. Every computed line retains a provenance DAG linking back to source document boxes, lookup table rows, and IRS/state instruction quotes.
2. **Offline-First & Private:** All parsing, calculation, storage, and PDF generation run strictly on the user's machine. Zero outbound network calls at runtime, enforced by Tauri's Content Security Policy (CSP) and a network-free Python engine.
3. **Document-First UX, Rules-Driven Precision:** Users enter source documents (W-2s, 1099s, 1098s) and answer plain-language questions, never raw IRS line IDs. A deterministic compiler maps source documents to the canonical input vocabulary shared across Federal and state TaxPacks so shared facts are entered once.
4. **Zero-Reimplementation Rules Execution:** The desktop app executes the exact restricted-Python DSL verified by `swiftfile-utilities` rather than reimplementing tax formulas in JavaScript or Rust.

---

## 2. High-Level System Architecture

SwiftFile is packaged as a **Tauri** desktop application with a **React + TypeScript** frontend and a bundled **Python** engine sidecar communicating over `stdin`/`stdout` JSON-RPC 2.0 (no open local TCP sockets).

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ Tauri Desktop Shell (Rust)                                              │
│  - Native window, menus, OS file dialogs, strict offline CSP            │
│  - Supervises bundled Python engine sidecar via stdin/stdout JSON-RPC   │
│  - Optional OS Keychain integration for return passphrase               │
├─────────────────────────────────────────────────────────────────────────┤
│ Frontend (React + TypeScript + Vite)                                    │
│  - Curated Interview Flow + Dynamic Registry Prompt Renderer            │
│  - Split-Screen Document Entry & Digital PDF/CSV/TXF Verification       │
│  - Forms Mode + PDF.js Form Preview + "Explain This Line" Trace Drawer  │
│  - Portal Filing Companion (IRS Free File Fillable Forms / CA CalFile)  │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │ Tauri invoke() -> JSON-RPC 2.0
                                    │ (newline-delimited stdin/stdout)
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Python Engine Sidecar (src/swiftfile/)                                  │
│                                                                         │
│  ┌─────────────────────┐      ┌──────────────────────────────────────┐  │
│  │ Encrypted Storage   │      │ Document Ingestion (v1: No OCR)      │  │
│  │ (.swiftfile file)   │      │ Digital PDF parsers + CSV/TXF 1099-B │  │
│  └──────────┬──────────┘      └──────────────────┬───────────────────┘  │
│             ▼                                    ▼                      │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ ReturnDocument (Pydantic source-of-truth: household, docs, facts) │  │
│  └───────────────────────────────┬───────────────────────────────────┘  │
│                                  │ Document-to-Fact Compiler            │
│                                  │ + Federal -> State Bridge            │
│                                  ▼                                      │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │ TaxPack Runtime Engine (Sandboxed Restricted-Python DSL)          │  │
│  │  - Loads & SHA-256 verifies bundled TaxPacks (federal/2025, ca/..)│  │
│  │  - Return-family & schedule selection (@decision_rule)            │  │
│  │  - Demand-driven memoized field evaluation + provenance DAG       │  │
│  └──────────┬────────────────────────────────────┬───────────────────┘  │
│             ▼                                    ▼                      │
│  ┌─────────────────────┐              ┌──────────────────────────────┐  │
│  │ Validation Engine   │              │ Filing Packet Exporter       │  │
│  │ Errors, warnings,   │              │ Filled AcroForm PDFs,        │  │
│  │ required statements │              │ Overflow Statements,         │  │
│  └─────────────────────┘              │ Portal Copy-Paste Guide      │  │
│                                       └──────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Repository Layout

```text
swiftfile/
├── docs/
│   ├── architecture.md            # This document
│   └── taxpack-spec.md            # Versioned TaxPack artifact & runtime contract
├── src/swiftfile/                 # Internal Python application engine
│   ├── model/                     # Persisted Pydantic models (ReturnDocument, W2, 1099s, Money)
│   ├── storage/                   # Encrypted .swiftfile container (Argon2id + AES-256-GCM)
│   ├── taxpack/                   # TaxPack archive loader, SHA-256 verifier, schema models
│   ├── compiler/                  # Source documents -> canonical facts + cross-jurisdiction bridges
│   │   ├── documents/             # Per-document aggregators (w2, 1099_int, 1099_div, 1099_b, ...)
│   │   └── bridges/               # Federal -> State bridges (ca.py, future ny.py, ma.py, ...)
│   ├── engine/                    # Sandboxed DSL executor, Money type, decision/schedule resolver
│   ├── trace/                     # Calculation provenance DAG & citation formatting
│   ├── ingest/                    # Deterministic digital PDF & CSV/TXF parsers (no OCR in v1)
│   ├── validation/                # Pre-filing diagnostics, math invariants, smart tax warnings
│   ├── export/                    # AcroForm PDF filler, overflow statements, portal filing guide
│   ├── flow/                      # Curated interview FlowGraph + dynamic prompt grouping
│   └── rpc/                       # Newline-delimited JSON-RPC 2.0 server over stdin/stdout
├── ui/                            # React + TypeScript + Vite frontend
│   └── src/
│       ├── ipc/                   # Typed Tauri command bindings
│       ├── screens/               # Curated interview screens + dynamic registry prompt renderer
│       ├── documents/             # Box-mirrored W-2 / 1099 editors + split-screen import review
│       ├── forms/                 # Forms Mode inspector + PDF.js preview + trace drawer
│       └── export/                # Filing Packet export + IRS FFFF / CA CalFile copy companion
├── src-tauri/                     # Rust Tauri shell
│   ├── src/
│   │   ├── main.rs                # Window lifecycle, CSP, menus
│   │   ├── sidecar.rs             # Python sidecar spawning, framing, crash recovery
│   │   └── commands.rs            # Thin Tauri commands + native file dialogs
│   ├── resources/taxpacks/        # Fetched & verified TaxPacks bundled into releases (gitignored)
│   └── binaries/                  # Built Python sidecar binary (gitignored)
├── taxpacks/                      # Committed unpacked verified TaxPacks (e.g., federal-2025, ca-2025)
├── taxpacks.lock.json             # Optional pinned public release archives for additional/archived packs
├── scripts/
│   ├── fetch_taxpacks.py          # Downloads and verifies optional TaxPacks from public releases
│   └── build_sidecar.py           # Bundles Python engine + PyMuPDF for Tauri externalBin
└── tests/
    ├── model/
    ├── engine/
    ├── compiler/
    ├── ingest/
    └── export/
```

> **Note on starter rules:** The initial hand-written starter rules under `src/swiftfile/rules/federal/ty2025/` are superseded by the TaxPack runtime engine (`src/swiftfile/engine/`) once Milestone 2 lands, keeping a single source of truth verified by `swiftfile-utilities`.

---

## 4. Core Data Layers

### 4.1 Persisted Return Model (`src/swiftfile/model/`)

`ReturnDocument` is the **only** taxpayer state persisted to disk. Derived tax calculations, form field values, and UI state are never persisted as authoritative truth (a non-authoritative carryover summary may be stored alongside it for next-year import).

Key components of `ReturnDocument`:

- **Metadata:** `schema_version`, `tax_year`, `taxpack_versions` (which TaxPack versions last evaluated the return).
- **Household:** `primary_filer`, `spouse`, `filing_status`, `address`, `dependents` (with TIN, DOB, relationship, months lived, student/disabled flags).
- **Jurisdictions & Residency:** `state_residencies` (`state`, `status: full_year | part_year | nonresident`, optional residency date ranges) used to select state TaxPacks and return families (e.g., CA `540` vs `540NR`).
- **Source Tax Documents (`source_documents.py`):**
  - `W2`: Employer info + EIN, Federal Boxes 1–6, Box 10 (dependent care), Box 12 (`list[Box12Item(code, amount)]`), Box 13 checkboxes (`statutory_employee`, `retirement_plan`, `third_party_sick_pay`), Box 14 (`list[Box14Item(label, amount)]`, e.g., CA SDI/VPDI), and Boxes 15–20 (`list[W2StateRow]` for state/local wages & withholding).
  - `Form1099INT`: Boxes 1, 2, 3 (US savings bonds / Treasury obligations), 4, 6 (foreign tax), 8 (tax-exempt interest), 11–13 (bond premium), plus state rows.
  - `Form1099DIV`: Boxes 1a, 1b, 2a, 2b, 3, 4, 5 (Section 199A), 7 (foreign tax), 12 (exempt-interest dividends), plus state rows.
  - `Form1099B`: Individual lots (description, date acquired, date sold, proceeds, cost basis, wash sale / adjustment code & amount, term, IRS basis-reporting category `A`/`B`/`D`/`E`) and optional broker summary totals for Category A/D no-adjustment reporting.
  - `Form1099NEC`, `Form1099MISC`, `Form1099R`, `Form1099G`, `Form1099SSA`, `Form1098`, `Form1098T`, `Form1095A`, `Form1099SA` / `Form5498SA`.
- **Direct Answers & Elections:**
  - `manual_facts: dict[str, Any]` (scoped or canonical fact IDs not produced by a structured source document, e.g., Schedule A charitable gifts, Schedule C expenses, CA Form 3853 coverage months).
  - `manual_choices: dict[str, str]`
  - `elections: dict[str, bool]`
  - `manual_rows: dict[str, list[dict[str, Any]]]` (repeatable rows not already generated from source documents).

### 4.2 Document-to-Fact Compiler & Cross-Jurisdiction Bridge (`src/swiftfile/compiler/`)

TaxPack rules consume canonical fact/choice/election IDs (e.g., `wages_salaries_tips`, `taxable_interest`, `filing_status`, `federal_adjusted_gross_income`) rather than raw W-2 objects. The compiler bridges these layers deterministically:

1. **Household Compilation:** Maps `ReturnDocument` filers, spouse, filing status, and dependents directly to the canonical cross-jurisdiction vocabulary (`CANONICAL_CORE_INPUTS` from `swiftfile-utilities`), plus tax-year derived indicators (such as age-65-or-older cutoffs computed from `date_of_birth` and `tax_year`).
2. **Document Aggregation with Provenance:**
   - Each document compiler sums or projects relevant boxes into canonical facts and `row_inputs` (e.g., W-2 Box 1 → `wages_salaries_tips`, Box 2 → federal withholding, Box 12 code `W` → employer HSA contributions, Box 16/17 filtered by state → state wages & withholding).
   - Every compiled fact carries `SourceContribution` records (document ID, employer/payer name, box number, amount) so provenance traces all the way back to the user's W-2 or 1099.
   - Explicit precedence: compiled document facts serve as defaults; any explicit user manual override is tracked separately with a warning badge so silent drift is impossible.
3. **Federal → State Bridge (`compiler/bridges/`):**
   - Federal TaxPack always evaluates first. Federal rules never import or branch on state logic.
   - A jurisdiction bridge (starting with `bridges/ca.py`) projects evaluated Federal semantic outputs (`adjusted_gross_income` → `federal_adjusted_gross_income`, Schedule A/C/D/E totals, etc.) into the state's input workspace.
   - State bridges also surface deterministic state-conformity adjustments directly from source documents—for example, for California:
     - 1099-INT Box 3 (US Treasury interest) → CA Schedule CA subtraction.
     - 1099-G Box 1 (unemployment compensation) → CA Schedule CA subtraction.
     - W-2 Box 12 code `W` (employer HSA contributions) → CA Schedule CA addition (California does not conform to federal HSA exclusion).
     - W-2 Box 14 `CASDI` / `VPDI` → CA SDI withholding/excess facts.
     - `state_residencies` → `full_year_resident` and `california_filing_form` selection inputs.

---

## 5. TaxPack Runtime Engine & Provenance (`src/swiftfile/engine/`, `src/swiftfile/trace/`)

### 5.1 Sandboxed Execution
- Before loading any TaxPack, `swiftfile.taxpack` verifies every file's SHA-256 digest against `taxpack.json` (and in release mode, against `taxpacks.lock.json`).
- Each `field-rules.py` and decision module is AST-validated against the restricted-Python DSL whitelist (no imports, no attribute access outside permitted DSL values, no I/O, no `eval`/`exec`) and executed in a locked-down builtins namespace.
- All monetary operations use a strict `Money` type backed by exact `Decimal` cents (`100` cents = `$1`), rejecting implicit mixing of money and plain numbers.

### 5.2 Return-Family & Schedule Resolution
1. **Return Family Selection:** Evaluate return-level `@decision_rule(..., kind="filing")` modules together with taxpayer residency/preferences to select a single active return form per jurisdiction:
   - Federal: `federal.form1040` (or `federal.form1040sr` if opted in and eligible).
   - California: `ca.form540` (full-year resident), `ca.form5402ez` (if eligible and preferred), or `ca.form540nr` (part-year / nonresident).
   - Incompatible return families are excluded from the active evaluation context (enforcing `forms_compatible` isolation so competing semantic providers never collide).
2. **Schedule Applicability:** Evaluate `@decision_rule(..., kind="schedule")` for all schedules compatible with the active return to classify each as `required`, `optional`, or `not_applicable`.
3. **Refund-Filing Advisory:** If a return's filing decision is `not_required` but tax withholding or refundable credits (EITC, ACTC, CalEITC, etc.) exceed `$0`, surface an advisory recommending filing to claim the refund.

### 5.3 Demand-Driven Field Evaluation & Provenance Tracing
- Forms within a TaxPack can be mutually dependent at the form level (e.g., Form 1040 ↔ Schedules 1/2/3/A/8812) while remaining acyclic at the field level.
- The engine evaluates fields lazily with memoization and active-stack cycle detection (`evaluating` set), evaluating all target fields of the active return and required/opted-in schedules.
- During evaluation, the tracer records a `FieldTraceNode` for every computed field:
  - `field_id`, `form_id`, `line_id`, `value`, `mode`, `provides`
  - `upstream_fields`: field IDs read via `field()` / `semantic_value()`
  - `facts_read`: fact/choice/election IDs read (linked to `SourceContribution`s from the compiler)
  - `table_lookups`: `(table_id, keys, matched_row)`
  - `evidence`: `embedded(...)`, `instruction(...)`, and `table_evidence(...)` citations returned by the rule
  - `requirements`: any `require(...)` attachment/statement obligations triggered
- Unanswered inputs read on active forms (`unprovided_facts_read`) are collected and joined with `registry.json` metadata to drive dynamic follow-up prompts.

---

## 6. Document Ingestion (v1: Manual + Digital PDF / CSV / TXF)

Scanned/photo OCR is intentionally deferred to a later phase so v1 remains lightweight, fully offline, and high-precision.

1. **Box-Mirrored Manual Entry (Always Available):**
   - Editors mirror the physical box layout of W-2, 1099-INT, 1099-DIV, 1099-NEC, 1099-R, 1099-G, 1098, etc., with inline box tooltips and validation (e.g., SSN/EIN formatting, Box 2 ≤ Box 1 sanity check).
2. **Deterministic Digital PDF Extraction (`src/swiftfile/ingest/pdf/`):**
   - Uses PyMuPDF (`fitz`) locally to inspect text-selectable PDFs from payroll providers (ADP, Gusto, Workday, Rippling) and brokerages (Vanguard, Fidelity, Schwab, etc.).
   - Classifies the document type from form headers and extracts box values via layout/anchor parsers.
   - **Scanned PDF Detection:** If a PDF contains no extractable text layer, SwiftFile informs the user immediately and opens the PDF side-by-side next to the manual box-mirrored editor so they can transcribe it effortlessly without switching windows.
3. **Structured Brokerage Importers (`src/swiftfile/ingest/csv_txf.py`):**
   - Imports **TXF** (Tax Exchange Format) and **CSV** files for Form 1099-B / Form 8949 stock/ETF/crypto lots, plus supports IRS Category A/D summary entry when basis is reported with no adjustments.
4. **Mandatory Verification Step:**
   - Every imported document opens in a split-screen **Review & Confirm** view (PDF preview on the left via PDF.js, parsed boxes on the right with missing/unusual fields highlighted). Nothing is committed to `ReturnDocument` until the user confirms.

---

## 7. User Experience & Hybrid Flow Engine

SwiftFile combines a **curated interview** for the common path with **schema-driven dynamic prompts** for the long tail of all TaxPack forms:

1. **Curated Interview Sections (`src/swiftfile/flow/`):**
   - **Profile & Residency:** Filers, filing status, address, dependents, states lived/worked in.
   - **Income:** Document Hub for W-2s, 1099-INT, 1099-DIV, 1099-B, 1099-NEC/Schedule C, 1099-R, 1099-G, and other income.
   - **Deductions & Adjustments:** HSA (Form 8889), IRA, student loan interest, and Standard vs. Itemized (Schedule A) with live Federal & CA comparison.
   - **Credits:** Child Tax Credit (Schedule 8812), Dependent Care (Form 2441), Education (Form 8863), Saver's Credit (Form 8880), Marketplace Health Insurance (Form 8962).
   - **State Return (CA, expandable):** Pre-populated from Federal; focuses only on state-specific items (residency dates, CA health coverage / Form 3853, Renter's Credit, Schedule CA adjustments, CA estimated tax payments).
   - **Review & File:** Pre-filing diagnostics, forms inspection, PDF export, and Portal Filing Companion.
2. **Dynamic Prompt Fallback:**
   - Any unanswered `fact`/`choice`/`election` in `unprovided_facts_read` for an active form/schedule that is not bound to a curated screen is automatically grouped by `(form_id, section)` and rendered using its `label`, `description`, `type`, and `options` from `registry.json` and `field-rules.py`.
   - This ensures every form in a TaxPack (all 34 Federal + 45 CA forms and future states) is immediately completable without hand-coding screens for rare schedules.
3. **Forms Mode & Live Explainability:**
   - Persistent **Live Summary Banner** showing Federal and State Refund / Amount Owed updating on every edit.
   - **Forms Mode** lists all active forms and populated lines alongside a live PDF.js preview. Clicking any value opens the **"Explain This Line"** drawer displaying the provenance DAG, contributing W-2/1099 boxes, lookup table match, and official instruction quotes.

---

## 8. Pre-Filing Validation & Diagnostics (`src/swiftfile/validation/`)

Runs deterministically on every evaluation and blocks final export on hard errors:

- **Blocking Errors:** Missing required identity fields (SSN/ITIN, DOB, address), invalid TIN/EIN format, MFJ without spouse, unresolved required inputs on active forms, engine invariant violations (cycles, fractional cents on whole-dollar lines, return-family conflict).
- **Review Warnings:**
  - W-2 Box 12 code `W` present without HSA Form 8889 coverage details.
  - Standard vs. Itemized comparison for both Federal and State (highlighting split opportunities, e.g., taking Federal standard deduction while itemizing on CA).
  - Potential credit eligibility prompts (CA Renter's Credit, EITC, Saver's Credit).
  - Filing-for-refund notice when filing is not legally required but withholding > $0.
- **Required Statements Checklist:** Populated from `require(...)` calls emitted during rule evaluation.

---

## 9. Filing Packet & Portal Submission Outputs (`src/swiftfile/export/`)

Because individual taxpayers submit returns via official government portals (**IRS Free File Fillable Forms**, **CA CalFile**, etc.) or paper mail rather than raw IRS MeF XML (which requires EFIN transmitter credentials), export produces three deliverables:

1. **Filled Official AcroForm PDFs (`export/pdf_filler.py`):**
   - Uses PyMuPDF and each form's frozen `widget-map.json` + pinned `template.pdf` to fill every populated widget deterministically:
     - Applies formatting rules per `value_type` and `field-map.json` `component` (whole-dollar rounding, split dollar/cent boxes, SSN/EIN formatting, date components, exact checkbox/radio `on_state` values).
     - Generates **Overflow / Continuation Statement PDFs** (`export/statements.py`) when lists exceed physical PDF row capacity (e.g., >4 dependents, >14 Form 8949 trades, >14 Schedule B payers).
     - Produces both **individual form PDFs** and **combined filing packet PDFs** (`Federal-2025-Return.pdf`, `CA-2025-Return.pdf`) ordered by official Attachment Sequence Number, with an option to flatten widgets for reliable printing.
2. **Interactive Portal Filing Guide ("Copy-Paste Companion"):**
   - Available in-app and exported as a standalone offline HTML/PDF checklist, organized by portal (**IRS Free File Fillable Forms**, **CA CalFile**, and **Paper Mail**).
   - Displays every active form in exact portal sequence with only non-blank lines: `Line # | Label | Exact Value | [Copy] | [✓ Entered]`.
   - Includes portal-specific guidance (e.g., entering W-2s first in Free File Fillable Forms and cross-checking auto-calculated totals, paper-filing Copy B W-2 attachment reminders, and official mailing addresses / payment portal links).
3. **Carryover & Audit Snapshot:**
   - Stored inside the encrypted `.swiftfile` file (and optionally exported as JSON) with TaxPack version hashes and key carryovers (prior-year AGI for e-file identity verification, capital loss carryovers, employer/payer directory) for next tax year.
   - Clean extension point for future IRS MeF / state XML exporters without changing the engine or UI.

---

## 10. Tauri Shell, Sidecar IPC & Local Security

### 10.1 Sidecar IPC Protocol (`src/swiftfile/rpc/`, `src-tauri/src/sidecar.rs`)
- In release builds, the Python engine is bundled via PyInstaller (`scripts/build_sidecar.py`) into a single platform binary declared in Tauri `bundle.externalBin` (`swiftfile-engine-<target-triple>`). In development (`cargo tauri dev`), `src-tauri/src/sidecar.rs` automatically detects `SWIFTFILE_PYTHON`, `VIRTUAL_ENV`, or `.venv` and spawns `python3 -m swiftfile.rpc.server` directly against `src/` and `taxpacks/`.
- Communication uses **newline-delimited JSON-RPC 2.0** over `stdin`/`stdout` (UTF-8) with zero local HTTP servers or open TCP ports. `stderr` is reserved for sanitized, non-PII diagnostic logs.
- All file and folder paths are selected via Tauri native OS dialogs (`@tauri-apps/plugin-dialog`) so the frontend never holds arbitrary filesystem access.

Core RPC methods:
- `system.info` — engine version, loaded TaxPacks & SHA-256 digests
- `return.new` / `return.open` / `return.save` / `return.close`
- `return.update_profile` / `return.upsert_document` / `return.delete_document` / `return.set_facts` / `return.set_rows`
- `ingest.parse_file` — parse digital PDF / CSV / TXF into candidate document(s)
- `eval.summary` — active forms, refund/owed, unanswered prompts, diagnostics
- `eval.get_form` / `eval.explain_field`
- `export.preview_pdf` / `export.filing_packet`

### 10.2 Encrypted Storage (`src/swiftfile/storage/`)
Tax returns are saved as `.swiftfile` encrypted files:
- **Header (unencrypted, zero PII):** magic bytes (`SWFT`), format version, KDF parameters (`Argon2id` salt/memory/iterations), AES-GCM nonce, and non-sensitive metadata (`tax_year`, `updated_at`) for listing recent returns.
- **Payload (encrypted):** AES-256-GCM (with header bytes as AAD) wrapping zstd/gzip-compressed UTF-8 JSON of `ReturnDocument` + carryover snapshot.
- **Safety:** Atomic write (`temp file -> fsync -> rename`) with rotating local backups. Optional passphrase caching in the OS Keychain (macOS Keychain / Windows Credential Manager / Linux Secret Service) via Rust.
- **Zero-PII Logging:** SSNs, TINs, names, addresses, and dollar amounts are never written to logs or crash reports. Temporary PDF previews stay in memory or restricted app-private temp storage wiped on exit.

---

## 11. Implementation Milestones

1. **Milestone 1 — TaxPack Builder & Loader:** Implement `build_taxpack` in `swiftfile-utilities` (emitting `taxpack.json`, `widget-map.json`, pinned `template.pdf`, rules, decisions, and tables) and `src/swiftfile/taxpack/` + `taxpacks.lock.json` + `scripts/fetch_taxpacks.py` in this repo.
2. **Milestone 2 — Headless Engine, Compiler & PDF Export (Federal + CA):** Build `engine/`, `trace/`, expanded `model/`, `compiler/` + `bridges/ca.py`, `validation/`, and `export/pdf_filler.py`. Verify end-to-end against golden Federal + CA taxpayer fixtures.
3. **Milestone 3 — Tauri Shell, Sidecar IPC & Encrypted Storage:** Scaffold `src-tauri/`, `ui/`, `src/swiftfile/rpc/`, `src/swiftfile/storage/`, and `scripts/build_sidecar.py`.
4. **Milestone 4 — Guided Interview, Digital Ingestion & Portal Companion:** Implement curated screens, dynamic `registry.json` prompt renderer, split-screen digital PDF & CSV/TXF import verification, Forms Mode + "Explain This Line" drawer, and IRS FFFF / CA CalFile Copy-Paste Companion.
5. **Milestone 5 — State Expansion & Optional Local OCR:** Add NY, MA, VA, MD TaxPacks + state bridges, and introduce optional OS-native/local OCR for scanned W-2/1099 PDFs.
