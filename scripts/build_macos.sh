#!/bin/bash
# Build the ad hoc signed Apple Silicon DMG without Finder automation.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ "$(uname -sm)" == "Darwin arm64" ]] || { echo "Requires an Apple Silicon Mac" >&2; exit 1; }
version=$(node -p "require('./src-tauri/tauri.conf.json').version")
python=(uv run --isolated --no-project --python 3.12 --with-requirements scripts/requirements-macos.txt python)
npm --prefix ui ci
"${python[@]}" scripts/build_sidecar.py
"${python[@]}" scripts/release_notices.py
cargo tauri build --ci --bundles app --no-sign --config src-tauri/tauri.release.conf.json \
  --config '{"bundle":{"resources":{"../dist/THIRD-PARTY-NOTICES.txt":"THIRD-PARTY-NOTICES.txt"}}}' \
  -- --locked

app=src-tauri/target/release/bundle/macos/SwiftFile.app
# Keep PyInstaller's signature on the engine so its own Python library can load.
cmp src-tauri/binaries/swiftfile-engine-aarch64-apple-darwin "$app/Contents/MacOS/swiftfile-engine"
cmp LICENSE "$app/Contents/Resources/LICENSE"
cmp dist/THIRD-PARTY-NOTICES.txt "$app/Contents/Resources/THIRD-PARTY-NOTICES.txt"
codesign --force --sign - --options runtime "$app"
codesign --verify --deep --strict "$app"
SWIFTFILE_TAXPACK_DIR="$PWD/$app/Contents/Resources/taxpacks" \
  "$app/Contents/MacOS/swiftfile-engine" <<< '{"jsonrpc":"2.0","method":"system.info","id":1}'

stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
ditto "$app" "$stage/SwiftFile.app"
ln -s /Applications "$stage/Applications"
cp LICENSE dist/THIRD-PARTY-NOTICES.txt "$stage/"
dmg="SwiftFile_${version}_aarch64.dmg"
hdiutil create -ov -srcfolder "$stage" -volname SwiftFile -fs HFS+ -format UDZO "dist/$dmg"
hdiutil verify -quiet "dist/$dmg"
cd dist
shasum -a 256 "$dmg" > "$dmg.sha256"
