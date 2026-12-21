@field_rule(target="ca.source_documents.2025_540_ca.page_1.field_1", type="text", mode="copied")
def schedule_ca_taxpayer_name(context):
    taxpayer_name = semantic_value(context, "taxpayer.name", type="text")
    source = embedded("Name(s) as shown on tax return")
    if taxpayer_name is None:
        return no_value(evidence=[source])
    return value(taxpayer_name, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_ca.page_1.field_2", type="text", mode="copied")
def schedule_ca_taxpayer_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
    )
    source = embedded("SSN or ITIN")
    if ssn_or_itin is None:
        return no_value(evidence=[source])
    return value(ssn_or_itin, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_3",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_salaries_tips_federal(context):
    amount = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Total amount from federal Form(s) W-2, box 1. See instructions - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("Form(s) W-2, box 1. See instructions . . . . . . . 1a")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_salaries_tips_subtractions(context):
    amount = fact(
        context,
        "wages_salaries_tips_subtractions",
        type="money",
        label="Total amount from federal Form(s) W-2, box 1. See instructions - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("Form(s) W-2, box 1. See instructions . . . . . . . 1a")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_5",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_salaries_tips_additions(context):
    amount = fact(
        context,
        "wages_salaries_tips_additions",
        type="money",
        label="Total amount from federal Form(s) W-2, box 1. See instructions - Additions",
    )
    return value(
        amount,
        evidence=[embedded("Form(s) W-2, box 1. See instructions . . . . . . . 1a")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ca_household_employee_wages_federal(context):
    amount = fact(
        context,
        "household_employee_wages_not_reported_federal",
        type="money",
        label="Household employee wages not reported on federal Form(s) W-2 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . . . . 1b")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_7",
    type="money",
    mode="user_entry",
)
def schedule_ca_household_employee_wages_subtractions(context):
    amount = fact(
        context,
        "household_employee_wages_not_reported_subtractions",
        type="money",
        label="Household employee wages not reported on federal Form(s) W-2 - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . . . . 1b")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_ca_household_employee_wages_additions(context):
    amount = fact(
        context,
        "household_employee_wages_not_reported_additions",
        type="money",
        label="Household employee wages not reported on federal Form(s) W-2 - Additions",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . . . . 1b")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule_ca_tip_income_federal(context):
    amount = fact(
        context,
        "tip_income_not_reported_federal",
        type="money",
        label="Tip income not reported on line 1a - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("c Tip income not reported on line 1a . . . . . . . . . 1c")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_ca_tip_income_subtractions(context):
    amount = fact(
        context,
        "tip_income_not_reported_subtractions",
        type="money",
        label="Tip income not reported on line 1a - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("c Tip income not reported on line 1a . . . . . . . . . 1c")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule_ca_tip_income_additions(context):
    amount = fact(
        context,
        "tip_income_not_reported_additions",
        type="money",
        label="Tip income not reported on line 1a - Additions",
    )
    return value(
        amount,
        evidence=[embedded("c Tip income not reported on line 1a . . . . . . . . . 1c")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_12",
    type="money",
    mode="user_entry",
)
def schedule_ca_medicaid_waiver_payments_federal(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_not_reported_federal",
        type="money",
        label="Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2. See instructions . . . . 1d")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_13",
    type="money",
    mode="user_entry",
)
def schedule_ca_medicaid_waiver_payments_subtractions(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_not_reported_subtractions",
        type="money",
        label="Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2. See instructions . . . . 1d")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ca_medicaid_waiver_payments_additions(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_not_reported_additions",
        type="money",
        label="Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Additions",
    )
    return value(
        amount,
        evidence=[embedded("on federal Form(s) W-2. See instructions . . . . 1d")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_dependent_care_benefits_federal(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_federal",
        type="money",
        label="Taxable dependent care benefits from federal Form 2441, line 26 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 2441, line 26 . . . . . . . . . . . 1e")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_dependent_care_benefits_subtractions(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_subtractions",
        type="money",
        label="Taxable dependent care benefits from federal Form 2441, line 26 - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 2441, line 26 . . . . . . . . . . . 1e")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_dependent_care_benefits_additions(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_additions",
        type="money",
        label="Taxable dependent care benefits from federal Form 2441, line 26 - Additions",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 2441, line 26 . . . . . . . . . . . 1e")],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_ca_employer_provided_adoption_benefits_federal(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_federal",
        type="money",
        label="Employer-provided adoption benefits from federal Form 8839, line 31 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 8839, line 31")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_19",
    type="money",
    mode="user_entry",
)
def schedule_ca_employer_provided_adoption_benefits_subtractions(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_subtractions",
        type="money",
        label="Employer-provided adoption benefits from federal Form 8839, line 31 - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 8839, line 31")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_20",
    type="money",
    mode="user_entry",
)
def schedule_ca_employer_provided_adoption_benefits_additions(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_additions",
        type="money",
        label="Employer-provided adoption benefits from federal Form 8839, line 31 - Additions",
    )
    return value(
        amount,
        evidence=[embedded("from federal Form 8839, line 31")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_21",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_from_form_8919_federal(context):
    amount = fact(
        context,
        "wages_from_form_8919_federal",
        type="money",
        label="Wages from federal Form 8919, line 6. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("g Wages from federal Form 8919, line 6. . . . . . . 1g")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_22",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_from_form_8919_subtractions(context):
    amount = fact(
        context,
        "wages_from_form_8919_subtractions",
        type="money",
        label="Wages from federal Form 8919, line 6. - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("g Wages from federal Form 8919, line 6. . . . . . . 1g")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_from_form_8919_additions(context):
    amount = fact(
        context,
        "wages_from_form_8919_additions",
        type="money",
        label="Wages from federal Form 8919, line 6. - Additions",
    )
    return value(
        amount,
        evidence=[embedded("g Wages from federal Form 8919, line 6. . . . . . . 1g")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_24",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_earned_income_type(context):
    income_type = fact(
        context,
        "other_earned_income_type",
        type="text",
        label="Other earned income. See instr. Enter type & amount. - Type",
    )
    return value(
        income_type,
        evidence=[embedded("h Other earned income. See instr. Enter type & amount.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_25",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_earned_income_federal(context):
    amount = fact(
        context,
        "other_earned_income_federal",
        type="money",
        label="Other earned income. See instr. Enter type & amount. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[embedded("h Other earned income. See instr. Enter type & amount.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_earned_income_subtractions(context):
    amount = fact(
        context,
        "other_earned_income_subtractions",
        type="money",
        label="Other earned income. See instr. Enter type & amount. - Subtractions",
    )
    return value(
        amount,
        evidence=[embedded("h Other earned income. See instr. Enter type & amount.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_earned_income_additions(context):
    ev = [embedded("h Other earned income. See instr. Enter type & amount.")]
    excess_moving_reimb = dollars(0)
    reimb_3913 = semantic_value(context, "moving_expense.reimbursements_not_in_w2", type="money")
    if reimb_3913 is not None and reimb_3913 > dollars(0):
        is_mil = choice(
            context,
            "taxpayer.is_military_member",
            label="Are you a military member?",
            options={"no": "No", "yes": "Yes"},
        )
        if is_mil != "yes":
            exp_3913 = semantic_value(context, "moving_expense.total_expenses", type="money", blank="zero")
            if reimb_3913 > exp_3913:
                excess_moving_reimb = reimb_3913 - exp_3913
    amount = fact(
        context,
        "other_earned_income_additions",
        type="money",
        label="Other earned income. See instr. Enter type & amount. - Additions",
    )
    total = (amount if amount is not None else dollars(0)) + excess_moving_reimb
    if amount is None and excess_moving_reimb == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule_ca_nontaxable_combat_pay_election_additions(context):
    amount = fact(
        context,
        "nontaxable_combat_pay_election_additions",
        type="money",
        label="Nontaxable combat pay election. See instructions. - Additions",
    )
    return value(
        amount,
        evidence=[embedded("i Nontaxable combat pay election.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_wages_salaries_tips_federal",
)
def schedule_ca_total_wages_salaries_tips_federal(context):
    form_text = embedded("z Add line 1a through line 1i. . . . . . . . . . . . . . . . 1z")
    line_1a = field(context, "ca.source_documents.2025_540_ca.page_1.field_3", type="money", blank="zero")
    line_1b = field(context, "ca.source_documents.2025_540_ca.page_1.field_6", type="money", blank="zero")
    line_1c = field(context, "ca.source_documents.2025_540_ca.page_1.field_9", type="money", blank="zero")
    line_1d = field(context, "ca.source_documents.2025_540_ca.page_1.field_12", type="money", blank="zero")
    line_1e = field(context, "ca.source_documents.2025_540_ca.page_1.field_15", type="money", blank="zero")
    line_1f = field(context, "ca.source_documents.2025_540_ca.page_1.field_18", type="money", blank="zero")
    line_1g = field(context, "ca.source_documents.2025_540_ca.page_1.field_21", type="money", blank="zero")
    line_1h = field(context, "ca.source_documents.2025_540_ca.page_1.field_25", type="money", blank="zero")

    total = (
        line_1a
        + line_1b
        + line_1c
        + line_1d
        + line_1e
        + line_1f
        + line_1g
        + line_1h
    )
    if total == 0:
        return no_value(evidence=[form_text])
    return value(total, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_30",
    type="money",
    mode="calculated",
    provides="total_wages_salaries_tips_subtractions",
)
def schedule_ca_total_wages_salaries_tips_subtractions(context):
    form_text = embedded("z Add line 1a through line 1i. . . . . . . . . . . . . . . . 1z")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0014",
        "Generally, you will not make any adjustments on these lines. If you did not receive\nany of the following types of income, make no entry on line 1a through line 1i and\nline 1z in either column B or column C.",
    )
    line_1a = field(context, "ca.source_documents.2025_540_ca.page_1.field_4", type="money", blank="zero")
    line_1b = field(context, "ca.source_documents.2025_540_ca.page_1.field_7", type="money", blank="zero")
    line_1c = field(context, "ca.source_documents.2025_540_ca.page_1.field_10", type="money", blank="zero")
    line_1d = field(context, "ca.source_documents.2025_540_ca.page_1.field_13", type="money", blank="zero")
    line_1e = field(context, "ca.source_documents.2025_540_ca.page_1.field_16", type="money", blank="zero")
    line_1f = field(context, "ca.source_documents.2025_540_ca.page_1.field_19", type="money", blank="zero")
    line_1g = field(context, "ca.source_documents.2025_540_ca.page_1.field_22", type="money", blank="zero")
    line_1h = field(context, "ca.source_documents.2025_540_ca.page_1.field_26", type="money", blank="zero")

    total = (
        line_1a
        + line_1b
        + line_1c
        + line_1d
        + line_1e
        + line_1f
        + line_1g
        + line_1h
    )
    if total == 0:
        return no_value(evidence=[form_text, instr])
    return value(total, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_31",
    type="money",
    mode="calculated",
    provides="total_wages_salaries_tips_additions",
)
def schedule_ca_total_wages_salaries_tips_additions(context):
    form_text = embedded("z Add line 1a through line 1i. . . . . . . . . . . . . . . . 1z")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0014",
        "Generally, you will not make any adjustments on these lines. If you did not receive\nany of the following types of income, make no entry on line 1a through line 1i and\nline 1z in either column B or column C.",
    )
    line_1a = field(context, "ca.source_documents.2025_540_ca.page_1.field_5", type="money", blank="zero")
    line_1b = field(context, "ca.source_documents.2025_540_ca.page_1.field_8", type="money", blank="zero")
    line_1c = field(context, "ca.source_documents.2025_540_ca.page_1.field_11", type="money", blank="zero")
    line_1d = field(context, "ca.source_documents.2025_540_ca.page_1.field_14", type="money", blank="zero")
    line_1e = field(context, "ca.source_documents.2025_540_ca.page_1.field_17", type="money", blank="zero")
    line_1f = field(context, "ca.source_documents.2025_540_ca.page_1.field_20", type="money", blank="zero")
    line_1g = field(context, "ca.source_documents.2025_540_ca.page_1.field_23", type="money", blank="zero")
    line_1h = field(context, "ca.source_documents.2025_540_ca.page_1.field_27", type="money", blank="zero")
    line_1i = field(context, "ca.source_documents.2025_540_ca.page_1.field_28", type="money", blank="zero")

    total = (
        line_1a
        + line_1b
        + line_1c
        + line_1d
        + line_1e
        + line_1f
        + line_1g
        + line_1h
        + line_1i
    )
    if total == 0:
        return no_value(evidence=[form_text, instr])
    return value(total, evidence=[form_text, instr])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_32",
    type="money",
    mode="user_entry",
)
def schedule_ca_tax_exempt_interest_federal(context):
    amount = fact(
        context,
        "tax_exempt_interest_federal",
        type="money",
        label="Taxable interest. a",
    )
    return value(amount, evidence=[embedded("2 Taxable interest. a")])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_33",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_interest_federal(context):
    amount = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest. 2b - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_34",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_interest_subtractions(context):
    amount = fact(
        context,
        "taxable_interest_subtractions",
        type="money",
        label="Taxable interest. 2b - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0015",
                "Enter in column B the interest you received from:",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_35",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_interest_additions(context):
    amount = fact(
        context,
        "taxable_interest_additions",
        type="money",
        label="Taxable interest. 2b - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0015",
                "Enter in column C the interest you identi\ufb01ed as tax-exempt interest on your federal\nForm 1040 or 1040-SR, line 2a, and which you received from:",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_36",
    type="money",
    mode="user_entry",
)
def schedule_ca_qualified_dividends_federal(context):
    amount = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Ordinary dividends. See instructions. a",
    )
    return value(amount, evidence=[embedded("See instructions. a")])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule_ca_ordinary_dividends_federal(context):
    amount = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends. 3b - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends.   See instructions.  a   3b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_38",
    type="money",
    mode="user_entry",
)
def schedule_ca_ordinary_dividends_subtractions(context):
    amount = fact(
        context,
        "ordinary_dividends_subtractions",
        type="money",
        label="Ordinary dividends. 3b - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("See instructions. a 3b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0016",
                "Add dividends received from the following and enter in column B:",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_ca_ordinary_dividends_additions(context):
    amount = fact(
        context,
        "ordinary_dividends_additions",
        type="money",
        label="Ordinary dividends. 3b - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("See instructions. a 3b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0016",
                "Add dividends received from the following and enter in column C:",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_40",
    type="money",
    mode="user_entry",
)
def schedule_ca_total_ira_distributions_federal(context):
    amount = fact(
        context,
        "total_ira_distributions_federal",
        type="money",
        label="IRA distributions. See instructions. .a",
    )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instructions. .a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_41",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_ira_distributions_federal(context):
    amount = fact(
        context,
        "taxable_ira_distributions_federal",
        type="money",
        label="IRA distributions. 4b - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_42",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_ira_distributions_subtractions(context):
    amount = fact(
        context,
        "taxable_ira_distributions_subtractions",
        type="money",
        label="IRA distributions. 4b - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0017",
                "Less than the amount taxable under federal law, enter the difference in\ncolumn B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_43",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_ira_distributions_additions(context):
    amount = fact(
        context,
        "taxable_ira_distributions_additions",
        type="money",
        label="IRA distributions. 4b - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0017",
                "More than the amount taxable under federal law, enter the difference in\n\ncolumn C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_44",
    type="money",
    mode="user_entry",
)
def schedule_ca_total_pensions_and_annuities_federal(context):
    amount = fact(
        context,
        "total_pensions_and_annuities_federal",
        type="money",
        label="Pensions and annuities. See instructions. a",
    )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and"),
            embedded("annuities. See"),
            embedded("instructions. . . . .a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_pensions_and_annuities_federal(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_federal",
        type="money",
        label="Pensions and annuities. 5b - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("Federal Amounts"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_46",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_pensions_and_annuities_subtractions(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_subtractions",
        type="money",
        label="Pensions and annuities. 5b - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("Subtractions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0018",
                "If you received a federal Form RRB-1099-R, Annuities or Pensions by the Railroad\nRetirement Board, for railroad retirement bene\ufb01ts and included all or part of these\nbene\ufb01ts in taxable income in column A, enter the taxable bene\ufb01t amount in column\nB.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_47",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_pensions_and_annuities_additions(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_additions",
        type="money",
        label="Pensions and annuities. 5b - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0018",
                "If you began receiving a retirement annuity between July 1, 1986, and January 1,\n1987, and elected to use the three-year rule for California purposes and the annuity\nrules for federal purposes, enter in column C the amount of the annuity payments\nyou excluded for federal purposes.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_48",
    type="money",
    mode="user_entry",
)
def schedule_ca_total_social_security_benefits_federal(context):
    amount = fact(
        context,
        "total_social_security_benefits_federal",
        type="money",
        label="Social security benefits. a",
        description="Total social security benefits from federal Form 1040 or 1040-SR, line 6a.",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Social security"),
            embedded("benefits. . . . . . . .a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_49",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_social_security_benefits_federal(context):
    amount = fact(
        context,
        "taxable_social_security_benefits_federal",
        type="money",
        label="Social security benefits. 6b - Federal Amounts",
        description="Taxable social security benefits from federal Form 1040 or 1040-SR, line 6b.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 6. Social security benefits. Line 6b. Column A. Federal Amounts."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_50",
    type="money",
    mode="calculated",
    provides="taxable_social_security_benefits_subtractions",
)
def schedule_ca_taxable_social_security_benefits_subtractions(context):
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0019",
        "Enter in column B the amount of taxable\n\nU.S. social security beneﬁts or equivalent Tier 1 railroad retirement beneﬁts shown\non line 6b, column A.",
    )
    form_text = embedded("Line 6b. Column B. Subtractions.")
    line_6b_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_1.field_49",
        type="money",
    )
    if line_6b_federal is None:
        return no_value(evidence=[form_text, source])
    if line_6b_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_6b_federal, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_51",
    type="money",
    mode="user_entry",
)
def schedule_ca_capital_gain_or_loss_federal(context):
    amount = fact(
        context,
        "capital_gain_or_loss_federal",
        type="money",
        label="Capital gain or (loss). See instructions. 7a - Federal Amounts",
        description="Capital gain or (loss) from federal Form 1040 or 1040-SR, line 7a.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 7a. Capital gain or (loss). See instructions. Column A. Federal Amounts."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_52",
    type="money",
    mode="copied",
)
def schedule_ca_capital_gain_or_loss_subtractions(context):
    form_text = embedded("Line 7a. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0020",
        "If there are differences, use Schedule D (540),\nCalifornia Capital Gain or Loss Adjustment, to calculate the amount to enter on line\n7a.",
    )
    amount = semantic_value(
        context,
        "capital_gain_loss.schedule_ca_subtraction",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_53",
    type="money",
    mode="copied",
)
def schedule_ca_capital_gain_or_loss_additions(context):
    form_text = embedded("Line 7a. Column C. Additions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0020",
        "If there are differences, use Schedule D (540),\nCalifornia Capital Gain or Loss Adjustment, to calculate the amount to enter on line\n7a.",
    )
    amount = semantic_value(
        context,
        "capital_gain_loss.schedule_ca_addition",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_54",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_refunds_state_local_income_taxes_federal(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_of_state_and_local_income_taxes_federal",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes - Federal Amounts",
        description="Taxable refunds, credits, or offsets of state and local income taxes from federal Schedule 1 (Form 1040), line 1.",
    )
    return value(
        amount,
        evidence=[
            embedded("Section B – Additional Income from federal Schedule 1 (Form 1040). Line 1. Taxable refunds, credits, or offsets of state and local income taxes. Column A. Federal Amounts."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_55",
    type="money",
    mode="calculated",
    provides="taxable_refunds_credits_offsets_of_state_and_local_income_taxes_subtractions",
)
def schedule_ca_taxable_refunds_state_local_income_taxes_subtractions(context):
    form_text = embedded("Line 1. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0022",
        "California does not tax the state income tax refund. Enter in column B the amount\nof state tax refund entered in column A.",
    )
    line_1_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_1.field_54",
        type="money",
    )
    if line_1_federal is None or line_1_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_1_federal, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_56",
    type="money",
    mode="user_entry",
)
def schedule_ca_alimony_received_federal(context):
    amount = fact(
        context,
        "alimony_received_federal",
        type="money",
        label="Alimony received - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("2 a Alimony"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0007",
                "Enter on line 2a the same amount entered on your federal Schedule 1 (Form 1040),\nline 2a.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_57",
    type="money",
    mode="user_entry",
)
def schedule_ca_alimony_received_additions(context):
    amount = fact(
        context,
        "alimony_received_additions",
        type="money",
        label="Alimony received - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("2 a Alimony"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0023",
                "If you received alimony not included in your federal income and the divorce or\nseparation agreement was executed after December 31, 2018, and on or before\nDecember 31, 2025, or executed on or before December 31, 2018, and modiﬁed\nafter that date and on or before December 31, 2025 (if the modiﬁcation expressly\nprovides that the amendments apply), enter the alimony received in column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_58",
    type="date",
    mode="user_entry",
)
def schedule_ca_divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "divorce_or_separation_agreement_date",
        type="date",
        label="Date of original divorce or separation agreement",
    )
    return value(
        agreement_date,
        evidence=[
            embedded("b Date of original divorce or"),
            embedded("separation agreement. See instr."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0007",
                "Enter on line 2b the month and year of your original divorce or separation\nagreement that relates to the alimony payment, if any.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_59",
    type="money",
    mode="user_entry",
)
def schedule_ca_business_income_or_loss_federal(context):
    amount = fact(
        context,
        "business_income_or_loss_federal",
        type="money",
        label="Business income or (loss). See instructions. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("3 Business income or (loss). See instructions. . . . .3"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_60",
    type="money",
    mode="calculated",
    provides="schedule_ca_540.business_income_subtractions",
)
def schedule_ca_business_income_or_loss_subtractions(context):
    ev = [
        embedded("3 Business income or (loss). See instructions. . . . .3"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0024",
            "Figure the difference between the amounts allowed using federal law and\nCalifornia law. Enter the difference on line 3, column B or column C.",
        ),
    ]
    adj = semantic_value(context, "schedule_c_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        act_type_c_sub = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_c_sub != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_c" or sched is None:
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                fed_f = field(context, "ca.source_documents.2025_540_ca.page_1.field_68", type="money")
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                if sched == "schedule_c" or fed_c is not None or (fed_e is None and fed_f is None):
                    ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "business_income_or_loss_subtractions",
        type="money",
        label="Business income or (loss). See instructions. - Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_61",
    type="money",
    mode="calculated",
    provides="schedule_ca_540.business_income_additions",
)
def schedule_ca_business_income_or_loss_additions(context):
    ev = [
        embedded("3 Business income or (loss). See instructions. . . . .3"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0024",
            "Figure the difference between the amounts allowed using federal law and\nCalifornia law. Enter the difference on line 3, column B or column C.",
        ),
    ]
    adj = semantic_value(context, "schedule_c_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_c_add = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_c_add != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_c" or sched is None:
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                fed_f = field(context, "ca.source_documents.2025_540_ca.page_1.field_68", type="money")
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                if sched == "schedule_c" or fed_c is not None or (fed_e is None and fed_f is None):
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "business_income_or_loss_additions",
        type="money",
        label="Business income or (loss). See instructions. - Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_62",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_gains_or_losses_federal(context):
    amount = fact(
        context,
        "other_gains_or_losses_federal",
        type="money",
        label="Other gains or (losses) - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 4.",
    )
    return value(
        amount,
        evidence=[
            embedded("4 Other gains or (losses) . . . . . . . . . . . . . . . . . . . . .4"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_63",
    type="money",
    mode="copied",
)
def schedule_ca_other_gains_or_losses_subtractions(context):
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0025",
        "Therefore, you may have to adjust the amount of other\ngains or losses. Get Schedule D-1, Sales of Business Property.",
    )
    form_text = embedded("Line 4. Column B. Subtractions.")
    amount = semantic_value(context, "ordinary_gain_or_loss_adjustment_subtraction", type="money")
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_64",
    type="money",
    mode="copied",
)
def schedule_ca_other_gains_or_losses_additions(context):
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0025",
        "Therefore, you may have to adjust the amount of other\ngains or losses. Get Schedule D-1, Sales of Business Property.",
    )
    form_text = embedded("Line 4. Column C. Additions.")
    amount = semantic_value(context, "ordinary_gain_or_loss_adjustment_addition", type="money")
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_65",
    type="money",
    mode="user_entry",
)
def schedule_ca_rental_real_estate_royalties_etc_federal(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts_federal",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("5 Rental real estate, royalties, partnerships,"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_66",
    type="money",
    mode="calculated",
)
def schedule_ca_rental_real_estate_royalties_etc_subtractions(context):
    ev = [
        embedded("5 Rental real estate, royalties, partnerships,"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0026",
            "Adjustments to federal income or loss you reported in column A generally are\nnecessary because of the difference between California and federal law relating to\ndepreciation methods, special credits, and accelerated write-offs.",
        ),
    ]
    adj = semantic_value(context, "schedule_e_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        act_type_5s = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_5s != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_e":
                ftb3885a_sub = dep_sub + amort_sub
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                if fed_c is None and fed_e is not None:
                    ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts_subtractions",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. - Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_67",
    type="money",
    mode="calculated",
)
def schedule_ca_rental_real_estate_royalties_etc_additions(context):
    ev = [
        embedded("5 Rental real estate, royalties, partnerships,"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0026",
            "Adjustments to federal income or loss you reported in column A generally are\nnecessary because of the difference between California and federal law relating to\ndepreciation methods, special credits, and accelerated write-offs.",
        ),
    ]
    adj = semantic_value(context, "schedule_e_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_5a = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_5a != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_e":
                ftb3885a_add = dep_add + amort_add
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                if fed_c is None and fed_e is not None:
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts_additions",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. - Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)

@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_68",
    type="money",
    mode="user_entry",
)
def schedule_ca_farm_income_or_loss_federal(context):
    amount = fact(
        context,
        "farm_income_or_loss_federal",
        type="money",
        label="Farm income or (loss) - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 6.",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . . . .6"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_69",
    type="money",
    mode="calculated",
)
def schedule_ca_farm_income_or_loss_subtractions(context):
    ev = [
        embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . . . .6"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0027",
            "Adjustments to federal income or loss you report in column A generally are\nnecessary because of the difference between California and federal law relating to\ndepreciation methods, special credits, NOLs, and accelerated write-offs.",
        ),
    ]
    adj = semantic_value(context, "schedule_f_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        act_type_f_sub = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_f_sub != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_f":
                ftb3885a_sub = dep_sub + amort_sub
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                fed_f = field(context, "ca.source_documents.2025_540_ca.page_1.field_68", type="money")
                if fed_c is None and fed_e is None and fed_f is not None:
                    ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "farm_income_or_loss_subtractions",
        type="money",
        label="Farm income or (loss) - Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_70",
    type="money",
    mode="calculated",
)
def schedule_ca_farm_income_or_loss_additions(context):
    ev = [
        embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . . . .6"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0027",
            "Adjustments to federal income or loss you report in column A generally are\nnecessary because of the difference between California and federal law relating to\ndepreciation methods, special credits, NOLs, and accelerated write-offs.",
        ),
    ]
    adj = semantic_value(context, "schedule_f_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_f_add = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_f_add != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_f":
                ftb3885a_add = dep_add + amort_add
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money")
                fed_e = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money")
                fed_f = field(context, "ca.source_documents.2025_540_ca.page_1.field_68", type="money")
                if fed_c is None and fed_e is None and fed_f is not None:
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=ev)
        return no_value(evidence=ev)
    amount = fact(
        context,
        "farm_income_or_loss_additions",
        type="money",
        label="Farm income or (loss) - Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_71",
    type="money",
    mode="user_entry",
)
def schedule_ca_unemployment_compensation_federal(context):
    amount = fact(
        context,
        "unemployment_compensation_federal",
        type="money",
        label="Unemployment compensation - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 7.",
    )
    return value(
        amount,
        evidence=[
            embedded("7 Unemployment compensation"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_1.field_72",
    type="money",
    mode="calculated",
    provides="unemployment_compensation_subtractions",
)
def schedule_ca_unemployment_compensation_subtractions(context):
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0028",
        "California excludes unemployment compensation from taxable income. Enter on\nline 7, column B the amount of unemployment compensation shown in column A.",
    )
    form_text = embedded("Line 7. Column B. Subtractions.")
    line_7_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_1.field_71",
        type="money",
    )
    if line_7_federal is None:
        return no_value(evidence=[form_text, source])
    if line_7_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_7_federal, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_1",
    type="money",
    mode="user_entry",
)
def schedule_ca_federal_net_operating_loss_federal(context):
    amount = fact(
        context,
        "federal_net_operating_loss_federal",
        type="money",
        label="Federal net operating loss (subtracted) - Federal Amounts",
        description="Federal net operating loss from federal Schedule 1 (Form 1040), line 8a, entered as a positive amount.",
    )
    return value(
        amount,
        evidence=[
            embedded("a Federal net operating loss . . . . . . . . . . . . . . . . .8a"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_2",
    type="money",
    mode="calculated",
    provides="federal_net_operating_loss_additions",
)
def schedule_ca_federal_net_operating_loss_additions(context):
    form_text = embedded("Line 8a. Column C. Additions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
        "a. Federal Net Operating Loss – Enter the amount of the federal NOL included on\nline 8a, column A, as a positive number in column C.",
    )
    line_8a_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_2.field_1",
        type="money",
    )
    if line_8a_federal is None or line_8a_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(abs(line_8a_federal), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_3",
    type="money",
    mode="user_entry",
)
def schedule_ca_gambling_income_federal(context):
    amount = fact(
        context,
        "gambling_income_federal",
        type="money",
        label="Gambling - Federal Amounts",
        description="Gambling income from federal Schedule 1 (Form 1040), line 8b.",
    )
    return value(
        amount,
        evidence=[
            embedded("b Gambling. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_4",
    type="money",
    mode="user_entry",
)
def schedule_ca_gambling_income_subtractions(context):
    amount = fact(
        context,
        "gambling_income_subtractions",
        type="money",
        label="Gambling - Subtractions",
        description="California lottery winnings included in the federal amount on line 8b, column A.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8b. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "California lottery winnings – California excludes California lottery winnings from\ntaxable income. Enter in column B the amount of California lottery winnings\nincluded in the federal amount on line 8b, column A.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_5",
    type="money",
    mode="user_entry",
)
def schedule_ca_cancellation_of_debt_federal(context):
    amount = fact(
        context,
        "cancellation_of_debt_federal",
        type="money",
        label="Cancellation of debt - Federal Amounts",
        description="Cancellation of debt income from federal Schedule 1 (Form 1040), line 8c.",
    )
    return value(
        amount,
        evidence=[
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . . . . 8c"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ca_cancellation_of_debt_subtractions(context):
    amount = fact(
        context,
        "cancellation_of_debt_subtractions",
        type="money",
        label="Cancellation of debt - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8c. Column B. Subtractions."),
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . . . . 8c"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_7",
    type="money",
    mode="user_entry",
)
def schedule_ca_cancellation_of_debt_additions(context):
    amount = fact(
        context,
        "cancellation_of_debt_additions",
        type="money",
        label="Cancellation of debt - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8c. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "Mortgage forgiveness debt relief – California law does not conform to federal law\nregarding the exclusion of income from discharge of indebtedness from the\ndisposition of your principal residence occurring after December 31, 2017. Enter the\namount of discharge on line 8c, column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_8",
    type="money",
    mode="user_entry",
)
def schedule_ca_foreign_earned_income_exclusion_federal(context):
    amount = fact(
        context,
        "foreign_earned_income_exclusion_federal",
        type="money",
        label="Foreign earned income exclusion from federal Form 2555 (subtracted) - Federal Amounts",
        description="Foreign earned income exclusion from federal Schedule 1 (Form 1040), line 8d, entered as a positive amount.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8d. Foreign earned income exclusion from federal Form 2555. Column A. Federal Amounts."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_9",
    type="money",
    mode="calculated",
    provides="foreign_earned_income_exclusion_additions",
)
def schedule_ca_foreign_earned_income_exclusion_additions(context):
    form_text = embedded("Line 8d. Column C. Additions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
        "Federal foreign earned income and housing exclusion – Enter in column C, as a\npositive number, the amount excluded from federal income on federal Schedule 1\n(Form 1040), line 8d.",
    )
    line_8d_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_2.field_8",
        type="money",
    )
    if line_8d_federal is None or line_8d_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(abs(line_8d_federal), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_10",
    type="money",
    mode="user_entry",
)
def schedule_ca_income_from_form_8853_federal(context):
    amount = fact(
        context,
        "income_from_form_8853_federal",
        type="money",
        label="Income from federal Form 8853 - Federal Amounts",
        description="Income from federal Form 8853 entered on federal Schedule 1 (Form 1040), line 8e.",
    )
    return value(
        amount,
        evidence=[
            embedded("e Income from federal Form 8853 . . . . . . . . . . . 8e"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_11",
    type="money",
    mode="user_entry",
)
def schedule_ca_income_from_form_8853_additions(context):
    amount = fact(
        context,
        "income_from_form_8853_additions",
        type="money",
        label="Income from federal Form 8853 - Additions",
        description="Amount rolled over from an Archer MSA to an HSA.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8e. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "Enter the amount rolled over from an Archer MSA to an HSA on line 8e, column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_12",
    type="money",
    mode="user_entry",
)
def schedule_ca_income_from_form_8889_federal(context):
    amount = fact(
        context,
        "income_from_form_8889_federal",
        type="money",
        label="Income from federal Form 8889 - Federal Amounts",
        description="Income from federal Form 8889 entered on federal Schedule 1 (Form 1040), line 8f.",
    )
    return value(
        amount,
        evidence=[
            embedded("f Income from federal Form 8889. . . . . . . . . . . . 8f"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_13",
    type="money",
    mode="user_entry",
)
def schedule_ca_income_from_form_8889_subtractions(context):
    amount = fact(
        context,
        "income_from_form_8889_subtractions",
        type="money",
        label="Income from federal Form 8889 - Subtractions",
        description="HSA distributions not used for qualified medical expenses and included in federal income.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8f. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "HSA distributions for unqualiﬁed medical expense – Distributions from an HSA not\nused for qualiﬁed medical expenses, and included in federal income, are not\ntaxable for California purposes. Enter the distribution not used for qualiﬁed\nmedical expenses on line 8f, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ca_alaska_permanent_fund_dividends_federal(context):
    amount = fact(
        context,
        "alaska_permanent_fund_dividends_federal",
        type="money",
        label="Alaska Permanent Fund dividends - Federal Amounts",
        description="Alaska Permanent Fund dividends from federal Schedule 1 (Form 1040), line 8g.",
    )
    return value(
        amount,
        evidence=[
            embedded("g Alaska Permanent Fund dividends. . . . . . . . . . 8g"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ca_jury_duty_pay_federal(context):
    amount = fact(
        context,
        "jury_duty_pay_federal",
        type="money",
        label="Jury duty pay - Federal Amounts",
        description="Jury duty pay from federal Schedule 1 (Form 1040), line 8h.",
    )
    return value(
        amount,
        evidence=[
            embedded("h Jury duty pay. . . . . . . . . . . . . . . . . . . . . . . . . . 8h"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_16",
    type="money",
    mode="user_entry",
)
def schedule_ca_prizes_and_awards_federal(context):
    amount = fact(
        context,
        "prizes_and_awards_federal",
        type="money",
        label="Prizes and awards - Federal Amounts",
        description="Prizes and awards from federal Schedule 1 (Form 1040), line 8i.",
    )
    return value(
        amount,
        evidence=[
            embedded("i Prizes and awards . . . . . . . . . . . . . . . . . . . . . . 8i"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_activity_not_engaged_in_for_profit_income_federal(context):
    amount = fact(
        context,
        "activity_not_engaged_in_for_profit_income_federal",
        type="money",
        label="Activity not engaged in for profit income - Federal Amounts",
        description="Activity not engaged in for profit income from federal Schedule 1 (Form 1040), line 8j.",
    )
    return value(
        amount,
        evidence=[
            embedded("j Activity not engaged in for profit income . . . . . 8j"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_18",
    type="money",
    mode="user_entry",
)
def schedule_ca_stock_options_federal(context):
    amount = fact(
        context,
        "stock_options_federal",
        type="money",
        label="Stock options - Federal Amounts",
        description="Stock options income from federal Schedule 1 (Form 1040), line 8k.",
    )
    return value(
        amount,
        evidence=[
            embedded("k Stock options. . . . . . . . . . . . . . . . . . . . . . . . . . 8k"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_19",
    type="money",
    mode="user_entry",
)
def schedule_ca_stock_options_additions(context):
    amount = fact(
        context,
        "stock_options_additions",
        type="money",
        label="Stock options - Additions",
        description="California additions for stock options income reported on line 8k, column C.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8k. Column C. Additions."),
            embedded("k Stock options. . . . . . . . . . . . . . . . . . . . . . . . . . 8k"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_20",
    type="money",
    mode="user_entry",
)
def schedule_ca_income_from_rental_of_personal_property_federal(context):
    amount = fact(
        context,
        "income_from_rental_of_personal_property_federal",
        type="money",
        label="Income from the rental of personal property if you engaged in the rental for profit but were not in the business of renting such property - Federal Amounts",
        description="Income from the rental of personal property engaged in for profit from federal Schedule 1 (Form 1040), line 8l.",
    )
    return value(
        amount,
        evidence=[
            embedded("l Income from the rental of personal property"),
            embedded("not in the business of renting such property . . 8l"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_21",
    type="money",
    mode="user_entry",
)
def schedule_ca_olympic_and_paralympic_medals_usoc_prize_money_federal(context):
    amount = fact(
        context,
        "olympic_and_paralympic_medals_and_usoc_prize_money_federal",
        type="money",
        label="Olympic and Paralympic medals and USOC prize money - Federal Amounts",
        description="Olympic and Paralympic medals and USOC prize money from federal Schedule 1 (Form 1040), line 8m.",
    )
    return value(
        amount,
        evidence=[
            embedded("m Olympic and Paralympic medals and USOC"),
            embedded("prize money. . . . . . . . . . . . . . . . . . . . . . . . . . . 8m"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_22",
    type="money",
    mode="user_entry",
)
def schedule_ca_irc_section_951_a_inclusion_federal(context):
    amount = fact(
        context,
        "irc_section_951_a_inclusion_federal",
        type="money",
        label="IRC Section 951(a) inclusion - Federal Amounts",
        description="IRC Section 951(a) inclusion from federal Schedule 1 (Form 1040), line 8n.",
    )
    return value(
        amount,
        evidence=[
            embedded("n IRC Section 951(a) inclusion. . . . . . . . . . . . . . 8n"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_23",
    type="money",
    mode="calculated",
    provides="irc_section_951_a_inclusion_subtractions",
)
def schedule_ca_irc_section_951_a_inclusion_subtractions(context):
    form_text = embedded("Line 8n. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
        "IRC Section 951(a) Inclusion \u2013 Under federal law, if you are a U.S. shareholder of\na CFC, you must include IRC Section 951(a) amount in your income. California law\ndoes not conform. If you included the amount as income for federal purposes on\nline 8n, column A, enter the amount on line 8n, column B.",
    )
    line_8n_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_2.field_22",
        type="money",
    )
    if line_8n_federal is None or line_8n_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_8n_federal, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ca_irc_section_951a_a_inclusion_federal(context):
    amount = fact(
        context,
        "irc_section_951a_a_inclusion_federal",
        type="money",
        label="IRC Section 951A(a) inclusion - Federal Amounts",
        description="IRC Section 951A(a) inclusion from federal Schedule 1 (Form 1040), line 8o.",
    )
    return value(
        amount,
        evidence=[
            embedded("o IRC Section 951A(a) inclusion. . . . . . . . . . . . . 8o"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_25",
    type="money",
    mode="calculated",
    provides="irc_section_951a_a_inclusion_subtractions",
)
def schedule_ca_irc_section_951a_a_inclusion_subtractions(context):
    form_text = embedded("Line 8o. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
        "IRC Section 951A(a) Inclusion \u2013 Under federal law, if you are a U.S. shareholder\nof a CFC, you must include your GILTI in your income. California law does not\nconform. If you included GILTI as income for federal purposes on line 8o, column A,\nenter the amount on line 8o, column B.",
    )
    line_8o_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_2.field_24",
        type="money",
    )
    if line_8o_federal is None or line_8o_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_8o_federal, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ca_irc_section_461_l_excess_business_loss_adjustment_federal(context):
    amount = fact(
        context,
        "irc_section_461_l_excess_business_loss_adjustment_federal",
        type="money",
        label="IRC Section 461(l) excess business loss adjustment - Federal Amounts",
        description="IRC Section 461(l) excess business loss adjustment from federal Schedule 1 (Form 1040), line 8p.",
    )
    return value(
        amount,
        evidence=[
            embedded("p IRC Section 461(l) excess business loss adjustment 8p"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_27",
    type="money",
    mode="calculated",
    provides="irc_section_461_l_excess_business_loss_adjustment_subtractions",
)
def schedule_ca_irc_section_461_l_excess_business_loss_adjustment_subtractions(context):
    form_text = embedded("Line 8p. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
        "Enter the amount of the federal excess business loss adjustment included on line\n8p, column A, on line 8p, column B.",
    )
    line_8p_federal = field(
        context,
        "ca.source_documents.2025_540_ca.page_2.field_26",
        type="money",
    )
    if line_8p_federal is None or line_8p_federal == 0:
        return no_value(evidence=[form_text, source])
    return value(line_8p_federal, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_28",
    type="money",
    mode="user_entry",
)
def schedule_ca_irc_section_461_l_excess_business_loss_adjustment_additions(context):
    amount = fact(
        context,
        "irc_section_461_l_excess_business_loss_adjustment_additions",
        type="money",
        label="IRC Section 461(l) excess business loss adjustment - Additions",
        description="California excess business loss adjustment from form FTB 3461, line 16 or line 17.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 8p. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "Enter the amount from form FTB 3461, line 16 or line 17,\nwhichever applies, on line 8p, column C. Attach form FTB 3461 to the tax return.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_29",
    type="money",
    mode="user_entry",
)
def schedule_ca_taxable_distributions_from_able_account_federal(context):
    amount = fact(
        context,
        "taxable_distributions_from_an_able_account_federal",
        type="money",
        label="Taxable distributions from an ABLE account - Federal Amounts",
        description="Taxable distributions from an ABLE account from federal Schedule 1 (Form 1040), line 8q.",
    )
    return value(
        amount,
        evidence=[
            embedded("q Taxable distributions from an ABLE account . . 8q"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_30",
    type="money",
    mode="user_entry",
)
def schedule_ca_scholarship_and_fellowship_grants_not_reported_federal(context):
    amount = fact(
        context,
        "scholarship_and_fellowship_grants_not_reported_federal",
        type="money",
        label="Scholarship and fellowship grants not reported on federal Form(s) W-2 - Federal Amounts",
        description="Scholarship and fellowship grants not reported on federal Form(s) W-2 from federal Schedule 1 (Form 1040), line 8r.",
    )
    return value(
        amount,
        evidence=[
            embedded("r Scholarship and fellowship grants"),
            embedded("not reported on federal Form(s) W-2 . . . . . . . . 8r"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_31",
    type="money",
    mode="user_entry",
)
def schedule_ca_nontaxable_amount_of_medicaid_waiver_payments_federal(context):
    amount = fact(
        context,
        "nontaxable_amount_of_medicaid_waiver_payments_federal",
        type="money",
        label="Nontaxable amount of Medicaid waiver payments included on federal Form 1040, line 1a or line 1d. (subtracted) - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("s Nontaxable amount of Medicaid waiver payments"),
            embedded("included on federal Form 1040, line 1a or line 1d. .8s"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_32",
    type="money",
    mode="user_entry",
)
def schedule_ca_pension_or_annuity_nonqualified_deferred_compensation_federal(context):
    amount = fact(
        context,
        "pension_or_annuity_nonqualified_deferred_compensation_federal",
        type="money",
        label="Pension or annuity from a nonqualified deferred compensation plan or a nongovernmental IRC Section 457 plan - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("t Pension or annuity from a nonqualified"),
            embedded("deferred compensation plan or a"),
            embedded("nongovernmental IRC Section 457 plan . . . . . . 8t"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_33",
    type="money",
    mode="user_entry",
)
def schedule_ca_wages_earned_while_incarcerated_federal(context):
    amount = fact(
        context,
        "wages_earned_while_incarcerated_federal",
        type="money",
        label="Wages earned while incarcerated - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("u Wages earned while incarcerated. . . . . . . . . . . 8u"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_34",
    type="money",
    mode="user_entry",
)
def schedule_ca_digital_assets_received_as_ordinary_income_federal(context):
    amount = fact(
        context,
        "digital_assets_received_as_ordinary_income_federal",
        type="money",
        label="Digital assets received as ordinary income not reported elsewhere - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary income"),
            embedded("not reported elsewhere. . . . . . . . . . . . . . . . . . . 8v"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_35",
    type="money",
    mode="user_entry",
)
def schedule_ca_digital_assets_received_as_ordinary_income_subtractions(context):
    amount = fact(
        context,
        "digital_assets_received_as_ordinary_income_subtractions",
        type="money",
        label="Digital assets received as ordinary income not reported elsewhere - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary income"),
            embedded("not reported elsewhere. . . . . . . . . . . . . . . . . . . 8v"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_36",
    type="money",
    mode="user_entry",
)
def schedule_ca_digital_assets_received_as_ordinary_income_additions(context):
    amount = fact(
        context,
        "digital_assets_received_as_ordinary_income_additions",
        type="money",
        label="Digital assets received as ordinary income not reported elsewhere - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary income"),
            embedded("not reported elsewhere. . . . . . . . . . . . . . . . . . . 8v"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_37",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_income_type(context):
    income_type = fact(
        context,
        "other_income_type",
        type="text",
        label="Other income. List type and amount. - Type",
    )
    return value(
        income_type,
        evidence=[
            embedded("z Other income. List type and amount."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
                "Identify the type of income reported in the space provided.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_38",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_income_federal(context):
    amount = fact(
        context,
        "other_income_federal",
        type="money",
        label="Other income. List type and amount. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("z Other income. List type and amount."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
                "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_39",
    type="money",
    mode="calculated",
)
def schedule_ca_other_income_subtractions(context):
    ev = [
        embedded("z Other income. List type and amount."),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
            "If there is more than one\nitem to report on line 8z, attach a statement that lists each item and enter the total\nof all individual items in column B or column C as instructed below.",
        ),
    ]
    child_3803 = semantic_value(context, "child_income_exceeding_base_amount", type="money")
    ftb3803_sub = dollars(0)
    fed_8814 = fact(
        context,
        "federal_form_8814_line_6",
        type="money",
        label="Federal Form 8814, line 6 amount",
        description="Child's interest and dividend income included on federal Schedule 1 (Form 1040), line 8z from federal Form 8814, line 6 (enter 0 if no federal Form 8814 was filed).",
    )
    fed_8814_amt = fed_8814 if fed_8814 is not None else dollars(0)
    child_3803_amt = child_3803 if child_3803 is not None else dollars(0)
    if fed_8814_amt > child_3803_amt:
        ftb3803_sub = fed_8814_amt - child_3803_amt
    amount = fact(
        context,
        "other_income_subtractions",
        type="money",
        label="Other income. List type and amount. - Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3803_sub
    if amount is None and ftb3803_sub == dollars(0):
        return no_value(evidence=ev)
    return value(total, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_2.field_40",
    type="money",
    mode="calculated",
)
def schedule_ca_other_income_additions(context):
    ev = [
        embedded("z Other income. List type and amount."),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0029",
            "If there is more than one\nitem to report on line 8z, attach a statement that lists each item and enter the total\nof all individual items in column B or column C as instructed below.",
        ),
    ]
    child_3803 = semantic_value(context, "child_income_exceeding_base_amount", type="money")
    ftb5870a_part2_a = semantic_value(context, "ca.form5870a.part_2.section_a.line_2", type="money")
    ftb5870a_part2_b = semantic_value(context, "ca.form5870a.part_2.section_b.line_4", type="money")
    ftb3803_add = dollars(0)
    if child_3803 is not None and child_3803 > dollars(0):
        fed_8814 = fact(
            context,
            "federal_form_8814_line_6",
            type="money",
            label="Federal Form 8814, line 6 amount",
            description="Child's interest and dividend income included on federal Schedule 1 (Form 1040), line 8z from federal Form 8814, line 6 (enter 0 if no federal Form 8814 was filed).",
        )
        fed_8814_amt = fed_8814 if fed_8814 is not None else dollars(0)
        if child_3803 > fed_8814_amt:
            ftb3803_add = child_3803 - fed_8814_amt
    amount = fact(
        context,
        "other_income_additions",
        type="money",
        label="Other income. List type and amount. - Additions",
    )
    ftb5870a_add = (ftb5870a_part2_a if ftb5870a_part2_a is not None else dollars(0)) + (
        ftb5870a_part2_b if ftb5870a_part2_b is not None else dollars(0)
    )
    total = (amount if amount is not None else dollars(0)) + ftb3803_add + ftb5870a_add
    if amount is None and ftb3803_add == dollars(0) and ftb5870a_part2_a is None and ftb5870a_part2_b is None:
        return no_value(evidence=ev)
    return value(total, evidence=ev)

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_1",
    type="money",
    mode="calculated",
    provides="total_other_income_federal",
)
def schedule_ca_total_other_income_federal(context):
    form_text = embedded("9 a   Total other income.   Add line 8a through line 8z . . . . . . . . . . . . . . 9a")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0006",
        "Enter in Section A, line 1a through line 7a, and Section B, line 1 through line 9a the\nsame amounts entered on your federal Form 1040, U.S. Individual Income Tax\nReturn, or Form 1040-SR, U.S. Income Tax Return for Seniors, line 1a through line\n7a; and federal Schedule 1 (Form 1040), Additional Income and Adjustments to\nIncome, line 1 through line 9.",
    )
    line_8a = field(context, "ca.source_documents.2025_540_ca.page_2.field_1", type="money", blank="zero")
    line_8b = field(context, "ca.source_documents.2025_540_ca.page_2.field_3", type="money", blank="zero")
    line_8c = field(context, "ca.source_documents.2025_540_ca.page_2.field_5", type="money", blank="zero")
    line_8d = field(context, "ca.source_documents.2025_540_ca.page_2.field_8", type="money", blank="zero")
    line_8e = field(context, "ca.source_documents.2025_540_ca.page_2.field_10", type="money", blank="zero")
    line_8f = field(context, "ca.source_documents.2025_540_ca.page_2.field_12", type="money", blank="zero")
    line_8g = field(context, "ca.source_documents.2025_540_ca.page_2.field_14", type="money", blank="zero")
    line_8h = field(context, "ca.source_documents.2025_540_ca.page_2.field_15", type="money", blank="zero")
    line_8i = field(context, "ca.source_documents.2025_540_ca.page_2.field_16", type="money", blank="zero")
    line_8j = field(context, "ca.source_documents.2025_540_ca.page_2.field_17", type="money", blank="zero")
    line_8k = field(context, "ca.source_documents.2025_540_ca.page_2.field_18", type="money", blank="zero")
    line_8l = field(context, "ca.source_documents.2025_540_ca.page_2.field_20", type="money", blank="zero")
    line_8m = field(context, "ca.source_documents.2025_540_ca.page_2.field_21", type="money", blank="zero")
    line_8n = field(context, "ca.source_documents.2025_540_ca.page_2.field_22", type="money", blank="zero")
    line_8o = field(context, "ca.source_documents.2025_540_ca.page_2.field_24", type="money", blank="zero")
    line_8p = field(context, "ca.source_documents.2025_540_ca.page_2.field_26", type="money", blank="zero")
    line_8q = field(context, "ca.source_documents.2025_540_ca.page_2.field_29", type="money", blank="zero")
    line_8r = field(context, "ca.source_documents.2025_540_ca.page_2.field_30", type="money", blank="zero")
    line_8s = field(context, "ca.source_documents.2025_540_ca.page_2.field_31", type="money", blank="zero")
    line_8t = field(context, "ca.source_documents.2025_540_ca.page_2.field_32", type="money", blank="zero")
    line_8u = field(context, "ca.source_documents.2025_540_ca.page_2.field_33", type="money", blank="zero")
    line_8v = field(context, "ca.source_documents.2025_540_ca.page_2.field_34", type="money", blank="zero")
    line_8z = field(context, "ca.source_documents.2025_540_ca.page_2.field_38", type="money", blank="zero")
    additions = (
        line_8b + line_8c + line_8e + line_8f + line_8g + line_8h + line_8i
        + line_8j + line_8k + line_8l + line_8m + line_8n + line_8o + line_8p
        + line_8q + line_8r + line_8t + line_8u + line_8v + line_8z
    )
    subtracted = abs(line_8a) + abs(line_8d) + abs(line_8s)
    total = additions - subtracted
    if total == 0:
        return no_value(evidence=[form_text, source])
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_2",
    type="money",
    mode="calculated",
    provides="total_other_income_subtractions",
)
def schedule_ca_total_other_income_subtractions(context):
    form_text = embedded("9 a Total other income.")
    form_text_2 = embedded("Add line 8a through line 8z")
    line_8b = field(context, "ca.source_documents.2025_540_ca.page_2.field_4", type="money", blank="zero")
    line_8c = field(context, "ca.source_documents.2025_540_ca.page_2.field_6", type="money", blank="zero")
    line_8f = field(context, "ca.source_documents.2025_540_ca.page_2.field_13", type="money", blank="zero")
    line_8n = field(context, "ca.source_documents.2025_540_ca.page_2.field_23", type="money", blank="zero")
    line_8o = field(context, "ca.source_documents.2025_540_ca.page_2.field_25", type="money", blank="zero")
    line_8p = field(context, "ca.source_documents.2025_540_ca.page_2.field_27", type="money", blank="zero")
    line_8v = field(context, "ca.source_documents.2025_540_ca.page_2.field_35", type="money", blank="zero")
    line_8z = field(context, "ca.source_documents.2025_540_ca.page_2.field_39", type="money", blank="zero")
    total = line_8b + line_8c + line_8f + line_8n + line_8o + line_8p + line_8v + line_8z
    if total == 0:
        return no_value(evidence=[form_text, form_text_2])
    return value(total, evidence=[form_text, form_text_2])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_3",
    type="money",
    mode="calculated",
    provides="total_other_income_additions",
)
def schedule_ca_total_other_income_additions(context):
    form_text = embedded("9 a Total other income.")
    form_text_2 = embedded("Add line 8a through line 8z")
    line_8a = field(context, "ca.source_documents.2025_540_ca.page_2.field_2", type="money", blank="zero")
    line_8c = field(context, "ca.source_documents.2025_540_ca.page_2.field_7", type="money", blank="zero")
    line_8d = field(context, "ca.source_documents.2025_540_ca.page_2.field_9", type="money", blank="zero")
    line_8e = field(context, "ca.source_documents.2025_540_ca.page_2.field_11", type="money", blank="zero")
    line_8k = field(context, "ca.source_documents.2025_540_ca.page_2.field_19", type="money", blank="zero")
    line_8p = field(context, "ca.source_documents.2025_540_ca.page_2.field_28", type="money", blank="zero")
    line_8v = field(context, "ca.source_documents.2025_540_ca.page_2.field_36", type="money", blank="zero")
    line_8z = field(context, "ca.source_documents.2025_540_ca.page_2.field_40", type="money", blank="zero")
    total = line_8a + line_8c + line_8d + line_8e + line_8k + line_8p + line_8v + line_8z
    if total == 0:
        return no_value(evidence=[form_text, form_text_2])
    return value(total, evidence=[form_text, form_text_2])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_4",
    type="money",
    mode="calculated",
    provides="disaster_loss_deduction_subtractions",
)
def schedule_ca_disaster_loss_deduction_subtractions(context):
    form_text = embedded("b1 Disaster loss deduction from form FTB 3805V. 9b1")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0030",
        "If you have a California disaster loss carryover deduction and there is income in the\ncurrent taxable year, enter the total amount of disaster loss carryover deduction\nfrom your 2025 form FTB 3805V, Part III, line 2, column (f), as a positive number in\ncolumn B.",
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    total = dollars(0)
    used_1 = semantic_value(context, "prior_year_nol_amount_used_row_1", type="money", blank="zero")
    if used_1 != 0:
        type_1 = fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if type_1 in disaster_types:
            total = total + abs(used_1)
    used_2 = semantic_value(context, "prior_year_nol_amount_used_row_2", type="money", blank="zero")
    if used_2 != 0:
        type_2 = fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if type_2 in disaster_types:
            total = total + abs(used_2)
    used_3 = semantic_value(context, "prior_year_nol_amount_used_row_3", type="money", blank="zero")
    if used_3 != 0:
        type_3 = fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if type_3 in disaster_types:
            total = total + abs(used_3)
    used_4 = semantic_value(context, "prior_year_nol_amount_used_row_4", type="money", blank="zero")
    if used_4 != 0:
        type_4 = fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if type_4 in disaster_types:
            total = total + abs(used_4)
    if total == 0:
        return no_value(evidence=[form_text, source])
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_5",
    type="money",
    mode="calculated",
    provides="nol_deduction_ftb_3805v_subtractions",
)
def schedule_ca_nol_deduction_ftb_3805v_subtractions(context):
    form_text = embedded("b2 NOL deduction from form FTB 3805V 9b2")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0031",
        "If you have a California NOL carryover from prior\nyears, enter the total allowable California NOL carryover deduction for the current\nyear from form FTB 3805V, Part III, line 2, column (f), as a positive number in\ncolumn B.",
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    total = dollars(0)
    used_1 = semantic_value(context, "prior_year_nol_amount_used_row_1", type="money", blank="zero")
    if used_1 != 0:
        type_1 = fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if not (type_1 in disaster_types):
            total = total + abs(used_1)
    used_2 = semantic_value(context, "prior_year_nol_amount_used_row_2", type="money", blank="zero")
    if used_2 != 0:
        type_2 = fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if not (type_2 in disaster_types):
            total = total + abs(used_2)
    used_3 = semantic_value(context, "prior_year_nol_amount_used_row_3", type="money", blank="zero")
    if used_3 != 0:
        type_3 = fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if not (type_3 in disaster_types):
            total = total + abs(used_3)
    used_4 = semantic_value(context, "prior_year_nol_amount_used_row_4", type="money", blank="zero")
    if used_4 != 0:
        type_4 = fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL")
        if not (type_4 in disaster_types):
            total = total + abs(used_4)
    if total == 0:
        return no_value(evidence=[form_text, source])
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ca_nol_deduction_ftb_3805z_3807_3809_subtractions(context):
    amount = fact(
        context,
        "nol_deduction_ftb_3805z_3807_3809_subtractions",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 - Subtractions",
        description="Total NOL from form FTB 3805Z, FTB 3807, or FTB 3809, line 3b.",
    )
    return value(
        amount,
        evidence=[
            embedded("FTB 3807, or FTB 3809 9b3"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0032",
                "Enter in column B the total NOL ﬁgured on the following forms:",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_7",
    type="money",
    mode="calculated",
    provides="total_income_federal",
)
def schedule_ca_total_income_federal(context):
    form_text = embedded("10 Total. Add Section A, line 1z through line 7a,")
    form_text_2 = embedded("and Section B, line 1 through line 7, and line 9a")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0008",
        "Combine the amounts in Section A, line 1z through line 7a, and Section B, line 1\nthrough line 7 and line 9a.",
    )
    line_1z = field(context, "ca.source_documents.2025_540_ca.page_1.field_29", type="money", blank="zero")
    line_2b = field(context, "ca.source_documents.2025_540_ca.page_1.field_33", type="money", blank="zero")
    line_3b = field(context, "ca.source_documents.2025_540_ca.page_1.field_37", type="money", blank="zero")
    line_4b = field(context, "ca.source_documents.2025_540_ca.page_1.field_41", type="money", blank="zero")
    line_5b = field(context, "ca.source_documents.2025_540_ca.page_1.field_45", type="money", blank="zero")
    line_6b = field(context, "ca.source_documents.2025_540_ca.page_1.field_49", type="money", blank="zero")
    line_7a = field(context, "ca.source_documents.2025_540_ca.page_1.field_51", type="money", blank="zero")
    b_line_1 = field(context, "ca.source_documents.2025_540_ca.page_1.field_54", type="money", blank="zero")
    b_line_2a = field(context, "ca.source_documents.2025_540_ca.page_1.field_56", type="money", blank="zero")
    b_line_3 = field(context, "ca.source_documents.2025_540_ca.page_1.field_59", type="money", blank="zero")
    b_line_4 = field(context, "ca.source_documents.2025_540_ca.page_1.field_62", type="money", blank="zero")
    b_line_5 = field(context, "ca.source_documents.2025_540_ca.page_1.field_65", type="money", blank="zero")
    b_line_6 = field(context, "ca.source_documents.2025_540_ca.page_1.field_68", type="money", blank="zero")
    b_line_7 = field(context, "ca.source_documents.2025_540_ca.page_1.field_71", type="money", blank="zero")
    b_line_9a = field(context, "ca.source_documents.2025_540_ca.page_3.field_1", type="money", blank="zero")
    total = (
        line_1z + line_2b + line_3b + line_4b + line_5b + line_6b + line_7a
        + b_line_1 + b_line_2a + b_line_3 + b_line_4 + b_line_5 + b_line_6
        + b_line_7 + b_line_9a
    )
    if total == 0:
        return no_value(evidence=[form_text, form_text_2, source])
    return value(total, evidence=[form_text, form_text_2, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_8",
    type="money",
    mode="calculated",
    provides="total_income_subtractions",
)
def schedule_ca_total_income_subtractions(context):
    form_text = embedded("line 9a, and line 9b1 through line 9b3 in column B")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0033",
        "Add Section A, line 1z through line 7a, and Section B, line 1 through line 7, line 9a\nand line 9b1 through line 9b3 in column B.",
    )
    line_1z = field(context, "ca.source_documents.2025_540_ca.page_1.field_30", type="money", blank="zero")
    line_2b = field(context, "ca.source_documents.2025_540_ca.page_1.field_34", type="money", blank="zero")
    line_3b = field(context, "ca.source_documents.2025_540_ca.page_1.field_38", type="money", blank="zero")
    line_4b = field(context, "ca.source_documents.2025_540_ca.page_1.field_42", type="money", blank="zero")
    line_5b = field(context, "ca.source_documents.2025_540_ca.page_1.field_46", type="money", blank="zero")
    line_6b = field(context, "ca.source_documents.2025_540_ca.page_1.field_50", type="money", blank="zero")
    line_7a = field(context, "ca.source_documents.2025_540_ca.page_1.field_52", type="money", blank="zero")
    b_line_1 = field(context, "ca.source_documents.2025_540_ca.page_1.field_55", type="money", blank="zero")
    b_line_3 = field(context, "ca.source_documents.2025_540_ca.page_1.field_60", type="money", blank="zero")
    b_line_4 = field(context, "ca.source_documents.2025_540_ca.page_1.field_63", type="money", blank="zero")
    b_line_5 = field(context, "ca.source_documents.2025_540_ca.page_1.field_66", type="money", blank="zero")
    b_line_6 = field(context, "ca.source_documents.2025_540_ca.page_1.field_69", type="money", blank="zero")
    b_line_7 = field(context, "ca.source_documents.2025_540_ca.page_1.field_72", type="money", blank="zero")
    b_line_9a = field(context, "ca.source_documents.2025_540_ca.page_3.field_2", type="money", blank="zero")
    b_line_9b1 = field(context, "ca.source_documents.2025_540_ca.page_3.field_4", type="money", blank="zero")
    b_line_9b2 = field(context, "ca.source_documents.2025_540_ca.page_3.field_5", type="money", blank="zero")
    b_line_9b3 = field(context, "ca.source_documents.2025_540_ca.page_3.field_6", type="money", blank="zero")
    total = (
        line_1z + line_2b + line_3b + line_4b + line_5b + line_6b + line_7a
        + b_line_1 + b_line_3 + b_line_4 + b_line_5 + b_line_6 + b_line_7
        + b_line_9a + b_line_9b1 + b_line_9b2 + b_line_9b3
    )
    if total == 0:
        return no_value(evidence=[form_text, source])
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_9",
    type="money",
    mode="calculated",
    provides="total_income_additions",
)
def schedule_ca_total_income_additions(context):
    form_text = embedded("in column A and column C. Add Section A, line 1z")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0033",
        "Add Section A, line 1z through line 7a,\nand Section B, line 1 through line 7, and line 9a in column C.",
    )
    line_1z = field(context, "ca.source_documents.2025_540_ca.page_1.field_31", type="money", blank="zero")
    line_2b = field(context, "ca.source_documents.2025_540_ca.page_1.field_35", type="money", blank="zero")
    line_3b = field(context, "ca.source_documents.2025_540_ca.page_1.field_39", type="money", blank="zero")
    line_4b = field(context, "ca.source_documents.2025_540_ca.page_1.field_43", type="money", blank="zero")
    line_5b = field(context, "ca.source_documents.2025_540_ca.page_1.field_47", type="money", blank="zero")
    line_7a = field(context, "ca.source_documents.2025_540_ca.page_1.field_53", type="money", blank="zero")
    b_line_2a = field(context, "ca.source_documents.2025_540_ca.page_1.field_57", type="money", blank="zero")
    b_line_3 = field(context, "ca.source_documents.2025_540_ca.page_1.field_61", type="money", blank="zero")
    b_line_4 = field(context, "ca.source_documents.2025_540_ca.page_1.field_64", type="money", blank="zero")
    b_line_5 = field(context, "ca.source_documents.2025_540_ca.page_1.field_67", type="money", blank="zero")
    b_line_6 = field(context, "ca.source_documents.2025_540_ca.page_1.field_70", type="money", blank="zero")
    b_line_9a = field(context, "ca.source_documents.2025_540_ca.page_3.field_3", type="money", blank="zero")
    total = (
        line_1z + line_2b + line_3b + line_4b + line_5b + line_7a
        + b_line_2a + b_line_3 + b_line_4 + b_line_5 + b_line_6 + b_line_9a
    )
    if total == 0:
        return no_value(evidence=[form_text, source])
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_10",
    type="money",
    mode="user_entry",
)
def schedule_ca_educator_expenses_federal(context):
    amount = fact(
        context,
        "educator_expenses_federal",
        type="money",
        label="Educator expenses - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 11.",
    )
    return value(
        amount,
        evidence=[
            embedded("11 Educator expenses . . . . . . . . . . . . . . . . . . . . . . .11"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_11",
    type="money",
    mode="calculated",
    provides="educator_expenses_subtractions",
)
def schedule_ca_educator_expenses_subtractions(context):
    form_text = embedded("Line 11. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
        "Line 11 Educator Expenses – California law does not conform to federal law\nregarding educator expenses. Enter the amount from line 11, column A on line\n11, column B.",
    )
    line_11_a = field(context, "ca.source_documents.2025_540_ca.page_3.field_10", type="money")
    if line_11_a is None:
        return no_value(evidence=[form_text, source])
    if line_11_a == 0:
        return no_value(evidence=[form_text, source])
    return value(line_11_a, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_12",
    type="money",
    mode="user_entry",
)
def schedule_ca_certain_business_expenses_federal(context):
    amount = fact(
        context,
        "certain_business_expenses_reservists_performing_artists_fee_basis_government_officials_federal",
        type="money",
        label="Certain business expenses of reservists, performing artists, and fee-basis government officials - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 12.",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Certain business expenses of reservists, performing"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_13",
    type="money",
    mode="user_entry",
)
def schedule_ca_certain_business_expenses_subtractions(context):
    amount = fact(
        context,
        "certain_business_expenses_reservists_performing_artists_fee_basis_government_officials_subtractions",
        type="money",
        label="Certain business expenses of reservists, performing artists, and fee-basis government officials - Subtractions",
        description="Depreciation adjustment for unreimbursed employee business expenses on federal Form 2106 (see FTB Pub. 1001).",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Certain business expenses of reservists, performing"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "If claiming a depreciation deduction as an\nunreimbursed employee business expense on federal Form 2106, Employee\nBusiness Expenses, you may have an adjustment in column B or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ca_certain_business_expenses_additions(context):
    amount = fact(
        context,
        "certain_business_expenses_reservists_performing_artists_fee_basis_government_officials_additions",
        type="money",
        label="Certain business expenses of reservists, performing artists, and fee-basis government officials - Additions",
        description="Depreciation adjustment for unreimbursed employee business expenses on federal Form 2106 (see FTB Pub. 1001).",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Certain business expenses of reservists, performing"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "If claiming a depreciation deduction as an\nunreimbursed employee business expense on federal Form 2106, Employee\nBusiness Expenses, you may have an adjustment in column B or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ca_health_savings_account_deduction_federal(context):
    amount = fact(
        context,
        "health_savings_account_deduction_federal",
        type="money",
        label="Health savings account deduction - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 13.",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Health savings account deduction . . . . . . . . . . .13"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_16",
    type="money",
    mode="calculated",
    provides="health_savings_account_deduction_subtractions",
)
def schedule_ca_health_savings_account_deduction_subtractions(context):
    form_text = embedded("Line 13. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
        "California law does not conform. Enter\nthe amount from line 13, column A, on line 13, column B.",
    )
    line_13_a = field(context, "ca.source_documents.2025_540_ca.page_3.field_15", type="money")
    if line_13_a is None:
        return no_value(evidence=[form_text, source])
    if line_13_a == 0:
        return no_value(evidence=[form_text, source])
    return value(line_13_a, evidence=[form_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_moving_expenses_federal(context):
    amount = fact(
        context,
        "moving_expenses_federal",
        type="money",
        label="Moving expenses. Attach form FTB 3913. See instructions - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 14.",
    )
    return value(
        amount,
        evidence=[
            embedded("14 Moving expenses. Attach form FTB 3913."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_18",
    type="money",
    mode="calculated",
    provides="moving_expenses_additions",
)
def schedule_ca_moving_expenses_additions(context):
    form_text = embedded("Line 14. Column C. Additions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
        'If you are a non-military taxpayer and checked the "Yes" box on line 5 of form\nFTB 3913, enter the amount from form FTB 3913, line 5 on Schedule CA (540),\nPart I, line 14, column C.',
    )
    deduction = semantic_value(context, "moving_expense.deduction", type="money")
    if deduction is None or deduction == 0:
        return no_value(evidence=[form_text, source])
    is_military = choice(
        context,
        "taxpayer.is_military_member",
        label="Are you a military member?",
        options={"no": "No", "yes": "Yes"},
    )
    if is_military == "yes":
        return no_value(evidence=[form_text, source])
    return value(deduction, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_19",
    type="money",
    mode="user_entry",
)
def schedule_ca_deductible_part_of_self_employment_tax_federal(context):
    amount = fact(
        context,
        "deductible_part_of_self_employment_tax_federal",
        type="money",
        label="Deductible part of self-employment tax. See instructions. - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 15.",
    )
    return value(
        amount,
        evidence=[
            embedded("15 Deductible part of self-employment tax."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_20",
    type="money",
    mode="user_entry",
)
def schedule_ca_deductible_part_of_self_employment_tax_subtractions(context):
    amount = fact(
        context,
        "deductible_part_of_self_employment_tax_subtractions",
        type="money",
        label="Deductible part of self-employment tax. See instructions. - Subtractions",
        description="Amount from line 15, column A, if classified as an independent contractor for federal purposes and as an employee for California purposes.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 15. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "Line 15 Deductible Part of Self-employment Tax – A taxpayer may be\nclassiﬁed as an independent contractor for federal purposes and as an\nemployee for California purposes. This deduction is not allowed to an\nemployee. If for California purposes, the taxpayer is classiﬁed as an employee,\nan adjustment is needed in column B. Enter the amount from line 15, column A,\non line 15, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_21",
    type="money",
    mode="user_entry",
)
def schedule_ca_self_employed_sep_simple_qualified_plans_federal(context):
    amount = fact(
        context,
        "self_employed_sep_simple_and_qualified_plans_federal",
        type="money",
        label="Self-employed SEP, SIMPLE, and qualified plans. - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 16.",
    )
    return value(
        amount,
        evidence=[
            embedded("16 Self-employed SEP, SIMPLE, and qualified plans."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_22",
    type="money",
    mode="user_entry",
)
def schedule_ca_self_employed_health_insurance_deduction_federal(context):
    amount = fact(
        context,
        "self_employed_health_insurance_deduction_federal",
        type="money",
        label="Self-employed health insurance deduction. See instructions. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("17 Self-employed health insurance deduction."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ca_self_employed_health_insurance_deduction_subtractions(context):
    amount = fact(
        context,
        "self_employed_health_insurance_deduction_subtractions",
        type="money",
        label="Self-employed health insurance deduction. See instructions. - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("17 Self-employed health insurance deduction."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "Line 17 Self-employed Health Insurance Deduction – A taxpayer may be\nclassiﬁed as an independent contractor for federal purposes and as an\nemployee for California purposes. This deduction is not allowed to an\nemployee. If for California purposes, the taxpayer is classiﬁed as an employee,\nan adjustment is needed in column B. Enter the amount from line 17, column A,\non line 17, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ca_penalty_on_early_withdrawal_of_savings_federal(context):
    amount = fact(
        context,
        "penalty_on_early_withdrawal_of_savings_federal",
        type="money",
        label="Penalty on early withdrawal of savings - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("18 Penalty on early withdrawal of savings"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_25",
    type="money",
    mode="user_entry",
)
def schedule_ca_alimony_paid_federal(context):
    amount = fact(
        context,
        "alimony_paid_federal",
        type="money",
        label="Alimony paid. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("19 a Alimony paid."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0010",
                "Enter on line 19a the same amount entered on your federal Schedule 1 (Form 1040),\nline 19a.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ca_alimony_paid_additions(context):
    amount = fact(
        context,
        "alimony_paid_additions",
        type="money",
        label="Alimony paid. - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("19 a Alimony paid."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "Line 19a Alimony Paid – If you paid alimony and did not deduct it on your\nfederal tax return and the divorce or separation agreement was executed after\nDecember 31, 2018, and on or before December 31, 2025, or executed on or\nbefore December 31, 2018, and modiﬁed after that date and on or before\nDecember 31, 2025 (if the modiﬁcation expressly provides that the\namendments apply), enter the alimony paid in column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_27",
    type="text",
    mode="user_entry",
)
def schedule_ca_alimony_paid_recipient_ssn(context):
    ssn = fact(
        context,
        "alimony_paid_recipient_ssn",
        type="text",
        label="Recipient’s: SSN",
    )
    return value(
        ssn,
        evidence=[
            embedded("b Recipient’s: SSN"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0010",
                "Enter on line 19b the social security number (SSN) or individual taxpayer\nidentiﬁcation number (ITIN) and last name of the person to whom you paid alimony.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_28",
    type="text",
    mode="user_entry",
)
def schedule_ca_alimony_paid_recipient_last_name(context):
    last_name = fact(
        context,
        "alimony_paid_recipient_last_name",
        type="text",
        label="Recipient’s: Last Name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last Name"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0010",
                "Enter on line 19b the social security number (SSN) or individual taxpayer\nidentiﬁcation number (ITIN) and last name of the person to whom you paid alimony.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_29",
    type="date",
    mode="user_entry",
)
def schedule_ca_alimony_paid_divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "alimony_paid_divorce_or_separation_agreement_date",
        type="date",
        label="Date of original divorce or separation agreement. See instr.",
    )
    return value(
        agreement_date,
        evidence=[
            embedded("c Date of original divorce or separation agreement."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0010",
                "On line 19c, enter the month and year of your original divorce or separation\nagreement that relates to this deduction for alimony paid.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_30",
    type="money",
    mode="user_entry",
)
def schedule_ca_ira_deduction_federal(context):
    amount = fact(
        context,
        "ira_deduction_federal",
        type="money",
        label="IRA deduction - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 20"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_31",
    type="money",
    mode="user_entry",
)
def schedule_ca_ira_deduction_subtractions(context):
    amount = fact(
        context,
        "ira_deduction_subtractions",
        type="money",
        label="IRA deduction - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 20"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "408 election – To take the election, the federal deduction is taken on line 20,\ncolumn A. The election for California will be on line 20, column B or C. Get FTB\nPub. 1005 for more information.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_32",
    type="money",
    mode="user_entry",
)
def schedule_ca_ira_deduction_additions(context):
    amount = fact(
        context,
        "ira_deduction_additions",
        type="money",
        label="IRA deduction - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction . . . . . . . . . . . . . . . . . . . . . . . . . . . 20"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
                "408 election – To take the election, the federal deduction is taken on line 20,\ncolumn A. The election for California will be on line 20, column B or C. Get FTB\nPub. 1005 for more information.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_33",
    type="money",
    mode="user_entry",
)
def schedule_ca_student_loan_interest_deduction_federal(context):
    amount = fact(
        context,
        "student_loan_interest_deduction_federal",
        type="money",
        label="Student loan interest deduction - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 21.",
    )
    return value(
        amount,
        evidence=[
            embedded("21 Student loan interest deduction. . . . . . . . . . . . . . 21"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_34",
    type="money",
    mode="calculated",
    provides="student_loan_interest_deduction_additions",
)
def schedule_ca_student_loan_interest_deduction_additions(context):
    form_text = embedded("Line 21. Column C. Additions.")
    form_line = embedded("21 Student loan interest deduction. . . . . . . . . . . . . . 21")
    instr_line_21 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0034",
        "Line 21 Student Loan Interest Deduction \u2013 California law conforms to federal\nlaw regarding student loan interest deduction except for a spouse/RDP of a\nnon-California domiciled military taxpayer residing in a community property\nstate. Use the Student Loan Interest Deduction Worksheet to compute the\namount to enter on line 21. For more information, get FTB Pub. 1032.",
    )
    ws_lines_1_to_5 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0035",
        "1. Enter the total amount from Schedule CA (540), line 21, column A. If the\namount on line 1 is zero, STOP. You are not allowed a deduction for\nCalifornia.\n2. Enter the total interest you paid in 2025 on quali\ufb01ed student loans but\nnot more than $2,500 here.\n3. Add federal Schedule 1 (Form 1040), line 21 (student loan interest\ndeduction) to federal Form 1040 or 1040-SR, line 11b (AGI). Enter the\nresult here.\n4. Enter the amount shown below for your \ufb01ling status.\nSingle, head of household, or qualifying surviving spouse/RDP \u2013\n$85,000\nMarried/RDP \ufb01ling jointly \u2013 $170,000\n5. Is the amount on line 3 more than the amount on line 4?\nNo. Skip line 5 and line 6, enter -0- on line 7, and go to line 8.\nYes. Subtract line 4 from line 3.",
    )
    ws_lines_6_to_9 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0035",
        "6. Divide line 5 by $15,000 ($30,000 if married/RDP \ufb01ling jointly). Enter the\nresult as a decimal (rounded to at least three places). If the result is 1.000\nor more, enter 1.000.\n7. Multiply line 2 by line 6.\n8. Student loan interest deduction. Subtract line 7 from line 2.\n9. Student loan interest adjustment. If line 1 is less than line 8, enter the\ndifference here and on Schedule CA (540), line 21, column C.",
    )

    line_1 = field(
        context,
        "ca.source_documents.2025_540_ca.page_3.field_33",
        type="money",
    )
    if line_1 is None or line_1 <= 0:
        return no_value(evidence=[form_text, form_line, instr_line_21, ws_lines_1_to_5])

    is_military_spouse_exception = fact(
        context,
        "spouse_of_non_ca_domiciled_military_in_community_property_state",
        type="boolean",
        label="Spouse/RDP of a non-California domiciled military taxpayer residing in a community property state",
        description="California conforms to federal law for the student loan interest deduction except for a spouse/RDP of a non-California domiciled military taxpayer residing in a community property state.",
    )
    if not is_military_spouse_exception:
        return no_value(evidence=[form_text, form_line, instr_line_21])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_filing_jointly":
        line_4 = dollars(170000)
        divisor = dollars(30000)
    elif status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        line_4 = dollars(85000)
        divisor = dollars(15000)
    else:
        return no_value(evidence=[form_text, form_line, instr_line_21, ws_lines_1_to_5])

    qualified_interest_paid = fact(
        context,
        "qualified_student_loan_interest_paid",
        type="money",
        label="Total interest paid in 2025 on qualified student loans",
        description="Total interest you paid in 2025 on qualified student loans for the Student Loan Interest Deduction Worksheet, line 2.",
    )
    if qualified_interest_paid is None or qualified_interest_paid <= 0:
        return no_value(evidence=[form_text, form_line, instr_line_21, ws_lines_1_to_5])
    line_2 = min(qualified_interest_paid, dollars(2500))

    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540_ca.page_4.field_32",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[form_text, form_line, instr_line_21, ws_lines_1_to_5])

    line_3 = line_1 + federal_agi
    if line_3 > line_4:
        line_5 = line_3 - line_4
        line_6 = min(round_rate(line_5 / divisor, 3), 1)
        line_7 = round_dollars(line_2 * line_6)
    else:
        line_7 = dollars(0)

    line_8 = line_2 - line_7
    if line_1 < line_8:
        return value(
            line_8 - line_1,
            evidence=[
                form_text,
                form_line,
                instr_line_21,
                ws_lines_1_to_5,
                ws_lines_6_to_9,
            ],
        )
    return no_value(
        evidence=[
            form_text,
            form_line,
            instr_line_21,
            ws_lines_1_to_5,
            ws_lines_6_to_9,
        ]
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_35",
    type="text",
    mode="informational",
)
def schedule_ca_reserved_line_22(context):
    return None


@field_rule(
    target="ca.source_documents.2025_540_ca.page_3.field_36",
    type="money",
    mode="user_entry",
)
def schedule_ca_archer_msa_deduction_federal(context):
    amount = fact(
        context,
        "archer_msa_deduction_federal",
        type="money",
        label="Archer MSA deduction - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("23 Archer MSA deduction. . . . . . . . . . . . . . . . . . . . . 23"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_1",
    type="money",
    mode="user_entry",
)
def schedule_ca_jury_duty_pay_adjustment_federal(context):
    amount = fact(
        context,
        "jury_duty_pay_adjustment_federal",
        type="money",
        label="Jury duty pay - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24a.",
    )
    return value(
        amount,
        evidence=[
            embedded("a Jury duty pay . . . . . . . . . . . . . . . . . . . . . . . . . . . .24a"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_2",
    type="money",
    mode="user_entry",
)
def schedule_ca_deductible_expenses_rental_personal_property_federal(context):
    amount = fact(
        context,
        "deductible_expenses_rental_personal_property_federal",
        type="money",
        label="Deductible expenses related to income reported on line 8l from the rental of personal property engaged in for profit - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24b.",
    )
    return value(
        amount,
        evidence=[
            embedded("b Deductible expenses related to income reported"),
            embedded("engaged in for profit. . . . . . . . . . . . . . . . . . . . . . .24b"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_3",
    type="money",
    mode="user_entry",
)
def schedule_ca_deductible_expenses_rental_personal_property_subtractions(context):
    amount = fact(
        context,
        "deductible_expenses_rental_personal_property_subtractions",
        type="money",
        label="Deductible expenses related to income reported on line 8l from the rental of personal property engaged in for profit - Subtractions",
        description="Difference between federal and California deductible expenses for rental of personal property engaged in for profit, if the California amount is less than the federal amount.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24b. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "b. Deductible expenses related to income reported on line 8l from the rental\nof personal property engaged in for pro\ufb01t \u2013 Generally, California law\nconforms with federal law and no adjustment is needed. However, if\ndifferences exist, enter the difference between the federal and California\namount in column B or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_4",
    type="money",
    mode="user_entry",
)
def schedule_ca_deductible_expenses_rental_personal_property_additions(context):
    amount = fact(
        context,
        "deductible_expenses_rental_personal_property_additions",
        type="money",
        label="Deductible expenses related to income reported on line 8l from the rental of personal property engaged in for profit - Additions",
        description="Difference between federal and California deductible expenses for rental of personal property engaged in for profit, if the California amount is more than the federal amount.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24b. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "b. Deductible expenses related to income reported on line 8l from the rental\nof personal property engaged in for pro\ufb01t \u2013 Generally, California law\nconforms with federal law and no adjustment is needed. However, if\ndifferences exist, enter the difference between the federal and California\namount in column B or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_5",
    type="money",
    mode="user_entry",
)
def schedule_ca_nontaxable_olympic_paralympic_medals_usoc_prize_money_federal(context):
    amount = fact(
        context,
        "nontaxable_olympic_paralympic_medals_usoc_prize_money_federal",
        type="money",
        label="Nontaxable amount of the value of Olympic and Paralympic medals and USOC prize money reported on line 8m - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24c.",
    )
    return value(
        amount,
        evidence=[
            embedded("c Nontaxable amount of the value of Olympic and"),
            embedded("reported on line 8m . . . . . . . . . . . . . . . . . . . . . . .24c"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_6",
    type="text",
    mode="informational",
)
def schedule_ca_nontaxable_olympic_paralympic_medals_usoc_prize_money_subtractions(context):
    return None


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_7",
    type="money",
    mode="user_entry",
)
def schedule_ca_reforestation_amortization_and_expenses_federal(context):
    amount = fact(
        context,
        "reforestation_amortization_and_expenses_federal",
        type="money",
        label="Reforestation amortization and expenses - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24d.",
    )
    return value(
        amount,
        evidence=[
            embedded("d Reforestation amortization and expenses. . . . . . .24d"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_8",
    type="money",
    mode="user_entry",
)
def schedule_ca_reforestation_amortization_and_expenses_subtractions(context):
    amount = fact(
        context,
        "reforestation_amortization_and_expenses_subtractions",
        type="money",
        label="Reforestation amortization and expenses - Subtractions",
        description="Amount from column A that is for non-California qualified timber property.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24d. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "d. Reforestation amortization and expenses \u2013 California law allows a\ndeduction for reforestation amortization and expenses with respect to\nquali\ufb01ed timber property located in California. Enter the amount from column\nA that is for non-California quali\ufb01ed timber property in column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_9",
    type="money",
    mode="user_entry",
)
def schedule_ca_repayment_supplemental_unemployment_benefits_trade_act_federal(context):
    amount = fact(
        context,
        "repayment_supplemental_unemployment_benefits_trade_act_federal",
        type="money",
        label="Repayment of supplemental unemployment benefits under the federal Trade Act of 1974 - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24e.",
    )
    return value(
        amount,
        evidence=[
            embedded("e Repayment of supplemental unemployment"),
            embedded("benefits under the federal Trade Act of 1974 . . . .24e"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_10",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_irc_501c18d_pension_plans_federal(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501_c_18_d_pension_plans_federal",
        type="money",
        label="Contributions to IRC Section 501(c)(18)(D) pension plans - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24f.",
    )
    return value(
        amount,
        evidence=[
            embedded("f Contributions to IRC Section 501(c)(18)(D)"),
            embedded("pension plans . . . . . . . . . . . . . . . . . . . . . . . . . . . .24f"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_11",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_irc_501c18d_pension_plans_subtractions(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501_c_18_d_pension_plans_subtractions",
        type="money",
        label="Contributions to IRC Section 501(c)(18)(D) pension plans - Subtractions",
        description="California subtraction adjustment for contributions to IRC Section 501(c)(18)(D) pension plans (see FTB Pub. 1005).",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24f. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "f. Contributions to IRC Section 501(c)(18)(D) pension plans \u2013 If the\ncontribution amount for California is different than the federal amount, you\nwill need to make an adjustment in column B or column C. For more\ninformation, get FTB Pub. 1005.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_12",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_irc_501c18d_pension_plans_additions(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501_c_18_d_pension_plans_additions",
        type="money",
        label="Contributions to IRC Section 501(c)(18)(D) pension plans - Additions",
        description="California addition adjustment for contributions to IRC Section 501(c)(18)(D) pension plans (see FTB Pub. 1005).",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24f. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "f. Contributions to IRC Section 501(c)(18)(D) pension plans \u2013 If the\ncontribution amount for California is different than the federal amount, you\nwill need to make an adjustment in column B or column C. For more\ninformation, get FTB Pub. 1005.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_13",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_chaplains_irc_403b_plans_federal(context):
    amount = fact(
        context,
        "contributions_by_certain_chaplains_to_irc_section_403_b_plans_federal",
        type="money",
        label="Contributions by certain chaplains to IRC Section 403(b) plans - Federal Amounts",
        description="Amount from federal Schedule 1 (Form 1040), line 24g.",
    )
    return value(
        amount,
        evidence=[
            embedded("g Contributions by certain chaplains to"),
            embedded("IRC Section 403(b) plans . . . . . . . . . . . . . . . . . . .24g"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_chaplains_irc_403b_plans_subtractions(context):
    amount = fact(
        context,
        "contributions_by_certain_chaplains_to_irc_section_403_b_plans_subtractions",
        type="money",
        label="Contributions by certain chaplains to IRC Section 403(b) plans - Subtractions",
        description="California subtraction adjustment for contributions by certain chaplains to IRC Section 403(b) plans (see FTB Pub. 1005).",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24 g. Column B. Subtractions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "g. Contributions by certain chaplains to IRC Section 403(b) plans \u2013 If the\ncontribution amount for California is different than the federal amount, you\nwill need to make an adjustment in column B or column C. For more\ninformation, get FTB Pub. 1005.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ca_contributions_chaplains_irc_403b_plans_additions(context):
    amount = fact(
        context,
        "contributions_by_certain_chaplains_to_irc_section_403_b_plans_additions",
        type="money",
        label="Contributions by certain chaplains to IRC Section 403(b) plans - Additions",
        description="California addition adjustment for contributions by certain chaplains to IRC Section 403(b) plans (see FTB Pub. 1005).",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 24 g. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
                "g. Contributions by certain chaplains to IRC Section 403(b) plans \u2013 If the\ncontribution amount for California is different than the federal amount, you\nwill need to make an adjustment in column B or column C. For more\ninformation, get FTB Pub. 1005.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_16",
    type="money",
    mode="user_entry",
)
def schedule_ca_attorney_fees_discrimination_claims_federal(context):
    amount = fact(
        context,
        "attorney_fees_and_court_costs_unlawful_discrimination_claims_federal",
        type="money",
        label="Attorney fees and court costs for actions involving certain unlawful discrimination claims - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("h Attorney fees and court costs for actions involving"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_attorney_fees_irs_award_federal(context):
    amount = fact(
        context,
        "attorney_fees_and_court_costs_irs_award_federal",
        type="money",
        label="Attorney fees and court costs paid in connection with an IRS whistleblower award - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("i Attorney fees and court costs you paid in connection"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_18",
    type="money",
    mode="calculated",
    provides="attorney_fees_and_court_costs_irs_award_subtractions",
)
def schedule_ca_attorney_fees_irs_award_subtractions(context):
    form_text = embedded("Line 24i. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "California law does not conform to federal law regarding the\ndeduction of these attorney fees and court costs. Enter the amount from\ncolumn A in column B.",
    )
    line_24i_a = field(context, "ca.source_documents.2025_540_ca.page_4.field_17", type="money")
    if line_24i_a is None:
        return no_value(evidence=[form_text, source])
    if line_24i_a == 0:
        return no_value(evidence=[form_text, source])
    return value(line_24i_a, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_19",
    type="money",
    mode="user_entry",
)
def schedule_ca_housing_deduction_form_2555_federal(context):
    amount = fact(
        context,
        "housing_deduction_form_2555_federal",
        type="money",
        label="Housing deduction from federal Form 2555 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("j Housing deduction from federal Form 2555 . . . . .24j"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_20",
    type="money",
    mode="calculated",
    provides="housing_deduction_form_2555_subtractions",
)
def schedule_ca_housing_deduction_form_2555_subtractions(context):
    form_text = embedded("Line 24j. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "j. Housing deduction from federal Form 2555 – If you claimed the foreign\nhousing deduction for federal purposes, enter the amount from column A in\ncolumn B.",
    )
    line_24j_a = field(context, "ca.source_documents.2025_540_ca.page_4.field_19", type="money")
    if line_24j_a is None:
        return no_value(evidence=[form_text, source])
    if line_24j_a == 0:
        return no_value(evidence=[form_text, source])
    return value(line_24j_a, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_21",
    type="money",
    mode="user_entry",
)
def schedule_ca_excess_deductions_irc_67e_federal(context):
    amount = fact(
        context,
        "excess_deductions_irc_section_67_e_expenses_federal",
        type="money",
        label="Excess deductions of IRC Section 67(e) expenses from federal Schedule K-1 (Form 1041) - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("k Excess deductions of IRC Section 67(e) expenses"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_22",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_adjustments_type(context):
    adj_type = fact(
        context,
        "other_adjustments_type",
        type="text",
        label="Other adjustments. List type and amount. - Type",
    )
    return value(adj_type, evidence=[embedded("z Other adjustments. List type and amount.")])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_adjustments_federal(context):
    amount = fact(
        context,
        "other_adjustments_federal",
        type="money",
        label="Other adjustments. List type and amount. - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("z Other adjustments. List type and amount."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
                "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_adjustments_subtractions(context):
    amount = fact(
        context,
        "other_adjustments_subtractions",
        type="money",
        label="Other adjustments. List type and amount. - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("z Other adjustments. List type and amount."),
            embedded("Line 24z. Column B. Subtractions."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_25",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_adjustments_additions(context):
    amount = fact(
        context,
        "other_adjustments_additions",
        type="money",
        label="Other adjustments. List type and amount. - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("z Other adjustments. List type and amount."),
            embedded("Line 24z. Column C. Additions."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_26",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_federal",
)
def schedule_ca_total_other_adjustments_federal(context):
    form_text_1 = embedded("25 Total other adjustments. Add line 24a through")
    form_text_2 = embedded("line 24z . . .. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .25")
    col_label = embedded("Line 25. Total other adjustments. Add line 24a through line 24z. Column A. Federal Amounts.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0009",
        "Enter the same amounts entered on your federal Schedule 1 (Form 1040), line 11\nthrough line 18 and line 20 through line 25.",
    )
    line_24a = field(context, "ca.source_documents.2025_540_ca.page_4.field_1", type="money", blank="zero")
    line_24b = field(context, "ca.source_documents.2025_540_ca.page_4.field_2", type="money", blank="zero")
    line_24c = field(context, "ca.source_documents.2025_540_ca.page_4.field_5", type="money", blank="zero")
    line_24d = field(context, "ca.source_documents.2025_540_ca.page_4.field_7", type="money", blank="zero")
    line_24e = field(context, "ca.source_documents.2025_540_ca.page_4.field_9", type="money", blank="zero")
    line_24f = field(context, "ca.source_documents.2025_540_ca.page_4.field_10", type="money", blank="zero")
    line_24g = field(context, "ca.source_documents.2025_540_ca.page_4.field_13", type="money", blank="zero")
    line_24h = field(context, "ca.source_documents.2025_540_ca.page_4.field_16", type="money", blank="zero")
    line_24i = field(context, "ca.source_documents.2025_540_ca.page_4.field_17", type="money", blank="zero")
    line_24j = field(context, "ca.source_documents.2025_540_ca.page_4.field_19", type="money", blank="zero")
    line_24k = field(context, "ca.source_documents.2025_540_ca.page_4.field_21", type="money", blank="zero")
    line_24z = field(context, "ca.source_documents.2025_540_ca.page_4.field_23", type="money", blank="zero")
    total = (
        line_24a
        + line_24b
        + line_24c
        + line_24d
        + line_24e
        + line_24f
        + line_24g
        + line_24h
        + line_24i
        + line_24j
        + line_24k
        + line_24z
    )
    if total == 0:
        return no_value(evidence=[form_text_1, form_text_2, col_label, source])
    return value(total, evidence=[form_text_1, form_text_2, col_label, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_27",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_subtractions",
)
def schedule_ca_total_other_adjustments_subtractions(context):
    form_text_1 = embedded("25 Total other adjustments. Add line 24a through")
    form_text_2 = embedded("line 24z . . .. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .25")
    col_label = embedded("Line 25. Column B. Subtractions.")
    line_24c_note = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "California law conforms to the federal law and no adjustment is needed. Leave\ncolumn B blank.",
    )
    line_24b = field(context, "ca.source_documents.2025_540_ca.page_4.field_3", type="money", blank="zero")
    line_24d = field(context, "ca.source_documents.2025_540_ca.page_4.field_8", type="money", blank="zero")
    line_24f = field(context, "ca.source_documents.2025_540_ca.page_4.field_11", type="money", blank="zero")
    line_24g = field(context, "ca.source_documents.2025_540_ca.page_4.field_14", type="money", blank="zero")
    line_24i = field(context, "ca.source_documents.2025_540_ca.page_4.field_18", type="money", blank="zero")
    line_24j = field(context, "ca.source_documents.2025_540_ca.page_4.field_20", type="money", blank="zero")
    line_24z = field(context, "ca.source_documents.2025_540_ca.page_4.field_24", type="money", blank="zero")
    total = (
        line_24b
        + line_24d
        + line_24f
        + line_24g
        + line_24i
        + line_24j
        + line_24z
    )
    if total == 0:
        return no_value(evidence=[form_text_1, form_text_2, col_label, line_24c_note])
    return value(total, evidence=[form_text_1, form_text_2, col_label, line_24c_note])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_28",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_additions",
)
def schedule_ca_total_other_adjustments_additions(context):
    form_text_1 = embedded("25 Total other adjustments. Add line 24a through")
    form_text_2 = embedded("line 24z . . .. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .25")
    col_label = embedded("Line 25. Column C. Additions.")
    line_24b = field(context, "ca.source_documents.2025_540_ca.page_4.field_4", type="money", blank="zero")
    line_24f = field(context, "ca.source_documents.2025_540_ca.page_4.field_12", type="money", blank="zero")
    line_24g = field(context, "ca.source_documents.2025_540_ca.page_4.field_15", type="money", blank="zero")
    line_24z = field(context, "ca.source_documents.2025_540_ca.page_4.field_25", type="money", blank="zero")
    total = line_24b + line_24f + line_24g + line_24z
    if total == 0:
        return no_value(evidence=[form_text_1, form_text_2, col_label])
    return value(total, evidence=[form_text_1, form_text_2, col_label])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_29",
    type="money",
    mode="calculated",
    provides="total_adjustments_to_income_federal",
)
def schedule_ca_total_adjustments_to_income_federal(context):
    form_text = embedded("26 Add line 11 through line 23 and line 25 in")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0011",
        "Add line 11 through line 23 and line 25.",
    )
    line_11 = field(context, "ca.source_documents.2025_540_ca.page_3.field_10", type="money", blank="zero")
    line_12 = field(context, "ca.source_documents.2025_540_ca.page_3.field_12", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_540_ca.page_3.field_15", type="money", blank="zero")
    line_14 = field(context, "ca.source_documents.2025_540_ca.page_3.field_17", type="money", blank="zero")
    line_15 = field(context, "ca.source_documents.2025_540_ca.page_3.field_19", type="money", blank="zero")
    line_16 = field(context, "ca.source_documents.2025_540_ca.page_3.field_21", type="money", blank="zero")
    line_17 = field(context, "ca.source_documents.2025_540_ca.page_3.field_22", type="money", blank="zero")
    line_18 = field(context, "ca.source_documents.2025_540_ca.page_3.field_24", type="money", blank="zero")
    line_19a = field(context, "ca.source_documents.2025_540_ca.page_3.field_25", type="money", blank="zero")
    line_20 = field(context, "ca.source_documents.2025_540_ca.page_3.field_30", type="money", blank="zero")
    line_21 = field(context, "ca.source_documents.2025_540_ca.page_3.field_33", type="money", blank="zero")
    line_23 = field(context, "ca.source_documents.2025_540_ca.page_3.field_36", type="money", blank="zero")
    line_25 = field(context, "ca.source_documents.2025_540_ca.page_4.field_26", type="money", blank="zero")

    total = (
        line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
        + line_17
        + line_18
        + line_19a
        + line_20
        + line_21
        + line_23
        + line_25
    )
    if total == 0:
        return no_value(evidence=[form_text, instr])
    return value(total, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_30",
    type="money",
    mode="calculated",
    provides="total_adjustments_to_income_subtractions",
)
def schedule_ca_total_adjustments_to_income_subtractions(context):
    form_text = embedded("26 Add line 11 through line 23 and line 25 in")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "Line 26 – Add line 11 through line 23 and line 25 in column B and column C.",
    )
    line_11 = field(context, "ca.source_documents.2025_540_ca.page_3.field_11", type="money", blank="zero")
    line_12 = field(context, "ca.source_documents.2025_540_ca.page_3.field_13", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_540_ca.page_3.field_16", type="money", blank="zero")
    line_15 = field(context, "ca.source_documents.2025_540_ca.page_3.field_20", type="money", blank="zero")
    line_17 = field(context, "ca.source_documents.2025_540_ca.page_3.field_23", type="money", blank="zero")
    line_20 = field(context, "ca.source_documents.2025_540_ca.page_3.field_31", type="money", blank="zero")
    line_25 = field(context, "ca.source_documents.2025_540_ca.page_4.field_27", type="money", blank="zero")

    total = (
        line_11
        + line_12
        + line_13
        + line_15
        + line_17
        + line_20
        + line_25
    )
    if total == 0:
        return no_value(evidence=[form_text, instr])
    return value(total, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_31",
    type="money",
    mode="calculated",
    provides="total_adjustments_to_income_additions",
)
def schedule_ca_total_adjustments_to_income_additions(context):
    form_text = embedded("26 Add line 11 through line 23 and line 25 in")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "Line 26 – Add line 11 through line 23 and line 25 in column B and column C.",
    )
    line_12 = field(context, "ca.source_documents.2025_540_ca.page_3.field_14", type="money", blank="zero")
    line_14 = field(context, "ca.source_documents.2025_540_ca.page_3.field_18", type="money", blank="zero")
    line_19a = field(context, "ca.source_documents.2025_540_ca.page_3.field_26", type="money", blank="zero")
    line_20 = field(context, "ca.source_documents.2025_540_ca.page_3.field_32", type="money", blank="zero")
    line_21 = field(context, "ca.source_documents.2025_540_ca.page_3.field_34", type="money", blank="zero")
    line_25 = field(context, "ca.source_documents.2025_540_ca.page_4.field_28", type="money", blank="zero")

    total = (
        line_12
        + line_14
        + line_19a
        + line_20
        + line_21
        + line_25
    )
    if total == 0:
        return no_value(evidence=[form_text, instr])
    return value(total, evidence=[form_text, instr])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_32",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_federal",
)
def schedule_ca_adjusted_gross_income_federal(context):
    form_text = embedded("columns A, B, and C. See instructions . . . . . . . . . . .27")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0012",
        "Subtract line 26 from line 10.",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_3.field_7",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_4.field_29",
        type="money",
        blank="zero",
    )
    raw_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_3.field_7",
        type="money",
    )
    raw_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_4.field_29",
        type="money",
    )
    if raw_10 is None and raw_26 is None:
        return no_value(evidence=[form_text, instr])
    return value(line_10 - line_26, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_33",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_subtractions",
)
def schedule_ca_adjusted_gross_income_subtractions(context):
    form_text = embedded("columns A, B, and C. See instructions . . . . . . . . . . .27")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "Subtract line 26 from line 10 in column B and column C.",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_4.field_30",
        type="money",
        blank="zero",
    )
    diff = line_10 - line_26
    if diff == 0:
        return no_value(evidence=[form_text, instr])
    return value(diff, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_4.field_34",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_additions",
)
def schedule_ca_adjusted_gross_income_additions(context):
    form_text = embedded("columns A, B, and C. See instructions . . . . . . . . . . .27")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036",
        "Subtract line 26 from line 10 in column B and column C.",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_4.field_31",
        type="money",
        blank="zero",
    )
    diff = line_10 - line_26
    if diff == 0:
        return no_value(evidence=[form_text, instr])
    return value(diff, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_1",
    type="boolean",
    mode="user_entry",
)
def schedule_ca_did_not_itemize_federal_itemize_california(context):
    did_not_itemize = fact(
        context,
        "did_not_itemize_federal_itemize_california",
        type="boolean",
        label="Check the box if you did NOT itemize for federal but will itemize for California",
    )
    return value(
        did_not_itemize,
        evidence=[
            embedded(
                "Check the box if you did NOT itemize for federal but will itemize for California"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_2",
    type="money",
    mode="user_entry",
)
def schedule_ca_medical_and_dental_expenses(context):
    amount = fact(
        context,
        "medical_and_dental_expenses",
        type="money",
        label="Medical and dental expenses",
    )
    return value(
        amount,
        evidence=[
            embedded("1 Medical and"),
            embedded("dental expenses"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_3",
    type="money",
    mode="calculated",
    provides="federal_agi_for_medical_expenses",
)
def schedule_ca_federal_agi_for_medical_expenses(context):
    form_text = embedded(
        "Line 2. Enter amount from federal Form 1040 or 1040-SR, line 11b."
    )
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540_ca.page_4.field_32",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[form_text])
    return value(federal_agi, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_4",
    type="money",
    mode="calculated",
    provides="medical_expenses_floor",
)
def schedule_ca_medical_expenses_floor(context):
    form_text = embedded("Line 3. Multiply line 2 by 7.5% (0.075).")
    line_2 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_3",
        type="money",
    )
    if line_2 is None:
        return no_value(evidence=[form_text])
    floor_amount = max(dollars(0), round_dollars(line_2 * 0.075))
    return value(floor_amount, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_5",
    type="money",
    mode="calculated",
    provides="medical_and_dental_expenses_federal",
)
def schedule_ca_medical_and_dental_expenses_federal(context):
    form_text = embedded(
        "Line 4. Subtract line 3 from line 1. If line 3 is more than line 1, enter 0. Column A. Federal Amounts ."
    )
    line_1 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_2",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[form_text])
    line_3 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_4",
        type="money",
        blank="zero",
    )
    if line_3 > line_1:
        return value(dollars(0), evidence=[form_text])
    return value(line_1 - line_3, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ca_medical_and_dental_expenses_additions(context):
    amount = fact(
        context,
        "medical_and_dental_expenses_additions",
        type="money",
        label="Medical and dental expenses - Additions",
        description="Additional medical and dental expense deduction allowed for California (for example, self-employed health insurance for California employees or qualified medical expenses paid with tax-free HSA distributions exceeding 7.5% of federal AGI).",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 4. Column C. Additions."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0040",
                "Enter the\ndifference between the medical and dental expense deduction allowed for\nCalifornia and federal on line 4, column C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_7",
    type="money",
    mode="user_entry",
)
def schedule_ca_state_and_local_income_or_sales_taxes_federal(context):
    amount = fact(
        context,
        "state_and_local_income_or_sales_taxes_federal",
        type="money",
        label="State and local income tax or general sales taxes. - Federal Amounts",
        description="State and local income tax or general sales taxes from federal Schedule A (Form 1040), line 5a.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Taxes You Paid. Line 5a. State and local income tax or general sales taxes. Column A. Federal Amounts."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_8",
    type="money",
    mode="calculated",
    provides="state_and_local_income_or_sales_taxes_subtractions",
)
def schedule_ca_state_and_local_income_or_sales_taxes_subtractions(context):
    form_text = embedded("Line 5a. Column B. Subtractions.")
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0041",
        "California does not allow a deduction for state and local income tax (including\nlimited partnership tax and income or franchise tax paid by corporations) and State\nDisability Insurance (SDI) or state and local general sales tax. Enter that amount on\nline 5a, column B.",
    )
    line_5a_a = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_7",
        type="money",
    )
    if line_5a_a is None or line_5a_a == 0:
        return no_value(evidence=[form_text, source])
    return value(line_5a_a, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_9",
    type="money",
    mode="user_entry",
)
def schedule_ca_state_and_local_real_estate_taxes_federal(context):
    amount = fact(
        context,
        "state_and_local_real_estate_taxes_federal",
        type="money",
        label="State and local real estate taxes - Federal Amounts",
        description="State and local real estate taxes from federal Schedule A (Form 1040), line 5b.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 5b. State and local real estate taxes. Column A. Federal Amounts.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_10",
    type="money",
    mode="user_entry",
)
def schedule_ca_state_and_local_personal_property_taxes_federal(context):
    amount = fact(
        context,
        "state_and_local_personal_property_taxes_federal",
        type="money",
        label="State and local personal property taxes - Federal Amounts",
        description="State and local personal property taxes from federal Schedule A (Form 1040), line 5c.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Line 5c.  State and local personal property taxes. Column A. Federal Amounts."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_11",
    type="money",
    mode="calculated",
    provides="total_state_and_local_taxes_federal",
)
def schedule_ca_total_state_and_local_taxes_federal(context):
    form_text = embedded("Line 5d. Add line 5a through line 5c. Column A. Federal Amounts.")
    line_5a = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_9",
        type="money",
        blank="zero",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_10",
        type="money",
        blank="zero",
    )
    total = line_5a + line_5b + line_5c
    if total == 0:
        return no_value(evidence=[form_text])
    return value(total, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_12",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limited_federal",
)
def schedule_ca_state_and_local_taxes_limited_federal(context):
    form_text = embedded(
        "Line 5e. Enter the smaller of line 5d or $40,000 ($20,000 if married filing separately) in column A. Enter the amount from line 5 a, column B in line 5e, column B. Enter the difference from line 5d and line 5e, column A in line 5e, column C. Column A. Federal Amounts."
    )
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0041",
        "Line 5e \u2013 The federal deduction for state and local tax is limited to $40,000\n($20,000 for married \ufb01ling separately) for the aggregate of state and local income\ntaxes and property taxes.",
    )
    line_5d = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_11",
        type="money",
    )
    if line_5d is None:
        return no_value(evidence=[form_text, source])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_filing_separately":
        base_cap = dollars(20000)
        phase_start = dollars(250000)
        floor_cap = dollars(5000)
    else:
        base_cap = dollars(40000)
        phase_start = dollars(500000)
        floor_cap = dollars(10000)
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (Form 1040, line 11)",
    )
    if fagi is not None and fagi > phase_start:
        limit = max(floor_cap, base_cap - round_dollars((fagi - phase_start) * 0.30))
    else:
        limit = base_cap
    return value(min(line_5d, limit), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_13",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limited_subtractions",
)
def schedule_ca_state_and_local_taxes_limited_subtractions(context):
    form_text = embedded("Line 5e. Column B. Subtractions.")
    line_text = embedded("Enter the amount from line 5a, column B\nin line 5e, column B.")
    line_5a_b = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_8",
        type="money",
    )
    if line_5a_b is None:
        return no_value(evidence=[form_text, line_text])
    return value(line_5a_b, evidence=[form_text, line_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_14",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limited_additions",
)
def schedule_ca_state_and_local_taxes_limited_additions(context):
    form_text = embedded("Line 5e. Column C. Additions.")
    line_text = embedded(
        "Enter the difference from line 5d and line 5e,\ncolumn A in line 5e, column C . . . . . . . . . . . . . . . .5e"
    )
    source = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0041",
        "Line 5e \u2013 The federal deduction for state and local tax is limited to $40,000\n($20,000 for married \ufb01ling separately) for the aggregate of state and local income\ntaxes and property taxes. California does not conform. If your deduction was limited\nunder federal law, enter an adjustment on line 5e, column C for the amount over the\nfederal limit.",
    )
    line_5d = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_11",
        type="money",
    )
    line_5e_a = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_12",
        type="money",
    )
    if line_5d is None or line_5e_a is None:
        return no_value(evidence=[form_text, line_text, source])
    diff = line_5d - line_5e_a
    if diff <= 0:
        return no_value(evidence=[form_text, line_text, source])
    return value(diff, evidence=[form_text, line_text, source])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_15",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_taxes_type(context):
    tax_type = fact(
        context,
        "other_taxes_type",
        type="text",
        label="Other taxes. List type",
    )
    return value(
        tax_type,
        evidence=[embedded("6 Other taxes. List type")],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_16",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_taxes_federal(context):
    amount = fact(
        context,
        "other_taxes_federal",
        type="money",
        label="Other taxes. List type - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other taxes. List type"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_taxes_subtractions(context):
    amount = fact(
        context,
        "other_taxes_subtractions",
        type="money",
        label="Other taxes. List type - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other taxes. List type"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0042",
                "California does not allow a deduction for foreign income taxes. Enter that amount\non line 6, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_18",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_taxes_additions(context):
    amount = fact(
        context,
        "other_taxes_additions",
        type="money",
        label="Other taxes. List type - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other taxes. List type"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0042",
                "Federal law suspended the deduction for foreign property taxes. California law\ndoes not conform. Enter the amount on line 6, column C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_19",
    type="money",
    mode="calculated",
    provides="total_taxes_paid_federal",
)
def schedule_ca_total_taxes_paid_federal(context):
    form_text = embedded("7 Add line 5e and line 6. . . . . . . . . . . . . . . . . . . . . . . . .7")
    col_text = embedded("Federal Amounts")
    line_5e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_16",
        type="money",
        blank="zero",
    )
    raw_5e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_12",
        type="money",
    )
    raw_6 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_16",
        type="money",
    )
    if raw_5e is None and raw_6 is None:
        return no_value(evidence=[form_text, col_text])
    total = line_5e + line_6
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_20",
    type="money",
    mode="calculated",
    provides="total_taxes_paid_subtractions",
)
def schedule_ca_total_taxes_paid_subtractions(context):
    form_text = embedded("7 Add line 5e and line 6. . . . . . . . . . . . . . . . . . . . . . . . .7")
    col_text = embedded("Subtractions")
    line_5e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_13",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_17",
        type="money",
        blank="zero",
    )
    total = line_5e + line_6
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_21",
    type="money",
    mode="calculated",
    provides="total_taxes_paid_additions",
)
def schedule_ca_total_taxes_paid_additions(context):
    form_text = embedded("7 Add line 5e and line 6. . . . . . . . . . . . . . . . . . . . . . . . .7")
    col_text = embedded("Additions")
    line_5e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_14",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_18",
        type="money",
        blank="zero",
    )
    total = line_5e + line_6
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_22",
    type="money",
    mode="user_entry",
)
def schedule_ca_home_mortgage_interest_1098_federal(context):
    amount = fact(
        context,
        "home_mortgage_interest_and_points_form_1098_federal",
        type="money",
        label="Home mortgage interest and points reported to you on federal Form 1098 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("8 a Home mortgage interest and points reported to"),
            embedded("you on federal Form 1098 . . . . . . . . . . . . . . . . . . .8a"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ca_home_mortgage_interest_1098_additions(context):
    amount = fact(
        context,
        "home_mortgage_interest_and_points_form_1098_additions",
        type="money",
        label="Home mortgage interest and points reported to you on federal Form 1098 - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("8 a Home mortgage interest and points reported to"),
            embedded("you on federal Form 1098 . . . . . . . . . . . . . . . . . . .8a"),
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0043",
                "If your deduction\nwas limited under federal law, enter an adjustment on line 8, column C for the\n\namount over the federal limit.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ca_home_mortgage_interest_not_1098_federal(context):
    amount = fact(
        context,
        "home_mortgage_interest_not_reported_form_1098_federal",
        type="money",
        label="Home mortgage interest not reported to you on federal Form 1098 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("b Home mortgage interest not reported to you"),
            embedded("on federal Form 1098. . . . . . . . . . . . . . . . . . . . . . .8b"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_25",
    type="money",
    mode="user_entry",
)
def schedule_ca_home_mortgage_interest_not_1098_additions(context):
    amount = fact(
        context,
        "home_mortgage_interest_not_reported_form_1098_additions",
        type="money",
        label="Home mortgage interest not reported to you on federal Form 1098 - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("b Home mortgage interest not reported to you"),
            embedded("on federal Form 1098. . . . . . . . . . . . . . . . . . . . . . .8b"),
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0043",
                "If your deduction\nwas limited under federal law, enter an adjustment on line 8, column C for the\n\namount over the federal limit.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ca_points_not_reported_1098_federal(context):
    amount = fact(
        context,
        "points_not_reported_form_1098_federal",
        type="money",
        label="Points not reported to you on federal Form 1098 - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("c Points not reported to you on federal Form 1098. .8c"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_27",
    type="money",
    mode="user_entry",
)
def schedule_ca_points_not_reported_1098_additions(context):
    amount = fact(
        context,
        "points_not_reported_form_1098_additions",
        type="money",
        label="Points not reported to you on federal Form 1098 - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("c Points not reported to you on federal Form 1098. .8c"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_28",
    type="text",
    mode="informational",
)
def schedule_ca_reserved_line_8d(context):
    return None


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_29",
    type="money",
    mode="calculated",
    provides="total_home_mortgage_interest_and_points_federal",
)
def schedule_ca_total_home_mortgage_interest_and_points_federal(context):
    form_text = embedded("e Add line 8a through line 8c. . . . . . . . . . . . . . . . . . .8e")
    col_text = embedded("Federal Amounts")

    line_8a = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_22",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_24",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_26",
        type="money",
        blank="zero",
    )
    raw_8a = field(context, "ca.source_documents.2025_540_ca.page_5.field_22", type="money")
    raw_8b = field(context, "ca.source_documents.2025_540_ca.page_5.field_24", type="money")
    raw_8c = field(context, "ca.source_documents.2025_540_ca.page_5.field_26", type="money")

    if raw_8a is None and raw_8b is None and raw_8c is None:
        return no_value(evidence=[form_text, col_text])

    total = line_8a + line_8b + line_8c
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_30",
    type="money",
    mode="user_entry",
)
def schedule_ca_total_home_mortgage_interest_and_points_subtractions(context):
    amount = fact(
        context,
        "total_home_mortgage_interest_and_points_subtractions",
        type="money",
        label="Add line 8a through line 8c. - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("e Add line 8a through line 8c. . . . . . . . . . . . . . . . . . .8e"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_31",
    type="money",
    mode="calculated",
    provides="total_home_mortgage_interest_and_points_additions",
)
def schedule_ca_total_home_mortgage_interest_and_points_additions(context):
    form_text = embedded("e Add line 8a through line 8c. . . . . . . . . . . . . . . . . . .8e")
    col_text = embedded("Additions")

    line_8a = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_23",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_25",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_27",
        type="money",
        blank="zero",
    )

    total = line_8a + line_8b + line_8c
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_32",
    type="money",
    mode="user_entry",
)
def schedule_ca_investment_interest_federal(context):
    amount = fact(
        context,
        "investment_interest_federal",
        type="money",
        label="Investment interest. - Federal Amounts",
        description="Investment interest from federal Schedule A (Form 1040), line 9.",
    )
    return value(
        amount,
        evidence=[
            embedded("9 Investment interest. . . . . . . . . . . . . . . . . . . . . . . . . . .9"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_33",
    type="money",
    mode="calculated",
    provides="investment_interest_subtractions",
)
def schedule_ca_investment_interest_subtractions(context):
    form_line = embedded("9 Investment interest.")
    col_label = embedded("Line 9. Column B. Subtractions.")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0044",
        "Your California deduction for investment interest expense may be different from\nyour federal deduction. Use form FTB 3526, Investment Interest Expense\nDeduction, to \ufb01gure the amount to enter on line 9, column B or column C.",
    )

    adjustment = semantic_value(
        context,
        "california_investment_interest_expense_deduction_adjustment",
        type="money",
    )
    if adjustment is None or adjustment <= dollars(0):
        return no_value(evidence=[form_line, col_label, instr])

    ca_deduction = semantic_value(
        context,
        "investment_interest_expense_deduction",
        type="money",
        blank="zero",
    )
    fed_deduction = fact(
        context,
        "federal_investment_interest_expense_deduction",
        type="money",
        label="Enter the amount from federal Form 4952, line 8.",
    )
    if fed_deduction is None:
        fed_deduction = field(
            context,
            "ca.source_documents.2025_540_ca.page_5.field_32",
            type="money",
            blank="zero",
        )

    if fed_deduction > ca_deduction:
        return value(adjustment, evidence=[form_line, col_label, instr])
    return no_value(evidence=[form_line, col_label, instr])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_34",
    type="money",
    mode="calculated",
    provides="investment_interest_additions",
)
def schedule_ca_investment_interest_additions(context):
    form_line = embedded("9 Investment interest.")
    col_label = embedded("Line 9. Column C. Additions.")
    instr = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0044",
        "Your California deduction for investment interest expense may be different from\nyour federal deduction. Use form FTB 3526, Investment Interest Expense\nDeduction, to \ufb01gure the amount to enter on line 9, column B or column C.",
    )

    adjustment = semantic_value(
        context,
        "california_investment_interest_expense_deduction_adjustment",
        type="money",
    )
    if adjustment is None or adjustment <= dollars(0):
        return no_value(evidence=[form_line, col_label, instr])

    ca_deduction = semantic_value(
        context,
        "investment_interest_expense_deduction",
        type="money",
        blank="zero",
    )
    fed_deduction = fact(
        context,
        "federal_investment_interest_expense_deduction",
        type="money",
        label="Enter the amount from federal Form 4952, line 8.",
    )
    if fed_deduction is None:
        fed_deduction = field(
            context,
            "ca.source_documents.2025_540_ca.page_5.field_32",
            type="money",
            blank="zero",
        )

    if ca_deduction > fed_deduction:
        return value(adjustment, evidence=[form_line, col_label, instr])
    return no_value(evidence=[form_line, col_label, instr])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_35",
    type="money",
    mode="calculated",
    provides="total_interest_paid_federal",
)
def schedule_ca_total_interest_paid_federal(context):
    form_text = embedded(
        "10 Add line 8e and line 9. . . . . . . . . . . . . . . . . . . . . . . .10"
    )
    col_text = embedded("Federal Amounts")
    line_8e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_29",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_32",
        type="money",
        blank="zero",
    )
    raw_8e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_29",
        type="money",
    )
    raw_9 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_32",
        type="money",
    )
    if raw_8e is None and raw_9 is None:
        return no_value(evidence=[form_text, col_text])
    total = line_8e + line_9
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_36",
    type="money",
    mode="calculated",
    provides="total_interest_paid_subtractions",
)
def schedule_ca_total_interest_paid_subtractions(context):
    form_text = embedded(
        "10 Add line 8e and line 9. . . . . . . . . . . . . . . . . . . . . . . .10"
    )
    col_text = embedded("Subtractions")
    line_8e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_30",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_33",
        type="money",
        blank="zero",
    )
    total = line_8e + line_9
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_5.field_37",
    type="money",
    mode="calculated",
    provides="total_interest_paid_additions",
)
def schedule_ca_total_interest_paid_additions(context):
    form_text = embedded(
        "10 Add line 8e and line 9. . . . . . . . . . . . . . . . . . . . . . . .10"
    )
    col_text = embedded("Additions")
    line_8e = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_31",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_34",
        type="money",
        blank="zero",
    )
    total = line_8e + line_9
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_1",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_by_cash_or_check_federal(context):
    amount = fact(
        context,
        "gifts_by_cash_or_check_federal",
        type="money",
        label="Gifts by cash or check - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("11 Gifts by cash or check.. . . . . . . . . . . . . . . . . . . . . . .11"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_2",
    type="money",
    mode="calculated",
)
def schedule_ca_gifts_by_cash_or_check_subtractions(context):
    ev = [
        embedded("11 Gifts by cash or check.. . . . . . . . . . . . . . . . . . . . . . .11"),
        embedded("Subtractions"),
        instruction(
            "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0045",
            "Figure the difference between the amount allowed using\nfederal law and the amount allowed using California law. Enter the difference on\nline 11, column B.",
        ),
    ]
    amount = fact(
        context,
        "gifts_by_cash_or_check_subtractions",
        type="money",
        label="Gifts by cash or check - Subtractions",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    # Cal. R&TC § 17240 limits cash charitable deductions to 50% of federal AGI (vs federal 60%).
    fed_cash = field(context, "ca.source_documents.2025_540_ca.page_6.field_1", type="money")
    if fed_cash is not None and fed_cash > dollars(0):
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
        )
        if fed_agi is None:
            fed_agi = field(context, "ca.source_documents.2025_540_ca.page_4.field_32", type="money")
        if fed_agi is not None:
            ca_limit = round_dollars(max(dollars(0), fed_agi) * 0.50)
            if fed_cash > ca_limit:
                return value(fed_cash - ca_limit, evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_3",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_by_cash_or_check_additions(context):
    amount = fact(
        context,
        "gifts_by_cash_or_check_additions",
        type="money",
        label="Gifts by cash or check - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("11 Gifts by cash or check.. . . . . . . . . . . . . . . . . . . . . . .11"),
            embedded("Additions"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_4",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_other_than_by_cash_or_check_federal(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_federal",
        type="money",
        label="Other than by cash or check - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other than by cash or check. . . . . . . . . . . . . . . . . . .12"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_5",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_other_than_by_cash_or_check_subtractions(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_subtractions",
        type="money",
        label="Other than by cash or check - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other than by cash or check. . . . . . . . . . . . . . . . . . .12"),
            embedded("Subtractions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0046",
                "Figure the difference between the amount allowed using\nfederal law and the amount allowed using California law. Enter the difference on\nline 12, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_other_than_by_cash_or_check_additions(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_additions",
        type="money",
        label="Other than by cash or check - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other than by cash or check. . . . . . . . . . . . . . . . . . .12"),
            embedded("Additions"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_7",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_carryover_from_prior_year_federal(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_federal",
        type="money",
        label="Carryover from prior year - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Carryover from prior year. . . . . . . . . . . . . . . . . . . . .13"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_8",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_carryover_from_prior_year_subtractions(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_subtractions",
        type="money",
        label="Carryover from prior year - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Carryover from prior year. . . . . . . . . . . . . . . . . . . . .13"),
            embedded("Subtractions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0047",
                "If the California carryover\nperiod for quali\ufb01ed conservation contribution deduction has expired, and you are\ndeducting a charitable contribution carryover for federal purposes on line 13,\ncolumn A, enter that carryover deduction amount on line 13, column B.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_9",
    type="money",
    mode="user_entry",
)
def schedule_ca_gifts_carryover_from_prior_year_additions(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_additions",
        type="money",
        label="Carryover from prior year - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Carryover from prior year. . . . . . . . . . . . . . . . . . . . .13"),
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0047",
                "Charitable contribution carryover deduction \u2013 If deducting a prior year charitable\ncontribution carryover, and the California carryover is larger than the federal\ncarryover, enter the additional amount on line 13, column C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_10",
    type="money",
    mode="calculated",
    provides="total_gifts_to_charity_federal",
)
def schedule_ca_total_gifts_to_charity_federal(context):
    form_text = embedded("14 Add line 11 through line 13")
    col_text = embedded("Federal Amounts")
    line_11 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_1",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_4",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_7",
        type="money",
        blank="zero",
    )
    raw_11 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_1",
        type="money",
    )
    raw_12 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_4",
        type="money",
    )
    raw_13 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_7",
        type="money",
    )
    if raw_11 is None and raw_12 is None and raw_13 is None:
        return no_value(evidence=[form_text, col_text])
    total = line_11 + line_12 + line_13
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_11",
    type="money",
    mode="calculated",
    provides="total_gifts_to_charity_subtractions",
)
def schedule_ca_total_gifts_to_charity_subtractions(context):
    form_text = embedded("14 Add line 11 through line 13")
    col_text = embedded("Subtractions")
    line_11 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_2",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_8",
        type="money",
        blank="zero",
    )
    total = line_11 + line_12 + line_13
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_12",
    type="money",
    mode="calculated",
    provides="total_gifts_to_charity_additions",
)
def schedule_ca_total_gifts_to_charity_additions(context):
    form_text = embedded("14 Add line 11 through line 13")
    col_text = embedded("Additions")
    line_11 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_3",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_6",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_9",
        type="money",
        blank="zero",
    )
    total = line_11 + line_12 + line_13
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_13",
    type="money",
    mode="user_entry",
)
def schedule_ca_casualty_or_theft_losses_federal(context):
    amount = fact(
        context,
        "casualty_or_theft_losses_federal",
        type="money",
        label="Casualty or theft loss(es) (other than net qualified disaster losses). Attach federal Form 4684. See instructions - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("losses). Attach federal Form 4684. See instructions"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ca_casualty_or_theft_losses_subtractions(context):
    amount = fact(
        context,
        "casualty_or_theft_losses_subtractions",
        type="money",
        label="Casualty or theft loss(es) (other than net qualified disaster losses). Attach federal Form 4684. See instructions - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("losses). Attach federal Form 4684. See instructions"),
            embedded("Subtractions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0048",
                "Enter the\ndifference between the federal and California amount in column B or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ca_casualty_or_theft_losses_additions(context):
    amount = fact(
        context,
        "casualty_or_theft_losses_additions",
        type="money",
        label="Casualty or theft loss(es) (other than net qualified disaster losses). Attach federal Form 4684. See instructions - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("losses). Attach federal Form 4684. See instructions"),
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0048",
                "Enter the\ndifference between the federal and California amount in column B or column C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_16",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_itemized_deductions_federal(context):
    amount = fact(
        context,
        "other_itemized_deductions_federal",
        type="money",
        label="Other—from list in federal instructions - Federal Amounts",
    )
    return value(
        amount,
        evidence=[
            embedded("Other Itemized Deductions"),
            embedded("Other—from list in federal instructions"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_itemized_deductions_subtractions(context):
    amount = fact(
        context,
        "other_itemized_deductions_subtractions",
        type="money",
        label="Other—from list in federal instructions - Subtractions",
    )
    return value(
        amount,
        evidence=[
            embedded("Other Itemized Deductions"),
            embedded("Other—from list in federal instructions"),
            embedded("Subtractions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0049",
                "Compare federal Form 2106, line 10 and the form completed using California\namounts. Enter the difference between the federal and California amount in column\nB or column C.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_18",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_itemized_deductions_additions(context):
    amount = fact(
        context,
        "other_itemized_deductions_additions",
        type="money",
        label="Other—from list in federal instructions - Additions",
    )
    return value(
        amount,
        evidence=[
            embedded("Other Itemized Deductions"),
            embedded("Other—from list in federal instructions"),
            embedded("Additions"),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0049",
                "Compare federal Form 2106, line 10 and the form completed using California\namounts. Enter the difference between the federal and California amount in column\nB or column C.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_19",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_subtotal_federal",
)
def schedule_ca_total_itemized_deductions_subtotal_federal(context):
    form_text = embedded(
        "17 Add lines 4, 7, 10, 14, 15, and 16 in\ncolumns A, B, and C. . . . . . . . . . . . . . . . . . . . . . . . .17"
    )
    col_text = embedded("Federal Amounts")

    line_4 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_5",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_19",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_35",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_13",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_16",
        type="money",
        blank="zero",
    )

    raw_4 = field(context, "ca.source_documents.2025_540_ca.page_5.field_5", type="money")
    raw_7 = field(context, "ca.source_documents.2025_540_ca.page_5.field_19", type="money")
    raw_10 = field(context, "ca.source_documents.2025_540_ca.page_5.field_35", type="money")
    raw_14 = field(context, "ca.source_documents.2025_540_ca.page_6.field_10", type="money")
    raw_15 = field(context, "ca.source_documents.2025_540_ca.page_6.field_13", type="money")
    raw_16 = field(context, "ca.source_documents.2025_540_ca.page_6.field_16", type="money")

    if (
        raw_4 is None
        and raw_7 is None
        and raw_10 is None
        and raw_14 is None
        and raw_15 is None
        and raw_16 is None
    ):
        return no_value(evidence=[form_text, col_text])

    total = line_4 + line_7 + line_10 + line_14 + line_15 + line_16
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_20",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_subtotal_subtractions",
)
def schedule_ca_total_itemized_deductions_subtotal_subtractions(context):
    form_text = embedded(
        "17 Add lines 4, 7, 10, 14, 15, and 16 in\ncolumns A, B, and C. . . . . . . . . . . . . . . . . . . . . . . . .17"
    )
    col_text = embedded("Subtractions")

    line_7 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_20",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_36",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_11",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_14",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_17",
        type="money",
        blank="zero",
    )

    total = line_7 + line_10 + line_14 + line_15 + line_16
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_21",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_subtotal_additions",
)
def schedule_ca_total_itemized_deductions_subtotal_additions(context):
    form_text = embedded(
        "17 Add lines 4, 7, 10, 14, 15, and 16 in\ncolumns A, B, and C. . . . . . . . . . . . . . . . . . . . . . . . .17"
    )
    col_text = embedded("Additions")

    line_4 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_6",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_37",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_12",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_15",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_18",
        type="money",
        blank="zero",
    )

    total = line_4 + line_7 + line_10 + line_14 + line_15 + line_16
    if total == 0:
        return no_value(evidence=[form_text, col_text])
    return value(total, evidence=[form_text, col_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_22",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_subtotal_combined",
)
def schedule_ca_total_itemized_deductions_subtotal_combined(context):
    form_text = embedded(
        "18 Total. Combine line 17 column A less column B plus column C . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n18"
    )

    line_17_col_a = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_19",
        type="money",
        blank="zero",
    )
    line_17_col_b = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_20",
        type="money",
        blank="zero",
    )
    line_17_col_c = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_21",
        type="money",
        blank="zero",
    )

    raw_a = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_19",
        type="money",
    )
    raw_b = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_20",
        type="money",
    )
    raw_c = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_21",
        type="money",
    )

    if raw_a is None and raw_b is None and raw_c is None:
        return no_value(evidence=[form_text])

    total = line_17_col_a - line_17_col_b + line_17_col_c
    return value(total, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ca_unreimbursed_employee_expenses(context):
    amount = fact(
        context,
        "unreimbursed_employee_expenses",
        type="money",
        label="Unreimbursed employee expenses: job travel, union dues, job education, etc. Attach federal Form 2106 if required. See instructions",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "19 Unreimbursed employee expenses: job travel, union dues, job education, etc.\nAttach federal Form 2106 if required. See instructions . . . . . . . . . . . . . . . . . . . . . . .\n19"
            ),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0050",
                "Enter the amount from line 10 of federal Form 2106 on line 19.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ca_tax_preparation_fees(context):
    amount = fact(
        context,
        "tax_preparation_fees",
        type="money",
        label="Tax preparation fees",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 20. Tax preparation fees."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0050",
                "Enter the fees you paid for preparation of your tax return, including fees paid for\n\ufb01ling your return electronically.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_25",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_expenses_type(context):
    expense_type = fact(
        context,
        "other_expenses_type",
        type="text",
        label="Other expenses: investment, safe deposit box, etc. List type.",
    )
    return value(
        expense_type,
        evidence=[
            embedded(
                "Line 21. Other expenses: investment, safe deposit box, etcetera. List type."
            ),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0050",
                "List the type of each expense next to line 21 and enter the total of these expenses\non line 21.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_expenses_amount(context):
    amount = fact(
        context,
        "other_expenses_amount",
        type="money",
        label="Other expenses: investment, safe deposit box, etc.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Line 21. Other expenses: investment, safe deposit box, etcetera. Enter amount."
            ),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0050",
                "List the type of each expense next to line 21 and enter the total of these expenses\non line 21.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_27",
    type="money",
    mode="calculated",
    provides="total_job_expenses_and_certain_miscellaneous_deductions",
)
def schedule_ca_total_job_expenses_and_certain_miscellaneous_deductions(context):
    form_text = embedded("Line 22. Add line 19 through line 21.")

    raw_19 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_23",
        type="money",
    )
    raw_20 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_24",
        type="money",
    )
    raw_21 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_26",
        type="money",
    )
    if raw_19 is None and raw_20 is None and raw_21 is None:
        return no_value(evidence=[form_text])

    line_19 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_23",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_24",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_26",
        type="money",
        blank="zero",
    )
    total = line_19 + line_20 + line_21
    return value(total, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_28",
    type="money",
    mode="calculated",
    provides="federal_agi_for_miscellaneous_deductions",
)
def schedule_ca_federal_agi_for_miscellaneous_deductions(context):
    form_text = embedded(
        "Line 23. Enter amount from federal Form 1040 or 1040-SR, line 11b ."
    )
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540_ca.page_4.field_32",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[form_text])
    return value(federal_agi, evidence=[form_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_29",
    type="money",
    mode="calculated",
    provides="miscellaneous_deductions_floor",
)
def schedule_ca_miscellaneous_deductions_floor(context):
    form_text = embedded("24 Multiply line 23 by 2% (0.02). If less than zero, enter 0.")
    line_23 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_28",
        type="money",
    )
    if line_23 is None:
        return no_value(evidence=[form_text])
    if line_23 <= 0:
        return value(dollars(0), evidence=[form_text])
    return value(round_dollars(line_23 * 0.02), evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_30",
    type="money",
    mode="calculated",
    provides="allowable_miscellaneous_deductions",
)
def schedule_ca_allowable_miscellaneous_deductions(context):
    form_text = embedded("25 Subtract line 24 from line 22. If line 24 is more than line 22, enter 0.")
    line_22 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_27",
        type="money",
    )
    line_24 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_29",
        type="money",
        blank="zero",
    )
    if line_22 is None:
        return no_value(evidence=[form_text])
    if line_24 >= line_22:
        return value(dollars(0), evidence=[form_text])
    return value(line_22 - line_24, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_31",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_before_adjustments",
)
def schedule_ca_total_itemized_deductions_before_adjustments(context):
    form_text = embedded("26 Total Itemized Deductions. Add line 18 and line 25")
    raw_18 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_22",
        type="money",
    )
    raw_25 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_30",
        type="money",
    )
    if raw_18 is None and raw_25 is None:
        return no_value(evidence=[form_text])
    line_18 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_22",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_30",
        type="money",
        blank="zero",
    )
    return value(line_18 + line_25, evidence=[form_text])


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_32",
    type="text",
    mode="user_entry",
)
def schedule_ca_other_itemized_deductions_adjustments_description(context):
    description = fact(
        context,
        "other_itemized_deductions_adjustments_description",
        type="text",
        label="Other adjustments. See instructions. Specify.",
    )
    return value(
        description,
        evidence=[
            embedded("27 Other adjustments. See instructions. Specify."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0051",
                "Adoption-related expenses – If you deducted adoption-related expenses on your\nfederal Schedule A (Form 1040) and are claiming the adoption cost credit for the\nsame amounts on your Form 540, enter the amount of the adoption cost credit\nclaimed as a negative number on line 27.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_33",
    type="money",
    mode="user_entry",
)
def schedule_ca_other_itemized_deductions_adjustments_amount(context):
    amount = fact(
        context,
        "other_itemized_deductions_adjustments_amount",
        type="money",
        label="Other adjustments. See instructions.",
    )
    return value(
        amount,
        evidence=[
            embedded("27 Other adjustments. See instructions. Specify."),
            instruction(
                "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0051",
                "Adoption-related expenses – If you deducted adoption-related expenses on your\nfederal Schedule A (Form 1040) and are claiming the adoption cost credit for the\nsame amounts on your Form 540, enter the amount of the adoption cost credit\nclaimed as a negative number on line 27.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_34",
    type="money",
    mode="calculated",
    provides="itemized_deductions_combined",
)
def schedule_ca_itemized_deductions_combined(context):
    form_text = embedded("28 Combine line 26 and line 27.")
    raw_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_31",
        type="money",
    )
    raw_27 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_33",
        type="money",
    )
    if raw_26 is None and raw_27 is None:
        return no_value(evidence=[form_text])

    line_26 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_31",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_33",
        type="money",
        blank="zero",
    )
    return value(line_26 + line_27, evidence=[form_text])

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_35",
    type="money",
    mode="calculated",
    provides="itemized_deductions_after_agi_limitation",
)
def schedule_ca_itemized_deductions_after_agi_limitation(context):
    form_q = embedded(
        "29 Is your federal AGI (Form 540, line 13) more than the amount shown below for your filing status?"
    )
    form_no = embedded("No. Transfer the amount on line 28 to line 29.")
    form_yes = embedded(
        "Yes. Complete the Itemized Deductions Worksheet in the instructions for Schedule CA (540), line 29."
    )
    instr_no = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0052",
        "NO\nTransfer the amount from line 28 to line 29. Do not complete the Itemized\nDeductions Worksheet.",
    )
    instr_yes = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0052",
        "YES\nComplete the Itemized Deductions Worksheet at the end of this line\ninstructions.",
    )
    ws_1_to_5 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0053",
        "1. Amount from Schedule CA (540), Part II, line 28.\n2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15\nplus any gambling losses included on line 16, if applicable.\n3. Subtract line 2 from line 1.\nIf the result is zero, STOP. Enter the amount from line 1 on Schedule CA (540),\nPart II, line 29.\n4. Multiply line 3 by 80% (.80).\n5. Amount from Form 540, line 13.",
    )
    ws_6_to_10 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0053",
        "6. Enter the amount from line 29 instructions for your \ufb01ling status.\n7. Subtract line 6 from line 5.\nIf the result is zero or less, STOP. Enter the amount from line 1 on Schedule CA\n\n(540), Part II, line 29.\n8. Multiply line 7 by 6% (.06).\n9. Compare line 4 and line 8. Enter the smaller amount here.\n10. Total itemized deductions. Subtract line 9 from line 1. Enter the result here and\non Schedule CA (540), Part II, line 29.",
    )

    line_28 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_34",
        type="money",
    )
    if line_28 is None:
        return no_value(evidence=[form_q, form_no, form_yes])

    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540_ca.page_4.field_32",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[form_q, form_no, form_yes])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status is None:
        return no_value(evidence=[form_q, form_no, form_yes])

    agi_threshold = lookup(
        context,
        "ca.scheduleca540.itemized_deductions_agi_limitation",
        keys=[status],
        type="money",
        column="agi_threshold",
    )
    if agi_threshold is None:
        return no_value(evidence=[form_q, form_no, form_yes])

    if federal_agi <= agi_threshold:
        return value(line_28, evidence=[form_q, form_no, instr_no])

    ws_line_1 = line_28
    sched_a_line_4 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_5",
        type="money",
        blank="zero",
    )
    sched_a_line_9 = field(
        context,
        "ca.source_documents.2025_540_ca.page_5.field_32",
        type="money",
        blank="zero",
    )
    sched_a_line_15 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_13",
        type="money",
        blank="zero",
    )
    sched_a_line_16 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_16",
        type="money",
        blank="zero",
    )

    gambling_losses = dollars(0)
    if sched_a_line_16 > 0:
        gambling_losses_input = fact(
            context,
            "federal_schedule_a_line_16_gambling_losses",
            type="money",
            label="Gambling losses included on federal Schedule A (Form 1040), line 16",
            description="Portion of federal Schedule A (Form 1040), line 16 (Schedule CA (540), Part II, line 16, column A) consisting of gambling losses, if applicable.",
        )
        if gambling_losses_input is not None:
            gambling_losses = gambling_losses_input

    ws_line_2 = sched_a_line_4 + sched_a_line_9 + sched_a_line_15 + gambling_losses
    ws_line_3 = ws_line_1 - ws_line_2
    if ws_line_3 <= 0:
        return value(
            ws_line_1,
            evidence=[form_q, form_yes, instr_yes, ws_1_to_5],
        )

    ws_line_4 = round_dollars(ws_line_3 * 0.80)
    ws_line_5 = federal_agi
    ws_line_6 = agi_threshold
    ws_line_7 = ws_line_5 - ws_line_6
    if ws_line_7 <= 0:
        return value(
            ws_line_1,
            evidence=[form_q, form_yes, instr_yes, ws_1_to_5, ws_6_to_10],
        )

    ws_line_8 = round_dollars(ws_line_7 * 0.06)
    ws_line_9 = min(ws_line_4, ws_line_8)
    ws_line_10 = ws_line_1 - ws_line_9
    return value(
        ws_line_10,
        evidence=[form_q, form_yes, instr_yes, ws_1_to_5, ws_6_to_10],
    )

@field_rule(
    target="ca.source_documents.2025_540_ca.page_6.field_36",
    type="money",
    mode="calculated",
    provides="deduction_larger_of_itemized_or_standard",
)
def schedule_ca_deduction_larger_of_itemized_or_standard(context):
    form_line = embedded(
        "30 Enter the larger of the amount on line 29 or your standard deduction shown below:"
    )
    form_transfer = embedded("Transfer the amount on line 30 to Form 540, line 18.")
    instr_line_30 = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0054",
        "If your \ufb01ling status is married/RDP \ufb01ling separately and your spouse itemizes, enter\nthe amount from line 29 (even if the standard deduction is larger).",
    )
    instr_mfs_note = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0052",
        "If married or an RDP and \ufb01ling a separate tax return, you and your spouse/RDP\nmust either both itemize your deductions (even if the itemized deductions of\none spouse/RDP are less than the standard deduction) or both take the\nstandard deduction.",
    )
    instr_dependent_note = instruction(
        "ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0052",
        "Also, if someone else can claim you as a dependent, claim the greater of the\nstandard deduction or your itemized deductions. See the instructions for\n\u201cCalifornia Standard Deduction Worksheet for Dependents\u201d within 540\nBooklet to \ufb01gure your standard deduction.",
    )

    line_29 = field(
        context,
        "ca.source_documents.2025_540_ca.page_6.field_35",
        type="money",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status is None:
        return no_value(evidence=[form_line, form_transfer])

    if status == "married_filing_separately":
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
        )
        if spouse_itemizes is True:
            return value(
                line_29 if line_29 is not None else dollars(0),
                evidence=[form_line, form_transfer, instr_line_30, instr_mfs_note],
            )
        if spouse_itemizes is None:
            return no_value(
                evidence=[form_line, form_transfer, instr_line_30, instr_mfs_note]
            )

    table_standard_deduction = lookup(
        context,
        "ca.scheduleca540.standard_deduction",
        keys=[status],
        type="money",
        column="standard_deduction",
    )
    if table_standard_deduction is None:
        return no_value(evidence=[form_line, form_transfer])

    can_be_claimed = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here.",
    )
    if can_be_claimed:
        earned_income = fact(
            context,
            "dependent_standard_deduction_earned_income",
            type="money",
            label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
        )
        if earned_income is None:
            wages_fb = fact(
                context,
                "wages_salaries_tips",
                type="money",
                label="Wages, salaries, tips, etc.",
            )
            if wages_fb is not None and wages_fb > dollars(0):
                earned_income = wages_fb + dollars(450)
        ws_line_1 = (
            round_dollars(earned_income) if earned_income is not None else dollars(0)
        )
        ws_line_2 = dollars(1350)
        ws_line_3 = max(ws_line_1, ws_line_2)
        ws_line_4 = table_standard_deduction
        standard_deduction = min(ws_line_3, ws_line_4)
        if status == "married_filing_separately":
            return value(
                standard_deduction,
                evidence=[
                    form_line,
                    form_transfer,
                    instr_mfs_note,
                    instr_dependent_note,
                ],
            )
        itemized = line_29 if line_29 is not None else dollars(0)
        return value(
            max(itemized, standard_deduction),
            evidence=[form_line, form_transfer, instr_dependent_note],
        )

    standard_deduction = table_standard_deduction
    if status == "married_filing_separately":
        return value(
            standard_deduction,
            evidence=[form_line, form_transfer, instr_mfs_note],
        )
    itemized = line_29 if line_29 is not None else dollars(0)
    return value(
        max(itemized, standard_deduction),
        evidence=[form_line, form_transfer],
    )
