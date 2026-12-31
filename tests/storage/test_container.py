"""Tests for encrypted `.swiftfile` return storage (Argon2id + AES-256-GCM)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from swiftfile.model import W2, Filer, FilingStatus, TaxReturnInput, Tin, TinType, dollars
from swiftfile.storage import (
    StorageError,
    WrongPassphraseError,
    open_encrypted_return,
    read_return_metadata,
    save_encrypted_return,
)


def _sample_input() -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="SecretName",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w2_1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
            ),
        ),
    )


def test_encrypted_save_open_and_zero_pii_header(tmp_path: Path) -> None:
    target = tmp_path / "my-2025.swiftfile"
    model = _sample_input()

    save_encrypted_return(
        target,
        model,
        "correct-horse-battery-staple",
        taxpack_versions={"federal": "1.0.0", "ca": "1.0.0"},
        carryover={"federal_agi_cents": 85000_00},
        kdf_time_cost=1,
        kdf_memory_cost_kib=8192,
    )

    raw_bytes = target.read_bytes()
    # Zero PII in raw file bytes (encrypted payload + non-PII header)
    assert b"SecretName" not in raw_bytes
    assert b"123-45-6789" not in raw_bytes
    assert b"Acme Corp" not in raw_bytes

    meta = read_return_metadata(target)
    assert meta.tax_year == 2025

    env = open_encrypted_return(target, "correct-horse-battery-staple")
    assert env.return_input == model
    assert env.taxpack_versions == {"federal": "1.0.0", "ca": "1.0.0"}
    assert env.carryover["federal_agi_cents"] == 85000_00


def test_wrong_passphrase_and_tamper_rejected(tmp_path: Path) -> None:
    target = tmp_path / "return.swiftfile"
    save_encrypted_return(
        target,
        _sample_input(),
        "good-pass",
        kdf_time_cost=1,
        kdf_memory_cost_kib=8192,
    )

    with pytest.raises(WrongPassphraseError):
        open_encrypted_return(target, "wrong-pass")

    # Tamper with the last byte (ciphertext/tag)
    corrupted = bytearray(target.read_bytes())
    corrupted[-1] ^= 0xFF
    target.write_bytes(bytes(corrupted))
    with pytest.raises(WrongPassphraseError):
        open_encrypted_return(target, "good-pass")

    # Bad magic
    bad = tmp_path / "bad.swiftfile"
    bad.write_bytes(b"NOPE12345678")
    with pytest.raises(StorageError, match="bad magic"):
        read_return_metadata(bad)


def test_backup_created_on_overwrite(tmp_path: Path) -> None:
    target = tmp_path / "return.swiftfile"
    save_encrypted_return(
        target, _sample_input(), "pass", kdf_time_cost=1, kdf_memory_cost_kib=8192
    )
    assert not target.with_suffix(".swiftfile.bak").exists()
    save_encrypted_return(
        target, _sample_input(), "pass", kdf_time_cost=1, kdf_memory_cost_kib=8192
    )
    assert target.with_suffix(".swiftfile.bak").is_file()


def test_sandbox_single_file_write_fallback_without_parent_dir_permission(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Under macOS App Sandbox, NSSavePanel grants write access to `target` only, not sibling files."""
    target = tmp_path / "sandboxed.swiftfile"
    model = _sample_input()
    target.write_bytes(b"placeholder")

    def deny_sibling(*args: object, **kwargs: object) -> object:
        raise PermissionError("Operation not permitted")

    monkeypatch.setattr("swiftfile.storage.container.shutil.copy2", deny_sibling)
    monkeypatch.setattr("swiftfile.storage.container.tempfile.mkstemp", deny_sibling)

    meta = save_encrypted_return(
        target,
        model,
        "sandbox-pass",
        kdf_time_cost=1,
        kdf_memory_cost_kib=8192,
    )
    assert meta.tax_year == 2025
    assert not target.with_suffix(".swiftfile.bak").exists()
    env = open_encrypted_return(target, "sandbox-pass")
    assert env.return_input == model
