@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_1",
    type="text",
    mode="user_entry",
)
def name_of_proprietor(context):
    proprietor = fact(
        context,
        "name_of_proprietor",
        type="text",
        label="Name of proprietor",
    )
    return value(proprietor, evidence=[embedded("Name of proprietor")])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_2",
    type="text",
    mode="user_entry",
)
def proprietor_ssn(context):
    ssn = fact(
        context,
        "proprietor_ssn",
        type="text",
        label="Social security number (SSN)",
    )
    return value(ssn, evidence=[embedded("Social security number (SSN)")])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_3",
    type="text",
    mode="user_entry",
)
def principal_business_or_profession(context):
    business_profession = fact(
        context,
        "principal_business_or_profession",
        type="text",
        label="A Principal business or profession, including product or service (see instructions)",
    )
    return value(
        business_profession,
        evidence=[
            embedded(
                "A Principal business or profession, including product or service (see instructions)"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_4",
    type="text",
    mode="calculated",
    provides="principal_business_activity_code",
)
def principal_business_activity_code(context):
    source = instruction(
        "federal.source_documents.i1040sc.section_0015",
        "Enter on line B the six-digit code from the Principal Business or\nProfessional Activity Codes chart at the end of these",
    )
    form_label = embedded("B Enter code from instructions")
    activity = fact(
        context,
        "federal.schedulec.principal_business_activity",
        type="text",
        label="Principal business activity",
    )
    if activity is None:
        return no_value(evidence=[source, form_label])
    code = lookup(
        context,
        "federal.schedulec.principal_business_activity_codes",
        keys=[activity],
        type="text",
        column="code",
    )
    if code is None:
        return no_value(evidence=[source, form_label])
    return value(code, evidence=[source, form_label])

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_5",
    type="text",
    mode="user_entry",
)
def business_name(context):
    name = fact(
        context,
        "business_name",
        type="text",
        label="C Business name. If no separate business name, leave blank.",
    )
    return value(
        name,
        evidence=[
            embedded("C Business name. If no separate business name, leave blank.")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_6",
    type="text",
    mode="user_entry",
)
def employer_id_number(context):
    ein = fact(
        context,
        "employer_id_number",
        type="text",
        label="D Employer ID number (EIN) (see instr.)",
    )
    return value(
        ein,
        evidence=[
            embedded("D Employer ID number (EIN) (see instr.)"),
            instruction(
                "federal.source_documents.i1040sc.section_0016",
                "Enter on line D the EIN that was issued to you on Form SS-4.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_7",
    type="text",
    mode="user_entry",
)
def business_street_address(context):
    address = fact(
        context,
        "business_street_address",
        type="text",
        label="E Business address (including suite or room no.)",
    )
    return value(
        address,
        evidence=[
            embedded("E Business address (including suite or room no.)"),
            instruction(
                "federal.source_documents.i1040sc.section_0017",
                "Enter your business address. Show a street address instead of a\nbox number. Include the suite or room number, if any.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_8",
    type="text",
    mode="user_entry",
)
def business_city_state_zip(context):
    city_state_zip = fact(
        context,
        "business_city_state_zip",
        type="text",
        label="City, town or post office, state, and ZIP code",
    )
    return value(
        city_state_zip,
        evidence=[
            embedded("City, town or post office, state, and ZIP code"),
            instruction(
                "federal.source_documents.i1040sc.section_0017",
                "Enter your business address.",
            ),
        ],
    )

@field_rule(target='federal.source_documents.f1040sc.page_1.field_9', type='choice', mode='choice')
def accounting_method_cash(context):
    method = choice(context, 'federal.schedulec.accounting_method', label='F Accounting method: (1) Cash', options={'accrual': 'Accrual', 'cash': 'Cash', 'other': 'Other (specify)'})
    evidence = [embedded('Cash'), instruction('federal.source_documents.i1040sc.section_0018', 'If you use the cash method, show all items of taxable income\nactually or constructively received during the year (in cash,\nproperty, or services).')]
    if method == 'cash':
        return value('cash', evidence=[embedded('Cash'), instruction('federal.source_documents.i1040sc.section_0018', 'If you use the cash method, show all items of taxable income\nactually or constructively received during the year (in cash,\nproperty, or services).')])
    return no_value(evidence=[embedded('Cash'), instruction('federal.source_documents.i1040sc.section_0018', 'If you use the cash method, show all items of taxable income\nactually or constructively received during the year (in cash,\nproperty, or services).')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_10', type='choice', mode='choice')
def accounting_method_accrual(context):
    method = choice(context, 'federal.schedulec.accounting_method', label='F Accounting method: (1) Cash', options={'accrual': 'Accrual', 'cash': 'Cash', 'other': 'Other (specify)'})
    evidence = [embedded('Accrual'), instruction('federal.source_documents.i1040sc.section_0018', 'Unless you\nare a small business taxpayer (defined later under Part III), you\nmust use an accrual method for sales and purchases of\ninventory items.')]
    if method == 'accrual':
        return value('accrual', evidence=[embedded('Accrual'), instruction('federal.source_documents.i1040sc.section_0018', 'Unless you\nare a small business taxpayer (defined later under Part III), you\nmust use an accrual method for sales and purchases of\ninventory items.')])
    return no_value(evidence=[embedded('Accrual'), instruction('federal.source_documents.i1040sc.section_0018', 'Unless you\nare a small business taxpayer (defined later under Part III), you\nmust use an accrual method for sales and purchases of\ninventory items.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_11', type='choice', mode='choice')
def accounting_method_other(context):
    method = choice(context, 'federal.schedulec.accounting_method', label='F Accounting method: (1) Cash', options={'accrual': 'Accrual', 'cash': 'Cash', 'other': 'Other (specify)'})
    evidence = [embedded('Other (specify)'), instruction('federal.source_documents.i1040sc.section_0018', 'Generally, you can use the cash method, an accrual method, or\nany other method permitted by the Internal Revenue Code.')]
    if method == 'other':
        return value('other', evidence=[embedded('Other (specify)'), instruction('federal.source_documents.i1040sc.section_0018', 'Generally, you can use the cash method, an accrual method, or\nany other method permitted by the Internal Revenue Code.')])
    return no_value(evidence=[embedded('Other (specify)'), instruction('federal.source_documents.i1040sc.section_0018', 'Generally, you can use the cash method, an accrual method, or\nany other method permitted by the Internal Revenue Code.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_12', type='text', mode='user_entry')
def other_accounting_method_specification(context):
    ev = [embedded('Other (specify)'), instruction('federal.source_documents.i1040sc.section_0018', 'Generally, you can use the cash method, an accrual method, or\nany other method permitted by the Internal Revenue Code.')]
    method = field(context, 'federal.source_documents.f1040sc.page_1.field_11', type='choice')
    if method != 'other':
        return no_value(evidence=ev)
    specification = fact(context, 'other_accounting_method_specification', type='text', label='F Other (specify)')
    return value(specification, evidence=ev)

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_13",
    type="choice",
    mode="choice",
)
def material_participation_yes(context):
    selected = choice(
        context,
        "material_participation",
        label="G Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on losses - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = instruction(
        "federal.source_documents.i1040sc.section_0019",
        "If your business activity is not a rental activity and you meet any\nof the material participation tests, explained next, or the\nexception for oil and gas applies, check the “Yes” box.",
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes"), cite])
    return no_value(evidence=[embedded("Yes"), cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_14",
    type="choice",
    mode="choice",
)
def material_participation_no(context):
    selected = choice(
        context,
        "material_participation",
        label="G Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on losses - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = instruction(
        "federal.source_documents.i1040sc.section_0019",
        "Otherwise, check “No.”",
    )
    if selected == "no":
        return value("no", evidence=[embedded("No"), cite])
    return no_value(evidence=[embedded("No"), cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_15",
    type="boolean",
    mode="user_entry",
)
def started_or_acquired_business_during_year(context):
    flag = fact(
        context,
        "started_or_acquired_business_during_year",
        type="boolean",
        label="H If you started or acquired this business during 2025, check here",
    )
    return value(
        flag,
        evidence=[
            embedded("H If you started or acquired this business during 2025, check here"),
            instruction(
                "federal.source_documents.i1040sc.section_0020",
                "If you started or acquired this business in 2025, check the box on\nline H.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_16",
    type="choice",
    mode="choice",
)
def required_to_file_1099_yes(context):
    selected = choice(
        context,
        "required_to_file_1099",
        label="I Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = instruction(
        "federal.source_documents.i1040sc.section_0021",
        "If you made any payment in 2025 that would require you to file\nany Forms 1099, check the “Yes” box.",
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes"), cite])
    return no_value(evidence=[embedded("Yes"), cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_17",
    type="choice",
    mode="choice",
)
def required_to_file_1099_no(context):
    selected = choice(
        context,
        "required_to_file_1099",
        label="I Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = instruction(
        "federal.source_documents.i1040sc.section_0021",
        "Otherwise, check the “No”\nbox.",
    )
    if selected == "no":
        return value("no", evidence=[embedded("No"), cite])
    return no_value(evidence=[embedded("No"), cite])

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_18",
    type="choice",
    mode="choice",
)
def filed_or_will_file_required_1099_yes(context):
    line_i = choice(
        context,
        "required_to_file_1099",
        label="I Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = embedded("If “Yes,” did you or will you file required Form(s) 1099?")
    if line_i != "yes":
        return no_value(evidence=[cite, embedded("Yes")])
    selected = choice(
        context,
        "filed_or_will_file_required_1099",
        label="J If “Yes,” did you or will you file required Form(s) 1099? - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[cite, embedded("Yes")])
    return no_value(evidence=[cite, embedded("Yes")])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_19",
    type="choice",
    mode="choice",
)
def filed_or_will_file_required_1099_no(context):
    line_i = choice(
        context,
        "required_to_file_1099",
        label="I Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    cite = embedded("If “Yes,” did you or will you file required Form(s) 1099?")
    if line_i != "yes":
        return no_value(evidence=[cite, embedded("No")])
    selected = choice(
        context,
        "filed_or_will_file_required_1099",
        label="J If “Yes,” did you or will you file required Form(s) 1099? - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[cite, embedded("No")])
    return no_value(evidence=[cite, embedded("No")])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_20",
    type="boolean",
    mode="user_entry",
)
def statutory_employee(context):
    flag = fact(
        context,
        "statutory_employee",
        type="boolean",
        label="Was this income reported on Form W-2 with the “Statutory employee” box checked?",
    )
    return value(
        flag,
        evidence=[
            embedded("Form W-2 and the “Statutory employee” box on that form was checked"),
            instruction(
                "federal.source_documents.i1040sc.section_0022",
                "Enter your statutory employee income from box 1 of\nForm W-2 on line 1 of Schedule C and check the box on that\nline.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_21",
    type="money",
    mode="user_entry",
)
def gross_receipts_or_sales(context):
    amount = fact(
        context,
        "gross_receipts_or_sales",
        type="money",
        label="Gross receipts or sales",
    )
    return value(
        amount,
        evidence=[
            embedded("Gross receipts or sales. See instructions for line 1 and check the box if this income was reported to you on"),
            instruction(
                "federal.source_documents.i1040sc.section_0022",
                "Enter gross receipts from your trade or business.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_22",
    type="money",
    mode="user_entry",
)
def returns_and_allowances(context):
    amount = fact(
        context,
        "returns_and_allowances",
        type="money",
        label="Returns and allowances",
        description="Sales returns and allowances, entered as a positive number.",
    )
    return value(
        amount,
        evidence=[
            embedded("Returns and allowances"),
            instruction(
                "federal.source_documents.i1040sc.section_0022",
                "Report your sales returns and allowances as a positive number\non line 2.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_23",
    type="money",
    mode="calculated",
    provides="gross_receipts_less_returns",
)
def gross_receipts_less_returns(context):
    line_1 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_21",
        type="money",
    )
    line_2 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_22",
        type="money",
        blank="zero",
    )
    cite = embedded("Subtract line 2 from line 1")
    if line_1 is None:
        return no_value(evidence=[cite])
    return value(line_1 - line_2, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_24",
    type="money",
    mode="copied",
)
def cost_of_goods_sold(context):
    cogs = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_13",
        type="money",
    )
    cite = embedded("Cost of goods sold (from line 42)")
    if cogs is None:
        return no_value(evidence=[cite])
    return value(cogs, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_25",
    type="money",
    mode="calculated",
    provides="gross_profit",
)
def gross_profit(context):
    line_3 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_23",
        type="money",
    )
    line_4 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_24",
        type="money",
    )
    cite = embedded("Gross profit. Subtract line 4 from line 3")
    if line_3 is None and line_4 is None:
        return no_value(evidence=[cite])
    l3 = line_3 if line_3 is not None else dollars(0)
    l4 = line_4 if line_4 is not None else dollars(0)
    return value(l3 - l4, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_26",
    type="money",
    mode="user_entry",
)
def other_income(context):
    income = fact(
        context,
        "other_income",
        type="money",
        label="6 Other income, including federal and state gasoline or fuel tax credit or refund (see instructions)",
    )
    return value(
        income,
        evidence=[
            embedded(
                "Other income, including federal and state gasoline or fuel tax credit or refund (see instructions)"
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0022",
                "Report on line 6 business income not reported elsewhere in Part\nI.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_27",
    type="money",
    mode="calculated",
    provides="gross_income",
)
def gross_income(context):
    line_5 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_25",
        type="money",
    )
    cite = embedded("Gross income. Add lines 5 and 6")
    if line_5 is None:
        line_6 = field(
            context,
            "federal.source_documents.f1040sc.page_1.field_26",
            type="money",
        )
        if line_6 is None:
            return no_value(evidence=[cite])
        return value(line_6, evidence=[cite])
    line_6 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_26",
        type="money",
        blank="zero",
    )
    return value(line_5 + line_6, evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_28",
    type="money",
    mode="user_entry",
)
def advertising_expense(context):
    expense = fact(
        context,
        "advertising_expense",
        type="money",
        label="8 Advertising",
    )
    return value(
        expense,
        evidence=[
            embedded("Advertising"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_29",
    type="money",
    mode="user_entry",
)
def car_and_truck_expenses(context):
    expense = fact(
        context,
        "car_and_truck_expenses",
        type="money",
        label="9 Car and truck expenses (see instructions)",
    )
    return value(
        expense,
        evidence=[
            embedded("Car and truck expenses"),
            instruction(
                "federal.source_documents.i1040sc.section_0024",
                "Enter the total on line 9. Do not deduct depreciation, rent or\nlease payments, or your actual operating expenses.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_30",
    type="money",
    mode="user_entry",
)
def commissions_and_fees_expense(context):
    expense = fact(
        context,
        "commissions_and_fees_expense",
        type="money",
        label="10 Commissions and fees",
    )
    return value(
        expense,
        evidence=[
            embedded("Commissions and fees"),
            instruction(
                "federal.source_documents.i1040sc.section_0025",
                "Enter the total commissions and fees for the tax year.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_31",
    type="money",
    mode="user_entry",
)
def contract_labor_expense(context):
    expense = fact(
        context,
        "contract_labor_expense",
        type="money",
        label="11 Contract labor (see instructions)",
    )
    return value(
        expense,
        evidence=[
            embedded("Contract labor (see instructions)"),
            instruction(
                "federal.source_documents.i1040sc.section_0026",
                "Enter the total cost of contract labor for the tax year.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_32",
    type="money",
    mode="user_entry",
)
def depletion_expense(context):
    expense = fact(
        context,
        "depletion_expense",
        type="money",
        label="12 Depletion",
    )
    return value(
        expense,
        evidence=[
            embedded("Depletion"),
            instruction(
                "federal.source_documents.i1040sc.section_0027",
                "Enter your deduction for depletion on this line.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_33",
    type="money",
    mode="user_entry",
)
def depreciation_and_section_179_expense(context):
    expense = fact(
        context,
        "depreciation_and_section_179_expense",
        type="money",
        label="13 Depreciation and section 179 expense deduction (not included in Part III) (see instructions)",
    )
    return value(
        expense,
        evidence=[
            embedded("Depreciation and section 179"),
            instruction(
                "federal.source_documents.i1040sc.section_0028",
                "See the Instructions for Form\n4562 and Pub. 946 to figure the amount to enter on line 13.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_34",
    type="money",
    mode="user_entry",
)
def employee_benefit_programs_expense(context):
    expense = fact(
        context,
        "employee_benefit_programs_expense",
        type="money",
        label="14 Employee benefit programs (other than on line 19)",
    )
    return value(
        expense,
        evidence=[
            embedded("Employee benefit programs"),
            instruction(
                "federal.source_documents.i1040sc.section_0029",
                "Deduct contributions to employee benefit programs that are not\nan incidental part of a pension or profit-sharing plan included on\nline 19.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_35",
    type="money",
    mode="user_entry",
)
def insurance_expense_other_than_health(context):
    expense = fact(
        context,
        "insurance_expense_other_than_health",
        type="money",
        label="15 Insurance (other than health)",
    )
    return value(
        expense,
        evidence=[
            embedded("Insurance (other than health)"),
            instruction(
                "federal.source_documents.i1040sc.section_0030",
                "Deduct premiums paid for business insurance on line 15.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_36",
    type="money",
    mode="user_entry",
)
def mortgage_interest_expense(context):
    expense = fact(
        context,
        "mortgage_interest_expense",
        type="money",
        label="16 Interest (see instructions): a Mortgage (paid to banks, etc.)",
    )
    return value(
        expense,
        evidence=[
            embedded("Mortgage (paid to banks, etc.)"),
            instruction(
                "federal.source_documents.i1040sc.section_0031",
                "If you have a mortgage on real property used in\nyour business, enter on line 16a the interest you paid for 2025 to\nbanks or other financial institutions for which you received a\nForm 1098 (or similar statement).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_37",
    type="money",
    mode="user_entry",
)
def other_interest_expense(context):
    expense = fact(
        context,
        "other_interest_expense",
        type="money",
        label="16 Interest (see instructions): b Other",
    )
    return value(
        expense,
        evidence=[
            embedded("Other"),
            instruction(
                "federal.source_documents.i1040sc.section_0031",
                "If you did not receive a Form\n1098, enter the interest on line 16b.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_38",
    type="money",
    mode="user_entry",
)
def legal_and_professional_services_expense(context):
    expense = fact(
        context,
        "legal_and_professional_services_expense",
        type="money",
        label="17 Legal and professional services",
    )
    return value(
        expense,
        evidence=[
            embedded("Legal and professional services"),
            instruction(
                "federal.source_documents.i1040sc.section_0032",
                "Include on this line fees charged by accountants and attorneys\nthat are ordinary and necessary expenses directly related to\noperating your business.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_39",
    type="money",
    mode="user_entry",
)
def office_expense(context):
    expense = fact(
        context,
        "office_expense",
        type="money",
        label="18 Office expense (see instructions)",
    )
    return value(
        expense,
        evidence=[
            embedded("Office expense (see instructions)"),
            instruction(
                "federal.source_documents.i1040sc.section_0033",
                "Include on this line your expenses for\noffice supplies and postage.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_40",
    type="money",
    mode="user_entry",
)
def pension_and_profit_sharing_plans_expense(context):
    expense = fact(
        context,
        "pension_and_profit_sharing_plans_expense",
        type="money",
        label="19 Pension and profit-sharing plans",
    )
    return value(
        expense,
        evidence=[
            embedded("Pension and profit-sharing plans"),
            instruction(
                "federal.source_documents.i1040sc.section_0034",
                "Enter your deduction for the contributions you made for the\nbenefit of your employees to a pension, profit-sharing, or annuity\nplan (including SEP, SIMPLE, and SARSEP plans described in\nPub. 560).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_41",
    type="money",
    mode="user_entry",
)
def rent_or_lease_vehicles_machinery_and_equipment_expense(context):
    expense = fact(
        context,
        "rent_or_lease_vehicles_machinery_and_equipment_expense",
        type="money",
        label="20 Rent or lease (see instructions): a Vehicles, machinery, and equipment",
    )
    return value(
        expense,
        evidence=[
            embedded("Vehicles, machinery, and equipment"),
            instruction(
                "federal.source_documents.i1040sc.section_0035",
                "If you rented or leased vehicles, machinery, or equipment, enter\non line 20a the business portion of your rental cost.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_42",
    type="money",
    mode="user_entry",
)
def rent_or_lease_other_business_property_expense(context):
    expense = fact(
        context,
        "rent_or_lease_other_business_property_expense",
        type="money",
        label="20 Rent or lease (see instructions): b Other business property",
    )
    return value(
        expense,
        evidence=[
            embedded("Other business property"),
            instruction(
                "federal.source_documents.i1040sc.section_0035",
                "Enter on line 20b amounts paid to rent or lease other\nproperty, such as office space in a building.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_43",
    type="money",
    mode="user_entry",
)
def repairs_and_maintenance_expense(context):
    expense = fact(
        context,
        "repairs_and_maintenance_expense",
        type="money",
        label="21 Repairs and maintenance",
    )
    return value(
        expense,
        evidence=[
            embedded("Repairs and maintenance"),
            instruction(
                "federal.source_documents.i1040sc.section_0036",
                "Deduct the cost of incidental repairs and maintenance that do\nnot add to the property’s value or appreciably prolong its life.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_44",
    type="money",
    mode="user_entry",
)
def supplies_expense(context):
    expense = fact(
        context,
        "supplies_expense",
        type="money",
        label="22 Supplies (not included in Part III)",
    )
    return value(
        expense,
        evidence=[
            embedded("Supplies (not included in Part III)"),
            instruction(
                "federal.source_documents.i1040sc.section_0037",
                "In most cases, you can deduct the cost of materials and supplies\nonly to the extent you actually consumed and used them in your",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_45",
    type="money",
    mode="user_entry",
)
def taxes_and_licenses_expense(context):
    expense = fact(
        context,
        "taxes_and_licenses_expense",
        type="money",
        label="23 Taxes and licenses",
    )
    return value(
        expense,
        evidence=[
            embedded("Taxes and licenses"),
            instruction(
                "federal.source_documents.i1040sc.section_0038",
                "You can deduct the following taxes and licenses on this line.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_46",
    type="money",
    mode="user_entry",
)
def travel_expense(context):
    expense = fact(
        context,
        "travel_expense",
        type="money",
        label="24 Travel and meals: a Travel",
    )
    return value(
        expense,
        evidence=[
            embedded("Travel"),
            instruction(
                "federal.source_documents.i1040sc.section_0039",
                "Enter your expenses for lodging and transportation connected\nwith overnight travel for business while away from your tax home.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_47",
    type="money",
    mode="user_entry",
)
def deductible_meals_expense(context):
    expense = fact(
        context,
        "deductible_meals_expense",
        type="money",
        label="24 Travel and meals: b Deductible meals (see instructions)",
    )
    return value(
        expense,
        evidence=[
            embedded("Deductible meals (see instructions)"),
            instruction(
                "federal.source_documents.i1040sc.section_0040",
                "Enter your deductible business meal expenses.",
            ),
        ],
    )

@field_rule(target='federal.source_documents.f1040sc.page_1.field_48', type='money', mode='user_entry')
def utilities_expense(context):
    expense = fact(context, 'utilities_expense', type='money', label='25 Utilities')
    return value(expense, evidence=[embedded('Utilities'), instruction('federal.source_documents.i1040sc.section_0041', 'Deduct utility expenses only for your trade or business.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_49', type='money', mode='user_entry')
def wages_less_employment_credits_expense(context):
    expense = fact(context, 'wages_less_employment_credits_expense', type='money', label='26 Wages (less employment credits)')
    return value(expense, evidence=[embedded('Wages (less employment credits)'), instruction('federal.source_documents.i1040sc.section_0042', 'Enter the total salaries and wages for the tax year reduced by the\namount of the following credit(s), if applicable.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_50', type='money', mode='user_entry')
def energy_efficient_commercial_buildings_deduction(context):
    deduction = fact(context, 'energy_efficient_commercial_buildings_deduction', type='money', label='27a Energy efficient commercial bldgs deduction (attach Form 7205)')
    return value(deduction, evidence=[embedded('deduction (attach Form 7205) .'), instruction('federal.source_documents.i1040sc.section_0043', 'Attach Form 7205 to\nyour tax return.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_51', type='money', mode='copied')
def other_expenses_line_27b(context):
    total = field(context, 'federal.source_documents.f1040sc.page_2.field_46', type='money')
    cite = [embedded('Other expenses (from line 48) .'), instruction('federal.source_documents.i1040sc.section_0056', 'Enter the total\non lines 48 and 27b.')]
    if total is None:
        return no_value(evidence=[embedded('Other expenses (from line 48) .'), instruction('federal.source_documents.i1040sc.section_0056', 'Enter the total\non lines 48 and 27b.')])
    return value(total, evidence=[embedded('Other expenses (from line 48) .'), instruction('federal.source_documents.i1040sc.section_0056', 'Enter the total\non lines 48 and 27b.')])

@field_rule(target='federal.source_documents.f1040sc.page_1.field_52', type='money', mode='calculated', provides='total_expenses_before_home_business_use')
def total_expenses_before_home_business_use(context):
    cite = embedded('Total expenses before expenses for business use of home. Add lines 8 through 27b .')
    expenses = [field(context, 'federal.source_documents.f1040sc.page_1.field_28', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_29', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_30', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_31', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_32', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_33', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_34', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_35', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_36', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_37', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_38', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_39', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_40', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_41', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_42', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_43', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_44', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_45', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_46', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_47', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_48', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_49', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_50', type='money', blank='zero'), field(context, 'federal.source_documents.f1040sc.page_1.field_51', type='money', blank='zero')]
    return value(sum(expenses), evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_53",
    type="money",
    mode="calculated",
    provides="tentative_profit_or_loss",
)
def tentative_profit_or_loss(context):
    cite = embedded("Tentative profit or (loss). Subtract line 28 from line 7 .")
    line_7 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_52",
        type="money",
        blank="zero",
    )
    if line_7 == 0 and line_28 == 0:
        return no_value(evidence=[cite])
    return value(line_7 - line_28, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_54",
    type="whole_number",
    mode="user_entry",
)
def simplified_method_home_total_square_footage(context):
    skip_cite = instruction(
        "federal.source_documents.i1040sc.section_0044",
        "do not complete the additional entry\nspaces on line 30 for total square footage of your home and of\nthe part of the home used for business.",
    )
    use_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "If you elect to use the\nsimplified method for the business use of a home, complete the\nadditional entry spaces on line 30 for that home only.",
    )
    label_cite = embedded(
        "Simplified method filers only: Enter the total square footage of (a) your home:"
    )
    elected = election(
        context,
        "elect_simplified_method_for_home_office",
        label="Have you elected to use the simplified method for your home for 2025?",
    )
    if not elected:
        return no_value(evidence=[label_cite, skip_cite])
    total_sq_ft = fact(
        context,
        "simplified_method_home_total_square_footage",
        type="whole_number",
        label="Total square footage of your home",
    )
    return value(total_sq_ft, evidence=[label_cite, use_cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_55",
    type="whole_number",
    mode="user_entry",
)
def simplified_method_business_square_footage(context):
    skip_cite = instruction(
        "federal.source_documents.i1040sc.section_0044",
        "do not complete the additional entry\nspaces on line 30 for total square footage of your home and of\nthe part of the home used for business.",
    )
    use_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "If you elect to use the\nsimplified method for the business use of a home, complete the\nadditional entry spaces on line 30 for that home only.",
    )
    label_cite = embedded("and (b) the part of your home used for business:")
    elected = election(
        context,
        "elect_simplified_method_for_home_office",
        label="Have you elected to use the simplified method for your home for 2025?",
    )
    if not elected:
        return no_value(evidence=[label_cite, skip_cite])
    business_sq_ft = fact(
        context,
        "simplified_method_business_square_footage",
        type="whole_number",
        label="Square footage of the part of your home used for business",
    )
    return value(business_sq_ft, evidence=[label_cite, use_cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_56",
    type="money",
    mode="calculated",
    provides="expenses_for_business_use_of_home",
)
def expenses_for_business_use_of_home(context):
    form_cite = embedded(
        "Expenses for business use of your home. Do not report these expenses elsewhere. Attach Form 8829"
    )
    f8829_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "include the amount from\nline 36 of Form 8829 on line 30",
    )
    combine_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "Combine the amount you figured\nusing the simplified method and the amounts you figured on your\nForms 8829, and then enter the total on line 30",
    )
    simplified_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "Include the\namount from line 5 of the Simplified Method Worksheet on\nline 30.",
    )
    rate_cite = instruction(
        "federal.source_documents.i1040sc.section_0044",
        "used regularly\nand exclusively for business, regularly for daycare, or regularly\nfor storage of inventory or product samples, by $5.",
    )
    cap_cite = instruction(
        "federal.source_documents.i1040sc.section_0044",
        "The area you\nuse to figure your deduction cannot exceed 300 square feet.",
    )
    full_year_cite = instruction(
        "federal.source_documents.i1040sc.section_0045",
        "If you used the same area for the entire year, enter the smaller of the square feet you actually used or 300.",
    )
    average_cite = instruction(
        "federal.source_documents.i1040sc.section_0049",
        "You figure the\naverage monthly allowable square footage by adding the amount\nof allowable square feet you used in each month and dividing the\nsum by 12.",
    )
    line_1_cite = instruction(
        "federal.source_documents.i1040sc.section_0045",
        "Gross income limitation. Subtract line D from line C.",
    )
    line_3c_cite = instruction(
        "federal.source_documents.i1040sc.section_0046",
        "Multiply line 3a by line 3b and enter the result to two decimal places",
    )
    line_5_cite = instruction(
        "federal.source_documents.i1040sc.section_0046",
        "Enter the smaller of line 1 or line 4 here",
    )
    daycare_cite = instruction(
        "federal.source_documents.i1040sc.section_0048",
        "Divide line 1 by line 2. Enter the result as a decimal amount",
    )

    form_8829_amount = semantic_value(
        context, "allowable_expenses_for_business_use_of_home", type="money"
    )
    elected = election(
        context,
        "elect_simplified_method_for_home_office",
        label="Have you elected to use the simplified method for your home for 2025?",
    )
    if not elected:
        if form_8829_amount is None:
            return no_value(evidence=[form_cite, f8829_cite])
        return value(form_8829_amount, evidence=[form_cite, f8829_cite])

    # Worksheet line 1: gross income limitation
    line_a = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_53",
        type="money",
        blank="zero",
    )
    all_from_home = fact(
        context,
        "all_business_gross_income_from_home_use",
        type="boolean",
        label="Is all gross income from this business derived from the qualified business use of your home?",
    )
    line_d = fact(
        context,
        "loss_from_business_not_derived_from_home_use",
        type="money",
        label="Loss from the business not derived from business use of your home",
    ) or dollars(0)
    if all_from_home is False:
        home_gross = fact(
            context,
            "gross_income_from_business_use_of_home",
            type="money",
            label="Part of gross income derived from the qualified business use of your home",
        ) or dollars(0)
        line_28 = field(context, "federal.source_documents.f1040sc.page_1.field_52", type="money", blank="zero")
        worksheet_line_1 = home_gross - line_28 - abs(line_d)
    else:
        line_b = fact(
            context,
            "gain_derived_from_business_use_of_home",
            type="money",
            label="Gain derived from business use of your home",
        ) or dollars(0)
        worksheet_line_1 = line_a + line_b - abs(line_d)

    # Worksheet line 2: allowable square footage
    full_year = fact(
        context,
        "simplified_method_full_year_same_area",
        type="boolean",
        label="Did you use the same area of your home for qualified business use for the entire year?",
    )
    if full_year:
        business_sq_ft = field(
            context,
            "federal.source_documents.f1040sc.page_1.field_55",
            type="whole_number",
        )
        if business_sq_ft is None:
            return no_value(evidence=[form_cite, simplified_cite])
        worksheet_line_2 = min(business_sq_ft, 300)
    else:
        month_total = 0
        for month_sq_ft in [
            fact(context, "simplified_method_monthly_square_feet.january", type="whole_number", label="Square feet used for qualified business use in January", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.february", type="whole_number", label="Square feet used for qualified business use in February", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.march", type="whole_number", label="Square feet used for qualified business use in March", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.april", type="whole_number", label="Square feet used for qualified business use in April", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.may", type="whole_number", label="Square feet used for qualified business use in May", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.june", type="whole_number", label="Square feet used for qualified business use in June", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.july", type="whole_number", label="Square feet used for qualified business use in July", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.august", type="whole_number", label="Square feet used for qualified business use in August", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.september", type="whole_number", label="Square feet used for qualified business use in September", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.october", type="whole_number", label="Square feet used for qualified business use in October", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.november", type="whole_number", label="Square feet used for qualified business use in November", description="Enter 0 if qualified business use was less than 15 days that month."),
            fact(context, "simplified_method_monthly_square_feet.december", type="whole_number", label="Square feet used for qualified business use in December", description="Enter 0 if qualified business use was less than 15 days that month."),
        ]:
            if month_sq_ft is not None:
                month_total = month_total + min(month_sq_ft, 300)
        worksheet_line_2 = month_total / 12

    # Worksheet line 3b: daycare ratio
    daycare_not_exclusive = fact(
        context,
        "daycare_facility_not_used_exclusively_for_business",
        type="boolean",
        label="Is your home used as a daycare facility not used exclusively for business?",
    )
    ratio = 1
    if daycare_not_exclusive:
        hours_used = fact(
            context,
            "daycare_hours_used",
            type="whole_number",
            label="Days used for daycare during the year multiplied by hours used per day",
        )
        hours_available = fact(
            context,
            "total_daycare_available_hours",
            type="whole_number",
            label="Total hours available for use during the year",
        )
        if hours_used is None or hours_available is None or hours_available == 0:
            return no_value(evidence=[form_cite, daycare_cite])
        ratio = hours_used / hours_available

    # Worksheet line 3c: $5 x line 3b, rounded to nearest cent
    raw_3c = dollars(5) * ratio
    truncated_3c = truncate_cents(raw_3c)
    if (truncated_3c + cents(1)) - raw_3c <= raw_3c - truncated_3c:
        worksheet_line_3c = truncated_3c + cents(1)
    else:
        worksheet_line_3c = truncated_3c

    worksheet_line_4 = round_cents(worksheet_line_3c * worksheet_line_2)
    worksheet_line_5 = min(worksheet_line_1, worksheet_line_4)
    if worksheet_line_5 < dollars(0):
        worksheet_line_5 = dollars(0)

    other_homes = form_8829_amount
    if other_homes is None:
        other_homes = dollars(0)
    return value(
        worksheet_line_5 + other_homes,
        evidence=[
            form_cite,
            simplified_cite,
            combine_cite,
            rate_cite,
            cap_cite,
            full_year_cite,
            average_cite,
            line_1_cite,
            line_3c_cite,
            daycare_cite,
            line_5_cite,
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_57",
    type="money",
    mode="calculated",
    provides="net_profit_or_loss",
)
def net_profit_or_loss(context):
    cite = embedded("Net profit or (loss). Subtract line 30 from line 29.")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0050",
        "subtract line 30 from line 29.\nThe result is your net profit.",
    )
    line_29 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_53",
        type="money",
    )
    if line_29 is None:
        return no_value(evidence=[cite, inst])
    line_30 = field(
        context,
        "federal.source_documents.f1040sc.page_1.field_56",
        type="money",
        blank="zero",
    )
    raw_net = line_29 - line_30
    if raw_net < dollars(0):
        allowable = raw_net
        box_32b = field(context, "federal.source_documents.f1040sc.page_1.field_59", type="choice")
        if box_32b == "some_investment_not_at_risk":
            f6198 = fact(
                context,
                "schedule_c_allowable_loss_form_6198",
                type="money",
                label="Allowable Schedule C loss after Form 6198 at-risk limitation (enter as negative or 0)",
            )
            if f6198 is not None:
                allowable = max(raw_net, min(dollars(0), -abs(f6198)))
        line_g_no = field(context, "federal.source_documents.f1040sc.page_1.field_14", type="choice")
        if line_g_no == "no" and allowable < dollars(0):
            pal = fact(
                context,
                "schedule_c_allowable_passive_loss_form_8582",
                type="money",
                label="Allowable passive activity loss for this Schedule C business after Form 8582 limitation (enter as negative or 0)",
            )
            if pal is not None:
                allowable = max(allowable, min(dollars(0), -abs(pal)))
        return value(allowable, evidence=[cite, inst])
    if raw_net > dollars(0):
        has_prior_pal = fact(
            context,
            "schedule_c_has_prior_year_unallowed_pal",
            type="boolean",
            label="Do you have prior-year unallowed passive activity losses for this business allowed this year on Form 8582?",
        )
        if has_prior_pal:
            prior_pal = fact(
                context,
                "schedule_c_allowed_prior_year_pal_amount",
                type="money",
                label="Prior-year unallowed passive activity loss allowed this year for this Schedule C business (Form 8582)",
            ) or dollars(0)
            return value(raw_net - abs(prior_pal), evidence=[cite, inst])
    return value(raw_net, evidence=[cite, inst])

@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_58",
    type="choice",
    mode="choice",
)
def schedule_c_all_investment_at_risk(context):
    form_cite = embedded("All investment is at risk.")
    box_cite = instruction(
        "federal.source_documents.i1040sc.section_0051",
        "If all amounts are at risk in this\nbusiness, check box 32a.",
    )
    loss_cite = instruction(
        "federal.source_documents.i1040sc.section_0051",
        "Before determining your loss, check\nbox 32a or 32b to indicate whether the loss from your business\nactivity is limited by the at-risk rules.",
    )
    line_29 = field(context, "federal.source_documents.f1040sc.page_1.field_53", type="money")
    line_30 = field(context, "federal.source_documents.f1040sc.page_1.field_56", type="money", blank="zero")
    if line_29 is None or (line_29 - line_30) >= dollars(0):
        return no_value(evidence=[form_cite, box_cite, loss_cite])
    selected = choice(
        context,
        "schedule_c_investment_at_risk",
        label="Schedule C line 32: Is all your investment in this business at risk?",
        description="Answer only for a Schedule C loss. Choose 'some investment is not at risk' if you have nonrecourse loans, protected amounts, or similar amounts for which you are not at risk.",
        options={
            "all_investment_at_risk": "All investment is at risk",
            "some_investment_not_at_risk": "Some investment is not at risk",
        },
    )
    if selected == "all_investment_at_risk":
        return value("all_investment_at_risk", evidence=[form_cite, box_cite, loss_cite])
    return no_value(evidence=[form_cite, box_cite, loss_cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_1.field_59",
    type="choice",
    mode="choice",
)
def schedule_c_some_investment_not_at_risk(context):
    form_cite = embedded("Some investment is not")
    box_cite = instruction(
        "federal.source_documents.i1040sc.section_0051",
        "If some investment is not\nat risk, check box 32b; the at-risk rules apply to your loss.",
    )
    loss_cite = instruction(
        "federal.source_documents.i1040sc.section_0051",
        "Before determining your loss, check\nbox 32a or 32b to indicate whether the loss from your business\nactivity is limited by the at-risk rules.",
    )
    line_29 = field(context, "federal.source_documents.f1040sc.page_1.field_53", type="money")
    line_30 = field(context, "federal.source_documents.f1040sc.page_1.field_56", type="money", blank="zero")
    if line_29 is None or (line_29 - line_30) >= dollars(0):
        return no_value(evidence=[form_cite, box_cite, loss_cite])
    selected = choice(
        context,
        "schedule_c_investment_at_risk",
        label="Schedule C line 32: Is all your investment in this business at risk?",
        description="Answer only for a Schedule C loss. Choose 'some investment is not at risk' if you have nonrecourse loans, protected amounts, or similar amounts for which you are not at risk.",
        options={
            "all_investment_at_risk": "All investment is at risk",
            "some_investment_not_at_risk": "Some investment is not at risk",
        },
    )
    if selected == "some_investment_not_at_risk":
        return value("some_investment_not_at_risk", evidence=[form_cite, box_cite, loss_cite])
    return no_value(evidence=[form_cite, box_cite, loss_cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_1",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_cost(context):
    flag = fact(
        context,
        "inventory_valuation_method_cost",
        type="boolean",
        label="Do you value closing inventory at cost?",
    )
    return value(
        flag,
        evidence=[
            embedded("Cost"),
            instruction(
                "federal.source_documents.i1040sc.section_0053",
                "Your inventories can be valued at cost, the lower of cost or\nmarket, or any other method approved by the IRS.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_2",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_lower_of_cost_or_market(context):
    flag = fact(
        context,
        "inventory_valuation_method_lower_of_cost_or_market",
        type="boolean",
        label="Do you value closing inventory at the lower of cost or market?",
    )
    return value(
        flag,
        evidence=[
            embedded("Lower of cost or market"),
            instruction(
                "federal.source_documents.i1040sc.section_0053",
                "Your inventories can be valued at cost, the lower of cost or\nmarket, or any other method approved by the IRS.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_3",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_other(context):
    flag = fact(
        context,
        "inventory_valuation_method_other",
        type="boolean",
        label="Do you value closing inventory using another IRS-approved method?",
        description="If so, attach an explanation.",
    )
    return value(
        flag,
        evidence=[
            embedded("Other (attach explanation)"),
            instruction(
                "federal.source_documents.i1040sc.section_0053",
                "Your inventories can be valued at cost, the lower of cost or\nmarket, or any other method approved by the IRS.",
            ),
        ],
    )

@field_rule(target='federal.source_documents.f1040sc.page_2.field_4', type='choice', mode='choice')
def change_in_inventory_quantities_costs_or_valuations_yes(context):
    selected = choice(context, 'change_in_inventory_quantities_costs_or_valuations', label='34 Was there any change in determining quantities, costs, or valuations between opening and closing inventory? If “Yes,” attach explanation - Yes', options={'no': 'No', 'yes': 'Yes'})
    cite = [embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('Yes')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('Yes')])
    return no_value(evidence=[embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('Yes')])

@field_rule(target='federal.source_documents.f1040sc.page_2.field_5', type='choice', mode='choice')
def change_in_inventory_quantities_costs_or_valuations_no(context):
    selected = choice(context, 'change_in_inventory_quantities_costs_or_valuations', label='34 Was there any change in determining quantities, costs, or valuations between opening and closing inventory? If “Yes,” attach explanation - No', options={'no': 'No', 'yes': 'Yes'})
    cite = [embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('No')]
    if selected == 'no':
        return value('no', evidence=[embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('No')])
    return no_value(evidence=[embedded('Was there any change in determining quantities, costs, or valuations between opening and closing inventory?'), embedded('No')])

@field_rule(target='federal.source_documents.f1040sc.page_2.field_6', type='money', mode='user_entry')
def inventory_at_beginning_of_year(context):
    inv = fact(context, 'inventory_at_beginning_of_year', type='money', label='35 Inventory at beginning of year. If different from last year’s closing inventory, attach explanation')
    return value(inv, evidence=[embedded('Inventory at beginning of year. If different from last year’s closing inventory, attach explanation .'), instruction('federal.source_documents.i1040sc.section_0054', 'If you are changing your method of accounting beginning with\n2025, refigure last year’s closing inventory using your new\nmethod of accounting and enter the result on line 35.')])

@field_rule(target='federal.source_documents.f1040sc.page_2.field_7', type='money', mode='user_entry')
def purchases_less_cost_of_items_withdrawn_for_personal_use(context):
    purchases = fact(context, 'purchases_less_cost_of_items_withdrawn_for_personal_use', type='money', label='36 Purchases less cost of items withdrawn for personal use')
    return value(purchases, evidence=[embedded('Purchases less cost of items withdrawn for personal use')])

@field_rule(target='federal.source_documents.f1040sc.page_2.field_8', type='money', mode='user_entry')
def cost_of_labor(context):
    labor = fact(context, 'cost_of_labor', type='money', label='37 Cost of labor. Do not include any amounts paid to yourself')
    return value(labor, evidence=[embedded('Cost of labor. Do not include any amounts paid to yourself .')])

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_9",
    type="money",
    mode="user_entry",
)
def materials_and_supplies_cogs(context):
    amount = fact(
        context,
        "materials_and_supplies_cogs",
        type="money",
        label="38 Materials and supplies",
    )
    return value(amount, evidence=[embedded("Materials and supplies")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_10",
    type="money",
    mode="user_entry",
)
def other_cogs_costs(context):
    amount = fact(
        context,
        "other_cogs_costs",
        type="money",
        label="39 Other costs",
    )
    return value(amount, evidence=[embedded("Other costs .")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_11",
    type="money",
    mode="calculated",
    provides="cogs_total_costs_added",
)
def cogs_total_costs_added(context):
    cite = embedded("Add lines 35 through 39")
    line_35 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_6",
        type="money",
    )
    line_36 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_7",
        type="money",
    )
    line_37 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_8",
        type="money",
    )
    line_38 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_9",
        type="money",
    )
    line_39 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_10",
        type="money",
    )
    line_41 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_12",
        type="money",
    )
    if (
        line_35 is None
        and line_36 is None
        and line_37 is None
        and line_38 is None
        and line_39 is None
        and line_41 is None
    ):
        return no_value(evidence=[cite])

    val_35 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_6",
        type="money",
        blank="zero",
    )
    val_36 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_7",
        type="money",
        blank="zero",
    )
    val_37 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_8",
        type="money",
        blank="zero",
    )
    val_38 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_9",
        type="money",
        blank="zero",
    )
    val_39 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_10",
        type="money",
        blank="zero",
    )
    return value(val_35 + val_36 + val_37 + val_38 + val_39, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_12",
    type="money",
    mode="user_entry",
)
def inventory_at_end_of_year(context):
    amount = fact(
        context,
        "inventory_at_end_of_year",
        type="money",
        label="41 Inventory at end of year",
    )
    return value(amount, evidence=[embedded("Inventory at end of year")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_13",
    type="money",
    mode="calculated",
    provides="total_cost_of_goods_sold",
)
def total_cost_of_goods_sold(context):
    cite = embedded(
        "Cost of goods sold. Subtract line 41 from line 40. Enter the result here and on line 4"
    )
    line_40 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_11",
        type="money",
    )
    if line_40 is None:
        return no_value(evidence=[cite])
    line_41 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    return value(line_40 - line_41, evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_14",
    type="text",
    mode="user_entry",
)
def vehicle_placed_in_service_month(context):
    cite = embedded("When did you place your vehicle in service for business purposes? (month/day/year)")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    month = fact(
        context,
        "vehicle_placed_in_service_date.month",
        type="text",
        label="Month you placed your vehicle in service for business (MM)",
    )
    return value(month, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_15",
    type="text",
    mode="user_entry",
)
def vehicle_placed_in_service_day(context):
    cite = embedded("When did you place your vehicle in service for business purposes? (month/day/year)")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    day = fact(
        context,
        "vehicle_placed_in_service_date.day",
        type="text",
        label="Day you placed your vehicle in service for business (DD)",
    )
    return value(day, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_16",
    type="text",
    mode="user_entry",
)
def vehicle_placed_in_service_year(context):
    cite = embedded("When did you place your vehicle in service for business purposes? (month/day/year)")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    year = fact(
        context,
        "vehicle_placed_in_service_date.year",
        type="text",
        label="Year you placed your vehicle in service for business (YYYY)",
    )
    return value(year, evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_17",
    type="whole_number",
    mode="user_entry",
)
def vehicle_business_miles(context):
    cite = embedded("Of the total number of miles you drove your vehicle during 2025, enter the number of miles you used your vehicle for:")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    miles = fact(
        context,
        "vehicle_business_miles",
        type="whole_number",
        label="Miles you drove your vehicle for business in 2025",
    )
    return value(miles, evidence=[cite, embedded("Business")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_18",
    type="whole_number",
    mode="user_entry",
)
def vehicle_commuting_miles(context):
    cite = embedded("Of the total number of miles you drove your vehicle during 2025, enter the number of miles you used your vehicle for:")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0055",
        "If you converted your vehicle during the year from\npersonal to business use (or vice versa), enter your commuting\nmiles only for the period you drove your vehicle for business.",
    )
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    miles = fact(
        context,
        "vehicle_commuting_miles",
        type="whole_number",
        label="Commuting miles you drove your vehicle in 2025",
        description="Commuting is generally travel between your home and a work location.",
    )
    return value(miles, evidence=[cite, embedded("Commuting (see instructions)"), inst])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_19",
    type="whole_number",
    mode="user_entry",
)
def vehicle_other_miles(context):
    cite = embedded("Of the total number of miles you drove your vehicle during 2025, enter the number of miles you used your vehicle for:")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite])
    miles = fact(
        context,
        "vehicle_other_miles",
        type="whole_number",
        label="Other (personal, non-commuting) miles you drove your vehicle in 2025",
    )
    return value(miles, evidence=[cite, embedded("c Other")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_20",
    type="choice",
    mode="choice",
)
def vehicle_available_personal_use_yes(context):
    cite = embedded("Was your vehicle available for personal use during off-duty hours?")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("Yes")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("Yes")])
    selected = choice(
        context,
        "vehicle_available_for_personal_use_off_duty",
        label="Was your vehicle available for personal use during off-duty hours?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[cite, embedded("Yes")])
    return no_value(evidence=[cite, embedded("Yes")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_21",
    type="choice",
    mode="choice",
)
def vehicle_available_personal_use_no(context):
    cite = embedded("Was your vehicle available for personal use during off-duty hours?")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("No")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("No")])
    selected = choice(
        context,
        "vehicle_available_for_personal_use_off_duty",
        label="Was your vehicle available for personal use during off-duty hours?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[cite, embedded("No")])
    return no_value(evidence=[cite, embedded("No")])

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_22",
    type="choice",
    mode="choice",
)
def another_vehicle_available_personal_use_yes(context):
    cite = embedded("Do you (or your spouse) have another vehicle available for personal use?.")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("Yes")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("Yes")])
    selected = choice(
        context,
        "another_vehicle_available_for_personal_use",
        label="Do you (or your spouse) have another vehicle available for personal use?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[cite, embedded("Yes")])
    return no_value(evidence=[cite, embedded("Yes")])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_23",
    type="choice",
    mode="choice",
)
def another_vehicle_available_personal_use_no(context):
    cite = embedded("Do you (or your spouse) have another vehicle available for personal use?.")
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("No")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("No")])
    selected = choice(
        context,
        "another_vehicle_available_for_personal_use",
        label="Do you (or your spouse) have another vehicle available for personal use?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[cite, embedded("No")])
    return no_value(evidence=[cite, embedded("No")])

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_24",
    type="choice",
    mode="choice",
)
def vehicle_deduction_evidence_support_yes(context):
    cite = embedded("Do you have evidence to support your deduction?")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0055",
        "Specific recordkeeping rules apply to car or truck expenses.",
    )
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("Yes")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("Yes")])
    selected = choice(
        context,
        "vehicle_deduction_evidence_support",
        label="Do you have evidence to support your vehicle deduction?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[cite, embedded("Yes"), inst])
    return no_value(evidence=[cite, embedded("Yes"), inst])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_25",
    type="choice",
    mode="choice",
)
def vehicle_deduction_evidence_support_no(context):
    cite = embedded("Do you have evidence to support your deduction?")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0055",
        "Specific recordkeeping rules apply to car or truck expenses.",
    )
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("No")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("No")])
    selected = choice(
        context,
        "vehicle_deduction_evidence_support",
        label="Do you have evidence to support your vehicle deduction?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[cite, embedded("No"), inst])
    return no_value(evidence=[cite, embedded("No"), inst])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_26",
    type="choice",
    mode="choice",
)
def vehicle_evidence_written_yes(context):
    cite = embedded("If “Yes,” is the evidence written?")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0055",
        "You may maintain written evidence by using an electronic\nstorage system that meets certain requirements.",
    )
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("Yes")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("Yes")])
    has_evidence = choice(
        context,
        "vehicle_deduction_evidence_support",
        label="Do you have evidence to support your vehicle deduction?",
        options={"no": "No", "yes": "Yes"},
    )
    if has_evidence != "yes":
        return no_value(evidence=[cite, embedded("Yes")])
    selected = choice(
        context,
        "vehicle_evidence_written",
        label="Is the evidence supporting your vehicle deduction written?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[cite, embedded("Yes"), inst])
    return no_value(evidence=[cite, embedded("Yes"), inst])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_27",
    type="choice",
    mode="choice",
)
def vehicle_evidence_written_no(context):
    cite = embedded("If “Yes,” is the evidence written?")
    inst = instruction(
        "federal.source_documents.i1040sc.section_0055",
        "You may maintain written evidence by using an electronic\nstorage system that meets certain requirements.",
    )
    line_9 = field(context, "federal.source_documents.f1040sc.page_1.field_29", type="money", blank="zero")
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[cite, embedded("No")])
    must_file_4562 = fact(
        context,
        "required_to_file_form_4562_for_this_business",
        type="boolean",
        label="Are you required to file Form 4562 for this business?",
        description="Form 4562 (Depreciation and Amortization) is a separate IRS form.",
    )
    if must_file_4562 is None or must_file_4562:
        return no_value(evidence=[cite, embedded("No")])
    has_evidence = choice(
        context,
        "vehicle_deduction_evidence_support",
        label="Do you have evidence to support your vehicle deduction?",
        options={"no": "No", "yes": "Yes"},
    )
    if has_evidence != "yes":
        return no_value(evidence=[cite, embedded("No")])
    selected = choice(
        context,
        "vehicle_evidence_written",
        label="Is the evidence supporting your vehicle deduction written?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[cite, embedded("No"), inst])
    return no_value(evidence=[cite, embedded("No"), inst])


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_28",
    type="text",
    mode="user_entry",
)
def other_expense_1_description(context):
    description = fact(
        context,
        "other_expense_1_description",
        type="text",
        label="Other business expense 1: type of expense",
        description="An ordinary and necessary business expense not included on lines 8-27a or line 30.",
    )
    return value(
        description,
        evidence=[
            embedded("Other Expenses. List below business expenses not included on lines 8-27a, or line 30."),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_29",
    type="money",
    mode="user_entry",
)
def other_expense_amount(context):
    amount = fact(
        context,
        "other_expense_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_30",
    type="text",
    mode="user_entry",
)
def other_expense_2_description(context):
    desc = fact(
        context,
        "other_expense_2_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_31",
    type="money",
    mode="user_entry",
)
def other_expense_2_amount(context):
    amount = fact(
        context,
        "other_expense_2_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_32",
    type="text",
    mode="user_entry",
)
def other_expense_3_description(context):
    desc = fact(
        context,
        "other_expense_3_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_33",
    type="money",
    mode="user_entry",
)
def other_expense_3_amount(context):
    amount = fact(
        context,
        "other_expense_3_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_34",
    type="text",
    mode="user_entry",
)
def other_expense_4_description(context):
    desc = fact(
        context,
        "other_expense_4_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_35",
    type="money",
    mode="user_entry",
)
def other_expense_4_amount(context):
    amount = fact(
        context,
        "other_expense_4_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_36",
    type="text",
    mode="user_entry",
)
def other_expense_5_description(context):
    desc = fact(
        context,
        "other_expense_5_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_37",
    type="money",
    mode="user_entry",
)
def other_expense_5_amount(context):
    amount = fact(
        context,
        "other_expense_5_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_38",
    type="text",
    mode="user_entry",
)
def other_expense_6_description(context):
    desc = fact(
        context,
        "other_expense_6_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_39",
    type="money",
    mode="user_entry",
)
def other_expense_6_amount(context):
    amount = fact(
        context,
        "other_expense_6_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_40",
    type="text",
    mode="user_entry",
)
def other_expense_7_description(context):
    desc = fact(
        context,
        "other_expense_7_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_41",
    type="money",
    mode="user_entry",
)
def other_expense_7_amount(context):
    amount = fact(
        context,
        "other_expense_7_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_42",
    type="text",
    mode="user_entry",
)
def other_expense_8_description(context):
    desc = fact(
        context,
        "other_expense_8_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_43",
    type="money",
    mode="user_entry",
)
def other_expense_8_amount(context):
    amount = fact(
        context,
        "other_expense_8_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_44",
    type="text",
    mode="user_entry",
)
def other_expense_9_description(context):
    desc = fact(
        context,
        "other_expense_9_description",
        type="text",
        label="Part V Other Expenses - description",
    )
    return value(
        desc,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_45",
    type="money",
    mode="user_entry",
)
def other_expense_9_amount(context):
    amount = fact(
        context,
        "other_expense_9_amount",
        type="money",
        label="Part V Other Expenses - amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Other Expenses. List below business expenses not included on lines 8-27a, or line 30."
            ),
            instruction(
                "federal.source_documents.i1040sc.section_0056",
                "List the type and amount of\neach expense separately in the space provided.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040sc.page_2.field_46",
    type="money",
    mode="calculated",
    provides="total_other_expenses",
)
def total_other_expenses_line_48(context):
    form_cite = embedded("Total other expenses. Enter here and on line 27b")
    instr_cite = instruction(
        "federal.source_documents.i1040sc.section_0056",
        "Enter the total\non lines 48 and 27b.",
    )

    line_1 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_29",
        type="money",
    )
    line_2 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_31",
        type="money",
    )
    line_3 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_33",
        type="money",
    )
    line_4 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_35",
        type="money",
    )
    line_5 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_37",
        type="money",
    )
    line_6 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_39",
        type="money",
    )
    line_7 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_41",
        type="money",
    )
    line_8 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_43",
        type="money",
    )
    line_9 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_45",
        type="money",
    )

    desc_1 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_28",
        type="text",
    )
    desc_2 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_30",
        type="text",
    )
    desc_3 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_32",
        type="text",
    )
    desc_4 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_34",
        type="text",
    )
    desc_5 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_36",
        type="text",
    )
    desc_6 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_38",
        type="text",
    )
    desc_7 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_40",
        type="text",
    )
    desc_8 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_42",
        type="text",
    )
    desc_9 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_44",
        type="text",
    )

    if (
        line_1 is None
        and line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
        and line_7 is None
        and line_8 is None
        and line_9 is None
        and desc_1 is None
        and desc_2 is None
        and desc_3 is None
        and desc_4 is None
        and desc_5 is None
        and desc_6 is None
        and desc_7 is None
        and desc_8 is None
        and desc_9 is None
    ):
        return no_value(evidence=[form_cite, instr_cite])

    val_1 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_29",
        type="money",
        blank="zero",
    )
    val_2 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_31",
        type="money",
        blank="zero",
    )
    val_3 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_33",
        type="money",
        blank="zero",
    )
    val_4 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_35",
        type="money",
        blank="zero",
    )
    val_5 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_37",
        type="money",
        blank="zero",
    )
    val_6 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_39",
        type="money",
        blank="zero",
    )
    val_7 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_41",
        type="money",
        blank="zero",
    )
    val_8 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_43",
        type="money",
        blank="zero",
    )
    val_9 = field(
        context,
        "federal.source_documents.f1040sc.page_2.field_45",
        type="money",
        blank="zero",
    )

    total = (
        val_1
        + val_2
        + val_3
        + val_4
        + val_5
        + val_6
        + val_7
        + val_8
        + val_9
    )
    return value(total, evidence=[form_cite, instr_cite])
