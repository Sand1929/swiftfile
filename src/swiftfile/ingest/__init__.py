"""Deterministic digital PDF, CSV, and TXF document ingestion (v1, no OCR)."""

from swiftfile.ingest.csv_txf import parse_csv_1099b, parse_document_file, parse_txf_1099b
from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate, SupportedDocType
from swiftfile.ingest.pdf_parser import parse_digital_pdf

__all__ = [
    "IngestionResult",
    "ParsedDocumentCandidate",
    "SupportedDocType",
    "parse_csv_1099b",
    "parse_digital_pdf",
    "parse_document_file",
    "parse_txf_1099b",
]
