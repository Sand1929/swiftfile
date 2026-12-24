@field_rule(target="ma.source_documents.2025_schedule_c.page_1.field_1", type="text", mode="user_entry")
def proprietor_first_name(context):
    first_name = fact(
        context,
        "proprietor_first_name",
        type="text",
        label="Proprietor's first name",
    )
    return value(first_name, evidence=[embedded("FIRST NAME")])


@field_rule(target="ma.source_documents.2025_schedule_c.page_1.field_2", type="text", mode="user_entry")
def proprietor_middle_initial(context):
    middle_initial = fact(
        context,
        "proprietor_middle_initial",
        type="text",
        label="Proprietor's middle initial",
    )
    return value(middle_initial, evidence=[embedded("M.I.")])


@field_rule(target="ma.source_documents.2025_schedule_c.page_1.field_3", type="text", mode="user_entry")
def proprietor_last_name(context):
    last_name = fact(
        context,
        "proprietor_last_name",
        type="text",
        label="Proprietor's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(target="ma.source_documents.2025_schedule_c.page_1.field_4", type="text", mode="user_entry")
def proprietor_ssn(context):
    ssn = fact(
        context,
        "proprietor_ssn",
        type="text",
        label="Social Security number of proprietor",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER OF PROPRIETOR")])


@field_rule(target="ma.source_documents.2025_schedule_c.page_1.field_5", type="text", mode="user_entry")
def business_name(context):
    b_name = fact(
        context,
        "business_name",
        type="text",
        label="Business name",
    )
    return value(b_name, evidence=[embedded("BUSINESS NAME")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_6",
    type="text",
    mode="user_entry",
)
def schedule_c_business_ein(context):
    ein = fact(
        context,
        "business_ein",
        type="text",
        label="Employer Identification Number (if any)",
    )
    return value(ein, evidence=[embedded("EMPLOYER IDENTIFICATION NUMBER(if any)")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_c_business_profession_product_service(context):
    profession = fact(
        context,
        "business_profession_product_service",
        type="text",
        label="Main business or profession, including product or service",
    )
    return value(
        profession,
        evidence=[
            embedded("MAIN BUSINESS OR PROFESSION, INCLUDING PRODUCT OR SERVICE")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_8",
    type="text",
    mode="user_entry",
)
def schedule_c_principal_business_code(context):
    code = fact(
        context,
        "principal_business_code",
        type="text",
        label="Principal business code (from U.S. Schedule C)",
    )
    return value(
        code, evidence=[embedded("PRINCIPAL BUSINESS CODE (from U.S. Schedule C)")]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_9",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_street(context):
    street = fact(
        context,
        "business_address_street",
        type="text",
        label="Business mailing address",
    )
    return value(
        street,
        evidence=[
            embedded(
                "MAILING ADDRESS (no. & street; apt./suite/postal box). If you have a foreign address, also complete line below."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_10",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_city(context):
    city = fact(
        context,
        "business_address_city",
        type="text",
        label="Business city or town",
    )
    return value(city, evidence=[embedded("CITY/TOWN")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_state(context):
    state = fact(
        context,
        "business_address_state",
        type="text",
        label="Business state",
    )
    return value(state, evidence=[embedded("STATE")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_12",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_zip(context):
    zip_code = fact(
        context,
        "business_address_zip",
        type="text",
        label="Business ZIP code",
    )
    return value(zip_code, evidence=[embedded("ZIP")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_foreign_province(context):
    province = fact(
        context,
        "business_address_foreign_province",
        type="text",
        label="Business foreign province, state, or county",
    )
    return value(province, evidence=[embedded("FOREIGN PROVINCE/STATE/COUNTY")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_14",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_foreign_country(context):
    country = fact(
        context,
        "business_address_foreign_country",
        type="text",
        label="Business foreign country or country code",
    )
    return value(
        country, evidence=[embedded("FOREIGN COUNTRY (OR COUNTRY CODE)")]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_15",
    type="text",
    mode="user_entry",
)
def schedule_c_business_address_foreign_postal_code(context):
    postal_code = fact(
        context,
        "business_address_foreign_postal_code",
        type="text",
        label="Business foreign postal code",
    )
    return value(postal_code, evidence=[embedded("FOREIGN POSTAL CODE")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_16",
    type="whole_number",
    mode="user_entry",
)
def schedule_c_business_number_of_employees(context):
    employees = fact(
        context,
        "business_number_of_employees",
        type="whole_number",
        label="Number of employees",
    )
    return value(
        employees,
        evidence=[
            embedded("ENTER THE NUMBER OF EMPLOYEES"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                "You must enter the\nnumber of your employees in the space provided.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_17",
    type="choice",
    mode="choice",
)
def schedule_c_accounting_method_cash(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (specify)",
        },
    )
    form_ev = embedded("Fill in accounting method: Cash Accrual Other (specify)")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "If you filed a return on the accrual basis last year,\nyour return for this year must be on the same\nbasis.",
    )
    if method == "cash":
        return value("cash", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_18",
    type="choice",
    mode="choice",
)
def schedule_c_accounting_method_accrual(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (specify)",
        },
    )
    form_ev = embedded("Fill in accounting method: Cash Accrual Other (specify)")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "If you filed a return on the accrual basis last year,\nyour return for this year must be on the same\nbasis.",
    )
    if method == "accrual":
        return value("accrual", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_19",
    type="choice",
    mode="choice",
)
def schedule_c_accounting_method_other(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (specify)",
        },
    )
    form_ev = embedded("Fill in accounting method: Cash Accrual Other (specify)")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "If you filed a return on the accrual basis last year,\nyour return for this year must be on the same\nbasis.",
    )
    if method == "other":
        return value("other", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_20",
    type="text",
    mode="user_entry",
)
def schedule_c_accounting_method_other_description(context):
    other_method = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_19",
        type="choice",
    )
    form_ev = embedded("Other (specify)")
    if other_method != "other":
        return no_value(evidence=[form_ev])
    description = fact(
        context,
        "accounting_method_other_description",
        type="text",
        label="Other accounting method (specify)",
    )
    return value(description, evidence=[form_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def schedule_c_materially_participated_in_business(context):
    participated = fact(
        context,
        "materially_participated_in_business",
        type="boolean",
        label="Materially participated in business operations",
    )
    return value(
        participated,
        evidence=[
            embedded(
                "Fill in if you materially participated in the operation of this business during 2025 (see line 33 instructions)"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def schedule_c_started_or_acquired_business_during_tax_year(context):
    started_or_acquired = fact(
        context,
        "started_or_acquired_business_during_tax_year",
        type="boolean",
        label="Started or acquired business during 2025",
    )
    return value(
        started_or_acquired,
        evidence=[
            embedded("Fill in if you started or acquired this business during 2025")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def schedule_c_made_payments_requiring_1099(context):
    made_payments = fact(
        context,
        "made_payments_requiring_1099",
        type="boolean",
        label="Made payments requiring Form 1099",
    )
    return value(
        made_payments,
        evidence=[
            embedded(
                "Fill in if you made any payments in 2025 that would require you to file Form(s) 1099"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def schedule_c_has_suspended_pal_related_to_schedule(context):
    has_suspended = fact(
        context,
        "has_suspended_pal_related_to_schedule",
        type="boolean",
        label="Suspended passive-activity loss related to this schedule",
    )
    return value(
        has_suspended,
        evidence=[
            embedded(
                "Fill in if you have any suspended PAL related to this schedule. See instructions and line 36"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def schedule_c_claimed_small_business_energy_sales_tax_exemption(context):
    claimed_exemption = fact(
        context,
        "claimed_small_business_energy_sales_tax_exemption",
        type="boolean",
        label="Claimed small business energy sales tax exemption",
    )
    return value(
        claimed_exemption,
        evidence=[
            embedded(
                "Fill in if you claimed the small business exemption from the sales tax on purchases of taxable energy or heating fuel during 2025"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_26",
    type="boolean",
    mode="user_entry",
)
def schedule_c_income_reported_on_w2_statutory_employee(context):
    statutory_employee = fact(
        context,
        "income_reported_on_w2_statutory_employee",
        type="boolean",
        label="Income reported on Form W-2 as statutory employee",
    )
    return value(
        statutory_employee,
        evidence=[
            embedded(
                "Fill in if this income was reported to you on Form W-2 and the “Statutory employee” box on that form was checked"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_27",
    type="boolean",
    mode="user_entry",
)
def schedule_c_interest_or_dividend_reported_on_us_schedule_c(context):
    has_interest_or_dividend = fact(
        context,
        "interest_or_dividend_reported_on_us_schedule_c",
        type="boolean",
        label="Interest or dividends reported on U.S. Schedule C, lines 1 and/or 6",
    )
    return value(
        has_interest_or_dividend,
        evidence=[
            embedded(
                "Fill in if interest or dividend reported on U.S. Schedule C, lines 1 and/or 6"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0002",
                "and dividend income reported on U.S.\nSchedule C, lines 1 and/or 6, fill in the oval and\nenter that amount in the space provided and in\nMassachusetts Schedule B, line 3.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule_c_interest_and_dividends_excluded_amount(context):
    has_interest_or_dividend = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_27",
        type="boolean",
    )
    form_ev = embedded(
        "Do not include interest and dividends in Schedule C, lines 1 and 4. Enter this amount here and on Schedule B, line 3. See instructions"
    )
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0002",
        "and dividend income reported on U.S.\nSchedule C, lines 1 and/or 6, fill in the oval and\nenter that amount in the space provided and in\nMassachusetts Schedule B, line 3.",
    )
    if has_interest_or_dividend is not True:
        return no_value(evidence=[form_ev, instr_ev])
    excluded_amount = fact(
        context,
        "interest_and_dividends_excluded_amount",
        type="money",
        label="Interest and dividends excluded from Schedule C",
        description="Interest (other than from Massachusetts banks) and dividend income reported on U.S. Schedule C, lines 1 and/or 6, excluded from Massachusetts Schedule C, lines 1 and 4 and reported on Schedule B, line 3.",
    )
    return value(excluded_amount, evidence=[form_ev, instr_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule_c_gross_receipts_or_sales(context):
    receipts = fact(
        context,
        "gross_receipts_or_sales",
        type="money",
        label="Gross receipts or sales",
        description="Gross receipts or sales from your business, including Form 1099-MISC trade or business amounts and statutory employee Form W-2 box 1 income, excluding interest (other than from Massachusetts banks) and dividend income.",
    )
    return value(
        receipts,
        evidence=[
            embedded("1 a. Gross receipts or sales."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0003",
                "In the boxes provided, enter gross receipts or\nsales from your business.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_30",
    type="money",
    mode="user_entry",
)
def schedule_c_returns_and_allowances(context):
    returns_and_allowances = fact(
        context,
        "returns_and_allowances",
        type="money",
        label="Returns and allowances",
    )
    return value(
        returns_and_allowances,
        evidence=[embedded("b. Returns and allowances")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_31",
    type="boolean",
    mode="calculated",
    provides="gross_receipts_less_returns_is_loss",
)
def schedule_c_gross_receipts_less_returns_is_loss(context):
    line_1a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_1b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_30",
        type="money",
        blank="zero",
    )
    net_receipts = line_1a - line_1b
    return value(
        net_receipts < dollars(0),
        evidence=[
            embedded("a – b = 1"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_32",
    type="money",
    mode="calculated",
    provides="gross_receipts_less_returns_and_allowances",
)
def schedule_c_gross_receipts_less_returns_and_allowances(context):
    line_1a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_1b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_30",
        type="money",
        blank="zero",
    )
    net_receipts = line_1a - line_1b
    return value(
        abs(net_receipts),
        evidence=[
            embedded("a – b = 1"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_33",
    type="money",
    mode="copied",
)
def schedule_c_cost_of_goods_sold(context):
    cogs = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_19",
        type="money",
    )
    form_ev = embedded("2 Cost of goods sold and/or operations (Schedule C-1, line 8)")
    if cogs is None:
        return no_value(evidence=[form_ev])
    return value(cogs, evidence=[form_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_34",
    type="boolean",
    mode="calculated",
    provides="gross_profit_is_loss",
)
def schedule_c_gross_profit_is_loss(context):
    line_1_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_31",
        type="boolean",
    )
    line_1_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_33",
        type="money",
        blank="zero",
    )
    signed_line_1 = -line_1_amount if line_1_is_loss else line_1_amount
    profit = signed_line_1 - line_2
    return value(
        profit < dollars(0),
        evidence=[
            embedded("Gross profit. Subtract line 2 from line 1"),
            embedded(
                "If any line shows a loss, mark an X in box at left of the line."
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_35",
    type="money",
    mode="calculated",
    provides="gross_profit",
)
def schedule_c_gross_profit(context):
    line_1_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_31",
        type="boolean",
    )
    line_1_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_33",
        type="money",
        blank="zero",
    )
    signed_line_1 = -line_1_amount if line_1_is_loss else line_1_amount
    profit = signed_line_1 - line_2
    return value(
        abs(profit),
        evidence=[
            embedded("Gross profit. Subtract line 2 from line 1"),
            embedded(
                "If any line shows a loss, mark an X in box at left of the line."
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_36",
    type="money",
    mode="user_entry",
)
def schedule_c_other_income(context):
    other_income = fact(
        context,
        "other_income",
        type="money",
        label="Other business income",
        description="Other business income, including bartering income at fair market value. Do not include interest income (other than from Massachusetts banks) and dividends.",
    )
    return value(
        other_income,
        evidence=[
            embedded(
                "4 Other income. Do not include interest income (other than from Mass. banks) and dividends"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0004",
                "If you received bartering income, you must report\nthe fair market value of goods or services received\nin payment for your goods and services in line 4.\n\nDo not include interest income (other than from\nMassachusetts banks) and dividends here.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_37",
    type="boolean",
    mode="calculated",
    provides="gross_income_is_loss",
)
def schedule_c_gross_income_is_loss(context):
    line_3_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_34",
        type="boolean",
    )
    line_3_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_36",
        type="money",
        blank="zero",
    )
    signed_line_3 = -line_3_amount if line_3_is_loss else line_3_amount
    gross = signed_line_3 + line_4
    return value(
        gross < dollars(0),
        evidence=[
            embedded("5 Gross income. Add line 3 and line 4"),
            embedded(
                "If any line shows a loss, mark an X in box at left of the line."
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_38",
    type="money",
    mode="calculated",
    provides="gross_income",
)
def schedule_c_gross_income(context):
    line_3_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_34",
        type="boolean",
    )
    line_3_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_36",
        type="money",
        blank="zero",
    )
    signed_line_3 = -line_3_amount if line_3_is_loss else line_3_amount
    gross = signed_line_3 + line_4
    return value(
        abs(gross),
        evidence=[
            embedded("5 Gross income. Add line 3 and line 4"),
            embedded(
                "If any line shows a loss, mark an X in box at left of the line."
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_c_advertising_expense(context):
    amount = fact(
        context,
        "advertising_expense",
        type="money",
        label="Advertising expenses",
    )
    return value(amount, evidence=[embedded("6 Advertising")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_40",
    type="money",
    mode="user_entry",
)
def schedule_c_bad_debts_from_sales_or_services(context):
    amount = fact(
        context,
        "bad_debts_from_sales_or_services",
        type="money",
        label="Bad debts from sales or services",
    )
    return value(
        amount,
        evidence=[embedded("7 Bad debts from sales or services")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_41",
    type="money",
    mode="user_entry",
)
def schedule_c_car_and_truck_expenses(context):
    amount = fact(
        context,
        "car_and_truck_expenses",
        type="money",
        label="Car and truck expenses",
    )
    return value(amount, evidence=[embedded("8 Car and truck expenses")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_42",
    type="money",
    mode="user_entry",
)
def schedule_c_commissions_and_fees(context):
    amount = fact(
        context,
        "commissions_and_fees",
        type="money",
        label="Commissions and fees",
    )
    return value(amount, evidence=[embedded("9 a. Commissions and fees.")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_43",
    type="money",
    mode="user_entry",
)
def schedule_c_contract_labor(context):
    amount = fact(
        context,
        "contract_labor",
        type="money",
        label="Contract labor",
    )
    return value(amount, evidence=[embedded("b. Contract Labor")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_44",
    type="money",
    mode="calculated",
    provides="commissions_and_contract_labor_total",
)
def schedule_c_commissions_and_contract_labor_total(context):
    line_9a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_42",
        type="money",
        blank="zero",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_43",
        type="money",
        blank="zero",
    )
    return value(line_9a + line_9b, evidence=[embedded("a + b = 9")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_c_depletion_expense(context):
    amount = fact(
        context,
        "depletion_expense",
        type="money",
        label="Depletion",
    )
    return value(amount, evidence=[embedded("10 Depletion")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_46",
    type="money",
    mode="user_entry",
)
def schedule_c_depreciation_and_section_179_deduction(context):
    amount = fact(
        context,
        "depreciation_and_section_179_deduction",
        type="money",
        label="Depreciation and Section 179 deduction",
    )
    return value(
        amount,
        evidence=[embedded("11 Depreciation and Section 179 deduction")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_47",
    type="money",
    mode="user_entry",
)
def schedule_c_employee_benefit_programs(context):
    amount = fact(
        context,
        "employee_benefit_programs",
        type="money",
        label="Employee benefit programs (other than in line 17)",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Employee benefit programs (other than in line 17)")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_1.field_48",
    type="money",
    mode="user_entry",
)
def schedule_c_insurance_other_than_health(context):
    amount = fact(
        context,
        "insurance_other_than_health",
        type="money",
        label="Insurance (other than health)",
    )
    return value(
        amount,
        evidence=[embedded("13 Insurance (other than health)")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_c_page_2_proprietor_ssn(context):
    ssn = fact(
        context,
        "proprietor_ssn",
        type="text",
        label="Social Security number of proprietor",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_2",
    type="money",
    mode="user_entry",
)
def schedule_c_mortgage_interest_paid_to_financial_institutions(context):
    amount = fact(
        context,
        "mortgage_interest_paid_to_financial_institutions",
        type="money",
        label="Mortgage interest paid to financial institutions",
    )
    return value(
        amount,
        evidence=[
            embedded("14 a. Mortgage interest paid to financial institutions")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_3",
    type="money",
    mode="user_entry",
)
def schedule_c_other_interest_expense(context):
    amount = fact(
        context,
        "other_interest_expense",
        type="money",
        label="Other business interest",
        description="Other deductible business interest, taking into account the Massachusetts business interest deduction limitation under IRC section 163(j) based on 2024 rules.",
    )
    return value(
        amount,
        evidence=[
            embedded("b. Other interest"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0015",
                "Taxpayers should take the Massachusetts limitation\ninto account when calculating the amount of interest\nentered on Line 14b.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_4",
    type="boolean",
    mode="calculated",
    provides="interest_expense_total_is_loss",
)
def schedule_c_interest_expense_total_is_loss(context):
    line_14a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_14b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_3",
        type="money",
        blank="zero",
    )
    total = line_14a + line_14b
    return value(
        total < dollars(0),
        evidence=[
            embedded("a + b = 14"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_5",
    type="money",
    mode="calculated",
    provides="interest_expense_total",
)
def schedule_c_interest_expense_total(context):
    line_14a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_14b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_3",
        type="money",
        blank="zero",
    )
    total = line_14a + line_14b
    return value(
        abs(total),
        evidence=[
            embedded("a + b = 14"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_6",
    type="money",
    mode="user_entry",
)
def schedule_c_legal_and_professional_services(context):
    amount = fact(
        context,
        "legal_and_professional_services",
        type="money",
        label="Legal and professional services",
    )
    return value(
        amount,
        evidence=[embedded("15 Legal and professional services")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_7",
    type="money",
    mode="user_entry",
)
def schedule_c_office_expense(context):
    amount = fact(
        context,
        "office_expense",
        type="money",
        label="Office expense",
    )
    return value(amount, evidence=[embedded("16 Office expense")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_8",
    type="money",
    mode="user_entry",
)
def schedule_c_pension_and_profit_sharing_plans(context):
    amount = fact(
        context,
        "pension_and_profit_sharing_plans",
        type="money",
        label="Pension and profit-sharing plans",
    )
    return value(
        amount,
        evidence=[embedded("17 Pension and profit-sharing plans")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_9",
    type="money",
    mode="user_entry",
)
def schedule_c_rent_or_lease_vehicles_machinery_and_equipment(context):
    amount = fact(
        context,
        "rent_or_lease_vehicles_machinery_and_equipment",
        type="money",
        label="Rent or lease of vehicles, machinery, and equipment",
    )
    return value(
        amount,
        evidence=[embedded("18 a. Vehicles, machinery and equipment")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_10",
    type="money",
    mode="user_entry",
)
def schedule_c_rent_or_lease_other_business_property(context):
    amount = fact(
        context,
        "rent_or_lease_other_business_property",
        type="money",
        label="Rent or lease of other business property",
    )
    return value(
        amount,
        evidence=[embedded("b. Other business property")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_11",
    type="boolean",
    mode="calculated",
    provides="rent_or_lease_total_is_loss",
)
def schedule_c_rent_or_lease_total_is_loss(context):
    line_18a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_18b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_10",
        type="money",
        blank="zero",
    )
    total = line_18a + line_18b
    return value(
        total < dollars(0),
        evidence=[
            embedded("a + b = 18"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_12",
    type="money",
    mode="calculated",
    provides="rent_or_lease_total",
)
def schedule_c_rent_or_lease_total(context):
    line_18a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_18b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_10",
        type="money",
        blank="zero",
    )
    total = line_18a + line_18b
    return value(
        abs(total),
        evidence=[
            embedded("a + b = 18"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_13",
    type="money",
    mode="user_entry",
)
def schedule_c_repairs_and_maintenance_expense(context):
    amount = fact(
        context,
        "repairs_and_maintenance_expense",
        type="money",
        label="Repairs and maintenance",
    )
    return value(
        amount,
        evidence=[embedded("19 Repairs and maintenance")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_14",
    type="money",
    mode="user_entry",
)
def schedule_c_supplies_expense(context):
    amount = fact(
        context,
        "supplies_expense",
        type="money",
        label="Supplies (not included on Schedule C-1)",
    )
    return value(
        amount,
        evidence=[embedded("20 Supplies (not included on Schedule C-1)")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_15",
    type="money",
    mode="user_entry",
)
def schedule_c_taxes_and_licenses_expense(context):
    amount = fact(
        context,
        "taxes_and_licenses_expense",
        type="money",
        label="Taxes and licenses",
    )
    return value(
        amount,
        evidence=[embedded("21 Taxes and licenses")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_16",
    type="money",
    mode="user_entry",
)
def schedule_c_travel_expense(context):
    amount = fact(
        context,
        "travel_expense",
        type="money",
        label="Travel",
        description="Lodging and transportation expenses connected with overnight business travel while away from your tax home, excluding meals and entertainment.",
    )
    return value(
        amount,
        evidence=[
            embedded("22 Travel"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0010",
                "Enter your expenses for lodging and transporta\u00ad\ntion connected with overnight travel for business\nwhile away from your tax home.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_17",
    type="money",
    mode="calculated",
    provides="deductible_meals_expense",
)
def schedule_c_deductible_meals_expense(context):
    meals_100_actual = fact(
        context,
        "business_meals_100_percent_expenses",
        type="money",
        label="Actual business meal expenses qualifying for 100% deduction",
        description="Actual cost of business meals qualifying for the 100% deduction: meals and incidentals furnished or reimbursed to an employee and treated as wages subject to withholding, meals and incidentals provided to a nonemployee includible in gross income and reported on Form 1099-NEC, or food consumed by daycare recipients (or standard meal and snack rates for qualifying family daycare providers).",
    )
    meals_80_actual = fact(
        context,
        "business_meals_80_percent_dot_expenses",
        type="money",
        label="Actual business meal expenses subject to DOT hours-of-service limits",
        description="Actual cost (or standard meal allowance while traveling away from home) of business meals consumed during, or incident to, any period of duty subject to Department of Transportation (DOT) hours-of-service limits (80% deductible).",
    )
    meals_50_actual = fact(
        context,
        "business_meals_50_percent_expenses",
        type="money",
        label="Actual general business meal expenses",
        description="Actual cost (or standard meal allowance while traveling away from home) of general business meal expenses subject to the 50% deduction limit.",
    )
    line_1 = (
        meals_100_actual if meals_100_actual is not None else dollars(0)
    ) * 1.0
    line_2 = (
        meals_80_actual if meals_80_actual is not None else dollars(0)
    ) * 0.80
    line_3 = (
        meals_50_actual if meals_50_actual is not None else dollars(0)
    ) * 0.50
    total_deductible_meals = round_cents(line_1 + line_2 + line_3)
    return value(
        total_deductible_meals,
        evidence=[
            embedded(
                "23 Deductible meals. See instructions for appropriate percentage subject to limitations"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "Generally, you may deduct only 50% of your",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "Business meals are 100% deductible if:",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "is 80% of business meals consumed\nduring, or incident to, any period of duty for which\nthose limits are in effect.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "Daycare providers can deduct 100% of the actual\ncost of food consumed by daycare recipients.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0012",
                "Schedule C, Line 23 Worksheet\n\n1. 100% deductible meals . . .\n\n2. 80% deductible meals . . .\n\n3. 50% deductible meals . . .\n\n4. Total deductible meals Add lines 1 through 3\nEnter here and on\nSchedule C, line 23 . . . . .",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_18",
    type="money",
    mode="user_entry",
)
def schedule_c_utilities_expense(context):
    amount = fact(
        context,
        "utilities_expense",
        type="money",
        label="Utilities",
    )
    return value(amount, evidence=[embedded("24 Utilities")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_19",
    type="money",
    mode="user_entry",
)
def schedule_c_wages_expense(context):
    amount = fact(
        context,
        "wages_expense",
        type="money",
        label="Wages (before U.S. jobs credit)",
    )
    return value(
        amount,
        evidence=[embedded("25 Wages (before U.S. jobs credit)")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_20",
    type="money",
    mode="user_entry",
)
def schedule_c_other_expenses(context):
    amount = fact(
        context,
        "other_expenses",
        type="money",
        label="Other expenses",
        description="Other deductible business expenses, adjusted to exclude federal IRC section 174A domestic research and experimental expense deductions (not less than 0; report any excess on Schedule X, line 4), and including ordinary and necessary business expenses of a licensed Massachusetts marijuana business otherwise disallowed under IRC section 280E.",
    )
    return value(
        amount,
        evidence=[
            embedded("26 Other expenses"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0013",
                "the taxpayer should adjust Line 26 by sub\u00ad\ntracting the amount of the federal domestic re\u00ad\nsearch and experimental expense deduction from\nthe cumulative amount of other expenses on Line\n26.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0014",
                "These ordinary and\nnecessary trade or business expenses should be\nincluded on Schedule C, line 26 \u201cOther expenses.\u201d",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_21",
    type="money",
    mode="calculated",
    provides="total_expenses",
)
def schedule_c_total_expenses(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_39",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_45",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_48",
        type="money",
        blank="zero",
    )
    line_14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_4",
        type="boolean",
    )
    line_14_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_18_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_11",
        type="boolean",
    )
    line_18_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_20",
        type="money",
        blank="zero",
    )
    signed_line_14 = -line_14_amount if line_14_is_loss else line_14_amount
    signed_line_18 = -line_18_amount if line_18_is_loss else line_18_amount
    total = sum(
        [
            line_6,
            line_7,
            line_8,
            line_9,
            line_10,
            line_11,
            line_12,
            line_13,
            signed_line_14,
            line_15,
            line_16,
            line_17,
            signed_line_18,
            line_19,
            line_20,
            line_21,
            line_22,
            line_23,
            line_24,
            line_25,
            line_26,
        ]
    )
    return value(
        total,
        evidence=[
            embedded("27 Total expenses. Add lines 6 through 26"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_22",
    type="boolean",
    mode="calculated",
    provides="tentative_profit_or_loss_is_loss",
)
def schedule_c_tentative_profit_or_loss_is_loss(context):
    line_5_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_37",
        type="boolean",
    )
    line_5_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_21",
        type="money",
        blank="zero",
    )
    signed_line_5 = -line_5_amount if line_5_is_loss else line_5_amount
    diff = signed_line_5 - line_27
    return value(
        diff < dollars(0),
        evidence=[
            embedded("28 Tentative profit or loss. Subtract line 27 from line 5"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_23",
    type="money",
    mode="calculated",
    provides="tentative_profit_or_loss",
)
def schedule_c_tentative_profit_or_loss(context):
    line_5_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_37",
        type="boolean",
    )
    line_5_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_21",
        type="money",
        blank="zero",
    )
    signed_line_5 = -line_5_amount if line_5_is_loss else line_5_amount
    diff = signed_line_5 - line_27
    return value(
        abs(diff),
        evidence=[
            embedded("28 Tentative profit or loss. Subtract line 27 from line 5"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_24",
    type="money",
    mode="user_entry",
)
def schedule_c_business_use_of_home_expenses(context):
    amount = fact(
        context,
        "business_use_of_home_expenses",
        type="money",
        label="Expenses for business use of your home",
    )
    return value(
        amount,
        evidence=[embedded("29 Expenses for business use of your home")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_25",
    type="money",
    mode="user_entry",
)
def schedule_c_abandoned_building_renovation_deduction(context):
    amount = fact(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        label="Abandoned Building Renovation Deduction",
        description="10% of the costs incurred in renovating a qualifying abandoned building located in an Economic Opportunity Area (EOA) designated as abandoned by the Economic Assistance Coordinating Council.",
    )
    return value(
        amount,
        evidence=[
            embedded("30 Abandoned Building Renovation Deduction"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0015",
                "In line 30 enter 10% of the costs of renovating a\nqualifying abandoned building.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_26",
    type="boolean",
    mode="calculated",
    provides="profit_or_loss_is_loss",
)
def schedule_c_profit_or_loss_is_loss(context):
    line_28_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_22",
        type="boolean",
    )
    line_28_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_25",
        type="money",
        blank="zero",
    )
    signed_line_28 = -line_28_amount if line_28_is_loss else line_28_amount
    diff = signed_line_28 - (line_29 + line_30)
    return value(
        diff < dollars(0),
        evidence=[
            embedded(
                "Profit or loss. Subtract total of line 29 and 30 from line 28. If a profit enter here and on line 34."
            ),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0016",
                "Subtract the total of line 29 and line 30 from line\n28. If a profit enter here and on line 34. If a loss\nenter here and go to line 32.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_27",
    type="money",
    mode="calculated",
    provides="profit_or_loss",
)
def schedule_c_profit_or_loss(context):
    line_28_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_22",
        type="boolean",
    )
    line_28_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_25",
        type="money",
        blank="zero",
    )
    signed_line_28 = -line_28_amount if line_28_is_loss else line_28_amount
    diff = signed_line_28 - (line_29 + line_30)
    return value(
        abs(diff),
        evidence=[
            embedded(
                "Profit or loss. Subtract total of line 29 and 30 from line 28. If a profit enter here and on line 34."
            ),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0016",
                "Subtract the total of line 29 and line 30 from line\n28. If a profit enter here and on line 34. If a loss\nenter here and go to line 32.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_28",
    type="boolean",
    mode="calculated",
    provides="deductible_loss_is_loss",
)
def schedule_c_deductible_loss_is_loss(context):
    line_32 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_29",
        type="money",
    )
    form_ev = embedded(
        "32 Deductible loss. If you have a loss on line 31 it may be limited. See line 33"
    )
    loss_box_ev = embedded("If showing a loss, mark an X in box at left")
    instr_32 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0017",
        "If line 31 is a loss do not enter the loss in line\n32 until you have applied the at-risk rules and the\npassive-activity loss rules.",
    )
    if line_32 is None:
        return no_value(evidence=[form_ev, loss_box_ev, instr_32])
    return value(line_32 > dollars(0), evidence=[form_ev, loss_box_ev, instr_32])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_29",
    type="money",
    mode="calculated",
    provides="deductible_loss",
)
def schedule_c_deductible_loss(context):
    line_31_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_26",
        type="boolean",
    )
    line_31_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_27",
        type="money",
        blank="zero",
    )
    form_ev = embedded(
        "32 Deductible loss. If you have a loss on line 31 it may be limited. See line 33"
    )
    instr_32 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0017",
        "If line 31 is a loss do not enter the loss in line\n32 until you have applied the at-risk rules and the\npassive-activity loss rules.",
    )
    if not line_31_is_loss:
        return no_value(evidence=[form_ev, instr_32])
    at_risk = choice(
        context,
        "investment_at_risk",
        label="Investment at risk",
        description="Indicate whether all of your investment in this business is at risk (line 33a) or only some of your investment is at risk (line 33b).",
        options={
            "all_at_risk": "All investment is at risk",
            "some_not_at_risk": "Some investment is not at risk",
        },
    )
    materially_participated = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_21",
        type="boolean",
    )
    if at_risk == "all_at_risk" and materially_participated is True:
        instr_33_all = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0018",
            "Fill in the oval in line 33a if all of your investment\nis at risk. Enter your loss from line 31 on line 32.",
        )
        return value(line_31_amount, evidence=[form_ev, instr_32, instr_33_all])
    allowable_limited_loss = fact(
        context,
        "schedule_c_allowable_limited_loss",
        type="money",
        label="Allowable loss from pro forma U.S. Form 6198 and/or Form 8582",
        description="Enter as a positive amount your allowable Massachusetts loss figured on a pro forma U.S. Form 6198 (if some investment is not at risk) and/or a pro forma U.S. Form 8582 (if you did not materially participate in the operation of this business). Enter 0 if your at-risk amount is 0 or less.",
    )
    if (at_risk is None or materially_participated is None) and allowable_limited_loss is None:
        return no_value(evidence=[form_ev, instr_32])
    allowable = (
        allowable_limited_loss
        if allowable_limited_loss is not None
        else dollars(0)
    )
    deductible = min(max(allowable, dollars(0)), line_31_amount)
    instr_33_limited = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0018",
        "To determine the amount of\nyour allowable loss, complete a pro forma copy\nof U.S. Form 6198 that reflects only income being\nreported on your Massachusetts return. Enter the\namount calculated on U.S. Form 6198 in line 32. If\nyou did not materially participate in the operation\nof this business, your loss is further limited. Use\nthe amounts calculated on your pro forma U.S.\nForm 6198 to complete a pro forma U.S. Form\n8582. If your at-risk amount is 0 or less, enter 0\nin line 32.",
    )
    return value(deductible, evidence=[form_ev, instr_32, instr_33_limited])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_30",
    type="choice",
    mode="choice",
)
def schedule_c_investment_all_at_risk(context):
    line_31_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_26",
        type="boolean",
    )
    form_ev = embedded("33a. All investment at risk.")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0018",
        "Fill in the oval in line 33a if all of your investment\nis at risk.",
    )
    if not line_31_is_loss:
        return no_value(evidence=[form_ev, instr_ev])
    at_risk = choice(
        context,
        "investment_at_risk",
        label="Investment at risk",
        description="Indicate whether all of your investment in this business is at risk (line 33a) or only some of your investment is at risk (line 33b).",
        options={
            "all_at_risk": "All investment is at risk",
            "some_not_at_risk": "Some investment is not at risk",
        },
    )
    if at_risk == "all_at_risk":
        return value("all_at_risk", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_31",
    type="choice",
    mode="choice",
)
def schedule_c_investment_some_not_at_risk(context):
    line_31_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_26",
        type="boolean",
    )
    form_ev = embedded("33b. Some investment is not at risk.")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0018",
        "Fill in the oval in line 33b if only some of your in\u00ad\nvestment is at risk.",
    )
    if not line_31_is_loss:
        return no_value(evidence=[form_ev, instr_ev])
    at_risk = choice(
        context,
        "investment_at_risk",
        label="Investment at risk",
        description="Indicate whether all of your investment in this business is at risk (line 33a) or only some of your investment is at risk (line 33b).",
        options={
            "all_at_risk": "All investment is at risk",
            "some_not_at_risk": "Some investment is not at risk",
        },
    )
    if at_risk == "some_not_at_risk":
        return value("some_not_at_risk", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_32",
    type="money",
    mode="calculated",
    provides="profit_from_line_31",
)
def schedule_c_profit_from_line_31(context):
    line_31_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_26",
        type="boolean",
    )
    line_31_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_27",
        type="money",
    )
    form_ev = embedded("34 Profit from line 31.")
    instr_31 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0016",
        "If a profit enter here and on line 34. If a loss\nenter here and go to line 32.",
    )
    instr_34 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0019",
        "Enter the profit from line 31.",
    )
    if line_31_is_loss or line_31_amount is None:
        return no_value(evidence=[form_ev, instr_31, instr_34])
    return value(line_31_amount, evidence=[form_ev, instr_31, instr_34])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_33",
    type="boolean",
    mode="calculated",
    provides="total_profit_or_loss_is_loss",
)
def schedule_c_total_profit_or_loss_is_loss(context):
    line_32_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_28",
        type="boolean",
    )
    line_32_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_32",
        type="money",
        blank="zero",
    )
    signed_line_32 = -line_32_amount if line_32_is_loss else line_32_amount
    total = signed_line_32 + line_34
    return value(
        total < dollars(0),
        evidence=[
            embedded("35 Total profit or loss. Combine lines 32 and 34"),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0020",
                "If line 31 is a profit enter the amount from line 34.\nIf line 31 is a loss enter the amount from line 32.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_34",
    type="money",
    mode="calculated",
    provides="total_profit_or_loss",
)
def schedule_c_total_profit_or_loss(context):
    raw_line_32 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_29",
        type="money",
    )
    raw_line_34 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_32",
        type="money",
    )
    if raw_line_32 is None and raw_line_34 is None:
        return no_value(
            evidence=[embedded("35 Total profit or loss. Combine lines 32 and 34")]
        )
    line_32_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_28",
        type="boolean",
    )
    line_32_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_32",
        type="money",
        blank="zero",
    )
    signed_line_32 = -line_32_amount if line_32_is_loss else line_32_amount
    total = signed_line_32 + line_34
    return value(
        abs(total),
        evidence=[
            embedded("35 Total profit or loss. Combine lines 32 and 34"),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0020",
                "If line 31 is a profit enter the amount from line 34.\nIf line 31 is a loss enter the amount from line 32.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_35",
    type="boolean",
    mode="calculated",
    provides="allowable_prior_year_suspended_pal_is_loss",
)
def schedule_c_allowable_prior_year_suspended_pal_is_loss(context):
    line_36 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_36",
        type="money",
    )
    form_ev = embedded(
        "36 Allowable prior-year suspended PAL you are applying"
    )
    loss_box_ev = embedded("If showing a loss, mark an X in box at left")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0025",
        "If you are claiming prior-year PAL,\nenter the amount of those allowable prior-year\nsuspended PAL you are applying in line 36.",
    )
    if line_36 is None:
        return no_value(evidence=[form_ev, loss_box_ev, instr_ev])
    return value(
        line_36 > dollars(0), evidence=[form_ev, loss_box_ev, instr_ev]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_36",
    type="money",
    mode="user_entry",
)
def schedule_c_allowable_prior_year_suspended_pal(context):
    has_pal = field(
        context,
        "ma.source_documents.2025_schedule_c.page_1.field_24",
        type="boolean",
    )
    form_ev = embedded(
        "36 Allowable prior-year suspended PAL you are applying"
    )
    if not has_pal:
        instr_zero_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0021",
            "If your gross income is more than your expenses\nand you do not have prior-year unallowed pas\u00ad\nsive-activity losses, enter 0 in line 36.",
        )
        return value(dollars(0), evidence=[form_ev, instr_zero_ev])
    amount = fact(
        context,
        "allowable_prior_year_suspended_pal",
        type="money",
        label="Allowable prior-year suspended PAL you are applying",
        description="Enter as a non-negative amount the eligible Massachusetts prior-year unallowed passive-activity losses (PAL) you are applying for this activity, calculated using a pro forma U.S. Form 8582.",
    )
    instr_pal_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0025",
        "If you are claiming prior-year PAL,\nenter the amount of those allowable prior-year\nsuspended PAL you are applying in line 36.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, instr_pal_ev])
    return value(abs(amount), evidence=[form_ev, instr_pal_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_37",
    type="boolean",
    mode="calculated",
    provides="net_profit_or_loss_is_loss",
)
def schedule_c_net_profit_or_loss_is_loss(context):
    raw_line_35 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_34",
        type="money",
    )
    if raw_line_35 is None:
        return no_value(
            evidence=[
                embedded(
                    "37 Net profit or loss. Combine line 35 and 36. Enter here and on Form 1, line 6a or Form 1 NR/PY, line 8a"
                ),
                embedded("If showing a loss, mark an X in box at left"),
            ]
        )
    line_35_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_33",
        type="boolean",
    )
    line_35_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_36_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_35",
        type="boolean",
    )
    line_36_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_36",
        type="money",
        blank="zero",
    )
    signed_line_35 = -line_35_amount if line_35_is_loss else line_35_amount
    signed_line_36 = -line_36_amount if line_36_is_loss else line_36_amount
    total = signed_line_35 + signed_line_36
    return value(
        total < dollars(0),
        evidence=[
            embedded(
                "37 Net profit or loss. Combine line 35 and 36. Enter here and on Form 1, line 6a or Form 1 NR/PY, line 8a"
            ),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0022",
                "Combine lines 35 and 36, then include on Form\n1, line 6a.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_2.field_38",
    type="money",
    mode="calculated",
    provides="net_profit_or_loss",
)
def schedule_c_net_profit_or_loss(context):
    raw_line_35 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_34",
        type="money",
    )
    if raw_line_35 is None:
        return no_value(
            evidence=[
                embedded(
                    "37 Net profit or loss. Combine line 35 and 36. Enter here and on Form 1, line 6a or Form 1 NR/PY, line 8a"
                ),
            ]
        )
    line_35_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_33",
        type="boolean",
    )
    line_35_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_36_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_35",
        type="boolean",
    )
    line_36_amount = field(
        context,
        "ma.source_documents.2025_schedule_c.page_2.field_36",
        type="money",
        blank="zero",
    )
    signed_line_35 = -line_35_amount if line_35_is_loss else line_35_amount
    signed_line_36 = -line_36_amount if line_36_is_loss else line_36_amount
    total = signed_line_35 + signed_line_36
    return value(
        abs(total),
        evidence=[
            embedded(
                "37 Net profit or loss. Combine line 35 and 36. Enter here and on Form 1, line 6a or Form 1 NR/PY, line 8a"
            ),
            embedded("If showing a loss, mark an X in box at left"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0022",
                "Combine lines 35 and 36, then include on Form\n1, line 6a.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_1",
    type="text",
    mode="copied",
)
def schedule_c_page_3_proprietor_first_name(context):
    first_name = fact(
        context,
        "proprietor_first_name",
        type="text",
        label="Proprietor's first name",
    )
    return value(first_name, evidence=[embedded("FIRST NAME")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_2",
    type="text",
    mode="copied",
)
def schedule_c_page_3_proprietor_middle_initial(context):
    middle_initial = fact(
        context,
        "proprietor_middle_initial",
        type="text",
        label="Proprietor's middle initial",
    )
    return value(middle_initial, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_3",
    type="text",
    mode="copied",
)
def schedule_c_page_3_proprietor_last_name(context):
    last_name = fact(
        context,
        "proprietor_last_name",
        type="text",
        label="Proprietor's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_4",
    type="text",
    mode="copied",
)
def schedule_c_page_3_proprietor_ssn(context):
    ssn = fact(
        context,
        "proprietor_ssn",
        type="text",
        label="Social Security number of proprietor",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER OF PROPRIETOR")])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_5",
    type="choice",
    mode="choice",
)
def schedule_c1_closing_inventory_valuation_method_cost(context):
    method = choice(
        context,
        "closing_inventory_valuation_method",
        label="Method used to value closing inventory",
        options={
            "cost": "Cost",
            "lower_of_cost_or_market": "Lower of cost or market",
            "other": "Other (enclose explanation)",
        },
    )
    form_ev = embedded(
        "Fill in method used to value closing inventory: Cost Lower of cost or market Other (enclose explanation)"
    )
    if method == "cost":
        return value("cost", evidence=[form_ev])
    return no_value(evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_6",
    type="choice",
    mode="choice",
)
def schedule_c1_closing_inventory_valuation_method_lower_of_cost_or_market(
    context,
):
    method = choice(
        context,
        "closing_inventory_valuation_method",
        label="Method used to value closing inventory",
        options={
            "cost": "Cost",
            "lower_of_cost_or_market": "Lower of cost or market",
            "other": "Other (enclose explanation)",
        },
    )
    form_ev = embedded(
        "Fill in method used to value closing inventory: Cost Lower of cost or market Other (enclose explanation)"
    )
    if method == "lower_of_cost_or_market":
        return value("lower_of_cost_or_market", evidence=[form_ev])
    return no_value(evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_7",
    type="choice",
    mode="choice",
)
def schedule_c1_closing_inventory_valuation_method_other(context):
    method = choice(
        context,
        "closing_inventory_valuation_method",
        label="Method used to value closing inventory",
        options={
            "cost": "Cost",
            "lower_of_cost_or_market": "Lower of cost or market",
            "other": "Other (enclose explanation)",
        },
    )
    form_ev = embedded(
        "Fill in method used to value closing inventory: Cost Lower of cost or market Other (enclose explanation)"
    )
    if method == "other":
        supporting(
            context,
            "closing_inventory_other_method_explanation",
            type="text",
            label="Explanation of other closing inventory valuation method",
            evidence=[form_ev],
        )
        require(
            context,
            "closing_inventory_other_method_explanation",
            evidence=[form_ev],
        )
        return value("other", evidence=[form_ev])
    return no_value(evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_8",
    type="boolean",
    mode="user_entry",
)
def schedule_c1_inventory_valuation_method_change(context):
    changed = fact(
        context,
        "inventory_valuation_method_change",
        type="boolean",
        label="Change in determining inventory quantities, costs, or valuations",
        description="Indicate whether there was any change in determining quantities, costs, or valuations between opening and closing inventory.",
    )
    form_ev = embedded(
        "Fill in and enclose explanation if there was any change in determining quantities, costs or valuations between opening and closing inventory."
    )
    if changed is True:
        supporting(
            context,
            "inventory_valuation_method_change_explanation",
            type="text",
            label="Explanation of change in determining inventory quantities, costs, or valuations",
            evidence=[form_ev],
        )
        require(
            context,
            "inventory_valuation_method_change_explanation",
            evidence=[form_ev],
        )
    return value(changed, evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_9",
    type="boolean",
    mode="user_entry",
)
def schedule_c1_inventory_beginning_differs_from_prior_closing(context):
    differs = fact(
        context,
        "inventory_beginning_differs_from_prior_closing",
        type="boolean",
        label="Beginning inventory differs from last year's closing inventory",
        description="Indicate whether inventory at the beginning of the year is different from last year's closing inventory.",
    )
    form_ev = embedded(
        "Fill in and enclose explanation if inventory at beginning of year is different from last year\u2019s closing inventory."
    )
    if differs is True:
        supporting(
            context,
            "inventory_beginning_differs_from_prior_closing_explanation",
            type="text",
            label="Explanation of difference between beginning inventory and last year's closing inventory",
            evidence=[form_ev],
        )
        require(
            context,
            "inventory_beginning_differs_from_prior_closing_explanation",
            evidence=[form_ev],
        )
    return value(differs, evidence=[form_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_10",
    type="money",
    mode="user_entry",
)
def schedule_c1_inventory_at_beginning_of_year(context):
    amount = fact(
        context,
        "inventory_at_beginning_of_year",
        type="money",
        label="Inventory at beginning of year",
    )
    return value(
        amount,
        evidence=[embedded("1 Inventory at beginning of year")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_11",
    type="money",
    mode="user_entry",
)
def schedule_c1_purchases(context):
    amount = fact(
        context,
        "purchases",
        type="money",
        label="Purchases",
    )
    return value(
        amount,
        evidence=[embedded("2 a. Purchases")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_12",
    type="money",
    mode="user_entry",
)
def schedule_c1_items_withdrawn_for_personal_use(context):
    amount = fact(
        context,
        "items_withdrawn_for_personal_use",
        type="money",
        label="Items withdrawn for personal use",
    )
    return value(
        amount,
        evidence=[embedded("b. Items withdrawn for personal use")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_13",
    type="money",
    mode="calculated",
    provides="purchases_less_personal_items",
)
def schedule_c1_purchases_less_personal_items(context):
    line_2a = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_12",
        type="money",
        blank="zero",
    )
    return value(line_2a - line_2b, evidence=[embedded("a - b = 2")])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_14",
    type="money",
    mode="user_entry",
)
def schedule_c1_cost_of_labor(context):
    amount = fact(
        context,
        "cost_of_labor",
        type="money",
        label="Cost of labor (do not include salary paid to yourself)",
    )
    return value(
        amount,
        evidence=[
            embedded("3 Cost of labor (do not include salary paid to yourself)")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_15",
    type="money",
    mode="user_entry",
)
def schedule_c1_materials_and_supplies(context):
    amount = fact(
        context,
        "materials_and_supplies",
        type="money",
        label="Materials and supplies",
    )
    return value(
        amount,
        evidence=[embedded("4 Materials and supplies")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_16",
    type="money",
    mode="user_entry",
)
def schedule_c1_other_costs(context):
    amount = fact(
        context,
        "other_costs",
        type="money",
        label="Other costs (enclose statement)",
    )
    form_ev = embedded("5 Other costs (enclose statement).")
    if amount is not None and amount != dollars(0):
        supporting(
            context,
            "schedule_c1_other_costs_statement",
            type="text",
            label="Statement of other costs for Schedule C-1, line 5",
            evidence=[form_ev],
        )
        require(
            context,
            "schedule_c1_other_costs_statement",
            evidence=[form_ev],
        )
    return value(amount, evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_17",
    type="money",
    mode="calculated",
    provides="total_inventory_and_costs",
)
def schedule_c1_total_inventory_and_costs(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_16",
        type="money",
        blank="zero",
    )
    total = sum([line_1, line_2, line_3, line_4, line_5])
    return value(
        total,
        evidence=[embedded("6 Add lines 1 through 5.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_18",
    type="money",
    mode="user_entry",
)
def schedule_c1_inventory_at_end_of_year(context):
    amount = fact(
        context,
        "inventory_at_end_of_year",
        type="money",
        label="Inventory at end of year",
    )
    return value(
        amount,
        evidence=[embedded("7 Inventory at end of year")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_c.page_3.field_19",
    type="money",
    mode="calculated",
    provides="cost_of_goods_sold",
)
def schedule_c1_cost_of_goods_sold(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_17",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_c.page_3.field_18",
        type="money",
        blank="zero",
    )
    return value(
        line_6 - line_7,
        evidence=[
            embedded(
                "8 Cost of goods sold and/or operations. Subtract line 7 from line 6. Enter here and on Schedule C, line 2"
            )
        ],
    )
