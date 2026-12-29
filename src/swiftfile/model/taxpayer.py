"""Taxpayer and return-level input model."""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import Field, field_validator, model_validator

from swiftfile.model.base import SwiftFileModel
from swiftfile.model.source_documents import (
    W2,
    Form1095A,
    Form1098,
    Form1098E,
    Form1098T,
    Form1099B,
    Form1099DIV,
    Form1099G,
    Form1099INT,
    Form1099MISC,
    Form1099NEC,
    Form1099OID,
    Form1099R,
    Form1099SA,
    FormSSA1099,
)


class FilingStatus(StrEnum):
    SINGLE = "single"
    MARRIED_FILING_JOINTLY = "married_filing_jointly"
    MARRIED_FILING_SEPARATELY = "married_filing_separately"
    HEAD_OF_HOUSEHOLD = "head_of_household"
    QUALIFYING_SURVIVING_SPOUSE = "qualifying_surviving_spouse"


class ResidencyStatus(StrEnum):
    FULL_YEAR = "full_year"
    PART_YEAR = "part_year"
    NONRESIDENT = "nonresident"


class StateResidency(SwiftFileModel):
    state: Annotated[str, Field(min_length=2, max_length=2)]
    status: ResidencyStatus = ResidencyStatus.FULL_YEAR
    start_date: date | None = None
    end_date: date | None = None

    @field_validator("state")
    @classmethod
    def state_uppercase(cls, value: str) -> str:
        return value.upper()


class TinType(StrEnum):
    SSN = "ssn"
    ITIN = "itin"
    ATIN = "atin"
    UNKNOWN = "unknown"


class Tin(SwiftFileModel):
    value: str
    type: TinType = TinType.UNKNOWN

    @field_validator("value")
    @classmethod
    def value_must_have_nine_digits(cls, value: str) -> str:
        digits = "".join(ch for ch in value if ch.isdigit())
        if len(digits) != 9:
            raise ValueError("TIN must contain exactly 9 digits")
        return value

    @property
    def normalized(self) -> str:
        return "".join(ch for ch in self.value if ch.isdigit())

    @property
    def formatted(self) -> str:
        digits = self.normalized
        return f"{digits[:3]}-{digits[3:5]}-{digits[5:]}"


class Address(SwiftFileModel):
    line1: str
    city: str
    state: Annotated[str, Field(min_length=2, max_length=2)]
    postal_code: str
    line2: str | None = None

    @field_validator("state")
    @classmethod
    def state_uppercase(cls, value: str) -> str:
        return value.upper()


class Filer(SwiftFileModel):
    id: str
    first_name: str
    last_name: str
    date_of_birth: date
    tin: Tin
    middle_initial: Annotated[str, Field(min_length=1, max_length=1)] | None = None
    suffix: str | None = None
    is_blind: bool = False
    can_be_claimed_as_dependent: bool = False
    occupation: str | None = None

    @field_validator("middle_initial")
    @classmethod
    def middle_initial_uppercase(cls, value: str | None) -> str | None:
        return value.upper() if value else value


class Dependent(SwiftFileModel):
    id: str
    first_name: str
    last_name: str
    date_of_birth: date
    relationship: str
    months_lived_with_taxpayer: Annotated[int, Field(ge=0, le=12)]
    tin: Tin | None = None
    is_student: bool = False
    is_disabled: bool = False


TopicStatus = Literal["in_progress", "completed", "skipped"]


class TaxReturnInput(SwiftFileModel):
    tax_year: Annotated[int, Field(ge=2024, le=2100)]
    primary_filer: Filer
    filing_status: FilingStatus | None = None
    spouse: Filer | None = None
    address: Address | None = None
    dependents: tuple[Dependent, ...] = ()
    state_residencies: tuple[StateResidency, ...] = ()
    w2s: tuple[W2, ...] = ()
    form1099_ints: tuple[Form1099INT, ...] = ()
    form1099_divs: tuple[Form1099DIV, ...] = ()
    form1099_bs: tuple[Form1099B, ...] = ()
    form1099_necs: tuple[Form1099NEC, ...] = ()
    form1099_rs: tuple[Form1099R, ...] = ()
    form1099_gs: tuple[Form1099G, ...] = ()
    form1098s: tuple[Form1098, ...] = ()
    form1098_es: tuple[Form1098E, ...] = ()
    form1098_ts: tuple[Form1098T, ...] = ()
    form1099_miscs: tuple[Form1099MISC, ...] = ()
    form1099_oids: tuple[Form1099OID, ...] = ()
    form1099_sas: tuple[Form1099SA, ...] = ()
    ssa1099s: tuple[FormSSA1099, ...] = ()
    form1095_as: tuple[Form1095A, ...] = ()
    elections: dict[str, str | bool | int] = Field(default_factory=dict)
    enabled_schedules: tuple[str, ...] = ()
    manual_facts: dict[str, Any] = Field(default_factory=dict)
    manual_choices: dict[str, str] = Field(default_factory=dict)
    manual_rows: dict[str, tuple[dict[str, Any], ...]] = Field(default_factory=dict)
    interview_answers: dict[str, Any] = Field(default_factory=dict)
    topic_states: dict[str, TopicStatus] = Field(default_factory=dict)

    @model_validator(mode="after")
    def spouse_required_for_mfj(self) -> TaxReturnInput:
        if self.filing_status == FilingStatus.MARRIED_FILING_JOINTLY and self.spouse is None:
            raise ValueError("spouse is required for married_filing_jointly")
        return self
