@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_schedule_vac(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on Virginia return")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_2",
    type="text",
    mode="user_entry",
)
def primary_ssn_schedule_vac(context):
    ssn = fact(
        context,
        "primary_ssn",
        type="text",
        label="Social Security Number",
    )
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_3",
    type="money",
    mode="calculated",
    provides="overpayment_balance_available",
)
def overpayment_balance_available(context):
    source = instruction(
        "va.source_documents.2025_schedule_vac.section_0002",
        "Enter the overpayment amount computed on your return less the amount credited\n"
        "to estimated tax for next year. The total contribution amount in Section B below may\n"
        "not exceed this amount.",
    )
    overpayment_760 = semantic_value(context, "tax_overpayment", type="money")
    overpayment_760py = semantic_value(context, "overpayment_amount", type="money")
    overpayment_763 = semantic_value(context, "form_763_overpayment_amount", type="money")

    if overpayment_760 is not None:
        credited = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        credit_amount = dollars(0) if credited is None else credited
        return value(max(dollars(0), overpayment_760 - credit_amount), evidence=[source])

    if overpayment_760py is not None:
        credited = fact(
            context,
            "overpayment_credited_to_estimated_tax",
            type="money",
            label="Amount of overpayment on Line 28 to be CREDITED TO 2026 ESTIMATED INCOME TAX",
        )
        credit_amount = dollars(0) if credited is None else credited
        return value(max(dollars(0), overpayment_760py - credit_amount), evidence=[source])

    if overpayment_763 is not None:
        credited = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        credit_amount = dollars(0) if credited is None else credited
        return value(max(dollars(0), overpayment_763 - credit_amount), evidence=[source])

    return no_value(evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_4",
    type="text",
    mode="user_entry",
)
def program_type_code_program_1(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "program_type_code.program_1",
        type="text",
        label="Program Type",
    )
    return value(code, evidence=[embedded("Program Type")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_5",
    type="text",
    mode="user_entry",
)
def beneficiary_last_name_program_1(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    last_name = fact(
        context,
        "beneficiary_last_name.program_1",
        type="text",
        label="Beneficiary’s Last Name",
    )
    return value(last_name, evidence=[embedded("Beneficiary’s Last Name")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_6",
    type="money",
    mode="user_entry",
)
def contribution_amount_program_1(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "contribution_amount.program_1",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_7",
    type="text",
    mode="user_entry",
)
def account_number_program_1(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    account_number = fact(
        context,
        "account_number.program_1",
        type="text",
        label="Account Number (For CollegeAmerica or ABLEAmerica, contact your financial advisor)",
    )
    return value(account_number, evidence=[embedded("Account Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_8",
    type="text",
    mode="user_entry",
)
def routing_number_program_1(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    _pt = field(context, "va.source_documents.2025_schedule_vac.page_1.field_4", type="text")
    if _pt != "4":
        return no_value(evidence=[embedded("Routing Number")])
    routing_number = fact(
        context,
        "routing_number.program_1",
        type="text",
        label="Routing Number (Required for CollegeAmerica or ABLEAmerica Only)",
    )
    return value(routing_number, evidence=[embedded("Routing Number")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_9",
    type="text",
    mode="user_entry",
)
def program_type_code_program_2(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "program_type_code.program_2",
        type="text",
        label="Program Type",
    )
    return value(code, evidence=[embedded("Program Type")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_10",
    type="text",
    mode="user_entry",
)
def beneficiary_last_name_program_2(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    last_name = fact(
        context,
        "beneficiary_last_name.program_2",
        type="text",
        label="Beneficiary’s Last Name",
    )
    return value(last_name, evidence=[embedded("Beneficiary’s Last Name")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_11",
    type="money",
    mode="user_entry",
)
def contribution_amount_program_2(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "contribution_amount.program_2",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_12",
    type="text",
    mode="user_entry",
)
def account_number_program_2(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    account_number = fact(
        context,
        "account_number.program_2",
        type="text",
        label="Account Number (For CollegeAmerica or ABLEAmerica, contact your financial advisor)",
    )
    return value(account_number, evidence=[embedded("Account Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_13",
    type="text",
    mode="user_entry",
)
def routing_number_program_2(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    _pt = field(context, "va.source_documents.2025_schedule_vac.page_1.field_9", type="text")
    if _pt != "4":
        return no_value(evidence=[embedded("Routing Number")])
    routing_number = fact(
        context,
        "routing_number.program_2",
        type="text",
        label="Routing Number (Required for CollegeAmerica or ABLEAmerica Only)",
    )
    return value(routing_number, evidence=[embedded("Routing Number")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_14",
    type="text",
    mode="user_entry",
)
def program_type_code_program_3(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "program_type_code.program_3",
        type="text",
        label="Program Type",
    )
    return value(code, evidence=[embedded("Program Type")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_15",
    type="text",
    mode="user_entry",
)
def beneficiary_last_name_program_3(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    last_name = fact(
        context,
        "beneficiary_last_name.program_3",
        type="text",
        label="Beneficiary’s Last Name",
    )
    return value(last_name, evidence=[embedded("Beneficiary’s Last Name")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_16",
    type="money",
    mode="user_entry",
)
def contribution_amount_program_3(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "contribution_amount.program_3",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_17",
    type="text",
    mode="user_entry",
)
def account_number_program_3(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    account_number = fact(
        context,
        "account_number.program_3",
        type="text",
        label="Account Number (For CollegeAmerica or ABLEAmerica, contact your financial advisor)",
    )
    return value(account_number, evidence=[embedded("Account Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_18",
    type="text",
    mode="user_entry",
)
def routing_number_program_3(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    _pt = field(context, "va.source_documents.2025_schedule_vac.page_1.field_14", type="text")
    if _pt != "4":
        return no_value(evidence=[embedded("Routing Number")])
    routing_number = fact(
        context,
        "routing_number.program_3",
        type="text",
        label="Routing Number (Required for CollegeAmerica or ABLEAmerica Only)",
    )
    return value(routing_number, evidence=[embedded("Routing Number")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_19",
    type="text",
    mode="user_entry",
)
def program_type_code_program_4(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "program_type_code.program_4",
        type="text",
        label="Program Type",
    )
    return value(code, evidence=[embedded("Program Type")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_20",
    type="text",
    mode="user_entry",
)
def beneficiary_last_name_program_4(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    last_name = fact(
        context,
        "beneficiary_last_name.program_4",
        type="text",
        label="Beneficiary’s Last Name",
    )
    return value(last_name, evidence=[embedded("Beneficiary’s Last Name")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_21",
    type="money",
    mode="user_entry",
)
def contribution_amount_program_4(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "contribution_amount.program_4",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_22",
    type="text",
    mode="user_entry",
)
def account_number_program_4(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    account_number = fact(
        context,
        "account_number.program_4",
        type="text",
        label="Account Number (For CollegeAmerica or ABLEAmerica, contact your financial advisor)",
    )
    return value(account_number, evidence=[embedded("Account Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_23",
    type="text",
    mode="user_entry",
)
def routing_number_program_4(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    _pt = field(context, "va.source_documents.2025_schedule_vac.page_1.field_19", type="text")
    if _pt != "4":
        return no_value(evidence=[embedded("Routing Number")])
    routing_number = fact(
        context,
        "routing_number.program_4",
        type="text",
        label="Routing Number (Required for CollegeAmerica or ABLEAmerica Only)",
    )
    return value(routing_number, evidence=[embedded("Routing Number")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_24",
    type="text",
    mode="user_entry",
)
def program_type_code_program_5(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "program_type_code.program_5",
        type="text",
        label="Program Type",
    )
    return value(code, evidence=[embedded("Program Type")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_25",
    type="text",
    mode="user_entry",
)
def beneficiary_last_name_program_5(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    last_name = fact(
        context,
        "beneficiary_last_name.program_5",
        type="text",
        label="Beneficiary’s Last Name",
    )
    return value(last_name, evidence=[embedded("Beneficiary’s Last Name")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_26",
    type="money",
    mode="user_entry",
)
def contribution_amount_program_5(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "contribution_amount.program_5",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_27",
    type="text",
    mode="user_entry",
)
def account_number_program_5(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    account_number = fact(
        context,
        "account_number.program_5",
        type="text",
        label="Account Number (For CollegeAmerica or ABLEAmerica, contact your financial advisor)",
    )
    return value(account_number, evidence=[embedded("Account Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_28",
    type="text",
    mode="user_entry",
)
def routing_number_program_5(context):
    _ov1 = field(context, "va.source_documents.2025_schedule_vac.page_1.field_3", type="money")
    if _ov1 is None or _ov1 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    _pt = field(context, "va.source_documents.2025_schedule_vac.page_1.field_24", type="text")
    if _pt != "4":
        return no_value(evidence=[embedded("Routing Number")])
    routing_number = fact(
        context,
        "routing_number.program_5",
        type="text",
        label="Routing Number (Required for CollegeAmerica or ABLEAmerica Only)",
    )
    return value(routing_number, evidence=[embedded("Routing Number")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_29",
    type="boolean",
    mode="calculated",
    provides="schedule_vacs_attached",
)
def schedule_vacs_attached(context):
    source = instruction(
        "va.source_documents.2025_schedule_vac.section_0002",
        "If contributing to more than 5 accounts, use the supplemental Schedule VACS\n"
        "and fill in this oval.",
    )
    vacs_total = semantic_value(
        context,
        "savings_program_contributions.total_amount",
        type="money",
    )
    if vacs_total is not None and vacs_total > dollars(0):
        return value(boolean(True), evidence=[source])
    return value(boolean(False), evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_1.field_30",
    type="money",
    mode="calculated",
    provides="total_commonwealth_savers_contributions",
)
def total_commonwealth_savers_contributions(context):
    source_total = instruction(
        "va.source_documents.2025_schedule_vac.section_0002",
        "Total Amount. Enter the total contribution amount for all Commonwealth Savers\n"
        "accounts here and on Form 760, Line 30; Form 760PY, Line 30; or Form 763, Line\n"
        "30.",
    )
    source_limit = instruction(
        "va.source_documents.2025_schedule_vac.section_0002",
        "The total contribution amount in Section B below may\n"
        "not exceed this amount.",
    )
    available = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_1 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_6",
        type="money",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_11",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_16",
        type="money",
    )
    line_4 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_21",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_26",
        type="money",
    )
    vacs_total = semantic_value(
        context,
        "savings_program_contributions.total_amount",
        type="money",
    )

    if (
        line_1 is None
        and line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and vacs_total is None
    ):
        return no_value(evidence=[source_total, source_limit])

    total = (
        (dollars(0) if line_1 is None else line_1)
        + (dollars(0) if line_2 is None else line_2)
        + (dollars(0) if line_3 is None else line_3)
        + (dollars(0) if line_4 is None else line_4)
        + (dollars(0) if line_5 is None else line_5)
        + (dollars(0) if vacs_total is None else vacs_total)
    )
    return value(min(total, available), evidence=[source_total, source_limit])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_schedule_vac_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on Virginia return")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_2",
    type="text",
    mode="user_entry",
)
def primary_ssn_schedule_vac_page_2(context):
    ssn = fact(
        context,
        "primary_ssn",
        type="text",
        label="Social Security Number",
    )
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_3",
    type="money",
    mode="calculated",
    provides="voluntary_contributions_overpayment_balance_available",
)
def voluntary_contributions_overpayment_balance_available(context):
    source = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "Enter the overpayment amount computed\n\n"
        "on your return less the amount credited to estimated tax for next year and the\n"
        "amount of Commonwealth Savers contributions from Section I. The total of\n"
        "Lines 2 through 7 below may not exceed this amount.",
    )
    section_1_available = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_3",
        type="money",
    )
    if section_1_available is None:
        return no_value(evidence=[source])

    section_1_contributions = field(
        context,
        "va.source_documents.2025_schedule_vac.page_1.field_30",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), section_1_available - section_1_contributions),
        evidence=[source],
    )

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_4",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_2(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_2",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_5",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_2(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_2",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_6",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_3(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_3",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_7",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_3(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_3",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_8",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_4(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_4",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_9",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_4(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_4",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_10",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_5(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_5",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_11",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_5(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_5",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_12",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_6(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_6",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_13",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_6(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_6",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_14",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_7(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    code = fact(
        context,
        "voluntary_contribution_code.contribution_7",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_15",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_7(context):
    _ov2 = field(context, "va.source_documents.2025_schedule_vac.page_2.field_3", type="money")
    if _ov2 is None or _ov2 <= dollars(0):
        return no_value(evidence=[embedded("Overpayment Balance Available")])
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_7",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_16",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_8(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_8",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_17",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_8(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_8",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_18",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_9(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_9",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_19",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_9(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_9",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_20",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_10(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_10",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_21",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_10(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_10",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_22",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_11(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_11",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_23",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_11(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_11",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_24",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_12(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_12",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_25",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_12(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_12",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_26",
    type="text",
    mode="user_entry",
)
def voluntary_contribution_code_contribution_13(context):
    code = fact(
        context,
        "voluntary_contribution_code.contribution_13",
        type="text",
        label="Code",
    )
    return value(code, evidence=[embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_27",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_amount_contribution_13(context):
    amount = fact(
        context,
        "voluntary_contribution_amount.contribution_13",
        type="money",
        label="Contribution Amount",
    )
    return value(amount, evidence=[embedded("Contribution Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_vac.page_2.field_28",
    type="money",
    mode="calculated",
    provides="total_voluntary_contributions",
)
def total_voluntary_contributions(context):
    source_total = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "D Total Voluntary Contributions (add the contribution amounts on Lines\n\n"
        "14.\n\n"
        "2 through 13). Enter this amount here and on Line 31 of Form 760,\n"
        "Line 31 of Form 760PY, or Line 31 of Form 763.",
    )
    source_limit = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "The total of\n"
        "Lines 2 through 7 below may not exceed this amount.",
    )
    source_section_b = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "B Voluntary Contributions to be made from your refund.\n\n"
        "See instructions for a list of qualifying organizations\n"
        "and codes.",
    )
    source_section_c = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "C Voluntary Contributions to be made from your refund or\n\n"
        "tax payment. See instructions for details.",
    )

    available = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_3",
        type="money",
        blank="zero",
    )

    code_2 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_4",
        type="text",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_5",
        type="money",
    )
    code_3 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_6",
        type="text",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_7",
        type="money",
    )
    code_4 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_8",
        type="text",
    )
    line_4 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_9",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_11",
        type="money",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_13",
        type="money",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_15",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_17",
        type="money",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_19",
        type="money",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_21",
        type="money",
    )
    line_11 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_23",
        type="money",
    )
    line_12 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_25",
        type="money",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_schedule_vac.page_2.field_27",
        type="money",
    )

    if (
        line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
        and line_7 is None
        and line_8 is None
        and line_9 is None
        and line_10 is None
        and line_11 is None
        and line_12 is None
        and line_13 is None
    ):
        return no_value(evidence=[source_total, source_limit])

    amt_2 = dollars(0) if line_2 is None else line_2
    amt_3 = dollars(0) if line_3 is None else line_3
    amt_4 = dollars(0) if line_4 is None else line_4

    dem_codes = ("61", " 61", "61 ", " 61 ")
    rep_codes = ("62", " 62", "62 ", " 62 ")

    has_political_code = (
        code_2 in dem_codes
        or code_2 in rep_codes
        or code_3 in dem_codes
        or code_3 in rep_codes
        or code_4 in dem_codes
        or code_4 in rep_codes
    )

    if has_political_code:
        dem_total = dollars(0)
        rep_total = dollars(0)
        other_2_to_4_total = dollars(0)

        if code_2 in dem_codes:
            dem_total = dem_total + amt_2
        elif code_2 in rep_codes:
            rep_total = rep_total + amt_2
        else:
            other_2_to_4_total = other_2_to_4_total + amt_2

        if code_3 in dem_codes:
            dem_total = dem_total + amt_3
        elif code_3 in rep_codes:
            rep_total = rep_total + amt_3
        else:
            other_2_to_4_total = other_2_to_4_total + amt_3

        if code_4 in dem_codes:
            dem_total = dem_total + amt_4
        elif code_4 in rep_codes:
            rep_total = rep_total + amt_4
        else:
            other_2_to_4_total = other_2_to_4_total + amt_4

        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "1 = Single",
                "married_filing_jointly": "2 = Married, Filing Joint Return",
                "married_filing_separately": "Married, Filing Separate Returns (Form 760/760PY Status 3; Form 763 Status 4)",
                "married_filing_combined": "4 = Married, Filing Separately on a Combined Return (Form 760PY)",
                "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source (Form 763)",
            },
        )
        is_two_taxpayers = filing_status in (
            "married_filing_jointly",
            "married_filing_combined",
        )
        single_cap = dollars(25)
        two_taxpayer_cap = single_cap + single_cap

        if is_two_taxpayers:
            if dem_total > dollars(0) and rep_total > dollars(0):
                capped_political = min(dem_total, single_cap) + min(
                    rep_total, single_cap
                )
            else:
                capped_political = min(dem_total + rep_total, two_taxpayer_cap)
        else:
            capped_political = min(dem_total + rep_total, single_cap)

        lines_2_to_4_total = other_2_to_4_total + capped_political
    else:
        lines_2_to_4_total = amt_2 + amt_3 + amt_4

    section_b_total = (
        lines_2_to_4_total
        + (dollars(0) if line_5 is None else line_5)
        + (dollars(0) if line_6 is None else line_6)
        + (dollars(0) if line_7 is None else line_7)
    )
    section_c_total = (
        (dollars(0) if line_8 is None else line_8)
        + (dollars(0) if line_9 is None else line_9)
        + (dollars(0) if line_10 is None else line_10)
        + (dollars(0) if line_11 is None else line_11)
        + (dollars(0) if line_12 is None else line_12)
        + (dollars(0) if line_13 is None else line_13)
    )
    total = min(section_b_total, available) + section_c_total
    return value(
        total,
        evidence=[source_total, source_limit, source_section_b, source_section_c],
    )
