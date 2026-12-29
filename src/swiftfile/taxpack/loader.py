"""Verified TaxPack loader, archive extractor, and repository lookup."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import tarfile
from pathlib import Path

from swiftfile.taxpack.models import (
    AllCondition,
    AnyCondition,
    DocExistsCondition,
    FieldBinding,
    FieldMapArtifact,
    FormPackManifest,
    InputCondition,
    IntakeBindingsArtifact,
    InterviewArtifact,
    InterviewCondition,
    LoadedForm,
    LoadedTaxPack,
    LookupTable,
    NotCondition,
    PackageArtifact,
    RegistryArtifact,
    ScreenerStepItem,
    TaxInputStepItem,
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


def _walk_conditions(cond: InterviewCondition | None) -> list[InterviewCondition]:
    if cond is None:
        return []
    if isinstance(cond, (AllCondition, AnyCondition)):
        out: list[InterviewCondition] = [cond]
        for child in cond.conditions:
            out.extend(_walk_conditions(child))
        return out
    if isinstance(cond, NotCondition):
        return [cond, *_walk_conditions(cond.condition)]
    return [cond]


def _validate_interview_against_pack(
    interview: InterviewArtifact,
    *,
    manifest: TaxPackManifest,
    registry: RegistryArtifact,
    loaded_forms: dict[str, LoadedForm],
) -> None:
    if interview.jurisdiction != manifest.jurisdiction or interview.tax_year != manifest.tax_year:
        raise TaxPackVerificationError(
            f"interview.json ({interview.jurisdiction}/{interview.tax_year}) disagrees with "
            f"taxpack.json ({manifest.jurisdiction}/{manifest.tax_year})"
        )

    registry_ids = {entry.requirement.id for entry in registry.inputs} | set(registry.aliases)

    known_semantics: set[str] = set()
    for form in loaded_forms.values():
        for field_entry in form.field_map.fields:
            if field_entry.semantic_id:
                known_semantics.add(field_entry.semantic_id)
        sem_path = form.directory / "semantic-values.json"
        if sem_path.is_file():
            try:
                sem_doc = json.loads(sem_path.read_text(encoding="utf-8"))
            except ValueError as exc:
                raise TaxPackVerificationError(
                    f"Invalid semantic-values.json in {form.directory}: {exc}"
                ) from exc
            for item in sem_doc.get("values", sem_doc.get("semantic_values", ())):
                sid = item.get("id")
                if isinstance(sid, str) and sid:
                    known_semantics.add(sid)

    all_steps = (*interview.essentials, *(s for t in interview.topics for s in t.steps))
    screener_ids: set[str] = set()
    for step in all_steps:
        for item in step.items:
            if isinstance(item, ScreenerStepItem):
                if item.id in registry_ids:
                    raise TaxPackVerificationError(
                        f"interview.json screener {item.id!r} collides with registry.json input ID"
                    )
                screener_ids.add(item.id)

    def _check_cond(cond: InterviewCondition | None, where: str) -> None:
        for node in _walk_conditions(cond):
            if isinstance(node, InputCondition):
                if (
                    node.id != "filing_status"
                    and node.id not in registry_ids
                    and node.id not in screener_ids
                ):
                    raise TaxPackVerificationError(
                        f"interview.json {where} references unknown input_id {node.id!r}"
                    )
            elif isinstance(node, DocExistsCondition) and node.field_gt_zero is not None:
                from swiftfile.model import source_documents as sd

                doc_cls_map = {
                    "w2": sd.W2,
                    "1099_int": sd.Form1099INT,
                    "1099_div": sd.Form1099DIV,
                    "1099_b": sd.Form1099B,
                    "1099_nec": sd.Form1099NEC,
                    "1099_r": sd.Form1099R,
                    "1099_g": sd.Form1099G,
                    "1099_misc": sd.Form1099MISC,
                    "1099_oid": sd.Form1099OID,
                    "1099_sa": sd.Form1099SA,
                    "ssa_1099": sd.FormSSA1099,
                    "1098": sd.Form1098,
                    "1098_e": sd.Form1098E,
                    "1098_t": sd.Form1098T,
                    "1095_a": sd.Form1095A,
                }
                cls = doc_cls_map.get(node.doc)
                if cls is not None and node.field_gt_zero not in cls.model_fields:
                    raise TaxPackVerificationError(
                        f"interview.json {where} references unknown field_gt_zero "
                        f"{node.field_gt_zero!r} on doc {node.doc!r}"
                    )

    for topic in interview.topics:
        _check_cond(topic.show_when, f"topic {topic.id!r}")
        for rule in topic.auto_suggested_when:
            _check_cond(rule.when, f"topic {topic.id!r} auto_suggested_when")
        for fid in (*topic.related_form_ids, *topic.activate_if_optional):
            if fid not in loaded_forms:
                raise TaxPackVerificationError(
                    f"interview.json topic {topic.id!r} references unknown form_id {fid!r}"
                )
        if known_semantics:
            for metric in topic.summary_metrics:
                if metric.semantic_id not in known_semantics:
                    raise TaxPackVerificationError(
                        f"interview.json topic {topic.id!r} references unknown semantic_id "
                        f"{metric.semantic_id!r}"
                    )

    for step in all_steps:
        _check_cond(step.show_when, f"step {step.id!r}")
        for item in step.items:
            _check_cond(item.show_when, f"step {step.id!r} item")
            if isinstance(item, TaxInputStepItem) and item.input_id not in registry_ids:
                raise TaxPackVerificationError(
                    f"interview.json step {step.id!r} references input_id {item.input_id!r} "
                    f"not found in registry.json"
                )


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
        try:
            interview = InterviewArtifact.model_validate_json(
                interview_path.read_text(encoding="utf-8")
            )
        except Exception as exc:
            raise TaxPackVerificationError(
                f"Invalid interview.json in {root}: {exc}"
            ) from exc
        _validate_interview_against_pack(
            interview,
            manifest=manifest,
            registry=registry,
            loaded_forms=loaded_forms,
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
