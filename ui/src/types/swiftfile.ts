export type FilingStatus =
  | "single"
  | "married_filing_jointly"
  | "married_filing_separately"
  | "head_of_household"
  | "qualifying_surviving_spouse";

export type ResidencyStatus = "full_year" | "part_year" | "nonresident";

export interface Tin {
  value: string;
  type: "ssn" | "itin" | "atin" | "unknown";
}

export interface Address {
  line1: string;
  line2?: string | null;
  city: string;
  state: string;
  postal_code: string;
}

export interface Filer {
  id: string;
  first_name: string;
  middle_initial?: string | null;
  last_name: string;
  suffix?: string | null;
  date_of_birth: string;
  tin: Tin;
  is_blind: boolean;
  can_be_claimed_as_dependent: boolean;
  occupation?: string | null;
}

export interface Dependent {
  id: string;
  first_name: string;
  last_name: string;
  date_of_birth: string;
  relationship: string;
  months_lived_with_taxpayer: number;
  tin?: Tin | null;
  is_student: boolean;
  is_disabled: boolean;
}

export interface StateResidency {
  state: string;
  status: ResidencyStatus;
  start_date?: string | null;
  end_date?: string | null;
}

export interface Box12Entry {
  code: string;
  amount: number;
}

export interface Box14Entry {
  label: string;
  amount: number;
}

export interface W2StateRow {
  state: string;
  employer_state_id?: string | null;
  box16_state_wages: number;
  box17_state_income_tax: number;
  box18_local_wages?: number;
  box19_local_income_tax?: number;
  box20_locality_name?: string | null;
}

export interface W2 {
  id: string;
  filer_id: string;
  employer_name: string;
  employer_ein: string;
  box1_wages: number;
  box2_federal_income_tax_withheld: number;
  box3_social_security_wages: number;
  box4_social_security_tax_withheld: number;
  box5_medicare_wages: number | null;
  box6_medicare_tax_withheld: number;
  box10_dependent_care_benefits: number;
  box12_codes: string[];
  box12_items: Box12Entry[];
  box13_statutory_employee: boolean;
  box13_retirement_plan: boolean;
  box13_third_party_sick_pay: boolean;
  box14_items: Box14Entry[];
  state_rows: W2StateRow[];
}

export interface StateWithholdingRow {
  state: string;
  payer_state_id?: string | null;
  state_income: number;
  state_tax_withheld: number;
}

