@field_rule(target="ny.source_documents.it195_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_it195(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it195_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn_it195(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_3",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_1(context):
    amount = fact(
        context,
        "nys_529_deposit_amount.account_1",
        type="money",
        label="Amount to be deposited in first account",
    )
    return value(
        amount,
        evidence=[
            embedded("1a Amount to be deposited in first account (see instructions)")
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def routing_number_account_1(context):
    routing = fact(
        context,
        "nys_529_routing_number.account_1",
        type="text",
        label="Routing number",
    )
    return value(
        routing,
        evidence=[
            embedded("Routing number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_5",
    type="text",
    mode="calculated",
    provides="nys_529_plan_code_account_1",
)
def plan_code_account_1(context):
    plan = choice(
        context,
        "nys_529_plan.account_1",
        label="NYS 529 college savings program plan",
        options={
            "direct_plan": "New York’s 529 College Savings Program Direct Plan",
            "advisor_guided_plan": "New York’s 529 Advisor Guided College Savings Program",
            "New York’s 529 College Savings Program Direct Plan": "New York’s 529 College Savings Program Direct Plan",
            "New York’s 529 Advisor Guided College Savings Program": "New York’s 529 Advisor Guided College Savings Program",
        },
    )
    source_evidence = instruction(
        "ny.source_documents.it201i_2025.section_0003",
        "Lines 1c, 2c, and 3c: Enter the 3-digit plan code (see below)\nfor each account into which you want to make a direct deposit of\nyour refund.",
    )
    if plan is None:
        return no_value(evidence=[source_evidence])
    code = lookup(
        context,
        "ny.formit195.plan_codes_it201i",
        keys=[plan],
        type="text",
        column="plan_code",
    )
    if code is None:
        code = lookup(
            context,
            "ny.formit195.plan_codes_it203i",
            keys=[plan],
            type="text",
            column="plan_code",
        )
    if code is None:
        return no_value(evidence=[source_evidence])
    return value(code, evidence=[source_evidence, embedded("Plan code")])


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def account_number_account_1(context):
    account = fact(
        context,
        "nys_529_account_number.account_1",
        type="text",
        label="Account number",
    )
    return value(
        account,
        evidence=[
            embedded("Account number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_2(context):
    amount = fact(
        context,
        "nys_529_deposit_amount.account_2",
        type="money",
        label="Amount to be deposited in second account",
    )
    return value(
        amount,
        evidence=[
            embedded("2a Amount to be deposited in second account"),
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def routing_number_account_2(context):
    routing = fact(
        context,
        "nys_529_routing_number.account_2",
        type="text",
        label="Routing number",
    )
    return value(
        routing,
        evidence=[
            embedded("Routing number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_9",
    type="text",
    mode="calculated",
    provides="nys_529_plan_code_account_2",
)
def plan_code_account_2(context):
    plan = choice(
        context,
        "nys_529_plan.account_2",
        label="NYS 529 college savings program plan",
        options={
            "direct_plan": "New York’s 529 College Savings Program Direct Plan",
            "advisor_guided_plan": "New York’s 529 Advisor Guided College Savings Program",
            "New York’s 529 College Savings Program Direct Plan": "New York’s 529 College Savings Program Direct Plan",
            "New York’s 529 Advisor Guided College Savings Program": "New York’s 529 Advisor Guided College Savings Program",
        },
    )
    source_evidence = instruction(
        "ny.source_documents.it201i_2025.section_0003",
        "Lines 1c, 2c, and 3c: Enter the 3-digit plan code (see below)\nfor each account into which you want to make a direct deposit of\nyour refund.",
    )
    if plan is None:
        return no_value(evidence=[source_evidence])
    code = lookup(
        context,
        "ny.formit195.plan_codes_it201i",
        keys=[plan],
        type="text",
        column="plan_code",
    )
    if code is None:
        code = lookup(
            context,
            "ny.formit195.plan_codes_it203i",
            keys=[plan],
            type="text",
            column="plan_code",
        )
    if code is None:
        return no_value(evidence=[source_evidence])
    return value(code, evidence=[source_evidence, embedded("Plan code")])


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def account_number_account_2(context):
    account = fact(
        context,
        "nys_529_account_number.account_2",
        type="text",
        label="Account number",
    )
    return value(
        account,
        evidence=[
            embedded("Account number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_3(context):
    amount = fact(
        context,
        "nys_529_deposit_amount.account_3",
        type="money",
        label="Amount to be deposited in third account",
    )
    return value(
        amount,
        evidence=[
            embedded("3a Amount to be deposited in third account"),
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def routing_number_account_3(context):
    routing = fact(
        context,
        "nys_529_routing_number.account_3",
        type="text",
        label="Routing number",
    )
    return value(
        routing,
        evidence=[
            embedded("Routing number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_13",
    type="text",
    mode="calculated",
    provides="nys_529_plan_code_account_3",
)
def plan_code_account_3(context):
    plan = choice(
        context,
        "nys_529_plan.account_3",
        label="NYS 529 college savings program plan",
        options={
            "direct_plan": "New York’s 529 College Savings Program Direct Plan",
            "advisor_guided_plan": "New York’s 529 Advisor Guided College Savings Program",
            "New York’s 529 College Savings Program Direct Plan": "New York’s 529 College Savings Program Direct Plan",
            "New York’s 529 Advisor Guided College Savings Program": "New York’s 529 Advisor Guided College Savings Program",
        },
    )
    source_evidence = instruction(
        "ny.source_documents.it201i_2025.section_0003",
        "Lines 1c, 2c, and 3c: Enter the 3-digit plan code (see below)\nfor each account into which you want to make a direct deposit of\nyour refund.",
    )
    if plan is None:
        return no_value(evidence=[source_evidence])
    code = lookup(
        context,
        "ny.formit195.plan_codes_it201i",
        keys=[plan],
        type="text",
        column="plan_code",
    )
    if code is None:
        code = lookup(
            context,
            "ny.formit195.plan_codes_it203i",
            keys=[plan],
            type="text",
            column="plan_code",
        )
    if code is None:
        return no_value(evidence=[source_evidence])
    return value(code, evidence=[source_evidence, embedded("Plan code")])


@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def account_number_account_3(context):
    account = fact(
        context,
        "nys_529_account_number.account_3",
        type="text",
        label="Account number",
    )
    return value(
        account,
        evidence=[
            embedded("Account number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it195_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_nys_529_contribution_allocation",
)
def total_nys_529_contribution_allocation(context):
    line_1a = field(
        context,
        "ny.source_documents.it195_2025_fill_in.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2a = field(
        context,
        "ny.source_documents.it195_2025_fill_in.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_3a = field(
        context,
        "ny.source_documents.it195_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    total = line_1a + line_2a + line_3a
    return value(
        total,
        evidence=[
            embedded(
                "4 Add lines 1a, 2a, and 3a; enter here and on Form IT-201, line 78a, or Form IT-203, line 68a"
            )
        ],
    )
