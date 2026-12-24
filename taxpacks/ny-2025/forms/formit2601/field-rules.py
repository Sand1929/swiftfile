@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_taxpayer_name(context):
    taxpayer_name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on return",
    )
    return value(taxpayer_name, evidence=[embedded("Whereas, I, (name)")])


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_taxpayer_address(context):
    taxpayer_address = fact(
        context,
        "taxpayer_address",
        type="text",
        label="Address as shown on return",
    )
    return value(taxpayer_address, evidence=[embedded("(address as shown on return)")])


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_3",
    type="date",
    mode="user_entry",
)
def it260_1_page_1_nonresident_status_date(context):
    nonresident_date = fact(
        context,
        "nonresident_status_date",
        type="date",
        label="Date of change of status to nonresident",
    )
    return value(nonresident_date, evidence=[embedded("that of a nonresident on (date)")])


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_4",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_special_accrual_tax_increase_amount(context):
    amount = fact(
        context,
        "special_accrual_tax_increase_amount",
        type="money",
        label="Amount tax would have been increased by",
    )
    return value(
        amount,
        evidence=[
            embedded("amount of $"),
            embedded("if such election had not been made, and"),
        ],
    )

@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_5",
    type="date",
    mode="user_entry",
)
def it260_1_page_1_us_treasury_bonds_due_date(context):
    due_date = fact(
        context,
        "us_treasury_bonds_due_date",
        type="date",
        label="1. Certificated U.S. Treasury bonds: Due",
    )
    return value(
        due_date,
        evidence=[
            embedded("1."),
            embedded("Certificated U.S. Treasury bonds:"),
            embedded("Due"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_us_treasury_bonds_certificate_number(context):
    cert_number = fact(
        context,
        "us_treasury_bonds_certificate_number",
        type="text",
        label="1. Certificated U.S. Treasury bonds: Registration or certificate number",
    )
    return value(
        cert_number,
        evidence=[
            embedded("1."),
            embedded("Certificated U.S. Treasury bonds:"),
            embedded("Registration or"),
            embedded("certificate number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_us_treasury_bonds_par_value(context):
    par_value = fact(
        context,
        "us_treasury_bonds_par_value",
        type="money",
        label="1. Certificated U.S. Treasury bonds: Par or face value",
    )
    return value(
        par_value,
        evidence=[
            embedded("1."),
            embedded("Certificated U.S. Treasury bonds:"),
            embedded("Par or"),
            embedded("face value"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_us_treasury_bonds_market_value(context):
    market_val = fact(
        context,
        "us_treasury_bonds_market_value",
        type="money",
        label="1. Certificated U.S. Treasury bonds: Market value (as of date of filing with Tax Department)",
    )
    return value(
        market_val,
        evidence=[
            embedded("1."),
            embedded("Certificated U.S. Treasury bonds:"),
            embedded("Market value"),
            embedded("(as of date of filing with"),
            embedded("Tax Department)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_description_line_1(context):
    desc = fact(
        context,
        "nys_bonds_description_line_1",
        type="text",
        label="2. Certificated New York State bonds: Description (line 1)",
    )
    return value(
        desc,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_description_line_2(context):
    desc = fact(
        context,
        "nys_bonds_description_line_2",
        type="text",
        label="2. Certificated New York State bonds: Description (line 2)",
    )
    return value(
        desc,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_11",
    type="date",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_due_date(context):
    due_date = fact(
        context,
        "nys_bonds_due_date",
        type="date",
        label="2. Certificated New York State bonds: Due",
    )
    return value(
        due_date,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Due"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_certificate_number(context):
    cert_number = fact(
        context,
        "nys_bonds_certificate_number",
        type="text",
        label="2. Certificated New York State bonds: Registration or certificate number",
    )
    return value(
        cert_number,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Registration or"),
            embedded("certificate number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_par_value(context):
    par_val = fact(
        context,
        "nys_bonds_par_value",
        type="money",
        label="2. Certificated New York State bonds: Par or face value",
    )
    return value(
        par_val,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Par or"),
            embedded("face value"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_nys_bonds_market_value(context):
    market_val = fact(
        context,
        "nys_bonds_market_value",
        type="money",
        label="2. Certificated New York State bonds: Market value (as of date of filing with Tax Department)",
    )
    return value(
        market_val,
        evidence=[
            embedded("2."),
            embedded("Certificated New York State bonds or bonds of any political subdivision thereof:"),
            embedded("Market value"),
            embedded("(as of date of filing with"),
            embedded("Tax Department)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def it260_1_page_1_bank_deposit_financial_institution(context):
    institution = fact(
        context,
        "bank_deposit_financial_institution",
        type="text",
        label="3. Bank passbooks and/or certificates of deposit: Bank/financial institution",
    )
    return value(
        institution,
        evidence=[
            embedded("3."),
            embedded("Bank passbooks and/or certificates of deposit:"),
            embedded("Bank/financial institution"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def it260_1_page_1_bank_deposit_amount(context):
    amount = fact(
        context,
        "bank_deposit_amount",
        type="money",
        label="3. Bank passbooks and/or certificates of deposit: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("3."),
            embedded("Bank passbooks and/or certificates of deposit:"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_1.field_17",
    type="date",
    mode="user_entry",
)
def it260_1_page_1_bank_deposit_cd_maturity_date(context):
    maturity_date = fact(
        context,
        "bank_deposit_cd_maturity_date",
        type="date",
        label="3. Bank passbooks and/or certificates of deposit: If certificate of deposit, maturity date",
    )
    return value(
        maturity_date,
        evidence=[
            embedded("3."),
            embedded("Bank passbooks and/or certificates of deposit:"),
            embedded("If certificate of deposit,"),
            embedded("maturity date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def it260_1_page_2_standby_letter_of_credit_issuer_or_confirming_bank(context):
    issuer = fact(
        context,
        "standby_letter_of_credit_issuer_or_confirming_bank",
        type="text",
        label="4. Standby letter of credit: Issuer or confirming bank",
    )
    return value(
        issuer,
        evidence=[
            embedded("4."),
            embedded("Standby letter of credit:"),
            embedded("Issuer or confirming bank"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def it260_1_page_2_standby_letter_of_credit_amount(context):
    amount = fact(
        context,
        "standby_letter_of_credit_amount",
        type="money",
        label="4. Standby letter of credit: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("4."),
            embedded("Standby letter of credit:"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_2.field_3",
    type="date",
    mode="user_entry",
)
def it260_1_page_2_standby_letter_of_credit_expiration_date(context):
    expiration_date = fact(
        context,
        "standby_letter_of_credit_expiration_date",
        type="date",
        label="4. Standby letter of credit: Expiration date",
    )
    return value(
        expiration_date,
        evidence=[
            embedded("4."),
            embedded("Standby letter of credit:"),
            embedded("Expiration date"),
        ],
    )


@field_rule(
    target="ny.source_documents.it260_1_2025_fill_in.page_2.field_4",
    type="date",
    mode="user_entry",
)
def it260_1_page_2_taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Taxpayer signature date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Signature of taxpayer"),
            embedded("Date"),
        ],
    )
