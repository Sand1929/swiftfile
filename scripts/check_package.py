"""Check the installed engine, notices and TaxPacks before releasing native packages."""

import base64
import filecmp
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]


def check_install(root: Path) -> None:
    suffix = ".exe" if sys.platform == "win32" else ""
    (engine,) = root.rglob(f"swiftfile-engine{suffix}")
    (packs,) = (p for p in root.rglob("taxpacks") if p.is_dir())
    assert (engine.parent / f"swiftfile-desktop{suffix}").is_file()
    for path in [ROOT / "LICENSE", ROOT / "dist/THIRD-PARTY-NOTICES.txt"]:
        assert path.read_bytes() == (packs.parent / path.name).read_bytes()
    source = ROOT / "taxpacks"
    expected = {p.relative_to(source) for p in source.rglob("*") if p.is_file()}
    assert expected == {p.relative_to(packs) for p in packs.rglob("*") if p.is_file()}
    assert all(filecmp.cmp(source / f, packs / f, shallow=False) for f in expected)

    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "W-2 résumé.pdf"
        with pymupdf.open() as doc:  # type: ignore[no-untyped-call]
            for _ in range(2):
                doc.new_page().insert_text(
                    (30, 50),
                    "Form W-2 2025\nEIN: 12-3456789\nBox c: Example Labs\n"
                    "Box 1: 85000.00\nBox 2: 12000.00\nBox 3: 85000.00\n"
                    "Box 4: 5270.00\nBox 5: 85000.00\nBox 6: 1232.50",
                )
            doc.save(str(pdf))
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
        elif package.suffix == ".deb":
            subprocess.run(["dpkg-deb", "-x", package, root], check=True)
            check_install(root)
        elif package.suffix == ".rpm":
            root.mkdir()
            with subprocess.Popen(["rpm2cpio", package], stdout=subprocess.PIPE) as rpm:
                subprocess.run(
                    ["cpio", "-id", "--no-absolute-filenames"],
                    cwd=root,
                    stdin=rpm.stdout,
                    check=True,
                )
                assert rpm.wait() == 0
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
