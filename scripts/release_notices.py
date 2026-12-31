"""Collect notices from the locked build inputs for the native platform."""

from __future__ import annotations

import json
import platform
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

from packaging.requirements import Requirement

from scripts.build_sidecar import detect_target_triple

ROOT = Path(__file__).resolve().parents[1]


def license_files(directory: Path) -> list[Path]:
    return sorted(
        p
        for p in directory.iterdir()
        if p.is_file() and p.name.lower().startswith(("license", "copying", "notice", "copyright"))
    )


def main() -> None:
    version = json.loads((ROOT / "src-tauri/tauri.conf.json").read_text())["version"]
    manifest = [
        f"SwiftFile {version} — Copyright (c) 2026 Sand1929",
        "GNU AGPL v3 only. See LICENSE. Distributed without warranty.",
        "Official Apple App Store and Microsoft Store builds are authorized by the copyright holder.",
        "Source and build instructions: see the platform links on the release page.",
        "",
        "Third-party components and build tools retain their respective licenses.",
        f"Release page: https://github.com/Sand1929/swiftfile/releases/tag/v{version}",
        "",
    ]
    notices: dict[str, list[str]] = {}

    def add(label: str, url: str, files: list[Path]) -> None:
        manifest.append(f"{label} — {url}")
        if not files:
            raise ValueError(f"Missing license for {label}")
        for path in files:
            raw = path.read_bytes()
            try:
                text = raw.decode("utf-8").strip()
            except UnicodeDecodeError:
                text = raw.decode("latin-1").strip()
            notices.setdefault(text, []).append(label)

    python = platform.python_version()
    add(
        f"CPython {python}",
        f"https://www.python.org/ftp/python/{python}/Python-{python}.tgz",
        [
            f
            for f in (
                Path(sysconfig.get_path("stdlib")) / "LICENSE.txt",
                Path(sys.base_prefix) / "LICENSE.txt",
            )
            if f.is_file()
        ],
    )
    for line in (ROOT / "scripts/requirements-release.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        requirement = Requirement(line)
        if requirement.marker and not requirement.marker.evaluate():
            continue
        name = requirement.name
        package = metadata.distribution(name)
        pinned = package.version
        if not requirement.specifier.contains(pinned):
            raise ValueError(f"Expected {line}, found {package.version}")
        files = [
            Path(f.locate())
            for f in package.files or []
            if (
                f.name.lower().startswith(("license", "copying", "notice"))
                or (
                    len(f.parts) >= 2
                    and f.parts[0].endswith(".dist-info")
                    and f.parts[1] == "licenses"
                )
            )
            and Path(f.locate()).is_file()
        ]
        add(line, f"https://pypi.org/project/{name}/{pinned}/#files", files)

    node = ROOT / "ui/node_modules"
    lock = json.loads((ROOT / "ui/package-lock.json").read_text())
    for key, info in lock["packages"].items():
        if key and not info.get("dev"):
            name = key.removeprefix("node_modules/")
            add(f"{name} {info['version']}", info["resolved"], license_files(node / name))

    cargo = json.loads(
        subprocess.check_output(
            [
                "cargo",
                "metadata",
                "--format-version",
                "1",
                "--locked",
                "--filter-platform",
                detect_target_triple(),
            ],
            cwd=ROOT / "src-tauri",
        )
    )
    crates = {p["name"]: Path(p["manifest_path"]).parent for p in cargo["packages"]}
    # Some published crates omit the repository-level license. Use the matching
    # sibling license or standard text and retain the authors' attribution.
    shared = {
        "alloc-stdlib": crates["alloc-no-stdlib"] / "LICENSE",
        "tauri-plugin": crates["tauri"] / "LICENSE-MIT",
        "selectors": crates["cssparser"] / "LICENSE",
    }
    for crate in cargo["packages"]:
        if not crate["source"]:
            continue
        name, v = crate["name"], crate["version"]
        files = license_files(Path(crate["manifest_path"]).parent)
        if not files and name in shared:
            files = [shared[name]]
        label = f"{name} {v} ({crate['license']})"
        if not files and "MIT" in crate["license"]:
            authors = ", ".join(a.split(" <")[0] for a in crate["authors"])
            label += f" — {authors or name + ' contributors'}"
            mit = (crates["tauri"] / "LICENSE-MIT").read_text().split("Permission is hereby", 1)[1]
            notices.setdefault("MIT License\n\nPermission is hereby" + mit, []).append(label)
            manifest.append(f"{label} — https://crates.io/api/v1/crates/{name}/{v}/download")
            continue
        add(label, f"https://crates.io/api/v1/crates/{name}/{v}/download", files)

    output = ROOT / "dist/THIRD-PARTY-NOTICES.txt"
    output.parent.mkdir(exist_ok=True)
    with output.open("w", encoding="utf-8") as out:
        out.write("\n".join(manifest) + "\n")
        for text, labels in notices.items():
            out.write("\n\n" + "\n".join(labels) + "\n\n" + text + "\n")


if __name__ == "__main__":
    main()
