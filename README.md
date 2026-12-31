# SwiftFile

Free, local, open-source, deterministic desktop tax software.

- **License:** [GNU Affero General Public License v3.0 only](LICENSE) (`AGPL-3.0-only`).
- **Architecture:** See [`docs/architecture.md`](docs/architecture.md)
- **TaxPacks:** Verified, unpacked 2025 Federal, California, Massachusetts, Maryland, New York and Virginia TaxPacks are committed under `taxpacks/`.

## Compare a filed 2025 return

1. Select the states you filed in under **Profile & Residency**. Enter your documents and answers so SwiftFile can calculate the same year's returns.
2. Open **Compare Filed Return** and choose Federal or a state. Check that the displayed form matches your filed copy.
3. Enter amounts by line, or choose **Read filed PDF** for a digital copy matching the official form layout. Review the imported amounts. Scans, custom layouts and unreadable lines require manual entry.
4. Select **Differences & errors** to see where SwiftFile’s printed amounts differ. A positive difference means SwiftFile shows more on that line. **Unchecked nonzero** shows SwiftFile amounts still missing a filed value. Blank entries are skipped; enter `0` to compare a zero.

Comparison covers money amounts on the active main return for each jurisdiction. Use **Forms & Line Trace** to investigate calculations and schedules. Filed values stay in memory, separate from your tax inputs, saved file and exports. Opening another return or closing the app clears them.

## Local Development Quickstart

### Prerequisites
- Python 3.11+ (`pip install -e ".[dev]"`)
- Node.js 20+ (`npm --prefix ui install`)
- Rust (`rustup`) and Tauri CLI (`cargo install tauri-cli`) for launching the desktop window

### 1. Run the Python Engine Tests & Static Checks
Headless engine, compiler, PDF export, storage, and ingestion tests run directly against the committed `taxpacks/`:

```bash
python3 -m pytest
python3 -m ruff check src tests scripts
MYPYPATH=src python3 -m mypy --explicit-package-bases src tests scripts
npm --prefix ui test  # comparison tests, Node.js 22.6+
```

### 2. Run the Tauri Desktop App (Single Command)
```bash
cargo tauri dev
```

In development mode:
- Tauri starts Vite (`ui/`) with instant hot reload inside the native desktop window.
- `src-tauri/src/sidecar.rs` automatically detects your active Python virtual environment (`SWIFTFILE_PYTHON`, `VIRTUAL_ENV`, or `.venv`) and spawns `python3 -m swiftfile.rpc` over `stdin`/`stdout` (zero open TCP sockets) against `src/` and `taxpacks/`.
- Native OS file/folder dialogs are used for opening/saving encrypted `.swiftfile` returns, importing digital W-2/1099 PDF/CSV/TXF files, and exporting Filing Packets.

### 3. Build a Standalone Release Installer
The **Desktop packages** workflow builds on native GitHub runners. Choose `all` for all platforms or a single target for a rebuild. Each job tests the packaged engine before uploading installer and SHA-256 artifacts. Publishing is a separate step.

| Platform | Package | Build host |
| --- | --- | --- |
| macOS, Apple Silicon | ARM64 DMG | Apple Silicon Mac |
| macOS, Intel | x86-64 DMG | Intel Mac with Homebrew `openssl@3` |
| Windows x64 | NSIS installer & MSIX | Windows with MSVC, WebView2, and Windows SDK |
| Linux x86-64 | DEB and RPM | Ubuntu 24.04 with WebKitGTK 4.1 |

To build locally, use a fresh Python 3.12 virtual environment and a native Rust toolchain. The workflow lists the required Linux system packages. On Intel macOS, set `OPENSSL_DIR="$(brew --prefix openssl@3)"` and `OPENSSL_STATIC=1` in the environment before installing Python dependencies. On Windows run the script from Git Bash.

```bash
python -m pip install -r scripts/requirements-release.txt
bash scripts/build_desktop.sh
```

The build writes installers and third-party notices to `dist/`. Run `python scripts/check_package.py <installer>` to verify the packaged files, test a synthetic W-2 and return, and write the checksum. Windows installation tests run on disposable CI runners only. The Mac builds are ad hoc signed without Apple notarization; Windows and Linux builds are unsigned.

### 4. Updating or Adding TaxPacks (Maintainers)
- **Core active TaxPacks** live unpacked in `taxpacks/<jurisdiction>-<tax_year>/` (SHA-256 verified by `taxpack.json`) for zero-setup development and diffable rule auditing in PRs.
- **Additional / archived state-year TaxPacks** can be distributed via public GitHub Releases on this repo and fetched with `PYTHONPATH=src python3 scripts/fetch_taxpacks.py` (pinned by SHA-256 in `taxpacks.lock.json`).
- Set `SWIFTFILE_TAXPACK_DIR=/path/to/local/taxpacks` to test custom or unreleased packs locally.

## License and source

Copyright © 2026 Sand1929. You may use, modify, and redistribute SwiftFile under the [GNU AGPL version 3 only](LICENSE). SwiftFile comes without warranty. If you modify SwiftFile and let users interact with that modified version over a network, offer those users the corresponding source as described in section 13.

**App Store distribution:** As the copyright holder of SwiftFile, Sand1929 authorizes official distribution of SwiftFile binaries through the Apple App Store and Microsoft Store under their respective store terms (in addition to the GNU AGPL v3 terms applicable to the source repository). All bundled third-party runtime components use permissive open-source licenses.

Each [release](https://github.com/Sand1929/swiftfile/releases) links to its tagged source, including build scripts and TaxPacks. Third-party components retain their respective licenses; each release includes `THIRD-PARTY-NOTICES.txt`.
