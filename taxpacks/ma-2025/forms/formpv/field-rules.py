@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_1",
    type="text",
    mode="user_entry",
)
def spouse_name_pv(context):
    spouse = fact(
        context,
        "spouse_name",
        type="text",
        label="Name of taxpayer’s spouse",
    )
    return value(spouse, evidence=[embedded("Name of taxpayer’s spouse")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_2",
    type="text",
    mode="user_entry",
)
def spouse_ssn_pv(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Social Security number of taxpayer’s spouse",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number of taxpayer’s spouse")],
    )


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_address_state_pv(context):
    st = fact(
        context,
        "taxpayer_address_state",
        type="text",
        label="State",
    )
    return value(st, evidence=[embedded("State")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_address_zip_pv(context):
    zc = fact(
        context,
        "taxpayer_address_zip",
        type="text",
        label="Zip",
    )
    return value(zc, evidence=[embedded("Zip")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_pv(context):
    phone = fact(
        context,
        "taxpayer_phone",
        type="text",
        label="Phone",
    )
    return value(phone, evidence=[embedded("Phone")])

@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_6",
    type="text",
    mode="user_entry",
)
def taxpayer_email_pv(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="E-mail",
    )
    return value(email, evidence=[embedded("E-mail")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_7",
    type="boolean",
    mode="user_entry",
)
def name_or_address_changed_since_prior_year_pv(context):
    changed = fact(
        context,
        "name_or_address_changed_since_prior_year",
        type="boolean",
        label="Fill in if name/address changed since 2024",
    )
    return value(
        changed,
        evidence=[embedded("Fill in if name/address changed since 2024")],
    )


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_8",
    type="date",
    mode="user_entry",
)
def payment_period_end_date_pv(context):
    end_date = fact(
        context,
        "payment_period_end_date",
        type="date",
        label="Payment for period end date (mm/dd/yyyy)",
    )
    return value(
        end_date,
        evidence=[embedded("Payment for period end date (mm/dd/yyyy)")],
    )


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_9",
    type="text",
    mode="user_entry",
)
def taxpayer_name_pv(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
    )
    return value(name, evidence=[embedded("Name of taxpayer")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_pv(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_11",
    type="money",
    mode="calculated",
    provides="payment_voucher_amount_enclosed",
)
def payment_voucher_amount_enclosed_pv(context):
    form1_due = semantic_value(context, "return.tax_due", type="money", blank="zero")
    nrpy_due = semantic_value(context, "tax_due", type="money", blank="zero")
    m2210_penalty = semantic_value(
        context,
        "underpayment_penalty_total",
        type="money",
        blank="zero",
    )
    form1_refund = semantic_value(
        context,
        "return.refund_amount",
        type="money",
        blank="zero",
    )
    nrpy_refund = semantic_value(context, "refund_amount", type="money", blank="zero")
    form1_tax = semantic_value(
        context,
        "return.income_tax_after_credits_contributions_use_tax_and_hc_penalty",
        type="money",
    )
    form1_payments = semantic_value(
        context,
        "return.total_payments_and_refundable_credits",
        type="money",
    )
    nrpy_tax = semantic_value(
        context,
        "total_tax_after_credits_and_additions",
        type="money",
    )
    nrpy_payments = semantic_value(
        context,
        "total_payments_and_refundable_credits",
        type="money",
    )
    interest = dollars(0)
    penalty = dollars(0)
    if form1_tax is not None or form1_payments is not None:
        f1_int = fact(
            context,
            "return.interest_due",
            type="money",
            label="Interest",
        )
        f1_pen = fact(
            context,
            "return.penalty_due",
            type="money",
            label="Penalty",
        )
        if f1_int is not None:
            interest = interest + max(f1_int, dollars(0))
        if f1_pen is not None:
            penalty = penalty + max(f1_pen, dollars(0))
    if nrpy_tax is not None or nrpy_payments is not None:
        nr_int = fact(
            context,
            "interest_amount",
            type="money",
            label="Interest",
        )
        nr_pen = fact(
            context,
            "penalty_amount",
            type="money",
            label="Penalty",
        )
        if nr_int is not None:
            interest = interest + max(nr_int, dollars(0))
        if nr_pen is not None:
            penalty = penalty + max(nr_pen, dollars(0))
    amount = max(
        (form1_due + nrpy_due) + interest + penalty + m2210_penalty - (form1_refund + nrpy_refund),
        dollars(0),
    )
    return value(amount, evidence=[embedded("Amount enclosed")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_12",
    type="text",
    mode="user_entry",
)
def taxpayer_address_street_pv(context):
    street = fact(
        context,
        "taxpayer_address_street",
        type="text",
        label="Street address",
    )
    return value(street, evidence=[embedded("Street address")])


@field_rule(
    target="ma.source_documents.2025_form_pv.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_address_city_pv(context):
    city = fact(
        context,
        "taxpayer_address_city",
        type="text",
        label="City/Town",
    )
    return value(city, evidence=[embedded("City/Town")])
