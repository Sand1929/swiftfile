#!/usr/bin/env python3
"""Fetch and verify pinned TaxPack release artifacts declared in taxpacks.lock.json."""

from __future__ import annotations

import argparse
import sys
import tempfile
import urllib.request
from pathlib import Path

from swiftfile.taxpack import TaxPackLockfile, extract_taxpack_archive


def fetch_taxpacks(
    lockfile_path: Path,
    output_dir: Path,
    *,
    local_dir: Path | None = None,
    skip_archive_hash: bool = False,
) -> list[Path]:
    lockfile = TaxPackLockfile.model_validate_json(lockfile_path.read_text(encoding="utf-8"))
    installed: list[Path] = []
    output_dir.mkdir(parents=True, exist_ok=True)

    for pack_key, entry in sorted(lockfile.packs.items()):
        jurisdiction, year_str = pack_key.split("/", 1)
        archive_name = f"swiftfile-taxpack-{jurisdiction}-{year_str}-v{entry.version}.tar.gz"
        expected_hash = None if skip_archive_hash else entry.sha256

        if local_dir is not None:
            archive_path = local_dir / archive_name
            if not archive_path.is_file():
                raise FileNotFoundError(f"Local TaxPack archive not found: {archive_path}")
            pack_dir = extract_taxpack_archive(
                archive_path,
                output_dir,
                expected_sha256=expected_hash,
            )
        else:
            with tempfile.TemporaryDirectory(prefix="swiftfile-fetch-") as tmp:
                archive_path = Path(tmp) / archive_name
                urllib.request.urlretrieve(entry.url, archive_path)
                pack_dir = extract_taxpack_archive(
                    archive_path,
                    output_dir,
                    expected_sha256=expected_hash,
                )
        installed.append(pack_dir)
        print(f"Installed & verified {pack_key} v{entry.version} -> {pack_dir}", file=sys.stderr)

    return installed


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Fetch and SHA-256-verify pinned TaxPack release artifacts."
    )
    parser.add_argument(
        "--lockfile",
        type=Path,
        default=repo_root / "taxpacks.lock.json",
        help="Path to taxpacks.lock.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=repo_root / "taxpacks",
        help="Destination directory for extracted TaxPacks",
    )
    parser.add_argument(
        "--local-dir",
        type=Path,
        default=None,
        help="Load release archives from a local directory instead of downloading via HTTPS",
    )
    parser.add_argument(
        "--skip-archive-hash",
        action="store_true",
        help="Skip archive SHA-256 check (only for local dev packs; internal taxpack.json hashes are still verified)",
    )
    args = parser.parse_args()
    fetch_taxpacks(
        args.lockfile,
        args.output_dir,
        local_dir=args.local_dir,
        skip_archive_hash=args.skip_archive_hash,
    )


if __name__ == "__main__":
    main()
