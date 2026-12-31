#!/bin/bash
# Build, sandbox-sign, and package SwiftFile for the Apple Mac App Store (.pkg).
#
# Required env vars for a real App Store Connect upload:
#   APPLE_APP_SIGN_IDENTITY        e.g. "3rd Party Mac Developer Application: Name (TEAMID)"
#                                  or "Apple Distribution: Name (TEAMID)"
#   APPLE_INSTALLER_SIGN_IDENTITY  e.g. "3rd Party Mac Developer Installer: Name (TEAMID)"
#   APPLE_PROVISIONING_PROFILE     Path to Mac App Store .provisionprofile
#
# Optional env vars:
#   APPLE_BUILD_NUMBER             CFBundleVersion integer/build string (defaults to tauri.conf.json version)
#   APPLE_NON_EXEMPT_ENCRYPTION    true|false for ITSAppUsesNonExemptEncryption (defaults to false)
#
# Local verification without Apple Distribution certs:
#   bash scripts/build_macos_appstore.sh --dry-run [--skip-build]

set -euo pipefail
cd "$(dirname "$0")/.."
[[ "$(uname -s)" == "Darwin" ]] || { echo "Requires macOS" >&2; exit 1; }

dry_run=0
skip_build=0
for arg in "$@"; do
  case "$arg" in
    --dry-run) dry_run=1 ;;
    --skip-build) skip_build=1 ;;
    *) echo "Unknown argument: $arg" >&2; exit 1 ;;
  esac
done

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

if [[ "$dry_run" -eq 0 ]]; then
  : "${APPLE_APP_SIGN_IDENTITY:?Set APPLE_APP_SIGN_IDENTITY (or pass --dry-run)}"
  : "${APPLE_INSTALLER_SIGN_IDENTITY:?Set APPLE_INSTALLER_SIGN_IDENTITY (or pass --dry-run)}"
  : "${APPLE_PROVISIONING_PROFILE:?Set APPLE_PROVISIONING_PROFILE (or pass --dry-run)}"
  [[ -f "$APPLE_PROVISIONING_PROFILE" ]] || { echo "Provisioning profile not found: $APPLE_PROVISIONING_PROFILE" >&2; exit 1; }
fi

version=$(node -p "require('./src-tauri/tauri.conf.json').version")
build_number="${APPLE_BUILD_NUMBER:-$version}"
non_exempt_enc="${APPLE_NON_EXEMPT_ENCRYPTION:-false}"

mas_venv=""
stage=""
cleanup() {
  if [[ -n "$stage" ]]; then rm -rf "$stage"; fi
  if [[ -n "$mas_venv" ]]; then rm -rf "$mas_venv"; fi
}
trap cleanup EXIT

if [[ "$skip_build" -eq 0 ]]; then
  # Ensure we build the sidecar with a Python 3.12 runtime linked against macOS SDK >= 15.0
  # (python.org's universal2 installer uses SDK 12.1, which triggers App Store ITMS-90725).
  py_sdk_major=$(python3 - <<'PY' 2>/dev/null || echo 0
import re, subprocess, sys, sysconfig
from pathlib import Path
candidates = [
    Path(sysconfig.get_config_var("LIBDIR") or "") / (sysconfig.get_config_var("LDLIBRARY") or ""),
    Path(sys.base_prefix) / "Python",
    Path(sys.executable),
]
for cand in candidates:
    if cand.is_file():
        out = subprocess.check_output(["otool", "-l", str(cand)], text=True, stderr=subprocess.DEVNULL)
        m = re.search(r"LC_BUILD_VERSION[\s\S]*?sdk\s+(\d+)\.(\d+)", out)
        if m:
            print(m.group(1))
            break
PY
  )
  if [[ "${py_sdk_major:-0}" -lt 15 ]]; then
    if command -v uv >/dev/null 2>&1; then
      mas_venv=$(mktemp -d)
      echo "Active Python uses macOS SDK ${py_sdk_major:-unknown} (< 15); creating isolated uv Python 3.12.13 build env..." >&2
      uv python install 3.12.13
      uv venv --python 3.12.13 "$mas_venv"
      uv pip install --python "$mas_venv/bin/python" -r scripts/requirements-release.txt
      PATH="$mas_venv/bin:$PATH" bash scripts/build_desktop.sh app
      rm -rf "$mas_venv"
      mas_venv=""
    else
      echo "WARNING: Active Python uses macOS SDK ${py_sdk_major:-unknown} (< 15) and 'uv' is not installed." >&2
      bash scripts/build_desktop.sh app
    fi
  else
    bash scripts/build_desktop.sh app
  fi
fi

src_app=src-tauri/target/release/bundle/macos/SwiftFile.app
[[ -d "$src_app" ]] || { echo "Built app not found: $src_app" >&2; exit 1; }

stage=$(mktemp -d)
app="$stage/SwiftFile.app"
ditto "$src_app" "$app"

