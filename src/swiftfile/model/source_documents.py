"""Input models for source tax documents."""

from __future__ import annotations

from datetime import date
from typing import Annotated, Literal

from pydantic import Field

from swiftfile.model.base import SwiftFileModel
from swiftfile.model.money import ZERO_CENTS, Cents

Ein = Annotated[str, Field(pattern=r"^\d{2}-?\d{7}$")]
StateCode = Annotated[str, Field(min_length=2, max_length=2)]


class Box12Entry(SwiftFileModel):
    code: Annotated[str, Field(min_length=1, max_length=3)]
    amount: Cents = ZERO_CENTS


class Box14Entry(SwiftFileModel):
    label: str
    amount: Cents = ZERO_CENTS


class W2StateRow(SwiftFileModel):
    state: StateCode
    employer_state_id: str | None = None
    box16_state_wages: Cents = ZERO_CENTS
    box17_state_income_tax: Cents = ZERO_CENTS
    box18_local_wages: Cents = ZERO_CENTS
    box19_local_income_tax: Cents = ZERO_CENTS
    box20_locality_name: str | None = None


class StateWithholdingRow(SwiftFileModel):
    state: StateCode
    payer_state_id: str | None = None
    state_income: Cents = ZERO_CENTS
    state_tax_withheld: Cents = ZERO_CENTS


class W2(SwiftFileModel):
    id: str
    filer_id: str
    employer_name: str
    employer_ein: Ein
    box1_wages: Cents = ZERO_CENTS
    box2_federal_income_tax_withheld: Cents = ZERO_CENTS
    box3_social_security_wages: Cents = ZERO_CENTS
    box4_social_security_tax_withheld: Cents = ZERO_CENTS
    box5_medicare_wages: Cents | None = None
    box6_medicare_tax_withheld: Cents = ZERO_CENTS
    box10_dependent_care_benefits: Cents = ZERO_CENTS
    box12_codes: tuple[str, ...] = ()
    box12_items: tuple[Box12Entry, ...] = ()
    box13_statutory_employee: bool = False
    box13_retirement_plan: bool = False
    box13_third_party_sick_pay: bool = False
    box14_items: tuple[Box14Entry, ...] = ()
    state_rows: tuple[W2StateRow, ...] = ()


class Form1099INT(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1_interest_income: Cents = ZERO_CENTS
    box2_early_withdrawal_penalty: Cents = ZERO_CENTS
    box3_us_savings_bonds_interest: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    box6_foreign_tax_paid: Cents = ZERO_CENTS
    box8_tax_exempt_interest: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1099DIV(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1a_ordinary_dividends: Cents = ZERO_CENTS
    box1b_qualified_dividends: Cents = ZERO_CENTS
    box2a_capital_gain_distributions: Cents = ZERO_CENTS
    box3_nondividend_distributions: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    box5_section_199a_dividends: Cents = ZERO_CENTS
    box7_foreign_tax_paid: Cents = ZERO_CENTS
    box12_exempt_interest_dividends: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class CapitalAssetLot(SwiftFileModel):
    description: str
    date_acquired: date | None = None
    date_sold: date
    proceeds: Cents = ZERO_CENTS
    cost_basis: Cents = ZERO_CENTS
    adjustment_code: str | None = None
    adjustment_amount: Cents = ZERO_CENTS
    term: Literal["short", "long"] = "long"
    basis_reported_to_irs: bool = True


class Form1099B(SwiftFileModel):
    id: str
    recipient_filer_id: str
    broker_name: str
    lots: tuple[CapitalAssetLot, ...] = ()
    federal_income_tax_withheld: Cents = ZERO_CENTS


class Form1099NEC(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    payer_tin: Ein | None = None
    box1_nonemployee_compensation: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1099R(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1_gross_distribution: Cents = ZERO_CENTS
    box2a_taxable_amount: Cents | None = None
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    box7_distribution_code: str | None = None
    ira_sep_simple: bool = False
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1099G(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1_unemployment_compensation: Cents = ZERO_CENTS
    box2_state_local_income_tax_refunds: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1098(SwiftFileModel):
    id: str
    recipient_filer_id: str
    lender_name: str
    box1_mortgage_interest_received: Cents = ZERO_CENTS
    box5_mortgage_insurance_premiums: Cents = ZERO_CENTS
    box6_points_paid: Cents = ZERO_CENTS
    box10_property_taxes: Cents = ZERO_CENTS


class Form1098E(SwiftFileModel):
    id: str
    recipient_filer_id: str
    lender_name: str
    box1_student_loan_interest_received: Cents = ZERO_CENTS


class Form1098T(SwiftFileModel):
    id: str
    recipient_filer_id: str
    institution_name: str
    box1_payments_received: Cents = ZERO_CENTS
    box5_scholarships_or_grants: Cents = ZERO_CENTS


class Form1099MISC(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1_rents: Cents = ZERO_CENTS
    box2_royalties: Cents = ZERO_CENTS
    box3_other_income: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    box8_substitute_payments: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1099OID(SwiftFileModel):
    id: str
    recipient_filer_id: str
    payer_name: str
    box1_original_issue_discount: Cents = ZERO_CENTS
    box2_other_periodic_interest: Cents = ZERO_CENTS
    box4_federal_income_tax_withheld: Cents = ZERO_CENTS
    box8_oid_on_us_treasury: Cents = ZERO_CENTS
    box11_tax_exempt_oid: Cents = ZERO_CENTS
    state_rows: tuple[StateWithholdingRow, ...] = ()


class Form1099SA(SwiftFileModel):
    id: str
    recipient_filer_id: str
    trustee_name: str
    box1_gross_distribution: Cents = ZERO_CENTS
    box2_earnings_on_excess_contributions: Cents = ZERO_CENTS
    box3_distribution_code: str | None = None


class FormSSA1099(SwiftFileModel):
    id: str
    recipient_filer_id: str
    box3_benefits_paid: Cents = ZERO_CENTS
    box4_benefits_repaid: Cents = ZERO_CENTS
    box5_net_benefits: Cents = ZERO_CENTS
    box6_voluntary_federal_tax_withheld: Cents = ZERO_CENTS


class Form1095A(SwiftFileModel):
    id: str
    recipient_filer_id: str
    marketplace_id: str = ""
    annual_enrollment_premiums: Cents = ZERO_CENTS
    annual_slcsp_premium: Cents = ZERO_CENTS
    annual_advance_ptc: Cents = ZERO_CENTS
