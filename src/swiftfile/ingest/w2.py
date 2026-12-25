"""W-2 draft values and copy reconciliation. Only confirmed drafts enter a return."""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any

from swiftfile.ingest.models import FieldReview, FieldSource, FieldStatus, ParsedDocumentCandidate

AMOUNTS = {
    1: "box1_wages",
    2: "box2_federal_income_tax_withheld",
    3: "box3_social_security_wages",
    4: "box4_social_security_tax_withheld",
    5: "box5_medicare_wages",
    6: "box6_medicare_tax_withheld",
    10: "box10_dependent_care_benefits",
}
CHECKS = ("box13_statutory_employee", "box13_retirement_plan", "box13_third_party_sick_pay")
GROUPS = ("box12_items", "box14_items", "state_rows")
REQUIRED = ("employer_name", "employer_ein", *(AMOUNTS[n] for n in range(1, 7)))
FIELDS = (*REQUIRED, AMOUNTS[10], *CHECKS, *GROUPS, "tax_year")
BOX12_CODES = set("ABCDEFGHJKLMNPQRSTVWYZ") | {"AA", "BB", "DD", "EE", "FF", "GG", "HH", "II"}
MONEY = r"\$?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d{2})?"


def cents(text: str) -> int | None:
    text = text.strip()
    if len(text) > 20 or not re.fullmatch(MONEY, text):
        return None
    amount = int(Decimal(text.strip("$").replace(",", "")) * 100)
    return amount if amount < 2**53 else None


def parse_scalar(key: str, text: str) -> str | int | None:
    text = text.strip()
    if key == "employer_name":
        if not text or re.match(
            r"^(?:[a-f]\s+)?(?:control number|employee[’']s|employer[’']s name|"
            r"employer identification|social security wages|federal income tax|wages, tips)",
            text,
            re.IGNORECASE,
        ):
            return None
        return text
    if key == "employer_ein":
        digits = text.replace("-", "")
        if re.fullmatch(r"\d{2}-?\d{7}", text) and not digits.startswith("00"):
            return f"{digits[:2]}-{digits[2:]}"
        return None
    if key == "tax_year":
        return int(text) if re.fullmatch(r"20\d\d", text) else None
    return cents(text)


@dataclass
class Copy:
    page: int
    values: dict[str, Any] = field(default_factory=dict)
    sources: dict[str, FieldSource] = field(default_factory=dict)
    blank: set[str] = field(default_factory=set)
    uncertain: set[str] = field(default_factory=set)
    conflicts: set[str] = field(default_factory=set)
    # Comparison only. Never put employee identifiers into the import response.
    employee: str = ""
    control: str = ""

    def record(self, key: str, value: Any, origin: FieldSource, *, blank: bool = False) -> None:
        self.sources[key] = origin
        if value is not None:
            self.values[key] = value
        if blank:
            self.blank.add(key)
        else:
            self.blank.discard(key)


def same_statement(a: Copy, b: Copy) -> bool:
    ein = a.values.get("employer_ein")
    if not ein or ein != b.values.get("employer_ein"):
        return False
    for left, right in (
        (a.employee, b.employee),
        (a.control, b.control),
        (a.values.get("tax_year"), b.values.get("tax_year")),
    ):
        if left and right and left != right:
            return False
    # An employer can issue several statements. EIN alone is never sufficient.
    matches = [k for k in REQUIRED[2:] if k in a.values and a.values[k] == b.values.get(k)]
    differences = [
        k for k in REQUIRED[2:] if k in a.values and k in b.values and a.values[k] != b.values[k]
    ]
    return bool(matches) and (
        a.values == b.values
        or (len(matches) >= 4 and len(differences) <= 1 and any(a.values[k] for k in matches))
    )


