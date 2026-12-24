@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_1",
    type="date",
    mode="user_entry",
)
def fiscal_year_beginning_date(context):
    begin_date = fact(
        context,
        "fiscal_year_beginning_date",
        type="date",
        label="Taxable year beginning date",
        description="Beginning date of the taxable year, if filing for a fiscal year other than January 1–December 31, 2025.",
    )
    return value(
        begin_date,
        evidence=[
            embedded(
                "For the year January 1–December 31, 2025 or other taxable year beginning"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_2",
    type="date",
    mode="user_entry",
)
def fiscal_year_ending_date(context):
    end_date = fact(
        context,
        "fiscal_year_ending_date",
        type="date",
        label="Taxable year ending date",
        description="Ending date of the taxable year, if filing for a fiscal year other than January 1–December 31, 2025.",
    )
    return value(end_date, evidence=[embedded("ending")])


@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_3",
    type="money",
    mode="calculated",
    provides="total_tax_expected",
)
def total_tax_expected(context):
    form_type = choice(
        context,
        "form_planned_to_file",
        label="Type of form you plan to file",
        options={
            "form_1": "Form 1",
            "form_1_nr_py": "Form 1-NR/PY",
        },
        description="Select whether you plan to file Massachusetts Form 1 or Form 1-NR/PY.",
    )
    source = embedded(
        "1 Total tax you expect to owe for 2025 (Form 1, lines 28 and 34 (if applicable); Form 1-NR/PY, lines 32 and 38 (if applicable)"
    )
    if form_type == "form_1":
        total_tax = semantic_value(
            context, "return.total_tax", type="money", blank="zero"
        )
        use_tax = semantic_value(
            context, "return.use_tax", type="money", blank="zero"
        )
        return value(total_tax + use_tax, evidence=[source])
    elif form_type == "form_1_nr_py":
        total_tax = semantic_value(
            context, "total_tax", type="money", blank="zero"
        )
        use_tax = semantic_value(
            context, "use_tax_due", type="money", blank="zero"
        )
        return value(total_tax + use_tax, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_4",
    type="money",
    mode="calculated",
    provides="income_tax_withheld",
)
def income_tax_withheld(context):
    form_type = choice(
        context,
        "form_planned_to_file",
        label="Type of form you plan to file",
        options={
            "form_1": "Form 1",
            "form_1_nr_py": "Form 1-NR/PY",
        },
        description="Select whether you plan to file Massachusetts Form 1 or Form 1-NR/PY.",
    )
    source_1 = embedded(
        "2 Massachusetts income tax withheld from Form 1, lines 38, 49 and 50, if applicable);"
    )
    source_2 = embedded("Form 1-NR/PY, lines 42, 53 and 54 (if applicable).")
    if form_type == "form_1":
        withholding = semantic_value(
            context, "return.withholding.total", type="money", blank="zero"
        )
        excess_pfml = semantic_value(
            context,
            "return.excess_paid_family_leave_withholding",
            type="money",
            blank="zero",
        )
        nrw_withholding = semantic_value(
            context, "total_tax_withheld_nrw", type="money", blank="zero"
        )
        return value(
            withholding + excess_pfml + nrw_withholding,
            evidence=[source_1, source_2],
        )
    elif form_type == "form_1_nr_py":
        withholding = semantic_value(
            context,
            "total_massachusetts_income_tax_withheld",
            type="money",
            blank="zero",
        )
        excess_pfml_amount = semantic_value(
            context,
            "excess_paid_family_leave_withholding",
            type="money",
            blank="zero",
        )
        nrw_withholding = semantic_value(
            context, "total_tax_withheld_nrw", type="money", blank="zero"
        )
        return value(
            withholding + excess_pfml_amount + nrw_withholding,
            evidence=[source_1, source_2],
        )
    return no_value(evidence=[source_1, source_2])


@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_5",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_applied(context):
    overpayment = fact(
        context,
        "prior_year_overpayment_applied",
        type="money",
        label="2024 overpayment applied to 2025 estimated tax",
        description="2024 overpayment applied to your 2025 estimated tax (do not enter 2024 refund).",
    )
    return value(
        overpayment,
        evidence=[
            embedded(
                "3 2024 overpayment applied to your 2025 estimated tax (do not enter 2024 refund)."
            )
        ],
    )

@field_rule(target="ma.source_documents.2025_form_m_4868.page_1.field_6", type="money", mode="user_entry")
def massachusetts_estimated_tax_payments(context):
    payments = fact(context, "estimated_tax_payments", type="money", label="2025 Massachusetts estimated tax payments", description="Total 2025 Massachusetts estimated tax payments, not including the 2024 overpayment applied")
    return value(payments, evidence=[embedded("4 2025 Massachusetts estimated tax payments (do not include amount in line 3).")])


@field_rule(target="ma.source_documents.2025_form_m_4868.page_1.field_7", type="money", mode="calculated", provides="total_credits")
def total_credits_line_5(context):
    src = embedded("5 Credits (see Form 1, lines 29 through 31 and 43 through 47; Form 1-NR/PY, lines 33 through 35 and 47 through 51).")
    form = choice(context, "form_planned_to_file", label="Form you plan to file", options={"form_1": "Form 1, Full-Year Resident", "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident"})
    if form == "form_1":
        tax = semantic_value(context, "return.total_tax", type="money", blank="zero")
        after = semantic_value(context, "return.income_tax_after_credits", type="money", blank="zero")
        refundable = semantic_value(context, "return.total_refundable_credits", type="money", blank="zero")
        return value((tax - after) + refundable, evidence=[src])
    if form == "form_1_nr_py":
        tax = semantic_value(context, "total_tax", type="money", blank="zero")
        after = semantic_value(context, "income_tax_after_credits", type="money", blank="zero")
        refundable = semantic_value(context, "total_refundable_credits", type="money", blank="zero")
        return value((tax - after) + refundable, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ma.source_documents.2025_form_m_4868.page_1.field_8", type="money", mode="calculated", provides="total_payments_and_credits")
def total_payments_and_credits_line_6(context):
    line_2 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_4", type="money", blank="zero")
    line_3 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_5", type="money", blank="zero")
    line_4 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_6", type="money", blank="zero")
    line_5 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_7", type="money", blank="zero")
    return value(line_2 + line_3 + line_4 + line_5, evidence=[embedded("6 Total. Add lines 2 through 5.")])


@field_rule(target="ma.source_documents.2025_form_m_4868.page_1.field_9", type="money", mode="calculated", provides="amount_due")
def amount_due_line_7(context):
    src = embedded("7 Amount due. Subtract line 6 from line 1; not less than \u201c0\u201d.")
    line_1 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_3", type="money")
    if line_1 is None:
        return no_value(evidence=[src])
    line_6 = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_8", type="money", blank="zero")
    return value(max(line_1 - line_6, dollars(0)), evidence=[src])


@field_rule(target="ma.source_documents.2025_form_m_4868.page_1.field_10", type="date", mode="user_entry")
def payment_for_period_end_date(context):
    end = fact(context, "payment_period_end_date", type="date", label="Payment period end date", description="End date of the taxable period this extension payment applies to")
    return value(end, evidence=[embedded("Payment for period end date (mm/dd/yyyy)")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
    )
    return value(name, evidence=[embedded("Name of taxpayer")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_12",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_13",
    type="text",
    mode="user_entry",
)
def spouse_name(context):
    name = fact(
        context,
        "spouse_name",
        type="text",
        label="Name of taxpayer’s spouse",
    )
    return value(name, evidence=[embedded("Name of taxpayer’s spouse")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_14",
    type="text",
    mode="user_entry",
)
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Social Security number of taxpayer’s spouse",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security"),
            embedded("number of taxpayer’s spouse"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_15",
    type="choice",
    mode="choice",
)
def form_planned_to_file_form_1(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Type of form you plan to file",
        options={
            "form_1": "Form 1",
            "form_1_nr_py": "Form 1-NR/PY",
        },
    )
    if selected == "form_1":
        return value(
            "form_1",
            evidence=[
                embedded("Type of form you plan to file"),
                embedded("Form 1"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Type of form you plan to file"),
            embedded("Form 1"),
        ]
    )

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_16",
    type="choice",
    mode="choice",
)
def form_planned_to_file_form_1_nr_py(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Type of form you plan to file",
        options={
            "form_1": "Form 1",
            "form_1_nr_py": "Form 1-NR/PY",
        },
    )
    if selected == "form_1_nr_py":
        return value(
            "form_1_nr_py",
            evidence=[
                embedded("Type of form you plan to file"),
                embedded("Form 1-NR/PY"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Type of form you plan to file"),
            embedded("Form 1-NR/PY"),
        ]
    )

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_17",
    type="text",
    mode="user_entry",
)
def taxpayer_street_address(context):
    address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Mailing address",
    )
    return value(address, evidence=[embedded("Mailing address")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_18",
    type="text",
    mode="user_entry",
)
def taxpayer_city(context):
    city_val = fact(
        context,
        "taxpayer_city",
        type="text",
        label="City/Town",
    )
    return value(city_val, evidence=[embedded("City/Town")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_19",
    type="text",
    mode="user_entry",
)
def taxpayer_state(context):
    state_val = fact(
        context,
        "taxpayer_state",
        type="text",
        label="State",
    )
    return value(state_val, evidence=[embedded("State")])

@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_20",
    type="text",
    mode="user_entry",
)
def taxpayer_zip(context):
    zip_val = fact(
        context,
        "taxpayer_zip",
        type="text",
        label="Zip",
    )
    return value(zip_val, evidence=[embedded("Zip")])


@field_rule(
    target="ma.source_documents.2025_form_m_4868.page_1.field_21",
    type="money",
    mode="calculated",
    provides="amount_enclosed",
)
def amount_enclosed_voucher(context):
    src = embedded("Amount enclosed")
    due = field(context, "ma.source_documents.2025_form_m_4868.page_1.field_9", type="money")
    if due is None:
        return no_value(evidence=[src])
    return value(due, evidence=[src, embedded("7 Amount due. Subtract line 6 from line 1; not less than \u201c0\u201d")])
