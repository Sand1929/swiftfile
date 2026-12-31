"""Check the installed engine, notices and TaxPacks before releasing native packages."""

import base64
import filecmp
import hashlib
import json
import os
import plistlib
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _write_text_pdf(path: Path, lines: list[str], *, pages: int = 2) -> None:
    """Write a minimal multi-page PDF 1.4 with Helvetica text and zero third-party deps."""
    escaped = [s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") for s in lines]
    stream_lines = ["BT", "/F1 11 Tf", "30 742 Td", "15 TL"]
    for i, text in enumerate(escaped):
        stream_lines.append(f"({text}) Tj" if i == 0 else f"T* ({text}) Tj")
    stream_lines.append("ET")
    stream = "\n".join(stream_lines).encode("latin-1")

    objects: list[bytes] = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        f"<< /Type /Pages /Kids [{' '.join(f'{4 + i * 2} 0 R' for i in range(pages))}] /Count {pages} >>".encode("ascii"),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    for i in range(pages):
        content_id = 5 + i * 2
        objects.append(
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 3 0 R >> >> /Contents {content_id} 0 R >>".encode("ascii")
        )
        objects.append(
            f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"\nendstream"
        )

    out = bytearray(b"%PDF-1.4\n")
    offsets: list[int] = [0]
    for num, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out.extend(f"{num} 0 obj\n".encode("ascii") + body + b"\nendobj\n")
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode(
            "ascii"
        )
    )
    path.write_bytes(bytes(out))


def check_install(root: Path) -> None:
    suffix = ".exe" if sys.platform == "win32" else ""
    (engine,) = root.rglob(f"swiftfile-engine{suffix}")
    (desktop,) = root.rglob(f"swiftfile-desktop{suffix}")
    (packs,) = (p for p in root.rglob("taxpacks") if p.is_dir())
    assert desktop.is_file()
    assert (engine.parent / "_internal").is_dir()
    for path in [ROOT / "LICENSE", ROOT / "dist/THIRD-PARTY-NOTICES.txt"]:
        assert path.read_bytes() == (packs.parent / path.name).read_bytes()
    source = ROOT / "taxpacks"
    expected = {p.relative_to(source) for p in source.rglob("*") if p.is_file()}
    assert expected == {p.relative_to(packs) for p in packs.rglob("*") if p.is_file()}
    assert all(filecmp.cmp(source / f, packs / f, shallow=False) for f in expected)

    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "W-2 résumé.pdf"
        _write_text_pdf(
            pdf,
            [
                "Form W-2 2025",
                "EIN: 12-3456789",
                "Box c: Example Labs",
                "Box 1: 85000.00",
                "Box 2: 12000.00",
                "Box 3: 85000.00",
                "Box 4: 5270.00",
                "Box 5: 85000.00",
                "Box 6: 1232.50",
            ],
            pages=2,
        )
        example = {
            "tax_year": 2025,
            "filing_status": "single",
            "primary_filer": {
                "id": "filer_1",
                "first_name": "Zoë",
                "last_name": "Example",
                "date_of_birth": "1990-05-10",
                "tin": {"value": "123456789"},
            },
            "state_residencies": [{"state": "CA", "status": "full_year"}],
            "w2s": [
                {
                    "id": "sample",
                    "filer_id": "filer_1",
                    "employer_name": "Example Labs",
                    "employer_ein": "12-3456789",
                    "box1_wages": 8500000,
                }
            ],
        }
        requests = [
            ("system.info", {}),
            ("ingest.parse_file", {"path": str(pdf)}),
            ("ingest.preview_page", {"path": str(pdf), "page": 1}),
            ("return.evaluate", {"return_input": example}),
        ]
        data = "".join(
            json.dumps(
                {"jsonrpc": "2.0", "id": i, "method": method, "params": params}, ensure_ascii=False
            )
            + "\n"
            for i, (method, params) in enumerate(requests)
        )
        output = subprocess.run(
            [str(engine)],
            cwd=tmp,
            env={**os.environ, "SWIFTFILE_TAXPACK_DIR": str(packs)},
            input=data,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            timeout=180,
            check=True,
        )
        responses = [json.loads(line) for line in output.stdout.splitlines()]
        for response in responses:
            if "error" in response:
                raise RuntimeError(response["error"])
        info, result, preview, evaluation = [r["result"] for r in responses]
        assert len(info["available_packs"]) == len(list(source.glob("*/taxpack.json")))
        (w2,) = result["candidates"]
        assert w2["payload"]["box1_wages"] == 8500000
        assert w2["review"]["box1_wages"]["status"] == "verified"
        assert base64.b64decode(preview).startswith(b"\x89PNG")
        assert evaluation["federal"]["semantic_values"]["adjusted_gross_income"]["cents"] == 8500000
        assert "ca" in evaluation["states"]
    print(f"Verified {len(expected)} TaxPack files, licenses, W-2 import, preview and evaluation.")


