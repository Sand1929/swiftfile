"""Tests for TaxPack verification, archive extraction, and repository loading."""

from __future__ import annotations

import hashlib
import io
import json
import tarfile
from pathlib import Path

import pymupdf
import pytest

from swiftfile.taxpack import (
    ENV_TAXPACK_DIR,
    TaxPackLockfile,
    TaxPackRepository,
    TaxPackVerificationError,
    extract_taxpack_archive,
    load_taxpack,
    verify_taxpack_directory,
)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def create_synthetic_taxpack(
    root: Path,
    *,
    jurisdiction: str = "federal",
    tax_year: int = 2025,
    pack_version: str = "1.0.0",
) -> Path:
    """Create a valid, minimal, SHA-256-verified TaxPack with a real AcroForm PDF."""
    pack_dir = root / f"{jurisdiction}-{tax_year}"
    form_dir = pack_dir / "forms" / "form1040"
    tables_dir = form_dir / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)

    # Create a real 1-page PDF with two AcroForm widgets (Text + CheckBox)
    pdf_path = form_dir / "template.pdf"
    doc = pymupdf.open()  # type: ignore[no-untyped-call]
    page = doc.new_page(width=612, height=792)

    w_text = pymupdf.Widget()  # type: ignore[no-untyped-call]
    w_text.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
    w_text.field_name = "f1_wages"
    w_text.rect = pymupdf.Rect(100, 100, 250, 120)  # type: ignore[no-untyped-call]
    page.add_widget(w_text)

    w_tax = pymupdf.Widget()  # type: ignore[no-untyped-call]
    w_tax.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_TEXT
    w_tax.field_name = "f1_tax"
    w_tax.rect = pymupdf.Rect(100, 140, 250, 160)  # type: ignore[no-untyped-call]
    page.add_widget(w_tax)

    w_chk = pymupdf.Widget()  # type: ignore[no-untyped-call]
    w_chk.field_type = pymupdf.mupdf.PDF_WIDGET_TYPE_CHECKBOX
    w_chk.field_name = "c1_single"
    w_chk.rect = pymupdf.Rect(100, 180, 115, 195)  # type: ignore[no-untyped-call]
    page.add_widget(w_chk)

    doc.save(str(pdf_path))  # type: ignore[no-untyped-call]
    doc.close()  # type: ignore[no-untyped-call]

    pdf_sha = _sha256(pdf_path.read_bytes())

    # Write package.json & registry.json
    (pack_dir / "package.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "jurisdiction": jurisdiction,
                "tax_year": tax_year,
                "dependency_order": [f"{jurisdiction}.form1040"],
                "forms": [
                    {
                        "form_id": f"{jurisdiction}.form1040",
                        "directory": "form1040",
                        "dependencies": [],
                    }
                ],
                "mutually_dependent_forms": [],
                "field_order": [
                    f"{jurisdiction}.doc.page_1.field_1",
                    f"{jurisdiction}.doc.page_1.field_2",
                    f"{jurisdiction}.doc.page_1.field_3",
                ],
            }
        ),
        encoding="utf-8",
    )
    (pack_dir / "registry.json").write_text(
        json.dumps(
            {
                "inputs": [
                    {
                        "requirement": {
                            "id": "wages_salaries_tips",
                            "kind": "fact",
                            "type": "money",
                            "options": [],
                        },
                        "label": "Wages, salaries, tips",
                        "form_id": f"{jurisdiction}.form1040",
                        "line_id": "1a",
                    },
                    {
                        "requirement": {
                            "id": "filing_status",
                            "kind": "choice",
                            "type": "choice",
                            "options": ["single", "married_filing_jointly"],
                        },
                        "label": "Filing status",
                        "form_id": f"{jurisdiction}.form1040",
                    },
                ],
                "aliases": {"legacy_wages": "wages_salaries_tips"},
            }
        ),
        encoding="utf-8",
    )

    (form_dir / "manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "form_id": f"{jurisdiction}.form1040",
                "title": "Form 1040",
                "document_id": f"{jurisdiction}.doc",
                "kind": "return",
                "attaches_to": [],
                "amends": [],
                "attachment_sequence_no": "01",
                "form_pages": [1],
                "decision_file": "filing-requirements.py",
                "template_pdf": "template.pdf",
                "template_pdf_sha256": pdf_sha,
            }
        ),
        encoding="utf-8",
    )
    (form_dir / "field-map.json").write_text(
        json.dumps(
            {
                "form_id": f"{jurisdiction}.form1040",
                "document_id": f"{jurisdiction}.doc",
                "pages": [
                    {
                        "page": 1,
                        "fields": [
                            {
                                "field_id": f"{jurisdiction}.doc.page_1.field_1",
                                "line_id": "1a",
                                "label": "Wages",
                                "value_type": "money",
                                "mode": "user_entry",
                                "semantic_id": "wages_salaries_tips",
                                "binding": "input",
                                "evidence": ["Wages"],
                            },
                            {
                                "field_id": f"{jurisdiction}.doc.page_1.field_2",
                                "line_id": "16",
                                "label": "Tax",
                                "value_type": "money",
                                "mode": "calculated",
                                "semantic_id": "total_tax",
                                "binding": "output",
                                "evidence": ["Tax"],
                            },
                            {
                                "field_id": f"{jurisdiction}.doc.page_1.field_3",
                                "line_id": None,
                                "label": "Single",
                                "value_type": "boolean",
                                "mode": "choice",
                                "semantic_id": "filing_status",
                                "binding": "choice_option",
                                "group_id": "filing_status",
                                "option": "single",
                                "evidence": ["Single"],
                            },
                        ],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (form_dir / "widget-map.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "form_id": f"{jurisdiction}.form1040",
                "document_id": f"{jurisdiction}.doc",
                "template_pdf_sha256": pdf_sha,
                "widgets": {
                    f"{jurisdiction}.doc.page_1.field_1": {
                        "page": 1,
                        "widget_index": 1,
                        "pdf_field_name": "f1_wages",
                        "pdf_field_type": "Text",
                        "rect": [100.0, 100.0, 250.0, 120.0],
                        "on_state": None,
                        "off_state": None,
                        "max_len": None,
                        "read_only": False,
                    },
                    f"{jurisdiction}.doc.page_1.field_2": {
                        "page": 1,
                        "widget_index": 2,
                        "pdf_field_name": "f1_tax",
                        "pdf_field_type": "Text",
                        "rect": [100.0, 140.0, 250.0, 160.0],
                        "on_state": None,
                        "off_state": None,
                        "max_len": None,
                        "read_only": False,
                    },
                    f"{jurisdiction}.doc.page_1.field_3": {
                        "page": 1,
                        "widget_index": 3,
                        "pdf_field_name": "c1_single",
                        "pdf_field_type": "CheckBox",
                        "rect": [100.0, 180.0, 115.0, 195.0],
                        "on_state": "Yes",
                        "off_state": "Off",
                        "max_len": None,
                        "read_only": False,
                    },
                },
            }
        ),
        encoding="utf-8",
    )
    (form_dir / "semantic-values.json").write_text(
        json.dumps({"form_id": f"{jurisdiction}.form1040", "values": [], "row_rules": []}),
        encoding="utf-8",
    )
    (form_dir / "semantic-dependencies.json").write_text(
        json.dumps({"form_id": f"{jurisdiction}.form1040", "value_ids": [], "row_collections": []}),
        encoding="utf-8",
    )
    (tables_dir / "simple_tax.json").write_text(
        json.dumps(
            {
                "id": f"{jurisdiction}.form1040.simple_tax",
                "title": "Simple Tax Table",
                "key_dimensions": [
                    {
                        "id": "status",
                        "variable_id": "return.filing_status",
                        "match": "exact",
                        "type": "choice",
                    },
                    {
                        "id": "income",
                        "variable_id": "return.taxable_income",
                        "match": "range",
                        "type": "money",
                    },
                ],
                "key_fields": [
                    {"name": "status", "dimension_id": "status", "role": "exact"},
                    {
                        "name": "income_lo",
                        "dimension_id": "income",
                        "role": "lower_bound",
                        "inclusive": True,
                    },
                    {
                        "name": "income_hi",
                        "dimension_id": "income",
                        "role": "upper_bound",
                        "inclusive": False,
                    },
                ],
                "value_fields": [{"name": "tax", "type": "money", "description": "Tax"}],
                "entries": [
                    {"key": ["single", 0, 5000000], "values": [500000]},
                    {"key": ["single", 5000000, None], "values": [1000000]},
                ],
            }
        ),
        encoding="utf-8",
    )
    (form_dir / "field-rules.py").write_text(
        f"""@field_rule(target="{jurisdiction}.doc.page_1.field_1", type="money", mode="user_entry", provides="adjusted_gross_income")
def wages_line(context):
    w = fact(context, "wages_salaries_tips", type="money", label="Wages")
    return value(w, evidence=[embedded("Wages")])

@field_rule(target="{jurisdiction}.doc.page_1.field_2", type="money", mode="calculated", provides="total_tax")
def tax_line(context):
    wages = field(context, "{jurisdiction}.doc.page_1.field_1", type="money", blank="zero")
    status = choice(context, "filing_status", options={{"single": "Single"}}, label="Filing status")
    tax = lookup(context, "{jurisdiction}.form1040.simple_tax", keys=[status, wages], type="money")
    return value(tax, evidence=[table_evidence("{jurisdiction}.form1040.simple_tax", "Tax table")])

@field_rule(target="{jurisdiction}.doc.page_1.field_3", type="boolean", mode="choice")
def single_box(context):
    status = choice(context, "filing_status", options={{"single": "Single"}}, label="Filing status")
    return value(status == "single", evidence=[embedded("Single")])
""",
        encoding="utf-8",
    )
    (form_dir / "filing-requirements.py").write_text(
        f"""@decision_rule(target="{jurisdiction}.form1040", kind="filing")
def filing_req(context):
    wages = fact(context, "wages_salaries_tips", type="money", label="Wages") or dollars(0)
    if wages > dollars(15000):
        return outcome("must_file", reason="Gross income exceeds threshold.")
    return outcome("not_required", reason="Below threshold.")
""",
        encoding="utf-8",
    )

    files: dict[str, str] = {}
    for item in sorted(pack_dir.rglob("*")):
        if item.is_file():
            rel = item.relative_to(pack_dir).as_posix()
            files[rel] = _sha256(item.read_bytes())

    (pack_dir / "taxpack.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "dsl_version": 1,
                "jurisdiction": jurisdiction,
                "tax_year": tax_year,
                "pack_version": pack_version,
                "built_at": "2026-01-15T00:00:00Z",
                "forms": [
                    {
                        "form_id": f"{jurisdiction}.form1040",
                        "directory": "forms/form1040",
                        "kind": "return",
                    }
                ],
                "files": files,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return pack_dir


def test_verify_and_load_taxpack(tmp_path: Path) -> None:
    pack_dir = create_synthetic_taxpack(tmp_path)
    manifest = verify_taxpack_directory(pack_dir)
    assert manifest.jurisdiction == "federal"
    loaded = load_taxpack(pack_dir)
    assert loaded.pack_key == "federal/2025"
    assert "federal.form1040" in loaded.forms


def test_tampered_file_is_rejected(tmp_path: Path) -> None:
    pack_dir = create_synthetic_taxpack(tmp_path)
    rules_path = pack_dir / "forms/form1040/field-rules.py"
    rules_path.write_text(rules_path.read_text(encoding="utf-8") + "\n# tamper\n", encoding="utf-8")

    with pytest.raises(TaxPackVerificationError, match="SHA-256 mismatch"):
        load_taxpack(pack_dir)


def test_unexpected_extra_file_is_rejected(tmp_path: Path) -> None:
    pack_dir = create_synthetic_taxpack(tmp_path)
    (pack_dir / "evil.py").write_text("print('hi')", encoding="utf-8")

    with pytest.raises(TaxPackVerificationError, match="unexpected files"):
        verify_taxpack_directory(pack_dir)


def test_archive_extract_rejects_path_traversal(tmp_path: Path) -> None:
    bad_tar = tmp_path / "bad.tar.gz"
    with tarfile.open(bad_tar, "w:gz") as tar:
        info = tarfile.TarInfo(name="../escape.txt")
        data = b"oops"
        info.size = len(data)
        tar.addfile(info, io.BytesIO(data))

    with pytest.raises(TaxPackVerificationError, match="Unsafe archive path"):
        extract_taxpack_archive(bad_tar, tmp_path / "out")


def test_repository_env_override_and_lockfile(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    create_synthetic_taxpack(tmp_path)
    monkeypatch.setenv(ENV_TAXPACK_DIR, str(tmp_path))
    repo = TaxPackRepository()
    assert repo.available_packs() == [("federal", 2025)]
    loaded = repo.load("federal", 2025)
    assert loaded.manifest.pack_version == "1.0.0"

    lockfile_path = Path(__file__).resolve().parents[2] / "taxpacks.lock.json"
    lockfile = TaxPackLockfile.model_validate_json(lockfile_path.read_text(encoding="utf-8"))
    assert "federal/2025" in lockfile.packs
    assert "ca/2025" in lockfile.packs