def _state_rows(copies: list[Copy]) -> tuple[list[dict[str, Any]], bool]:
    """State copies may each print a different subset of the statement's rows."""
    by_state: dict[str, list[dict[str, Any]]] = {}
    conflict = False
    for copy in copies:
        rows: dict[str, list[dict[str, Any]]] = {}
        for row in copy.values["state_rows"]:
            rows.setdefault(row["state"], []).append(row)
        for state, entries in rows.items():
            if by_state.setdefault(state, entries) != entries:
                conflict = True
    return [row for entries in by_state.values() for row in entries], conflict


def _warnings(values: dict[str, Any]) -> list[str]:
    warnings = []
    if values.get(AMOUNTS[2], 0) > values.get(AMOUNTS[1], 0) > 0:
        warnings.append("Box 2 exceeds Box 1. Check federal withholding.")
    for n, rate in ((3, 0.062), (5, 0.0145)):
        wages, tax = values.get(AMOUNTS[n]), values.get(AMOUNTS[n + 1])
        if wages is not None and tax is not None and abs(tax - wages * rate) > 100:
            warnings.append(f"Check Boxes {n} and {n + 1}: withholding differs from the base rate.")
    for item in values.get("box12_items", []):
        if item["code"] not in BOX12_CODES:
            warnings.append("Unrecognized Box 12 code. Check the original statement.")
    return warnings


def reconcile(copies: list[Copy], filer_id: str) -> tuple[ParsedDocumentCandidate, ...]:
    groups: list[list[Copy]] = []
    for copy in copies:
        for group in groups:
            if all(same_statement(c, copy) for c in group):
                group.append(copy)
                break
        else:
            groups.append([copy])

    candidates = []
    for group in groups:
        payload: dict[str, Any] = {"id": f"w2_{uuid.uuid4().hex[:8]}", "filer_id": filer_id}
        review: dict[str, FieldReview] = {}
        extracted = []
        warnings = []
        year = None
        for key in FIELDS:
            status: FieldStatus
            found = [c for c in group if key in c.values]
            origins = tuple(c.sources.get(key, FieldSource(c.page, None)) for c in group)
            value = found[0].values[key] if found else None
            differs = any(c.values[key] != value for c in found)
            conflict = differs or any(key in c.conflicts for c in group)
            if key == "state_rows" and differs:
                value, conflict = _state_rows(found)
            uncertain = any(key in c.uncertain for c in group)
            if conflict or (key == AMOUNTS[10] and found and any(key in c.blank for c in group)):
                status = "conflict"
            elif uncertain:
                status = "missing"
            elif all(key in c.blank for c in group):
                status = "blank"
            elif not found:
                status = "missing"
            elif not differs and len(found) == len(group) > 1:
                status = "verified"
            else:
                status = "extracted"
            review[key] = FieldReview(status, origins)
            if status == "conflict":
                warnings.append(f"Conflicting values for {key.replace('_', ' ')}. Check the PDF.")
            elif differs:
                warnings.append(
                    "State rows combined from different copies. Review all state entries."
                )
            if key == "tax_year":
                year = value if status != "conflict" else None
            elif found:
                payload[key] = value
                if status in ("extracted", "verified"):
                    extracted.append(key)
        if any(review[k].status == "missing" for k in REQUIRED):
            warnings.append("Incomplete W-2: check the employer and Boxes 1–6 before adding.")
        if year is None:
            warnings.append("Tax year could not be read. Verify the year on the original.")
        if any(review[k].status == "missing" for k in (*GROUPS, *CHECKS, AMOUNTS[10])):
            warnings.append("Review unread optional boxes and add any missing entries.")
        if any(
            other is not group
            and other[0].values.get("employer_ein") == payload.get("employer_ein")
            for other in groups
        ):
            warnings.append("Possible duplicate: check other statements before adding.")
        warnings.extend(_warnings(payload))
        candidates.append(
            ParsedDocumentCandidate("w2", payload, tuple(extracted), tuple(warnings), review, year)
        )
    return tuple(candidates)
