# SwiftFile

Free, local, open-source, deterministic desktop tax software.

- **Architecture:** See [`docs/architecture.md`](docs/architecture.md)
- **TaxPacks:** Verified, unpacked TY2025 Federal and California TaxPacks are committed directly under `taxpacks/` so contributors can clone, run tests, and audit every tax rule offline with zero external tooling.

## Local Development Quickstart

### Prerequisites
- Python 3.11+ (`pip install -e ".[dev]"`)
- Node.js 20+ (`npm --prefix ui install`)
- Rust (`rustup`) and Tauri CLI (`cargo install tauri-cli`) for launching the desktop window

### 1. Run the Python Engine Tests & Static Checks
Headless engine, compiler, PDF export, storage, and ingestion tests run directly against the committed `taxpacks/` (34 Federal + 45 California TY2025 forms):

```bash
python3 -m pytest
python3 -m ruff check src tests scripts
MYPYPATH=src python3 -m mypy --explicit-package-bases src tests scripts
```

### 2. Run the Tauri Desktop App (Single Command)
```bash
cargo tauri dev
```

In development mode:
- Tauri starts Vite (`ui/`) with instant hot reload inside the native desktop window.
- `src-tauri/src/sidecar.rs` automatically detects your active Python virtual environment (`SWIFTFILE_PYTHON`, `VIRTUAL_ENV`, or `.venv`) and spawns `python3 -m swiftfile.rpc.server` over `stdin`/`stdout` (zero open TCP sockets) against `src/` and `taxpacks/`.
- Native OS file/folder dialogs are used for opening/saving encrypted `.swiftfile` returns, importing digital W-2/1099 PDF/CSV/TXF files, and exporting Filing Packets.

### 3. Build a Standalone Release Installer
```bash
# 1. Bundle the Python engine + PyMuPDF into src-tauri/binaries/swiftfile-engine-<target-triple>
python3 scripts/build_sidecar.py

# 2. Build ui/dist, compile Rust release binary, and bundle sidecar + taxpacks/
cargo tauri build --config src-tauri/tauri.release.conf.json
```

### 4. Updating or Adding TaxPacks (Maintainers)
- **Core active TaxPacks** live unpacked in `taxpacks/<jurisdiction>-<tax_year>/` (SHA-256 verified by `taxpack.json`) for zero-setup development and diffable rule auditing in PRs.
- **Additional / archived state-year TaxPacks** can be distributed via public GitHub Releases on this repo and fetched with `PYTHONPATH=src python3 scripts/fetch_taxpacks.py` (pinned by SHA-256 in `taxpacks.lock.json`).
- Set `SWIFTFILE_TAXPACK_DIR=/path/to/local/taxpacks` to test custom or unreleased packs locally.
