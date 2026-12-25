#!/bin/bash
# Run in the native Python release environment. On macOS use build_macos.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
case "$(uname -s)" in
  Darwin) [[ "${1:-}" == app ]] || exec bash scripts/build_macos.sh; bundles=app ;;
  Linux) bundles=deb,rpm ;;
  MINGW*|MSYS*) bundles=nsis ;;
  *) echo "Unsupported build host" >&2; exit 1 ;;
esac
npm --prefix ui ci --no-audit --no-fund
python scripts/build_sidecar.py
python -m scripts.release_notices
npx --yes --package=@tauri-apps/cli@2.13.1 tauri build --ci --bundles "$bundles" \
  --no-sign --config src-tauri/tauri.release.conf.json -- --locked
version=$(node -p "require('./src-tauri/tauri.conf.json').version")
bundle=src-tauri/target/release/bundle
case "$bundles" in
  nsis)
    cp "$bundle"/nsis/*-setup.exe "dist/SwiftFile_${version}_windows_x64_setup.exe" ;;
  deb,rpm)
    cp "$bundle"/deb/*.deb "dist/SwiftFile_${version}_amd64.deb"
    cp "$bundle"/rpm/*.rpm "dist/SwiftFile_${version}_x86_64.rpm" ;;
esac
