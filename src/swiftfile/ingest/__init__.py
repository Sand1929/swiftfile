"""Deterministic digital PDF, CSV, and TXF document ingestion (v1, no OCR)."""

from swiftfile.ingest.csv_txf import parse_csv_1099b, parse_document_file, parse_txf_1099b
from swiftfile.ingest.form1099b_classifier import Form1099BRowClassifier
from swiftfile.ingest.form1099b_parser import Form1099BPdfParseResult, parse_1099b_pdf_detailed
from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate, SupportedDocType
from swiftfile.ingest.pdf_parser import parse_digital_pdf

__all__ = [
    "Form1099BPdfParseResult",
    "Form1099BRowClassifier",
    "IngestionResult",
    "ParsedDocumentCandidate",
    "SupportedDocType",
    "parse_1099b_pdf_detailed",
    "parse_csv_1099b",
    "parse_digital_pdf",
    "parse_document_file",
    "parse_txf_1099b",
]