def _check_msix_manifest(root: Path) -> None:
    manifest_path = root / "AppxManifest.xml"
    assert manifest_path.is_file(), f"Missing AppxManifest.xml in {root}"
    tree = ET.parse(manifest_path)
    ns = {
        "p": "http://schemas.microsoft.com/appx/manifest/foundation/windows10",
        "uap": "http://schemas.microsoft.com/appx/manifest/uap/windows10",
    }
    identity = tree.find("p:Identity", ns)
    assert identity is not None
    version = identity.attrib["Version"]
    assert version.endswith(".0") and len(version.split(".")) == 4, version
    app = tree.find("p:Applications/p:Application", ns)
    assert app is not None and (root / app.attrib["Executable"]).is_file()
    logo = tree.findtext("p:Properties/p:Logo", namespaces=ns)
    assert logo and (root / logo.replace("\\", "/")).is_file()
    visual = app.find("uap:VisualElements", ns)
    assert visual is not None
    for attr in ("Square150x150Logo", "Square44x44Logo"):
        assert (root / visual.attrib[attr].replace("\\", "/")).is_file()
    tile = visual.find("uap:DefaultTile", ns)
    assert tile is not None
    for attr in ("Wide310x150Logo", "Square71x71Logo", "Square310x310Logo"):
        assert (root / tile.attrib[attr].replace("\\", "/")).is_file()


def _check_macos_appstore_bundle(app_root: Path) -> None:
    subprocess.run(["codesign", "--verify", "--deep", "--strict", str(app_root)], check=True)
    plist_path = app_root / "Contents" / "Info.plist"
    assert plist_path.is_file(), f"Missing Info.plist in {app_root}"
    plist = plistlib.loads(plist_path.read_bytes())
    assert plist.get("LSApplicationCategoryType") == "public.app-category.finance", plist
    assert "LSRequiresCarbon" not in plist, "Deprecated LSRequiresCarbon must be removed for MAS"
    assert isinstance(plist.get("ITSAppUsesNonExemptEncryption"), bool), plist
    assert plist.get("LSMinimumSystemVersion") == "13.0", plist
    assert (app_root / "Contents" / "Resources" / "PrivacyInfo.xcprivacy").is_file()
    engine = app_root / "Contents" / "Resources" / "engine" / "swiftfile-engine"
    assert engine.is_file() and (engine.parent / "_internal").is_dir()

    app_ent = subprocess.check_output(
        ["codesign", "-d", "--entitlements", ":-", str(app_root)],
        text=True,
        stderr=subprocess.DEVNULL,
    )
    assert "com.apple.security.app-sandbox" in app_ent
    assert "com.apple.security.files.user-selected.read-write" in app_ent

    eng_ent = subprocess.check_output(
        ["codesign", "-d", "--entitlements", ":-", str(engine)],
        text=True,
        stderr=subprocess.DEVNULL,
    )
    assert "com.apple.security.app-sandbox" in eng_ent
    assert "com.apple.security.inherit" in eng_ent


def main() -> None:
    package = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "app"
        if package.suffix == ".dmg":
            subprocess.run(
                [
                    "hdiutil",
                    "attach",
                    "-readonly",
                    "-nobrowse",
                    "-mountpoint",
                    str(root),
                    str(package),
                ],
                check=True,
            )
            try:
                check_install(root / "SwiftFile.app")
            finally:
                subprocess.run(["hdiutil", "detach", str(root)], check=True)
        elif package.suffix == ".pkg":
            subprocess.run(["pkgutil", "--expand-full", str(package), str(root)], check=True)
            (app_root,) = (p for p in root.rglob("SwiftFile.app") if p.is_dir())
            _check_macos_appstore_bundle(app_root)
            # Re-sign only this temporary extracted copy without `inherit` so unsandboxed Python
            # can smoke-test the packaged engine after verifying the real signature/entitlements.
            temp_engine = app_root / "Contents" / "Resources" / "engine" / "swiftfile-engine"
            subprocess.run(
                ["codesign", "--force", "--sign", "-", str(temp_engine)],
                check=True,
                stderr=subprocess.DEVNULL,
            )
            check_install(app_root)
        elif package.suffix == ".deb":
            subprocess.run(["dpkg-deb", "-x", package, root], check=True)
            check_install(root)
        elif package.suffix == ".rpm":
            root.mkdir()
            subprocess.run(["bsdtar", "-xf", package, "-C", root], check=True)
            check_install(root)
        elif package.suffix == ".msix":
            with zipfile.ZipFile(package) as archive:
                archive.extractall(root)
            _check_msix_manifest(root)
            check_install(root)
        elif package.suffix == ".exe":
            # Only run the NSIS installer on a disposable Windows runner.
            if os.environ.get("GITHUB_ACTIONS") != "true":
                raise RuntimeError("Run the Windows installation test in GitHub Actions")
            subprocess.run([package, "/S", f"/D={root}"], check=True, timeout=300)
            check_install(root)
        else:
            raise ValueError(package)
    with package.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    Path(f"{package}.sha256").write_text(
        f"{digest}  {package.name}\n", encoding="ascii", newline="\n"
    )
    print(f"{digest}  {package.name}")


if __name__ == "__main__":
    main()
