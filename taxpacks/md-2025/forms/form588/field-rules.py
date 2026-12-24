@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First Name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("First Name")])
    return value(first_name, evidence=[embedded("First Name")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last Name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_or_fein(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number OR Federal Identification Number",
    )
    if ssn is None:
        return no_value(
            evidence=[
                embedded("Social Security Number OR Federal Identification Number")
            ]
        )
    return value(
        ssn,
        evidence=[
            embedded("Social Security Number OR Federal Identification Number")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_5",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    spouse_fn = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    if spouse_fn is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(spouse_fn, evidence=[embedded("Spouse's First Name")])

@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(last_name, evidence=[embedded("Spouse's Last Name")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_9",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_1(context):
    amt = fact(
        context,
        "deposit_amount_account_1",
        type="money",
        label="Amount to be deposited in first account",
    )
    if amt is None:
        return no_value(
            evidence=[embedded("1. a. Amount to be deposited in first account")]
        )
    return value(
        amt,
        evidence=[embedded("1. a. Amount to be deposited in first account")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_10",
    type="text",
    mode="user_entry",
)
def routing_number_account_1(context):
    routing_num = fact(
        context,
        "routing_number_account_1",
        type="text",
        label="b. Routing number (9-digit)",
    )
    if routing_num is None:
        return no_value(evidence=[embedded("b. Routing number (9-digit)")])
    return value(
        routing_num,
        evidence=[embedded("b. Routing number (9-digit)")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_11",
    type="choice",
    mode="choice",
)
def account_type_account_1_checking(context):
    selected = choice(
        context,
        "account_type_account_1",
        label="First account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "checking":
        return value("checking", evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_12",
    type="choice",
    mode="choice",
)
def account_type_account_1_savings(context):
    selected = choice(
        context,
        "account_type_account_1",
        label="First account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "savings":
        return value("savings", evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_13",
    type="text",
    mode="user_entry",
)
def account_number_account_1(context):
    acct_num = fact(
        context,
        "account_number_account_1",
        type="text",
        label="d. Account number",
    )
    if acct_num is None:
        return no_value(evidence=[embedded("d. Account number")])
    return value(acct_num, evidence=[embedded("d. Account number")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_14",
    type="text",
    mode="user_entry",
)
def account_holder_name_account_1(context):
    holder_name = fact(
        context,
        "account_holder_name_account_1",
        type="text",
        label="e. Name(s) as it appear(s) on the bank account",
    )
    if holder_name is None:
        return no_value(
            evidence=[embedded("e. Name(s) as it appear(s) on the bank account")]
        )
    return value(
        holder_name,
        evidence=[embedded("e. Name(s) as it appear(s) on the bank account")],
    )

@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_15",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_2(context):
    amt = fact(
        context,
        "deposit_amount_account_2",
        type="money",
        label="Amount to be deposited in second account",
    )
    if amt is None:
        return no_value(
            evidence=[embedded("2. a. Amount to be deposited in second account")]
        )
    return value(
        amt,
        evidence=[embedded("2. a. Amount to be deposited in second account")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_16",
    type="text",
    mode="user_entry",
)
def routing_number_account_2(context):
    routing_num = fact(
        context,
        "routing_number_account_2",
        type="text",
        label="b. Routing number (9-digit)",
    )
    if routing_num is None:
        return no_value(evidence=[embedded("b. Routing number (9-digit)")])
    return value(
        routing_num,
        evidence=[embedded("b. Routing number (9-digit)")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_17",
    type="choice",
    mode="choice",
)
def account_type_account_2_checking(context):
    selected = choice(
        context,
        "account_type_account_2",
        label="Second account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "checking":
        return value("checking", evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_18",
    type="choice",
    mode="choice",
)
def account_type_account_2_savings(context):
    selected = choice(
        context,
        "account_type_account_2",
        label="Second account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "savings":
        return value("savings", evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_19",
    type="text",
    mode="user_entry",
)
def account_number_account_2(context):
    acct_num = fact(
        context,
        "account_number_account_2",
        type="text",
        label="d. Account number",
    )
    if acct_num is None:
        return no_value(evidence=[embedded("d. Account number")])
    return value(acct_num, evidence=[embedded("d. Account number")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_20",
    type="text",
    mode="user_entry",
)
def account_holder_name_account_2(context):
    holder_name = fact(
        context,
        "account_holder_name_account_2",
        type="text",
        label="e. Name(s) as it appear(s) on the bank account",
    )
    if holder_name is None:
        return no_value(
            evidence=[embedded("e. Name(s) as it appear(s) on the bank account")]
        )
    return value(
        holder_name,
        evidence=[embedded("e. Name(s) as it appear(s) on the bank account")],
    )

@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_21",
    type="money",
    mode="user_entry",
)
def deposit_amount_account_3(context):
    amt = fact(
        context,
        "deposit_amount_account_3",
        type="money",
        label="Amount to be deposited in third account",
    )
    if amt is None:
        return no_value(
            evidence=[embedded("3. a. Amount to be deposited in third account")]
        )
    return value(
        amt,
        evidence=[embedded("3. a. Amount to be deposited in third account")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_22",
    type="text",
    mode="user_entry",
)
def routing_number_account_3(context):
    routing_num = fact(
        context,
        "routing_number_account_3",
        type="text",
        label="b. Routing number (9-digit)",
    )
    if routing_num is None:
        return no_value(evidence=[embedded("b. Routing number (9-digit)")])
    return value(
        routing_num,
        evidence=[embedded("b. Routing number (9-digit)")],
    )


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_23",
    type="choice",
    mode="choice",
)
def account_type_account_3_checking(context):
    selected = choice(
        context,
        "account_type_account_3",
        label="Third account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "checking":
        return value("checking", evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_24",
    type="choice",
    mode="choice",
)
def account_type_account_3_savings(context):
    selected = choice(
        context,
        "account_type_account_3",
        label="Third account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "savings":
        return value("savings", evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_25",
    type="text",
    mode="user_entry",
)
def account_number_account_3(context):
    acct_num = fact(
        context,
        "account_number_account_3",
        type="text",
        label="d. Account number",
    )
    if acct_num is None:
        return no_value(evidence=[embedded("d. Account number")])
    return value(acct_num, evidence=[embedded("d. Account number")])


@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_26",
    type="text",
    mode="user_entry",
)
def account_holder_name_account_3(context):
    holder_name = fact(
        context,
        "account_holder_name_account_3",
        type="text",
        label="e. Name(s) as it appear(s) on the bank account",
    )
    if holder_name is None:
        return no_value(
            evidence=[embedded("e. Name(s) as it appear(s) on the bank account")]
        )
    return value(
        holder_name,
        evidence=[embedded("e. Name(s) as it appear(s) on the bank account")],
    )

@field_rule(
    target="md.source_documents.2025_form_588.page_1.field_27",
    type="money",
    mode="calculated",
    provides="total_direct_deposit_amount",
)
def total_direct_deposit_amount(context):
    line_1a = field(
        context,
        "md.source_documents.2025_form_588.page_1.field_9",
        type="money",
    )
    line_2a = field(
        context,
        "md.source_documents.2025_form_588.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_3a = field(
        context,
        "md.source_documents.2025_form_588.page_1.field_21",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "4. Total amount to be directly deposited. Add Lines 1a, 2a, and 3a. The total must equal the amount"
    )
    if line_1a is None:
        return no_value(evidence=[ev])
    return value(line_1a + line_2a + line_3a, evidence=[ev])
