@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_1", type="text", mode="user_entry")
def tax_year_of_expected_refund(context):
    year = fact(context, "tax_year_of_expected_refund", type="text", label="Tax year of expected refund")
    return value(year, evidence=[embedded("Tax year of expected refund")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_2", type="text", mode="user_entry")
def primary_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name")
    return value(name, evidence=[embedded("Name")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_3", type="text", mode="user_entry")
def primary_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_4", type="choice", mode="choice")
def primary_is_nondebtor_spouse(context):
    selected = choice(
        context,
        "nondebtor_spouse",
        label="Nondebtor spouse",
        options={
            "spouse": "Spouse",
            "taxpayer": "Taxpayer",
        },
    )
    cite = embedded("Fill in if nondebtor spouse")
    if selected == "taxpayer":
        return value("taxpayer", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_5", type="text", mode="user_entry")
def primary_taxpayer_street_address(context):
    street = fact(context, "taxpayer_street_address", type="text", label="Street address")
    return value(street, evidence=[embedded("Street address")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_6", type="text", mode="user_entry")
def primary_taxpayer_city(context):
    city = fact(context, "taxpayer_city", type="text", label="City/Town")
    return value(city, evidence=[embedded("City/Town")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_7", type="text", mode="user_entry")
def primary_taxpayer_state(context):
    state = fact(context, "taxpayer_state", type="text", label="State")
    return value(state, evidence=[embedded("State")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_8", type="text", mode="user_entry")
def primary_taxpayer_zip(context):
    zip_code = fact(context, "taxpayer_zip_code", type="text", label="Zip")
    return value(zip_code, evidence=[embedded("Zip")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_9", type="text", mode="user_entry")
def spouse_name_entry(context):
    name = fact(context, "spouse_name", type="text", label="Name of spouse (if filing joint return)")
    return value(name, evidence=[embedded("Name of spouse (if filing joint return)")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_10", type="text", mode="user_entry")
def spouse_ssn_entry(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Social Security number")
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_11", type="choice", mode="choice")
def spouse_is_nondebtor_spouse(context):
    selected = choice(
        context,
        "nondebtor_spouse",
        label="Nondebtor spouse",
        options={
            "spouse": "Spouse",
            "taxpayer": "Taxpayer",
        },
    )
    cite = embedded("Fill in if nondebtor spouse")
    if selected == "spouse":
        return value("spouse", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_12", type="text", mode="user_entry")
def executor_name_entry(context):
    name = fact(context, "executor_name", type="text", label="Name of executor(s)")
    return value(name, evidence=[embedded("Name of executor(s)")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_13", type="text", mode="user_entry")
def executor_designation_entry(context):
    designation = fact(context, "executor_designation", type="text", label="Designation")
    return value(designation, evidence=[embedded("Designation")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_14", type="text", mode="user_entry")
def executor_street_address_entry(context):
    street = fact(context, "executor_street_address", type="text", label="Street address")
    return value(street, evidence=[embedded("Street address")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_15", type="text", mode="user_entry")
def executor_city_entry(context):
    city = fact(context, "executor_city", type="text", label="City/Town")
    return value(city, evidence=[embedded("City/Town")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_16", type="text", mode="user_entry")
def executor_state_entry(context):
    state = fact(context, "executor_state", type="text", label="State")
    return value(state, evidence=[embedded("State")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_17", type="text", mode="user_entry")
def executor_zip_code_entry(context):
    zip_code = fact(context, "executor_zip_code", type="text", label="Zip")
    return value(zip_code, evidence=[embedded("Zip")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_18", type="money", mode="user_entry")
def total_income_nondebtor_spouse_entry(context):
    income = fact(
        context,
        "total_income_nondebtor_spouse",
        type="money",
        label="Total income (list all sources) a. Nondebtor spouse",
    )
    return value(income, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_19", type="money", mode="user_entry")
def total_income_other_spouse_entry(context):
    income = fact(
        context,
        "total_income_other_spouse",
        type="money",
        label="Total income (list all sources) b. Other spouse",
    )
    return value(income, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_20",
    type="money",
    mode="calculated",
    provides="total_income_joint",
)
def total_income_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_18", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_19", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_21", type="money", mode="user_entry")
def adjustments_to_income_nondebtor_spouse_entry(context):
    adjustments = fact(
        context,
        "adjustments_to_income_nondebtor_spouse",
        type="money",
        label="Adjustments to income a. Nondebtor spouse",
    )
    return value(adjustments, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_22", type="money", mode="user_entry")
def adjustments_to_income_other_spouse_entry(context):
    adjustments = fact(
        context,
        "adjustments_to_income_other_spouse",
        type="money",
        label="Adjustments to income b. Other spouse",
    )
    return value(adjustments, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_23",
    type="money",
    mode="calculated",
    provides="adjustments_to_income_joint",
)
def adjustments_to_income_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_21", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_22", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_24", type="money", mode="user_entry")
def deductions_nondebtor_spouse_entry(context):
    deductions = fact(
        context,
        "deductions_nondebtor_spouse",
        type="money",
        label="Deductions a. Nondebtor spouse",
    )
    return value(deductions, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_25", type="money", mode="user_entry")
def deductions_other_spouse_entry(context):
    deductions = fact(
        context,
        "deductions_other_spouse",
        type="money",
        label="Deductions b. Other spouse",
    )
    return value(deductions, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_26",
    type="money",
    mode="calculated",
    provides="deductions_joint",
)
def deductions_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_24", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_25", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_27", type="money", mode="user_entry")
def exemptions_nondebtor_spouse_entry(context):
    exemptions = fact(
        context,
        "exemptions_nondebtor_spouse",
        type="money",
        label="Exemptions a. Nondebtor spouse",
    )
    return value(exemptions, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_28", type="money", mode="user_entry")
def exemptions_other_spouse_entry(context):
    exemptions = fact(
        context,
        "exemptions_other_spouse",
        type="money",
        label="Exemptions b. Other spouse",
    )
    return value(exemptions, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_29",
    type="money",
    mode="calculated",
    provides="exemptions_joint",
)
def exemptions_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_27", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_28", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_30", type="money", mode="user_entry")
def credits_against_tax_nondebtor_spouse_entry(context):
    credits_amt = fact(
        context,
        "credits_against_tax_nondebtor_spouse",
        type="money",
        label="Credits against tax (do not include Limited Income Credit) a. Nondebtor spouse",
    )
    return value(credits_amt, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_31", type="money", mode="user_entry")
def credits_against_tax_other_spouse_entry(context):
    credits_amt = fact(
        context,
        "credits_against_tax_other_spouse",
        type="money",
        label="Credits against tax (do not include Limited Income Credit) b. Other spouse",
    )
    return value(credits_amt, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_32",
    type="money",
    mode="calculated",
    provides="credits_against_tax_joint",
)
def credits_against_tax_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_30", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_31", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_33", type="money", mode="user_entry")
def taxes_withheld_nondebtor_spouse_entry(context):
    taxes = fact(
        context,
        "taxes_withheld_nondebtor_spouse",
        type="money",
        label="Taxes withheld (include copies of all Forms W-2) a. Nondebtor spouse",
    )
    return value(taxes, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_34", type="money", mode="user_entry")
def taxes_withheld_other_spouse_entry(context):
    taxes = fact(
        context,
        "taxes_withheld_other_spouse",
        type="money",
        label="Taxes withheld (include copies of all Forms W-2) b. Other spouse",
    )
    return value(taxes, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_35",
    type="money",
    mode="calculated",
    provides="taxes_withheld_joint",
)
def taxes_withheld_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_33", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_34", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_36", type="money", mode="user_entry")
def tax_payments_nondebtor_spouse_entry(context):
    payments = fact(
        context,
        "tax_payments_nondebtor_spouse",
        type="money",
        label="Tax payments (amounts paid with return, estimated, etc.) a. Nondebtor spouse",
    )
    return value(payments, evidence=[embedded("a. Nondebtor spouse")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_37", type="money", mode="user_entry")
def tax_payments_other_spouse_entry(context):
    payments = fact(
        context,
        "tax_payments_other_spouse",
        type="money",
        label="Tax payments (amounts paid with return, estimated, etc.) b. Other spouse",
    )
    return value(payments, evidence=[embedded("b. Other spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_8379.page_1.field_38",
    type="money",
    mode="calculated",
    provides="tax_payments_joint",
)
def tax_payments_joint(context):
    col_a = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_36", type="money", blank="zero")
    col_b = field(context, "ma.source_documents.2025_form_m_8379.page_1.field_37", type="money", blank="zero")
    cite = embedded("(add col. a and col. b)")
    return value(col_a + col_b, evidence=[cite])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_39", type="boolean", mode="user_entry")
def refund_requested_in_nondebtor_spouse_name_only_entry(context):
    requested = fact(
        context,
        "refund_requested_in_nondebtor_spouse_name_only",
        type="boolean",
        label="Fill in if the refund due is being requested in the nondebtor spouse’s name only.",
    )
    return value(
        requested,
        evidence=[embedded("●Fill in if the refund due is being requested in the nondebtor spouse’s name only.")],
    )

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_40", type="date", mode="user_entry")
def nondebtor_spouse_signature_date_entry(context):
    sig_date = fact(
        context,
        "nondebtor_spouse_signature_date",
        type="date",
        label="Date",
    )
    return value(sig_date, evidence=[embedded("Date")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_41", type="date", mode="user_entry")
def preparer_signature_date_entry(context):
    sig_date = fact(
        context,
        "preparer.signature_date",
        type="date",
        label="Date",
    )
    return value(sig_date, evidence=[embedded("Date")])

@field_rule(target="ma.source_documents.2025_form_m_8379.page_1.field_42", type="text", mode="user_entry")
def preparer_ssn_entry(context):
    ssn = fact(
        context,
        "preparer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])
