"""Bundle the Python SwiftFile RPC sidecar (--onedir) for desktop & store distribution."""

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
    if machine not in {"arm64", "aarch64", "x86_64", "amd64"}:
        raise ValueError(f"Unsupported architecture: {machine}")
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

    sidecar_root = repo_root / "src-tauri" / "sidecar"
    out_dir = sidecar_root / "swiftfile-engine"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    sidecar_root.mkdir(parents=True, exist_ok=True)

    ext = ".exe" if "windows" in args.target else ""
    entrypoint = repo_root / "src" / "swiftfile" / "rpc" / "server.py"
    model_data_dir = (
        repo_root / "src" / "swiftfile" / "ingest" / "models_data" / "form1099b_row_classifier"
    )
    data_sep = ";" if "windows" in args.target else ":"
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--onedir",
        "--clean",
        "--noconfirm",
        "--name",
        "swiftfile-engine",
        "--paths",
        str(repo_root / "src"),
        "--add-data",
        f"{model_data_dir}{data_sep}swiftfile/ingest/models_data/form1099b_row_classifier",
        "--distpath",
        str(sidecar_root),
        str(entrypoint),
    ]
    print("Running:", " ".join(cmd), file=sys.stderr)
    subprocess.run(cmd, check=True, cwd=repo_root)
    built = out_dir / f"swiftfile-engine{ext}"
    if not built.is_file():
        raise FileNotFoundError(f"Expected sidecar binary not found: {built}")
    if not (out_dir / "_internal").is_dir():
        raise FileNotFoundError(f"Expected sidecar _internal directory not found: {out_dir}")
    print(f"Built Tauri sidecar (--onedir): {built}", file=sys.stderr)


if __name__ == "__main__":
    main()
