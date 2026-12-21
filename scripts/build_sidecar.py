"""Bundle the Python SwiftFile RPC sidecar binary for Tauri externalBin distribution."""

from __future__ import annotations

import argparse
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def detect_target_triple() -> str:
    sys_name = platform.system().lower()
    machine = platform.machine().lower()
    arch = "aarch64" if machine in {"arm64", "aarch64"} else "x86_64"
    if sys_name == "darwin":
        return f"{arch}-apple-darwin"
    if sys_name == "windows":
        return f"{arch}-pc-windows-msvc"
    return f"{arch}-unknown-linux-gnu"


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Build standalone swiftfile-engine Tauri sidecar.")
    parser.add_argument("--target", default=detect_target_triple())
    args = parser.parse_args()

    binaries_dir = repo_root / "src-tauri" / "binaries"
    binaries_dir.mkdir(parents=True, exist_ok=True)
    ext = ".exe" if "windows" in args.target else ""
    out_name = f"swiftfile-engine-{args.target}{ext}"

    entrypoint = repo_root / "src" / "swiftfile" / "rpc" / "server.py"
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--onefile",
        "--name",
        f"swiftfile-engine-{args.target}",
        "--paths",
        str(repo_root / "src"),
        "--distpath",
        str(binaries_dir),
        str(entrypoint),
    ]
    print("Running:", " ".join(cmd), file=sys.stderr)
    subprocess.run(cmd, check=True, cwd=repo_root)
    built = binaries_dir / out_name
    if not built.is_file():
        raise FileNotFoundError(f"Expected sidecar binary not found: {built}")
    print(f"Built Tauri sidecar: {built}", file=sys.stderr)
    _ = shutil  # keep import clean if extended for cleanup


if __name__ == "__main__":
    main()