engine="$app/Contents/Resources/engine/swiftfile-engine"
[[ -f "$engine" ]] || { echo "Missing sidecar binary: $engine" >&2; exit 1; }
chmod +x "$engine"

# Verify required bundle resources.
for req in LICENSE THIRD-PARTY-NOTICES.txt PrivacyInfo.xcprivacy; do
  [[ -f "$app/Contents/Resources/$req" ]] || { echo "Missing Contents/Resources/$req" >&2; exit 1; }
done

# Embed provisioning profile for real App Store builds.
if [[ "$dry_run" -eq 0 ]]; then
  cp "$APPLE_PROVISIONING_PROFILE" "$app/Contents/embedded.provisionprofile"
fi

# Clean and finalize Info.plist for Mac App Store validation.
plist="$app/Contents/Info.plist"
/usr/libexec/PlistBuddy -c "Delete :LSRequiresCarbon" "$plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :CFBundleVersion $build_number" "$plist"
/usr/libexec/PlistBuddy -c "Delete :ITSAppUsesNonExemptEncryption" "$plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :ITSAppUsesNonExemptEncryption bool $non_exempt_enc" "$plist"

# Check Mach-O SDK versions (App Store Connect rejects binaries built with old SDKs).
sdk_warnings=$(python3 - "$app" <<'PY'
import pathlib, re, subprocess, sys
app = pathlib.Path(sys.argv[1])
old = []
for p in sorted(app.rglob("*")):
    if not p.is_file() or p.is_symlink():
        continue
    if p.suffix not in {".dylib", ".so", ""} and p.parent.name not in {"MacOS", "engine", "_internal"}:
        continue
    with p.open("rb") as f:
        magic = f.read(4)
    if magic not in {b"\xcf\xfa\xed\xfe", b"\xfe\xed\xfa\xcf", b"\xca\xfe\xba\xbe"}:
        continue
    out = subprocess.check_output(["otool", "-l", str(p)], text=True, stderr=subprocess.DEVNULL)
    m = re.search(r"LC_BUILD_VERSION[\s\S]*?sdk\s+(\d+)\.(\d+)", out)
    if m and int(m.group(1)) < 15:
        old.append(f"{p.relative_to(app)} (sdk {m.group(1)}.{m.group(2)})")
for item in old[:10]:
    print(item)
if len(old) > 10:
    print(f"... and {len(old) - 10} more")
PY
)
if [[ -n "$sdk_warnings" ]]; then
  echo "ERROR: Bundled Mach-O binaries linked against macOS SDK < 15.0 (triggers App Store ITMS-90725):" >&2
  echo "$sdk_warnings" >&2
  echo "Tip: Install 'uv' (for automatic Python 3.12.13 SDK 15.5) or build with Homebrew python@3.12." >&2
  if [[ "$dry_run" -eq 0 ]]; then
    exit 1
  fi
fi

# Smoke-test the bundled sidecar before applying com.apple.security.inherit
# (macOS only allows inherit-entitled helpers to be spawned by a sandboxed parent app).
SWIFTFILE_TAXPACK_DIR="$app/Contents/Resources/taxpacks" \
  "$engine" <<< '{"jsonrpc":"2.0","method":"system.info","id":1}' >/dev/null

# Inside-out code signing with App Sandbox + child-process inherit entitlements.
app_entitlements="src-tauri/entitlements/app-store.plist"
inherit_entitlements="src-tauri/entitlements/app-store-inherit.plist"
if [[ "$dry_run" -eq 1 ]]; then
  sign_args=(--force --sign - --options runtime)
else
  sign_args=(--force --timestamp --sign "$APPLE_APP_SIGN_IDENTITY" --options runtime)
fi

while IFS= read -r -d '' bin; do
  if file -b "$bin" | grep -q "Mach-O"; then
    codesign "${sign_args[@]}" "$bin"
  fi
done < <(find "$app/Contents/Resources/engine/_internal" -type f \( -name "*.dylib" -o -name "*.so" -o -name "Python" \) -print0)

codesign "${sign_args[@]}" --entitlements "$inherit_entitlements" "$engine"
codesign "${sign_args[@]}" --entitlements "$app_entitlements" "$app"
codesign --verify --deep --strict --verbose=2 "$app"

mkdir -p dist
pkg="dist/SwiftFile_${version}_${arch}_appstore.pkg"
rm -f "$pkg" "$pkg.sha256"
if [[ "$dry_run" -eq 1 ]]; then
  productbuild --component "$app" /Applications "$pkg"
else
  productbuild --component "$app" /Applications \
    --sign "$APPLE_INSTALLER_SIGN_IDENTITY" \
    "$pkg"
fi

(cd dist && shasum -a 256 "$(basename "$pkg")" > "$(basename "$pkg").sha256")
echo "Built Mac App Store package: $pkg"
