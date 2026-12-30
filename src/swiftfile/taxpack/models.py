"""Pydantic schemas for TaxPack v1 artifacts and lockfile."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

WidgetValueFormat = Literal[
    "default",
    "whole_dollars",
    "cents_2digit",
    "rounded_dollars",
    "digits_only",
    "alphanumeric_only",
    "ssn_part_1",
    "ssn_part_2",
    "ssn_part_3",
    "date_mm_dd_yyyy",
    "date_mmddyyyy",
    "date_mm",
    "date_dd",
    "date_yyyy",
    "date_yy",
    "zip_5",
    "percent_int",
    "percent_dec",
    "rate_decimal",
    "rate_decimal_after_zero",
    "rate_fixed_4",
    "rate_decimal_no_dot",
    "boolean_y_blank",
    "boolean_x_blank",
]


class TaxPackModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)


class ValueType(StrEnum):
    BOOLEAN = "boolean"
    CHOICE = "choice"
    DATE = "date"
    MONEY = "money"
    RATE = "rate"
    TEXT = "text"
    WHOLE_NUMBER = "whole_number"


class EntryMode(StrEnum):
    CALCULATED = "calculated"
    CHOICE = "choice"
    COPIED = "copied"
    INFORMATIONAL = "informational"
    SIGNATURE = "signature"
    USER_ENTRY = "user_entry"


class FieldBinding(StrEnum):
    CHOICE_OPTION = "choice_option"
    COPY = "copy"
    INFORMATIONAL = "informational"
    INPUT = "input"
    OUTPUT = "output"
    SIGNATURE = "signature"
    UNRESOLVED = "unresolved"


class FormKind(StrEnum):
    ALTERNATE_RETURN = "alternate_return"
    RETURN = "return"
    SCHEDULE = "schedule"


class TaxPackVerification(TaxPackModel):
    catala_passed: bool = False
    policyengine_passed: bool = False
    smoke_tests_passed: bool = False
    ast_leads_zero: bool = False


class TaxPackFormIndexEntry(TaxPackModel):
    form_id: str
    directory: str
    kind: FormKind


class TaxPackManifest(TaxPackModel):
    schema_version: Literal[1] = 1
    dsl_version: Literal[1] = 1
    jurisdiction: str
    tax_year: int
    pack_version: str = Field(min_length=1)
    built_at: str = Field(min_length=1)
    source_repo: str = "swiftfile-utilities"
    source_commit: str | None = None
    verification: TaxPackVerification = Field(default_factory=TaxPackVerification)
    forms: tuple[TaxPackFormIndexEntry, ...]
    files: dict[str, str]


class FormPackManifest(TaxPackModel):
    schema_version: Literal[1] = 1
    form_id: str
    title: str
    document_id: str
    kind: FormKind
    attaches_to: tuple[str, ...] = ()
    amends: tuple[str, ...] = ()
    attachment_sequence_no: str | None = None
    form_pages: tuple[int, ...] = ()
    decision_file: str | None = None
    template_pdf: str = "template.pdf"
    template_pdf_sha256: str

    @property
    def is_return(self) -> bool:
        return self.kind in {FormKind.RETURN, FormKind.ALTERNATE_RETURN}

    def return_ids(self) -> frozenset[str] | None:
        if self.is_return:
            return frozenset({self.form_id}) | frozenset(self.amends)
        if self.attaches_to or self.amends:
            return frozenset(self.attaches_to) | frozenset(self.amends)
        return None


def forms_compatible(first: FormPackManifest, second: FormPackManifest) -> bool:
    """Whether two forms in a TaxPack can coexist on the same return."""
    if first.form_id == second.form_id:
        return True
    first_returns = first.return_ids()
    second_returns = second.return_ids()
    if first_returns is None or second_returns is None:
        return True
    return bool(first_returns & second_returns)


class WidgetBinding(TaxPackModel):
    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=False)

    page: int = Field(ge=1)
    widget_index: int = Field(ge=1)
    pdf_field_name: str | None = None
    pdf_field_type: str
    rect: tuple[float, float, float, float]
    on_state: str | None = None
    off_state: str | None = None
    option: str | None = None
    choice_values: tuple[str, ...] = ()
    max_len: int | None = None
    read_only: bool = False
    format: WidgetValueFormat = "default"
    source_field_id: str | None = None


class WidgetMapArtifact(TaxPackModel):
    schema_version: Literal[1] = 1
    form_id: str
    document_id: str
    template_pdf_sha256: str
    widgets: dict[str, WidgetBinding]


class FieldMapEntry(TaxPackModel):
    field_id: str
    line_id: str | None = None
    label: str
    value_type: ValueType
    mode: EntryMode
    semantic_id: str | None = None
    binding: FieldBinding
    group_id: str | None = None
    option: str | None = None
    component: str | None = None
    format: WidgetValueFormat = "default"
    evidence: tuple[str, ...] = ()
    reason: str | None = None


class FieldMapPage(TaxPackModel):
    page: int
    fields: tuple[FieldMapEntry, ...]


class FieldMapWarning(TaxPackModel):
    field_id: str
    page: int
    code: str
    evidence: str
    message: str


class FieldMapArtifact(TaxPackModel):
    form_id: str
    document_id: str
    pages: tuple[FieldMapPage, ...] = Field(min_length=1)
    warnings: tuple[FieldMapWarning, ...] = ()

    @property
    def fields(self) -> tuple[FieldMapEntry, ...]:
        return tuple(field for page in self.pages for field in page.fields)


class PackageDependency(TaxPackModel):
    provider_form_id: str
    semantic_value_ids: tuple[str, ...]


class PackageForm(TaxPackModel):
    form_id: str
    directory: str
    dependencies: tuple[PackageDependency, ...] = ()


class PackageArtifact(TaxPackModel):
    schema_version: Literal[1] = 1
    jurisdiction: str
    tax_year: int
    dependency_order: tuple[str, ...]
    forms: tuple[PackageForm, ...]
    mutually_dependent_forms: tuple[tuple[str, ...], ...] = ()
    field_order: tuple[str, ...] = ()


class InputRequirement(TaxPackModel):
    id: str
    kind: Literal["fact", "choice", "election", "record"]
    type: ValueType
    options: tuple[str, ...] = ()


class RegistryInputEntry(TaxPackModel):
    model_config = ConfigDict(extra="ignore", frozen=True, str_strip_whitespace=True)

    requirement: InputRequirement
    label: str
    description: str | None = None
    locations: tuple[str, ...] = ()
    form_id: str | None = None
    line_id: str | None = None
    partial_options: bool = False
    required: bool | None = None


class RegistryArtifact(TaxPackModel):
    model_config = ConfigDict(extra="ignore", frozen=True, str_strip_whitespace=True)

    inputs: tuple[RegistryInputEntry, ...] = ()
    aliases: dict[str, str] = Field(default_factory=dict)

    def by_id(self) -> dict[str, RegistryInputEntry]:
        return {entry.requirement.id: entry for entry in self.inputs}


class KeyMatch(StrEnum):
    EXACT = "exact"
    RANGE = "range"


class KeyRole(StrEnum):
    EXACT = "exact"
    LOWER_BOUND = "lower_bound"
    UPPER_BOUND = "upper_bound"


TableScalar = str | int | float | bool
TableKeyScalar = TableScalar | None


class TableKeyDimension(TaxPackModel):
    id: str
    variable_id: str
    match: KeyMatch
    type: ValueType


class TableKeyField(TaxPackModel):
    name: str
    dimension_id: str
    role: KeyRole
    inclusive: bool | None = None


class TableValueField(TaxPackModel):
    name: str
    type: ValueType
    description: str = ""


class TableEntry(TaxPackModel):
    key: tuple[TableKeyScalar, ...]
    values: tuple[TableScalar, ...] = Field(min_length=1)


class LookupTable(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True, str_strip_whitespace=True)

    id: str
    title: str
    form_references: tuple[str, ...] = ()
    key_dimensions: tuple[TableKeyDimension, ...] = Field(min_length=1)
    key_fields: tuple[TableKeyField, ...] = Field(min_length=1)
    value_fields: tuple[TableValueField, ...] = Field(min_length=1)
    entries: tuple[TableEntry, ...] = ()


class TaxPackLockEntry(TaxPackModel):
    version: str = Field(min_length=1)
    url: str = Field(min_length=1)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    dsl_version: Literal[1] = 1


class TaxPackLockfile(TaxPackModel):
    schema_version: Literal[1] = 1
    packs: dict[str, TaxPackLockEntry]


# ---------------------------------------------------------------------------
# TaxPack Interview Schema v2 (`interview.json`)
# ---------------------------------------------------------------------------

InterviewControl = Literal[
    "yes_no_pills",
    "radio_pills",
    "multi_select",
    "money",
    "whole_number",
    "text",
    "date",
    "select",
    "checkbox",
]
InterviewFieldVisibility = Literal["normal", "preparer_only", "ui_owned"]
InterviewContextFlag = Literal[
    "has_refund",
    "has_spouse",
    "has_dependents",
    "has_us_address",
    "primary_age_65_plus",
    "spouse_age_65_plus",
]
InterviewDocKind = Literal[
    "w2",
    "1099_int",
    "1099_div",
    "1099_b",
    "1099_nec",
    "1099_r",
    "1099_g",
    "1099_misc",
    "1099_oid",
    "1099_sa",
    "ssa_1099",
    "1098",
    "1098_e",
    "1098_t",
    "1095_a",
]
InlineDocEditorKind = Literal["1098", "1098_e", "1098_t", "1099_sa", "1095_a"]


class AllCondition(TaxPackModel):
    op: Literal["all"] = "all"
    conditions: tuple[InterviewCondition, ...] = Field(min_length=1)


class AnyCondition(TaxPackModel):
    op: Literal["any"] = "any"
    conditions: tuple[InterviewCondition, ...] = Field(min_length=1)


class NotCondition(TaxPackModel):
    op: Literal["not"] = "not"
    condition: InterviewCondition


class InputCondition(TaxPackModel):
    """Checks an interview screener answer, filing_status, manual input, or compiled intake input."""

    op: Literal["input"] = "input"
    id: str = Field(min_length=1)
    equals: bool | int | str | None = None
    in_values: tuple[str, ...] = ()
    contains: str | None = None
    gt: int | float | None = None
    is_set: bool | None = None

    @model_validator(mode="after")
    def require_predicate(self) -> InputCondition:
        if (
            self.equals is None
            and not self.in_values
            and self.contains is None
            and self.gt is None
            and self.is_set is None
        ):
            raise ValueError(f"InputCondition({self.id!r}) must specify at least one predicate")
        return self


class ContextFlagCondition(TaxPackModel):
    op: Literal["context_flag"] = "context_flag"
    flag: InterviewContextFlag
    equals: bool = True


class DocExistsCondition(TaxPackModel):
    op: Literal["doc_exists"] = "doc_exists"
    doc: InterviewDocKind
    box12_code: str | None = None
    box13_flag: Literal["retirement_plan", "statutory_employee", "third_party_sick_pay"] | None = (
        None
    )
    field_gt_zero: str | None = None

    @model_validator(mode="after")
    def validate_w2_only_filters(self) -> DocExistsCondition:
        if (self.box12_code is not None or self.box13_flag is not None) and self.doc != "w2":
            raise ValueError(
                f"DocExistsCondition box12_code/box13_flag require doc='w2', got {self.doc!r}"
            )
        return self


class SemanticCondition(TaxPackModel):
    """Checks an evaluated semantic value (enables cross-form follow-ups like Form 8606 / Sched A)."""

    op: Literal["semantic"] = "semantic"
    id: str = Field(min_length=1)
    jurisdiction: Literal["self", "federal"] = "self"
    equals: bool | int | str | None = None
    gt: int | float | None = None
    lt: int | float | None = None

    @model_validator(mode="after")
    def require_predicate(self) -> SemanticCondition:
        if self.equals is None and self.gt is None and self.lt is None:
            raise ValueError(f"SemanticCondition({self.id!r}) must specify equals, gt, or lt")
        return self


class FormActiveCondition(TaxPackModel):
    op: Literal["form_active"] = "form_active"
    form_id: str = Field(min_length=1)
    jurisdiction: Literal["self", "federal"] = "self"
    equals: bool = True


InterviewCondition = Annotated[
    AllCondition
    | AnyCondition
    | NotCondition
    | InputCondition
    | ContextFlagCondition
    | DocExistsCondition
    | SemanticCondition
    | FormActiveCondition,
    Field(discriminator="op"),
]


class InterviewFieldMeta(TaxPackModel):
    """Reusable plain-English display metadata for any TaxPack registry input ID."""

    question: str = Field(min_length=1)
    help_text: str | None = None
    where_to_find: str | None = None
    placeholder: str | None = None
    control: InterviewControl = "text"
    option_labels: dict[str, str] = Field(default_factory=dict)
    visibility: InterviewFieldVisibility = "normal"
    show_when: InterviewCondition | None = None
    required: bool | None = None


class TaxInputStepItem(TaxPackModel):
    """Binds a step widget to a canonical TaxPack input ID."""

    kind: Literal["input"] = "input"
    input_id: str = Field(min_length=1)
    required: bool = False
    show_when: InterviewCondition | None = None
    question_override: str | None = None
    help_text_override: str | None = None
    confirm_auto_filled: bool = False


class ScreenerStepItem(TaxPackModel):
    """Pure interview routing question stored in `TaxReturnInput.interview_answers`."""

    kind: Literal["screener"] = "screener"
    id: str = Field(pattern=r"^_[a-z0-9_]+(\.[a-z0-9_]+)*$")
    question: str = Field(min_length=1)
    help_text: str | None = None
    where_to_find: str | None = None
    control: Literal["yes_no_pills", "radio_pills", "multi_select", "select"] = "yes_no_pills"
    options: tuple[str, ...] = ()
    option_labels: dict[str, str] = Field(default_factory=dict)
    required: bool = True
    show_when: InterviewCondition | None = None


class DocEditorStepItem(TaxPackModel):
    """Embeds a reusable source-document editor synced 1:1 with Screen 2."""

    kind: Literal["doc_editor"] = "doc_editor"
    doc: InlineDocEditorKind
    title: str | None = None
    help_text: str | None = None
    allow_pdf_import: bool = True
    show_when: InterviewCondition | None = None


class CalloutStepItem(TaxPackModel):
    """Contextual guidance banner rendered inline inside a step."""

    kind: Literal["callout"] = "callout"
    tone: Literal["info", "tip", "warning"] = "info"
    title: str = Field(min_length=1)
    body: str = Field(min_length=1)
    show_when: InterviewCondition | None = None


StepItem = Annotated[
    TaxInputStepItem | ScreenerStepItem | DocEditorStepItem | CalloutStepItem,
    Field(discriminator="kind"),
]


class InterviewStep(TaxPackModel):
    id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    subtitle: str | None = None
    show_when: InterviewCondition | None = None
    items: tuple[StepItem, ...] = Field(min_length=1)


class InterviewCategory(TaxPackModel):
    id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    description: str = ""
    order: int = 0


class TopicSuggestionRule(TaxPackModel):
    when: InterviewCondition
    reason: str = Field(min_length=1)


class TopicSummaryMetric(TaxPackModel):
    label: str = Field(min_length=1)
    semantic_id: str = Field(min_length=1)
    format: Literal["money", "boolean", "text"] = "money"
    hide_if_zero: bool = True


class InterviewTopic(TaxPackModel):
    id: str = Field(min_length=1)
    category_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    description: str = ""
    order: int = 0
    keywords: tuple[str, ...] = ()
    show_when: InterviewCondition | None = None
    auto_suggested_when: tuple[TopicSuggestionRule, ...] = ()
    steps: tuple[InterviewStep, ...] = Field(min_length=1)
    summary_metrics: tuple[TopicSummaryMetric, ...] = ()
    related_form_ids: tuple[str, ...] = ()
    activate_if_optional: tuple[str, ...] = ()


class InterviewArtifact(TaxPackModel):
    schema_version: Literal[2] = 2
    jurisdiction: str = Field(min_length=1)
    tax_year: int
    categories: tuple[InterviewCategory, ...] = ()
    essentials: tuple[InterviewStep, ...] = ()
    topics: tuple[InterviewTopic, ...] = ()
    fields: dict[str, InterviewFieldMeta] = Field(default_factory=dict)

    def topics_by_id(self) -> dict[str, InterviewTopic]:
        return {topic.id: topic for topic in self.topics}

    @model_validator(mode="after")
    def validate_references(self) -> InterviewArtifact:
        cat_ids = {c.id for c in self.categories}
        if len(cat_ids) != len(self.categories):
            raise ValueError("Duplicate category IDs in interview.json")

        ess_ids = [s.id for s in self.essentials]
        if len(ess_ids) != len(set(ess_ids)):
            raise ValueError("Duplicate essential step IDs in interview.json")

        topic_ids: set[str] = set()
        for topic in self.topics:
            if topic.id in topic_ids:
                raise ValueError(f"Duplicate topic ID: {topic.id!r}")
            topic_ids.add(topic.id)
            if topic.category_id not in cat_ids:
                raise ValueError(
                    f"Topic {topic.id!r} references unknown category_id {topic.category_id!r}"
                )
            step_ids = [s.id for s in topic.steps]
            if len(step_ids) != len(set(step_ids)):
                raise ValueError(f"Duplicate step IDs in topic {topic.id!r}")

        for step in (*self.essentials, *(s for t in self.topics for s in t.steps)):
            for item in step.items:
                if isinstance(item, TaxInputStepItem) and item.input_id not in self.fields:
                    raise ValueError(
                        f"Step {step.id!r} references input_id {item.input_id!r} missing from fields"
                    )
        return self


AllCondition.model_rebuild()
AnyCondition.model_rebuild()
NotCondition.model_rebuild()
InterviewArtifact.model_rebuild()


# ---------------------------------------------------------------------------
# Pull-Based Declarative Intake Bindings (`intake-bindings.json`)
# ---------------------------------------------------------------------------

IntakeDocKind = Literal[
    "w2",
    "w2.state_rows",
    "w2.box12_items",
    "1099_int",
    "1099_int.state_rows",
    "1099_div",
    "1099_div.state_rows",
    "1099_g",
    "1099_g.state_rows",
    "1099_nec",
    "1099_nec.state_rows",
    "1099_r",
    "1099_r.state_rows",
    "1099_b",
    "1099_b.lots",
    "1099_misc",
    "1099_misc.state_rows",
    "1099_oid",
    "1099_oid.state_rows",
    "1099_sa",
    "ssa_1099",
    "1098",
    "1098_e",
    "1098_t",
    "1095_a",
]

IntakeFieldTransform = Literal[
    "identity",
    "first_and_middle",
    "full_name",
    "first_4_letters",
    "valid_ssn",
    "date_month_2digit",
    "date_day_2digit",
    "date_year_4digit",
    "equals_head_of_household",
    "is_negative",
    "boolean_to_yes_no",
    "is_full_year_resident",
    "is_full_year_resident_yes_no",
    "is_part_year_resident",
    "is_nonresident",
    "is_nonresident_or_part_year",
    "nonempty_str",
]

IntakeIndexedTransform = Literal[
    "identity",
    "first_and_middle",
    "full_name",
    "sum_int_taxable",
    "lived_over_half",
    "lived_in_us_over_half",
    "days_in_state",
]


class DocumentSumSource(TaxPackModel):
    doc: IntakeDocKind
    fields: tuple[str, ...] = ()
    expr: Literal["fields", "positive_gain", "positive_loss", "net_gain"] = "fields"
    fallback_field: str | None = None
    fallback_when_full_year_field: str | None = None
    where: dict[str, bool | str] = Field(default_factory=dict)
    label: str = Field(min_length=1)


class FieldIntakeBinding(TaxPackModel):
    op: Literal["field"] = "field"
    path: str = Field(min_length=1)
    transform: IntakeFieldTransform = "identity"
    when_filing_status: Literal["married_filing_jointly", "married_filing_separately"] | None = None
    when_present: Literal["spouse"] | None = None
    source_doc_type: Literal["profile", "federal_return"] = "profile"
    source_label: str = Field(min_length=1)


class ConstIntakeBinding(TaxPackModel):
    op: Literal["const"] = "const"
    value: bool | int | str
    when_present: Literal["address", "spouse"] | None = None


class MapChoiceIntakeBinding(TaxPackModel):
    op: Literal["map_choice"] = "map_choice"
    path: str = Field(min_length=1)
    mapping: dict[str, str]
    dependent_single_override: str | None = None
    default: str | None = None
    when_present: Literal["spouse"] | None = None


class SumIntakeBinding(TaxPackModel):
    op: Literal["sum"] = "sum"
    sources: tuple[DocumentSumSource, ...] = Field(min_length=1)
    default_zero: bool = False
    emit_zero_if_matched: bool = False
    abs_value: bool = False
    split_part: Literal["dollars", "cents"] | None = None


class ExistsIntakeBinding(TaxPackModel):
    op: Literal["exists"] = "exists"
    sources: tuple[DocumentSumSource, ...] = Field(min_length=1)
    gt_amount: int | None = None
    lt_sum: int | None = None
    default: bool = False


class CountIntakeBinding(TaxPackModel):
    op: Literal["count"] = "count"
    doc: Literal["dependents"] = "dependents"
    filter: Literal["all"] = "all"
    gt: int | None = None
    as_yes_no: bool = False


class ChoiceIfExistsIntakeBinding(TaxPackModel):
    op: Literal["choice_if_exists"] = "choice_if_exists"
    sources: tuple[DocumentSumSource, ...] = Field(min_length=1)
    choice_value: str = Field(min_length=1)


class FilingStatusDiffersIntakeBinding(TaxPackModel):
    op: Literal["filing_status_differs"] = "filing_status_differs"
    mapping: dict[str, str]


class InputRuleIntakeBinding(TaxPackModel):
    op: Literal["input_rule"] = "input_rule"


class UserQuestionIntakeBinding(TaxPackModel):
    op: Literal["user_question"] = "user_question"


class IndexedIntakeBinding(TaxPackModel):
    op: Literal["indexed"] = "indexed"
    doc: Literal["dependents", "1099_int", "1099_div", "1098_t"]
    slot_targets: tuple[str, ...] = Field(min_length=1)
    field: str = Field(min_length=1)
    transform: IntakeIndexedTransform = "identity"


ScalarIntakeBinding = Annotated[
    FieldIntakeBinding
    | ConstIntakeBinding
    | MapChoiceIntakeBinding
    | SumIntakeBinding
    | ExistsIntakeBinding
    | CountIntakeBinding
    | ChoiceIfExistsIntakeBinding
    | FilingStatusDiffersIntakeBinding
    | InputRuleIntakeBinding
    | UserQuestionIntakeBinding,
    Field(discriminator="op"),
]


class IntakeBindingsArtifact(TaxPackModel):
    schema_version: Literal[1] = 1
    jurisdiction: str
    tax_year: int
    bindings: dict[str, ScalarIntakeBinding] = Field(default_factory=dict)
    indexed_bindings: tuple[IndexedIntakeBinding, ...] = ()


@dataclass(frozen=True)
class LoadedForm:
    manifest: FormPackManifest
    directory: Path
    field_map: FieldMapArtifact
    widget_map: WidgetMapArtifact
    rules_source: str
    rules_path: Path
    decision_source: str | None
    decision_path: Path | None
    tables: dict[str, LookupTable]
    template_pdf_path: Path

    @property
    def form_id(self) -> str:
        return self.manifest.form_id

    def fields_by_id(self) -> dict[str, FieldMapEntry]:
        return {entry.field_id: entry for entry in self.field_map.fields}


@dataclass(frozen=True)
class LoadedTaxPack:
    manifest: TaxPackManifest
    root_dir: Path
    package: PackageArtifact
    registry: RegistryArtifact
    forms: dict[str, LoadedForm]
    interview: InterviewArtifact | None = None
    intake_bindings: IntakeBindingsArtifact | None = None
    input_rules_source: str | None = None
    input_rules_path: Path | None = None

    @property
    def jurisdiction(self) -> str:
        return self.manifest.jurisdiction

    @property
    def tax_year(self) -> int:
        return self.manifest.tax_year

    @property
    def pack_key(self) -> str:
        return f"{self.jurisdiction}/{self.tax_year}"

    def all_tables(self) -> dict[str, LookupTable]:
        tables: dict[str, LookupTable] = {}
        for form in self.forms.values():
            tables.update(form.tables)
        return tables
