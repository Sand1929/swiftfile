#!/bin/bash
# Build a native, ad hoc signed DMG without Finder automation.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ "$(uname -s)" == "Darwin" ]] || { echo "Requires macOS" >&2; exit 1; }
arch=$(uname -m)
if [[ "$arch" == arm64 ]]; then
  arch=aarch64
elif [[ "$arch" == x86_64 ]]; then
  export OPENSSL_DIR="$(brew --prefix openssl@3)"
  export OPENSSL_STATIC=1
else
  echo "Unsupported architecture: $arch" >&2
  exit 1
fi
version=$(node -p "require('./src-tauri/tauri.conf.json').version")
bash scripts/build_desktop.sh app

app=src-tauri/target/release/bundle/macos/SwiftFile.app
# Keep PyInstaller's signature on the engine so its own Python library can load.
cmp "src-tauri/binaries/swiftfile-engine-$arch-apple-darwin" "$app/Contents/MacOS/swiftfile-engine"
for binary in swiftfile-desktop swiftfile-engine; do
  lipo "$app/Contents/MacOS/$binary" -verify_arch "${arch/aarch64/arm64}"
done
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
dmg="SwiftFile_${version}_${arch}.dmg"
hdiutil create -ov -srcfolder "$stage" -volname SwiftFile -fs HFS+ -format UDZO "dist/$dmg"
hdiutil verify -quiet "dist/$dmg"
cd dist
shasum -a 256 "$dmg" > "$dmg.sha256"
