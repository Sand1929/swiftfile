@field_rule(target="md.source_documents.2025_form_502v.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name_entry(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    if first_name is None:
        return no_value(evidence=[embedded("Your First Name")])
    return value(first_name, evidence=[embedded("Your First Name")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial_entry(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer middle initial")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name_entry(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_4", type="text", mode="user_entry")
def spouse_first_name_entry(context):
    first_name = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    if first_name is None:
        return no_value(evidence=[embedded("Spouse’s First Name")])
    return value(first_name, evidence=[embedded("Spouse’s First Name")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_5", type="text", mode="user_entry")
def spouse_last_name_entry(context):
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_6", type="text", mode="user_entry")
def qualifying_organization_name_entry(context):
    org = fact(context, "qualifying_organization_name", type="text", label="Qualifying Organization")
    if org is None:
        return no_value(evidence=[embedded("Qualifying Organization*")])
    return value(org, evidence=[embedded("Qualifying Organization*")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_7", type="money", mode="user_entry")
def reimbursement_received_mileage_entry(context):
    reimbursement = fact(
        context,
        "reimbursement_received_mileage",
        type="money",
        label="Reimbursement received from mileage on Line 1",
    )
    if reimbursement is None:
        return no_value(evidence=[embedded("3.Reimbursement received from mileage on Line 1")])
    return value(reimbursement, evidence=[embedded("3.Reimbursement received from mileage on Line 1")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_8", type="money", mode="user_entry")
def itemized_deduction_amount_entry(context):
    deduction = fact(
        context,
        "itemized_deduction_amount",
        type="money",
        label="Amount included as an itemized deduction on your Maryland return",
    )
    if deduction is None:
        return no_value(evidence=[embedded("4.Amount included as an itemized deduction on your Maryland return (See Instructions.)")])
    return value(deduction, evidence=[embedded("4.Amount included as an itemized deduction on your Maryland return (See Instructions.)")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_9", type="text", mode="user_entry")
def spouse_middle_initial_entry(context):
    middle_initial = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_10", type="text", mode="user_entry")
def taxpayer_ssn_entry(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_11", type="text", mode="user_entry")
def spouse_ssn_entry(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    ev = embedded("Spouse’s First Name\tMI\tSpouse's Last Name\tSocial Security Number")
    if ssn is None:
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502v.page_1.field_12",
    type="money",
    mode="calculated",
    provides="mileage_multiplied_amount",
)
def mileage_multiplied_amount_calculation(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_13",
        type="whole_number",
    )
    ev = embedded("2.Multiply Line 1 by 70¢ (.70) and enter that amount here ................................ 2. 00")
    if line_1 is None:
        return no_value(evidence=[ev])
    amount = round_dollars(cents(70) * line_1)
    return value(amount, evidence=[ev])

@field_rule(target="md.source_documents.2025_form_502v.page_1.field_13", type="whole_number", mode="user_entry")
def charitable_mileage_incurred_entry(context):
    mileage = fact(
        context,
        "charitable_mileage_incurred",
        type="whole_number",
        label="Total mileage incurred in providing qualifying services from 01/01/25 to 12/31/25",
    )
    ev = embedded("1.Total mileage incurred in providing qualifying services from 01/01/25 to 12/31/25 .............. 1.")
    if mileage is None:
        return no_value(evidence=[ev])
    return value(mileage, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502v.page_1.field_14",
    type="money",
    mode="calculated",
    provides="charitable_vehicle_expenses_subtraction",
)
def charitable_vehicle_expenses_subtraction_calculation(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_15",
        type="money",
    )
    ev = embedded("6.Modifications for charitable vehicle expenses (Subtract Line 5 from Line 2.)")
    if line_2 is None or line_5 is None:
        return no_value(evidence=[ev])
    diff = line_2 - line_5
    if diff < dollars(0):
        return value(dollars(0), evidence=[ev])
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502v.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_maryland_deductions_from_mileage_allowance",
)
def total_maryland_deductions_from_mileage_allowance_calculation(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_12",
        type="money",
    )
    line_3_raw = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_7",
        type="money",
    )
    line_4_raw = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_8",
        type="money",
    )
    ev = embedded("5.Total Maryland deductions from mileage allowance (Add Lines 3 and 4.). ...................... 5.00")
    if line_2 is None and line_3_raw is None and line_4_raw is None:
        return no_value(evidence=[ev])
    line_3 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502v.page_1.field_8",
        type="money",
        blank="zero",
    )
    return value(line_3 + line_4, evidence=[ev])