export interface Form1099INT {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1_interest_income: number;
  box2_early_withdrawal_penalty: number;
  box3_us_savings_bonds_interest: number;
  box4_federal_income_tax_withheld: number;
  box6_foreign_tax_paid: number;
  box8_tax_exempt_interest: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099DIV {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1a_ordinary_dividends: number;
  box1b_qualified_dividends: number;
  box2a_capital_gain_distributions: number;
  box3_nondividend_distributions: number;
  box4_federal_income_tax_withheld: number;
  box5_section_199a_dividends: number;
  box7_foreign_tax_paid: number;
  box12_exempt_interest_dividends: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099G {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1_unemployment_compensation: number;
  box2_state_local_income_tax_refunds: number;
  box4_federal_income_tax_withheld: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099NEC {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  payer_tin?: string | null;
  box1_nonemployee_compensation: number;
  box4_federal_income_tax_withheld: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099R {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1_gross_distribution: number;
  box2a_taxable_amount: number | null;
  box4_federal_income_tax_withheld: number;
  box7_distribution_code: string | null;
  ira_sep_simple: boolean;
  state_rows: StateWithholdingRow[];
}

export interface Form1098 {
  id: string;
  recipient_filer_id: string;
  lender_name: string;
  box1_mortgage_interest_received: number;
  box5_mortgage_insurance_premiums: number;
  box6_points_paid: number;
  box10_property_taxes: number;
}

export interface Form1098E {
  id: string;
  recipient_filer_id: string;
  lender_name: string;
  box1_student_loan_interest_received: number;
}

export interface Form1098T {
  id: string;
  recipient_filer_id: string;
  institution_name: string;
  box1_payments_received: number;
  box5_scholarships_or_grants: number;
}

export interface Form1099MISC {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1_rents: number;
  box2_royalties: number;
  box3_other_income: number;
  box4_federal_income_tax_withheld: number;
  box8_substitute_payments: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099OID {
  id: string;
  recipient_filer_id: string;
  payer_name: string;
  box1_original_issue_discount: number;
  box2_other_periodic_interest: number;
  box4_federal_income_tax_withheld: number;
  box8_oid_on_us_treasury: number;
  box11_tax_exempt_oid: number;
  state_rows: StateWithholdingRow[];
}

export interface Form1099SA {
  id: string;
  recipient_filer_id: string;
  trustee_name: string;
  box1_gross_distribution: number;
  box2_earnings_on_excess_contributions: number;
  box3_distribution_code: string | null;
}

export interface FormSSA1099 {
  id: string;
  recipient_filer_id: string;
  box3_benefits_paid: number;
  box4_benefits_repaid: number;
  box5_net_benefits: number;
  box6_voluntary_federal_tax_withheld: number;
}

export interface Form1095A {
  id: string;
  recipient_filer_id: string;
  marketplace_id: string;
  annual_enrollment_premiums: number;
  annual_slcsp_premium: number;
  annual_advance_ptc: number;
}

export interface CapitalAssetLot {
  description: string;
  date_acquired?: string | null;
  date_sold: string;
  proceeds: number;
  cost_basis: number;
  adjustment_code?: string | null;
  adjustment_amount: number;
  term: "short" | "long";
  basis_reported_to_irs: boolean;
}

export interface Form1099B {
  id: string;
  recipient_filer_id: string;
  broker_name: string;
  lots: CapitalAssetLot[];
  federal_income_tax_withheld: number;
}

export type TopicStatus = "in_progress" | "completed" | "skipped";

export interface TaxReturnInput {
  tax_year: number;
  primary_filer: Filer;
  filing_status: FilingStatus | null;
  spouse: Filer | null;
  address: Address | null;
  dependents: Dependent[];
  state_residencies: StateResidency[];
  w2s: W2[];
  form1099_ints: Form1099INT[];
  form1099_divs: Form1099DIV[];
  form1099_bs: Form1099B[];
  form1099_necs: Form1099NEC[];
  form1099_rs: Form1099R[];
  form1099_gs: Form1099G[];
  form1098s: Form1098[];
  form1098_es?: Form1098E[];
  form1098_ts?: Form1098T[];
  form1099_miscs?: Form1099MISC[];
  form1099_oids?: Form1099OID[];
  form1099_sas?: Form1099SA[];
  ssa1099s?: FormSSA1099[];
  form1095_as?: Form1095A[];
  elections: Record<string, string | boolean | number>;
  enabled_schedules: string[];
  manual_facts: Record<string, unknown>;
  manual_choices: Record<string, string>;
  manual_rows: Record<string, Record<string, unknown>[]>;
  interview_answers: Record<string, unknown>;
  topic_states: Record<string, TopicStatus>;
}

export interface MoneyValue {
  cents: number;
  dollars: string;
}

export type InterviewControl =
  | "yes_no_pills"
  | "radio_pills"
  | "multi_select"
  | "money"
  | "whole_number"
  | "text"
  | "date"
  | "select"
  | "checkbox";

export type InlineDocEditorKind = "1098" | "1098_e" | "1098_t" | "1099_sa" | "1095_a";

export interface ResolvedStepItem {
  kind: "input" | "screener" | "doc_editor" | "callout";
  id?: string;
  storage?: "manual_facts" | "manual_choices" | "elections" | "interview_answers";
  value_type?: string;
  question?: string;
  help_text?: string | null;
  where_to_find?: string | null;
  placeholder?: string | null;
  control?: InterviewControl;
  options?: string[];
  option_labels?: Record<string, string>;
  required?: boolean;
  value?: unknown;
  status?: "unanswered" | "answered" | "auto_filled";
  auto_filled_source?: string | null;
  confirm_auto_filled?: boolean;
  doc?: InlineDocEditorKind;
  doc_count?: number;
  allow_pdf_import?: boolean;
  tone?: "info" | "tip" | "warning";
  title?: string;
  body?: string;
}

export interface ResolvedStep {
  id: string;
  title: string;
  subtitle: string | null;
  items: ResolvedStepItem[];
  complete: boolean;
}

export interface ResolvedSummaryMetric {
  label: string;
  formatted_value: string;
}

export type TopicPlanStatus =
  | "not_started"
  | "recommended"
  | "in_progress"
  | "completed"
  | "skipped";

export interface ResolvedTopic {
  id: string;
  jurisdiction: string;
  category_id: string;
  title: string;
  description: string;
  keywords: string[];
  status: TopicPlanStatus;
  recommended_reason: string | null;
  steps: ResolvedStep[];
  summary_metrics: ResolvedSummaryMetric[];
  related_form_ids: string[];
}

export interface ResolvedCategory {
  id: string;
  title: string;
  description: string;
  order: number;
}

export interface RemainingFormGroup {
  form_id: string;
  form_title: string;
  items: ResolvedStepItem[];
}

export interface JurisdictionInterviewPlan {
  jurisdiction: string;
  essentials: ResolvedStep[];
  categories: ResolvedCategory[];
  topics: ResolvedTopic[];
  required_unanswered: RemainingFormGroup[];
  remaining_unanswered: RemainingFormGroup[];
}

export interface FormMetaSummary {
  form_id: string;
  title: string;
  kind: string;
  populated_count: number;
}

export interface ScheduleMetaSummary {
  form_id: string;
  title: string;
  outcome: string;
  active: boolean;
  reason: string;
}

export interface JurisdictionSummary {
  jurisdiction: string;
  tax_year: number;
  pack_version: string;
  active_return_form_id: string;
  has_refund: boolean;
  filing_decision: { outcome: string; reason: string } | null;
  active_form_ids: string[];
  forms_meta: FormMetaSummary[];
  schedules_meta: ScheduleMetaSummary[];
  semantic_values: Record<string, unknown>;
  interview_plan: JurisdictionInterviewPlan | null;
  required_statements: string[];
}

export interface DiagnosticItem {
  code: string;
  severity: "error" | "warning" | "info";
  jurisdiction: string;
  message: string;
  form_id: string | null;
  field_id: string | null;
}

export interface ReturnEvaluationSummary {
  tax_year: number;
  has_blocking_errors: boolean;
  federal: JurisdictionSummary;
  states: Record<string, JurisdictionSummary>;
  diagnostics: DiagnosticItem[];
}

export interface FormLineEntry {
  field_id: string;
  line_id: string | null;
  label: string;
  value_type: string;
  mode: string;
  value: unknown;
  formatted_value: string | null;
}

export interface ComparisonLine {
  field_id: string;
  line_id: string | null;
  page: number;
  label: string;
  amount: string | null;
}

export interface FormDetailResult {
  form_id: string;
  title: string;
  kind: string;
  field_values: Record<string, unknown>;
  lines: FormLineEntry[];
}

export interface FieldExplanation {
  field_id: string;
  form_id: string;
  line_id: string | null;
  label: string | null;
  value_type: string;
  mode: string;
  provides: string | null;
  populated: boolean;
  value: unknown;
  upstream_fields: string[];
  upstream_semantics: string[];
  facts_read: string[];
  source_contributions: {
    doc_type: string;
    doc_id: string;
    label: string;
    amount_cents: number | null;
  }[];
  table_lookups: {
    table_id: string;
    keys: unknown[];
    column: string | null;
    result: unknown;
  }[];
  evidence: { kind: string; source_id: string | null; quote: string }[];
}

export interface PortalGuidePayload {
  jurisdiction: string;
  tax_year: number;
  portal_name: string;
  filing_outcome: string | null;
  notes: string[];
  required_statements: string[];
  forms: {
    form_id: string;
    title: string;
    attachment_sequence_no: string | null;
    lines: {
      field_id: string;
      line_id: string | null;
      label: string;
      formatted_value: string;
      mode: string;
    }[];
  }[];
}

export interface FieldReview {
  status: "verified" | "extracted" | "blank" | "missing" | "conflict";
  sources: { page: number; bbox: [number, number, number, number] | null }[];
}

export interface ReviewDispositionItem {
  row_id: string;
  row_label: string;
  form_type: string;
  description: string;
  date_acquired: string | null;
  date_sold: string | null;
  proceeds: number | null;
  cost_basis: number | null;
  basis_is_unknown: boolean;
  wash_sale: number;
  term: "short" | "long" | "undetermined";
  basis_reported_to_irs: boolean;
  form8949_box: string;
  review_reasons: string[];
  source: { page: number; bbox: [number, number, number, number] | null };
}

export interface IngestionPayload {
  source_path: string;
  file_kind: string;
  is_scanned_pdf: boolean;
  warnings: string[];
  candidates: {
    doc_type: string;
    payload: Record<string, unknown>;
    extracted_fields: string[];
    warnings: string[];
    review: Record<string, FieldReview>;
    tax_year: number | null;
    review_items?: ReviewDispositionItem[];
  }[];
}
