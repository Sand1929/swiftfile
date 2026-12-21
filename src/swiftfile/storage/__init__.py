"""Encrypted local return storage (.swiftfile container)."""

from swiftfile.storage.container import (
    ReturnFileMeta,
    SavedReturnEnvelope,
    StorageError,
    WrongPassphraseError,
    open_encrypted_return,
    read_return_metadata,
    save_encrypted_return,
)

__all__ = [
    "ReturnFileMeta",
    "SavedReturnEnvelope",
    "StorageError",
    "WrongPassphraseError",
    "open_encrypted_return",
    "read_return_metadata",
    "save_encrypted_return",
]
