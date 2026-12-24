"""Verified TaxPack loader, archive extractor, and repository lookup."""

from __future__ import annotations

import hashlib
import os
import shutil
import tarfile
from pathlib import Path

from swiftfile.taxpack.models import (
    FieldBinding,
    FieldMapArtifact,
    FormPackManifest,
    IntakeBindingsArtifact,
    InterviewArtifact,
    LoadedForm,
    LoadedTaxPack,
    LookupTable,
    PackageArtifact,
    RegistryArtifact,
    TaxPackManifest,
    WidgetMapArtifact,
)

SUPPORTED_SCHEMA_VERSIONS: frozenset[int] = frozenset({1})
SUPPORTED_DSL_VERSIONS: frozenset[int] = frozenset({1})
ENV_TAXPACK_DIR = "SWIFTFILE_TAXPACK_DIR"


class TaxPackVerificationError(ValueError):
    """Raised when a TaxPack fails schema, version, path, or SHA-256 verification."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_taxpack_directory(pack_dir: Path) -> TaxPackManifest:
    """Validate `taxpack.json` and verify SHA-256 digests of every file in `pack_dir`."""
    root = pack_dir.resolve()
    manifest_path = root / "taxpack.json"
    if not manifest_path.is_file():
        raise TaxPackVerificationError(f"Missing taxpack.json in {root}")

    try:
        manifest = TaxPackManifest.model_validate_json(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise TaxPackVerificationError(f"Invalid taxpack.json in {root}: {exc}") from exc

    if manifest.schema_version not in SUPPORTED_SCHEMA_VERSIONS:
        raise TaxPackVerificationError(
            f"Unsupported TaxPack schema_version={manifest.schema_version}"
        )
    if manifest.dsl_version not in SUPPORTED_DSL_VERSIONS:
        raise TaxPackVerificationError(
            f"Unsupported TaxPack dsl_version={manifest.dsl_version}"
        )

    actual_files: set[str] = set()
    for item in sorted(root.rglob("*")):
        if item.is_symlink():
            raise TaxPackVerificationError(f"Symlinks are forbidden in TaxPacks: {item}")
        if item.is_file():
            rel = item.relative_to(root).as_posix()
            if rel != "taxpack.json":
                actual_files.add(rel)

    expected_files = set(manifest.files)
    missing = sorted(expected_files - actual_files)
    if missing:
        raise TaxPackVerificationError(
            f"TaxPack {manifest.jurisdiction}/{manifest.tax_year} is missing files: "
            f"{', '.join(missing[:5])}"
        )
    extra = sorted(actual_files - expected_files)
    if extra:
        raise TaxPackVerificationError(
            f"TaxPack {manifest.jurisdiction}/{manifest.tax_year} contains unexpected files: "
            f"{', '.join(extra[:5])}"
        )

    for rel_path, expected_hash in manifest.files.items():
        if ".." in Path(rel_path).parts or Path(rel_path).is_absolute():
            raise TaxPackVerificationError(f"Unsafe manifest file path: {rel_path!r}")
        file_path = root / rel_path
        actual_hash = sha256_file(file_path)
        if actual_hash != expected_hash:
            raise TaxPackVerificationError(
                f"SHA-256 mismatch for {rel_path}: expected {expected_hash}, got {actual_hash}"
            )

    return manifest


def load_taxpack(pack_dir: Path, *, verify_hashes: bool = True) -> LoadedTaxPack:
    """Verify and load a TaxPack directory into memory."""
    root = pack_dir.resolve()
    if verify_hashes:
        manifest = verify_taxpack_directory(root)
    else:
        manifest = TaxPackManifest.model_validate_json(
            (root / "taxpack.json").read_text(encoding="utf-8")
        )

    package = PackageArtifact.model_validate_json(
        (root / "package.json").read_text(encoding="utf-8")
    )
    registry = RegistryArtifact.model_validate_json(
        (root / "registry.json").read_text(encoding="utf-8")
    )

    loaded_forms: dict[str, LoadedForm] = {}
    for index_entry in manifest.forms:
        form_dir = (root / index_entry.directory).resolve()
        if not form_dir.is_relative_to(root):
            raise TaxPackVerificationError(f"Form directory escapes pack root: {form_dir}")

        form_manifest = FormPackManifest.model_validate_json(
            (form_dir / "manifest.json").read_text(encoding="utf-8")
        )
        field_map = FieldMapArtifact.model_validate_json(
            (form_dir / "field-map.json").read_text(encoding="utf-8")
        )
        unresolved = [
            f.field_id for f in field_map.fields if f.binding == FieldBinding.UNRESOLVED
        ]
        if unresolved:
            raise TaxPackVerificationError(
                f"{form_manifest.form_id} has unresolved fields: {unresolved[0]}"
            )

        widget_map = WidgetMapArtifact.model_validate_json(
            (form_dir / "widget-map.json").read_text(encoding="utf-8")
        )
        template_pdf_path = form_dir / form_manifest.template_pdf
        if not template_pdf_path.is_file():
            raise TaxPackVerificationError(
                f"{form_manifest.form_id} missing template PDF: {template_pdf_path}"
            )
        if widget_map.template_pdf_sha256 != form_manifest.template_pdf_sha256:
            raise TaxPackVerificationError(
                f"{form_manifest.form_id} widget-map template SHA-256 disagrees with manifest.json"
            )

        rules_path = form_dir / "field-rules.py"
        rules_source = rules_path.read_text(encoding="utf-8")

        decision_path: Path | None = None
        decision_source: str | None = None
        if form_manifest.decision_file:
            decision_path = form_dir / form_manifest.decision_file
            decision_source = decision_path.read_text(encoding="utf-8")

        tables: dict[str, LookupTable] = {}
        tables_dir = form_dir / "tables"
        if tables_dir.is_dir():
            for table_path in sorted(tables_dir.glob("*.json")):
                tbl = LookupTable.model_validate_json(table_path.read_text(encoding="utf-8"))
                tables[tbl.id] = tbl

        loaded_forms[form_manifest.form_id] = LoadedForm(
            manifest=form_manifest,
            directory=form_dir,
            field_map=field_map,
            widget_map=widget_map,
            rules_source=rules_source,
            rules_path=rules_path,
            decision_source=decision_source,
            decision_path=decision_path,
            tables=tables,
            template_pdf_path=template_pdf_path,
        )

    interview: InterviewArtifact | None = None
    interview_path = root / "interview.json"
    if interview_path.is_file():
        interview = InterviewArtifact.model_validate_json(
            interview_path.read_text(encoding="utf-8")
        )

    intake_bindings: IntakeBindingsArtifact | None = None
    intake_bindings_path = root / "intake-bindings.json"
    if intake_bindings_path.is_file():
        intake_bindings = IntakeBindingsArtifact.model_validate_json(
            intake_bindings_path.read_text(encoding="utf-8")
        )

    input_rules_source: str | None = None
    input_rules_path: Path | None = None
    candidate_input_rules = root / "input-rules.py"
    if candidate_input_rules.is_file():
        input_rules_path = candidate_input_rules
        input_rules_source = candidate_input_rules.read_text(encoding="utf-8")

    return LoadedTaxPack(
        manifest=manifest,
        root_dir=root,
        package=package,
        registry=registry,
        forms=loaded_forms,
        interview=interview,
        intake_bindings=intake_bindings,
        input_rules_source=input_rules_source,
        input_rules_path=input_rules_path,
    )


def extract_taxpack_archive(
    archive_path: Path,
    destination_root: Path,
    *,
    expected_sha256: str | None = None,
) -> Path:
    """Safely extract and cryptographically verify a `.tar.gz` TaxPack release archive."""
    archive = archive_path.resolve()
    if expected_sha256 is not None:
        actual = sha256_file(archive)
        if actual != expected_sha256:
            raise TaxPackVerificationError(
                f"Archive SHA-256 mismatch for {archive.name}: "
                f"expected {expected_sha256}, got {actual}"
            )

    dest = destination_root.resolve()
    dest.mkdir(parents=True, exist_ok=True)

    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        if not members:
            raise TaxPackVerificationError(f"Empty TaxPack archive: {archive.name}")

        top_dirs: set[str] = set()
        for member in members:
            if member.issym() or member.islnk():
                raise TaxPackVerificationError(f"Links forbidden in archive: {member.name}")
            if not (member.isdir() or member.isreg()):
                raise TaxPackVerificationError(
                    f"Unsupported archive entry type for {member.name}"
                )
            rel = Path(member.name)
            if rel.is_absolute() or ".." in rel.parts:
                raise TaxPackVerificationError(f"Unsafe archive path: {member.name}")
            top_dirs.add(rel.parts[0])

        if len(top_dirs) != 1:
            raise TaxPackVerificationError(
                f"TaxPack archive must contain one root directory, got {sorted(top_dirs)}"
            )
        pack_slug = next(iter(top_dirs))
        target_pack_dir = dest / pack_slug
        if target_pack_dir.exists():
            shutil.rmtree(target_pack_dir)

        for member in members:
            target = (dest / member.name).resolve()
            if not target.is_relative_to(dest):
                raise TaxPackVerificationError(f"Archive path escapes destination: {member.name}")
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                extracted = tar.extractfile(member)
                if extracted is None:
                    raise TaxPackVerificationError(f"Could not read archive entry: {member.name}")
                target.write_bytes(extracted.read())

    verify_taxpack_directory(target_pack_dir)
    return target_pack_dir


class TaxPackRepository:
    """Resolves and caches verified TaxPacks from a local directory or env override."""

    def __init__(self, root_dir: Path | None = None) -> None:
        if root_dir is not None:
            self.root_dir = root_dir.resolve()
        elif os.environ.get(ENV_TAXPACK_DIR):
            self.root_dir = Path(os.environ[ENV_TAXPACK_DIR]).resolve()
        else:
            repo_root = Path(__file__).resolve().parents[3]
            committed = repo_root / "taxpacks"
            bundled = repo_root / "src-tauri" / "resources" / "taxpacks"
            self.root_dir = committed if committed.is_dir() else bundled
        self._cache: dict[tuple[str, int], LoadedTaxPack] = {}

    def pack_dir(self, jurisdiction: str, tax_year: int) -> Path:
        return self.root_dir / f"{jurisdiction.lower()}-{tax_year}"

    def available_packs(self) -> list[tuple[str, int]]:
        if not self.root_dir.is_dir():
            return []
        found: list[tuple[str, int]] = []
        for entry in sorted(self.root_dir.iterdir()):
            manifest_path = entry / "taxpack.json"
            if entry.is_dir() and manifest_path.is_file():
                manifest = TaxPackManifest.model_validate_json(
                    manifest_path.read_text(encoding="utf-8")
                )
                found.append((manifest.jurisdiction, manifest.tax_year))
        return found

    def load(self, jurisdiction: str, tax_year: int) -> LoadedTaxPack:
        key = (jurisdiction.lower(), tax_year)
        if key not in self._cache:
            target = self.pack_dir(jurisdiction, tax_year)
            if not target.is_dir():
                raise FileNotFoundError(
                    f"TaxPack {jurisdiction}/{tax_year} not found at {target}. "
                    f"Run scripts/fetch_taxpacks.py or set {ENV_TAXPACK_DIR}."
                )
            self._cache[key] = load_taxpack(target, verify_hashes=True)
        return self._cache[key]
