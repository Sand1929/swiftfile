"""Resolve masked heading predictions into document-local disposition context."""

from __future__ import annotations

from dataclasses import dataclass, field

HEADS = {
    "boundary": ["keep", "start", "continue", "end", "recap"],
    "form": ["keep", "1099-B", "1099-DA", "other"],
    "term": ["keep", "short", "long", "unknown"],
    "basis": ["keep", "reported", "unreported", "unknown"],
    "box": ["keep", *"ABCDEFGHIJKL", "unknown"],
    "proceeds": ["keep", "gross", "net", "unknown"],
    "security": ["keep", "start", "continue"],
}

# A printed return category can corroborate the model. C/F/I/L describe
# dispositions without a corresponding information return.
BOX_CONTEXT = {
    box: (form, term, reporting)
    for form, boxes in (("1099-B", "ABCDEF"), ("1099-DA", "GHIJKL"))
    for box, term, reporting in zip(
        boxes, ["short"] * 3 + ["long"] * 3, ["reported", "unreported", "unknown"] * 2
    )
}


def section_words(text: str) -> list[str]:
    return [w.strip(".,:;()") for w in text.lower().replace("-term", " term").split()]


@dataclass(frozen=True)
class Section:
    form: str
    term: str
    basis: str
    box: str
    proceeds: str
    evidence: tuple[str, ...]
    conflict: bool
    boundary: str = "keep"
    security: str = "keep"


@dataclass
class SectionState:
    """Only advance once per source row, including across ONNX block boundaries."""

    page: int | None = None
    has_trades: bool = False
    values: dict[str, str] = field(default_factory=dict)
    evidence: dict[str, str] = field(default_factory=dict)
    conflict: bool = False

    def reset(self, *, keep_form: bool = True) -> None:
        keys = ["form"] if keep_form and "form" in self.values else []
        self.values = {k: self.values[k] for k in keys}
        self.evidence = {k: self.evidence[k] for k in keys}
        self.has_trades = self.conflict = False

    def advance(
        self, page: int, rid: str, text: str, label: str, trade: bool, event: dict[str, str]
    ) -> Section:
        if self.page is not None and page not in (self.page, self.page + 1):
            self.reset(keep_form=False)
        self.page = page
        form = event["form"]
        if form != "keep":
            if form == "other" or self.values.get("form") != form:
                self.reset(keep_form=False)
            self.values["form"] = form
            self.evidence["form"] = rid

        boundary = event["boundary"]
        if boundary in ("start", "uncertain") or (boundary == "continue" and self.has_trades):
            self.reset()
            self.conflict = boundary == "uncertain"
        if boundary in ("start", "continue"):
            tokens = section_words(text)
            printed = {
                letter.upper()
                for i, letter in enumerate(tokens)
                if letter.upper() in BOX_CONTEXT
                and i > 0
                and (
                    tokens[i - 1] in ("box", "checkbox")
                    or (i >= 3 and tokens[i - 3 : i - 1] == ["8949", "part"])
                )
            }
            for key in ("term", "basis", "box", "proceeds"):
                value = event[key]
                if value == "keep":
                    continue
                if key == "box" and value in BOX_CONTEXT and printed != {value}:
                    self.conflict = True
                    continue
                if key in self.values and self.values[key] != value:
                    self.conflict = True
                self.values[key] = value
                self.evidence[key] = rid

        self.has_trades |= trade
        values = self.values.copy()
        box = values.get("box", "")
        conflict = self.conflict
        if box in BOX_CONTEXT:
            for key, expected in zip(("form", "term", "basis"), BOX_CONTEXT[box]):
                if values.setdefault(key, expected) != expected:
                    conflict = True
        section = Section(
            form=values.get("form", "unknown"),
            term="unknown" if conflict else values.get("term", "unknown"),
            basis="unknown" if conflict else values.get("basis", "unknown"),
            box=box if not conflict and box in BOX_CONTEXT else "",
            proceeds=values.get("proceeds", "unknown"),
            evidence=tuple(dict.fromkeys(self.evidence.values())),
            conflict=conflict,
            boundary=boundary,
            security=event.get("security", "keep"),
        )
        if boundary in ("end", "recap") or label == "category_total":
            self.reset()
        return section
