"""Encrypted local `.swiftfile` return container (Argon2id + AES-256-GCM + atomic writes)."""

from __future__ import annotations

import base64
import gzip
import json
import os
import shutil
import struct
import tempfile
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from argon2.low_level import Type as Argon2Type
from argon2.low_level import hash_secret_raw
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from swiftfile.model.taxpayer import TaxReturnInput

MAGIC = b"SWFT"
FORMAT_VERSION = 1
DEFAULT_TIME_COST = 3
DEFAULT_MEMORY_COST_KIB = 65536  # 64 MiB
DEFAULT_PARALLELISM = 1
KEY_LEN = 32
SALT_LEN = 16
NONCE_LEN = 12


class StorageError(ValueError):
    """Raised on corrupt container format, unsupported version, or wrong passphrase."""


class WrongPassphraseError(StorageError):
    """Raised when AES-GCM authentication fails (wrong passphrase or tampered file)."""


@dataclass(frozen=True)
class ReturnFileMeta:
    """Non-sensitive metadata stored in the unencrypted header (strictly zero PII)."""

    tax_year: int
    updated_at: str
    schema_version: int = 1


@dataclass(frozen=True)
class SavedReturnEnvelope:
    meta: ReturnFileMeta
    return_input: TaxReturnInput
    taxpack_versions: dict[str, str]
    carryover: dict[str, Any]


def _derive_key(
    passphrase: str,
    salt: bytes,
    *,
    time_cost: int,
    memory_cost: int,
    parallelism: int,
) -> bytes:
    if not passphrase:
        raise StorageError("Passphrase must not be empty")
    return hash_secret_raw(
        secret=passphrase.encode("utf-8"),
        salt=salt,
        time_cost=time_cost,
        memory_cost=memory_cost,
        parallelism=parallelism,
        hash_len=KEY_LEN,
        type=Argon2Type.ID,
    )


def _parse_container(raw: bytes) -> tuple[bytes, dict[str, Any], bytes]:
    if len(raw) < 8 or raw[:4] != MAGIC:
        raise StorageError("Not a valid .swiftfile container (bad magic bytes)")
    (header_len,) = struct.unpack(">I", raw[4:8])
    if header_len <= 0 or 8 + header_len > len(raw):
        raise StorageError("Corrupt .swiftfile container header length")
    header_bytes = raw[8 : 8 + header_len]
    ciphertext = raw[8 + header_len :]
    try:
        header = json.loads(header_bytes.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise StorageError(f"Corrupt .swiftfile header JSON: {exc}") from exc
    if not isinstance(header, dict) or header.get("format_version") != FORMAT_VERSION:
        raise StorageError(
            f"Unsupported .swiftfile format_version: {header.get('format_version')!r}"
        )
    return header_bytes, header, ciphertext


def read_return_metadata(path: Path) -> ReturnFileMeta:
    """Read non-PII container header metadata without decrypting or prompting for a passphrase."""
    _, header, _ = _parse_container(path.read_bytes())
    meta = header.get("meta")
    if not isinstance(meta, dict):
        raise StorageError("Missing metadata block in .swiftfile header")
    return ReturnFileMeta(
        tax_year=int(meta["tax_year"]),
        updated_at=str(meta["updated_at"]),
        schema_version=int(meta.get("schema_version", 1)),
    )


def save_encrypted_return(
    path: Path,
    return_input: TaxReturnInput,
    passphrase: str,
    *,
    taxpack_versions: dict[str, str] | None = None,
    carryover: dict[str, Any] | None = None,
    create_backup: bool = True,
    kdf_time_cost: int = DEFAULT_TIME_COST,
    kdf_memory_cost_kib: int = DEFAULT_MEMORY_COST_KIB,
    kdf_parallelism: int = DEFAULT_PARALLELISM,
) -> ReturnFileMeta:
    """Encrypt and atomically write a `.swiftfile` return container."""
    target = path.resolve()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        # Sandboxed apps (e.g. macOS App Sandbox) may have write access only to `target` itself.
        pass

    salt = os.urandom(SALT_LEN)
    nonce = os.urandom(NONCE_LEN)
    key = _derive_key(
        passphrase,
        salt,
        time_cost=kdf_time_cost,
        memory_cost=kdf_memory_cost_kib,
        parallelism=kdf_parallelism,
    )

    updated_at = datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = ReturnFileMeta(tax_year=return_input.tax_year, updated_at=updated_at, schema_version=1)

    header = {
        "format_version": FORMAT_VERSION,
        "kdf": "argon2id",
        "kdf_params": {
            "time_cost": kdf_time_cost,
            "memory_cost": kdf_memory_cost_kib,
            "parallelism": kdf_parallelism,
        },
        "salt_b64": base64.b64encode(salt).decode("ascii"),
        "nonce_b64": base64.b64encode(nonce).decode("ascii"),
        "meta": {
            "tax_year": meta.tax_year,
            "updated_at": meta.updated_at,
            "schema_version": meta.schema_version,
        },
    }
    header_bytes = json.dumps(header, separators=(",", ":"), sort_keys=True).encode("utf-8")

    payload = {
        "schema_version": 1,
        "taxpack_versions": dict(taxpack_versions or {}),
        "carryover": dict(carryover or {}),
        "return_input": return_input.model_dump(mode="json"),
    }
    plaintext = gzip.compress(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, header_bytes)

    container = MAGIC + struct.pack(">I", len(header_bytes)) + header_bytes + ciphertext

    if create_backup and target.is_file():
        backup_path = target.with_suffix(target.suffix + ".bak")
        try:
            shutil.copy2(target, backup_path)
        except PermissionError:
            # Under macOS App Sandbox, NSSavePanel grants write access only to `target`.
            pass

    # Prefer atomic temp file in same directory -> fsync -> os.replace.
    # Fall back to direct fsynced write when parent directory is non-writable (macOS App Sandbox).
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=".swiftfile-tmp-", dir=str(target.parent))
    except PermissionError:
        with target.open("wb") as handle:
            handle.write(container)
            handle.flush()
            os.fsync(handle.fileno())
        return meta

    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(container)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, target)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise

    return meta


def open_encrypted_return(path: Path, passphrase: str) -> SavedReturnEnvelope:
    """Decrypt, authenticate, and validate a `.swiftfile` return container."""
    header_bytes, header, ciphertext = _parse_container(path.read_bytes())
    if header.get("kdf") != "argon2id":
        raise StorageError(f"Unsupported KDF: {header.get('kdf')!r}")

    kdf_params = header["kdf_params"]
    salt = base64.b64decode(header["salt_b64"])
    nonce = base64.b64decode(header["nonce_b64"])
    key = _derive_key(
        passphrase,
        salt,
        time_cost=int(kdf_params["time_cost"]),
        memory_cost=int(kdf_params["memory_cost"]),
        parallelism=int(kdf_params["parallelism"]),
    )

    try:
        compressed = AESGCM(key).decrypt(nonce, ciphertext, header_bytes)
    except InvalidTag as exc:
        raise WrongPassphraseError("Incorrect passphrase or tampered .swiftfile file") from exc

    try:
        payload = json.loads(gzip.decompress(compressed).decode("utf-8"))
    except Exception as exc:
        raise StorageError(f"Corrupt decrypted payload: {exc}") from exc

    meta_raw = header["meta"]
    meta = ReturnFileMeta(
        tax_year=int(meta_raw["tax_year"]),
        updated_at=str(meta_raw["updated_at"]),
        schema_version=int(meta_raw.get("schema_version", 1)),
    )
    return_input = TaxReturnInput.model_validate(payload["return_input"])
    return SavedReturnEnvelope(
        meta=meta,
        return_input=return_input,
        taxpack_versions=dict(payload.get("taxpack_versions") or {}),
        carryover=dict(payload.get("carryover") or {}),
    )
