@field_rule(target="va.source_documents.2025_schedule_763_adj.page_1.field_1", type="text", mode="calculated",
            provides="primary_taxpayer.name")
def primary_taxpayer_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="First name")
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Middle initial")
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name")
    name_suffix = fact(context, "taxpayer_name_suffix", type="text", label="Suffix")
    source = embedded("Your Name")
    full_name = ""
    for part in (first_name, middle_initial, last_name, name_suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name == "":
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(target="va.source_documents.2025_schedule_763_adj.page_1.field_2", type="text", mode="user_entry")
def primary_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN")
    return value(ssn, evidence=[embedded("Your SSN")])


@field_rule(target="va.source_documents.2025_schedule_763_adj.page_1.field_3", type="money", mode="user_entry")
def interest_on_obligations_of_other_states(context):
    amount = fact(
        context,
        "additions.interest_on_obligations_of_other_states",
        type="money",
        label="Interest on obligations of other states",
        description="Interest on obligations of other states, exempt from federal income tax, but not from state tax.",
    )
    return value(
        amount,
        evidence=[embedded("Interest on obligations of other states, exempt from federal income tax, but not from state tax.")],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_4",
    type="money",
    mode="user_entry",
)
def conformity_addition(context):
    amount = fact(
        context,
        "additions.conformity_addition",
        type="money",
        label="Conformity addition - See instructions",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "2a. Conformity addition - See instructions.................................................................................."
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_5",
    type="text",
    mode="user_entry",
)
def other_addition_code_1(context):
    code = fact(
        context,
        "additions.other_addition_code.addition_1",
        type="text",
        label="Other additions to adjusted gross income: Code",
    )
    return value(code, evidence=[embedded("2b Other Addition Code")])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_6",
    type="money",
    mode="user_entry",
)
def other_addition_amount_1(context):
    amount = fact(
        context,
        "additions.other_addition_amount.addition_1",
        type="money",
        label="Other additions to adjusted gross income: Amount",
    )
    return value(amount, evidence=[embedded("2b Enter the amount")])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_7",
    type="text",
    mode="user_entry",
)
def other_addition_code_2(context):
    code = fact(
        context,
        "additions.other_addition_code.addition_2",
        type="text",
        label="Other additions to adjusted gross income: Code",
    )
    return value(code, evidence=[embedded("2c Other Addition Code")])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_8",
    type="money",
    mode="user_entry",
)
def other_addition_amount_2(context):
    amount = fact(
        context,
        "additions.other_addition_amount.addition_2",
        type="money",
        label="Other additions to adjusted gross income: Amount",
    )
    return value(amount, evidence=[embedded("2c Enter the Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_9",
    type="money",
    mode="calculated",
    provides="total_additions",
)
def total_additions(context):
    line_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_8",
        type="money",
        blank="zero",
    )
    schedule_adjs_additions = semantic_value(
        context,
        "schedule_adjs.additions.total",
        type="money",
        blank="zero",
    )
    if schedule_adjs_additions is None:
        schedule_adjs_additions = dollars(0)
    total = line_1 + line_2a + line_2b + line_2c + schedule_adjs_additions
    return value(
        total,
        evidence=[
            embedded(
                "Total Additions. Add Lines 1, 2a - 2c. Enter here and on Form 763, Line 2..............................."
            )
        ],
    )

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_1.field_10', type='money', mode='calculated', provides='subtractions.us_obligations_income')
def income_from_us_obligations(context):
    form_line = embedded('Income (interest, dividends or gains) from obligations or securities of the U.S. exempt from')
    line_instruction = instruction('va.source_documents.2025_form_763_instructions.section_0002', 'Enter the amount of income (interest, dividends and gain)')
    table_instruction = instruction('va.source_documents.2025_form_763_instructions.section_0002', 'The following is a partial list of taxable and exempt income.')
    other_instruction = instruction('va.source_documents.2025_form_763_instructions.section_0002', 'organizations not listed below, additional information must')
    evidence_list = [form_line, line_instruction, table_instruction, other_instruction]
    total = dollars(0)
    has_1 = election(context, 'subtractions.us_obligations.holding_1.present', label='Did you have income from a U.S. obligation included in federal AGI?', description='Interest, dividends or gains from obligations or securities of the U.S. or its authorities, commissions or instrumentalities.')
    if has_1:
        org_1 = choice(context, 'subtractions.us_obligations.holding_1.issuing_organization', label='Holding 1: Issuing organization', options={'Export‑Import Bank of the United States (Export‑Import Bank of Washington)': 'Export‑Import Bank of the United States (Export‑Import Bank of Washington)', 'Farm Credit Bank': 'Farm Credit Bank', 'Federal Deposit Insurance Corporation': 'Federal Deposit Insurance Corporation', 'Federal Home Loan Bank': 'Federal Home Loan Bank', 'Federal Home Loan Mortgage Corporation (Freddie Mac)': 'Federal Home Loan Mortgage Corporation (Freddie Mac)', 'Federal Intermediate Credit Bank': 'Federal Intermediate Credit Bank', 'Federal Land Bank': 'Federal Land Bank', 'Federal National Mortgage Association (Fannie Mae)': 'Federal National Mortgage Association (Fannie Mae)', 'Federal Reserve Stock': 'Federal Reserve Stock', 'Government National Mortgage Association (Ginnie Mae)': 'Government National Mortgage Association (Ginnie Mae)', 'Governments of Guam, Puerto Rico and Virgin Islands': 'Governments of Guam, Puerto Rico and Virgin Islands', 'International Bank for Reconstruction and Development': 'International Bank for Reconstruction and Development', 'Inter‑American Development Bank': 'Inter‑American Development Bank', 'Resolution Trust Corporation': 'Resolution Trust Corporation', 'Student Loan Marketing Association (Sallie Mae)': 'Student Loan Marketing Association (Sallie Mae)', 'Tennessee Valley Authority': 'Tennessee Valley Authority', 'US Postal Service': 'US Postal Service', 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)': 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)', 'other_documented': 'Other organization (documentation of exemption enclosed)'})
        amount_1 = fact(context, 'subtractions.us_obligations.holding_1.income_amount', type='money', label='Holding 1: Income included in federal AGI')
        if amount_1 is not None:
            if org_1 == 'other_documented':
                total = total + amount_1
            else:
                status_1 = lookup(context, 'va.schedule763adj.us_obligations_tax_status', keys=[org_1], type='text', column='va_tax_status')
                if status_1 == 'Exempt':
                    total = total + amount_1
        has_2 = election(context, 'subtractions.us_obligations.holding_2.present', label='Do you have another U.S. obligation holding?')
        if has_2:
            org_2 = choice(context, 'subtractions.us_obligations.holding_2.issuing_organization', label='Holding 2: Issuing organization', options={'Export‑Import Bank of the United States (Export‑Import Bank of Washington)': 'Export‑Import Bank of the United States (Export‑Import Bank of Washington)', 'Farm Credit Bank': 'Farm Credit Bank', 'Federal Deposit Insurance Corporation': 'Federal Deposit Insurance Corporation', 'Federal Home Loan Bank': 'Federal Home Loan Bank', 'Federal Home Loan Mortgage Corporation (Freddie Mac)': 'Federal Home Loan Mortgage Corporation (Freddie Mac)', 'Federal Intermediate Credit Bank': 'Federal Intermediate Credit Bank', 'Federal Land Bank': 'Federal Land Bank', 'Federal National Mortgage Association (Fannie Mae)': 'Federal National Mortgage Association (Fannie Mae)', 'Federal Reserve Stock': 'Federal Reserve Stock', 'Government National Mortgage Association (Ginnie Mae)': 'Government National Mortgage Association (Ginnie Mae)', 'Governments of Guam, Puerto Rico and Virgin Islands': 'Governments of Guam, Puerto Rico and Virgin Islands', 'International Bank for Reconstruction and Development': 'International Bank for Reconstruction and Development', 'Inter‑American Development Bank': 'Inter‑American Development Bank', 'Resolution Trust Corporation': 'Resolution Trust Corporation', 'Student Loan Marketing Association (Sallie Mae)': 'Student Loan Marketing Association (Sallie Mae)', 'Tennessee Valley Authority': 'Tennessee Valley Authority', 'US Postal Service': 'US Postal Service', 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)': 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)', 'other_documented': 'Other organization (documentation of exemption enclosed)'})
            amount_2 = fact(context, 'subtractions.us_obligations.holding_2.income_amount', type='money', label='Holding 2: Income included in federal AGI')
            if amount_2 is not None:
                if org_2 == 'other_documented':
                    total = total + amount_2
                else:
                    status_2 = lookup(context, 'va.schedule763adj.us_obligations_tax_status', keys=[org_2], type='text', column='va_tax_status')
                    if status_2 == 'Exempt':
                        total = total + amount_2
            has_3 = election(context, 'subtractions.us_obligations.holding_3.present', label='Do you have a third U.S. obligation holding?')
            if has_3:
                org_3 = choice(context, 'subtractions.us_obligations.holding_3.issuing_organization', label='Holding 3: Issuing organization', options={'Export‑Import Bank of the United States (Export‑Import Bank of Washington)': 'Export‑Import Bank of the United States (Export‑Import Bank of Washington)', 'Farm Credit Bank': 'Farm Credit Bank', 'Federal Deposit Insurance Corporation': 'Federal Deposit Insurance Corporation', 'Federal Home Loan Bank': 'Federal Home Loan Bank', 'Federal Home Loan Mortgage Corporation (Freddie Mac)': 'Federal Home Loan Mortgage Corporation (Freddie Mac)', 'Federal Intermediate Credit Bank': 'Federal Intermediate Credit Bank', 'Federal Land Bank': 'Federal Land Bank', 'Federal National Mortgage Association (Fannie Mae)': 'Federal National Mortgage Association (Fannie Mae)', 'Federal Reserve Stock': 'Federal Reserve Stock', 'Government National Mortgage Association (Ginnie Mae)': 'Government National Mortgage Association (Ginnie Mae)', 'Governments of Guam, Puerto Rico and Virgin Islands': 'Governments of Guam, Puerto Rico and Virgin Islands', 'International Bank for Reconstruction and Development': 'International Bank for Reconstruction and Development', 'Inter‑American Development Bank': 'Inter‑American Development Bank', 'Resolution Trust Corporation': 'Resolution Trust Corporation', 'Student Loan Marketing Association (Sallie Mae)': 'Student Loan Marketing Association (Sallie Mae)', 'Tennessee Valley Authority': 'Tennessee Valley Authority', 'US Postal Service': 'US Postal Service', 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)': 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)', 'other_documented': 'Other organization (documentation of exemption enclosed)'})
                amount_3 = fact(context, 'subtractions.us_obligations.holding_3.income_amount', type='money', label='Holding 3: Income included in federal AGI')
                if amount_3 is not None:
                    if org_3 == 'other_documented':
                        total = total + amount_3
                    else:
                        status_3 = lookup(context, 'va.schedule763adj.us_obligations_tax_status', keys=[org_3], type='text', column='va_tax_status')
                        if status_3 == 'Exempt':
                            total = total + amount_3
                has_4 = election(context, 'subtractions.us_obligations.holding_4.present', label='Do you have a fourth U.S. obligation holding?')
                if has_4:
                    org_4 = choice(context, 'subtractions.us_obligations.holding_4.issuing_organization', label='Holding 4: Issuing organization', options={'Export‑Import Bank of the United States (Export‑Import Bank of Washington)': 'Export‑Import Bank of the United States (Export‑Import Bank of Washington)', 'Farm Credit Bank': 'Farm Credit Bank', 'Federal Deposit Insurance Corporation': 'Federal Deposit Insurance Corporation', 'Federal Home Loan Bank': 'Federal Home Loan Bank', 'Federal Home Loan Mortgage Corporation (Freddie Mac)': 'Federal Home Loan Mortgage Corporation (Freddie Mac)', 'Federal Intermediate Credit Bank': 'Federal Intermediate Credit Bank', 'Federal Land Bank': 'Federal Land Bank', 'Federal National Mortgage Association (Fannie Mae)': 'Federal National Mortgage Association (Fannie Mae)', 'Federal Reserve Stock': 'Federal Reserve Stock', 'Government National Mortgage Association (Ginnie Mae)': 'Government National Mortgage Association (Ginnie Mae)', 'Governments of Guam, Puerto Rico and Virgin Islands': 'Governments of Guam, Puerto Rico and Virgin Islands', 'International Bank for Reconstruction and Development': 'International Bank for Reconstruction and Development', 'Inter‑American Development Bank': 'Inter‑American Development Bank', 'Resolution Trust Corporation': 'Resolution Trust Corporation', 'Student Loan Marketing Association (Sallie Mae)': 'Student Loan Marketing Association (Sallie Mae)', 'Tennessee Valley Authority': 'Tennessee Valley Authority', 'US Postal Service': 'US Postal Service', 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)': 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)', 'other_documented': 'Other organization (documentation of exemption enclosed)'})
                    amount_4 = fact(context, 'subtractions.us_obligations.holding_4.income_amount', type='money', label='Holding 4: Income included in federal AGI')
                    if amount_4 is not None:
                        if org_4 == 'other_documented':
                            total = total + amount_4
                        else:
                            status_4 = lookup(context, 'va.schedule763adj.us_obligations_tax_status', keys=[org_4], type='text', column='va_tax_status')
                            if status_4 == 'Exempt':
                                total = total + amount_4
                    has_5 = election(context, 'subtractions.us_obligations.holding_5.present', label='Do you have a fifth U.S. obligation holding?')
                    if has_5:
                        org_5 = choice(context, 'subtractions.us_obligations.holding_5.issuing_organization', label='Holding 5: Issuing organization', options={'Export‑Import Bank of the United States (Export‑Import Bank of Washington)': 'Export‑Import Bank of the United States (Export‑Import Bank of Washington)', 'Farm Credit Bank': 'Farm Credit Bank', 'Federal Deposit Insurance Corporation': 'Federal Deposit Insurance Corporation', 'Federal Home Loan Bank': 'Federal Home Loan Bank', 'Federal Home Loan Mortgage Corporation (Freddie Mac)': 'Federal Home Loan Mortgage Corporation (Freddie Mac)', 'Federal Intermediate Credit Bank': 'Federal Intermediate Credit Bank', 'Federal Land Bank': 'Federal Land Bank', 'Federal National Mortgage Association (Fannie Mae)': 'Federal National Mortgage Association (Fannie Mae)', 'Federal Reserve Stock': 'Federal Reserve Stock', 'Government National Mortgage Association (Ginnie Mae)': 'Government National Mortgage Association (Ginnie Mae)', 'Governments of Guam, Puerto Rico and Virgin Islands': 'Governments of Guam, Puerto Rico and Virgin Islands', 'International Bank for Reconstruction and Development': 'International Bank for Reconstruction and Development', 'Inter‑American Development Bank': 'Inter‑American Development Bank', 'Resolution Trust Corporation': 'Resolution Trust Corporation', 'Student Loan Marketing Association (Sallie Mae)': 'Student Loan Marketing Association (Sallie Mae)', 'Tennessee Valley Authority': 'Tennessee Valley Authority', 'US Postal Service': 'US Postal Service', 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)': 'US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)', 'other_documented': 'Other organization (documentation of exemption enclosed)'})
                        amount_5 = fact(context, 'subtractions.us_obligations.holding_5.income_amount', type='money', label='Holding 5: Income included in federal AGI')
                        if amount_5 is not None:
                            if org_5 == 'other_documented':
                                total = total + amount_5
                            else:
                                status_5 = lookup(context, 'va.schedule763adj.us_obligations_tax_status', keys=[org_5], type='text', column='va_tax_status')
                                if status_5 == 'Exempt':
                                    total = total + amount_5
    return value(total, evidence=[form_line, line_instruction, table_instruction, other_instruction])

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_11",
    type="money",
    mode="calculated",
    provides="subtractions.disability_income_taxpayer",
)
def taxpayer_disability_income_subtraction(context):
    form_line = embedded("5a. Enter YOUR disability subtraction on 5a")
    line_5_instruction = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "Enter the amount of disability income reported as wages (or\npayments in lieu of wages) on your federal return for permanent\nand total disability. On joint returns, each spouse can qualify\nfor the deduction. Individuals can deduct up to $20,000 of\ndisability income as defined under IRC § 22(c)(2)(b)(iii).",
    )
    your_line_instruction = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "You Enter YOUR subtraction on Line 5a.",
    )
    age_or_disability_note = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "NOTE: Eligible taxpayers may claim EITHER this disability\nincome subtraction OR the age deduction on Line 4, Form\n763. If you are married filing a joint return, each spouse\nmay claim, if eligible, either an age deduction or disability\nsubtraction. Use the one that benefits you the most.",
    )
    age_deduction = semantic_value(
        context,
        "nonresident_age_deduction_taxpayer",
        type="money",
        blank="zero",
    )
    if age_deduction is not None and age_deduction > dollars(0):
        return no_value(evidence=[form_line, age_or_disability_note])
    disability_income = fact(
        context,
        "subtractions.federal_disability_income_wages_taxpayer",
        type="money",
        label="Your disability income reported as wages on your federal return",
        description="Disability income reported as wages (or payments in lieu of wages) on your federal return for permanent and total disability under IRC § 22(c)(2)(b)(iii).",
    )
    if disability_income is None:
        return no_value(evidence=[form_line, line_5_instruction, your_line_instruction])
    subtraction = min(max(disability_income, dollars(0)), dollars(20000))
    return value(
        subtraction,
        evidence=[
            form_line,
            line_5_instruction,
            your_line_instruction,
            age_or_disability_note,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_12",
    type="money",
    mode="calculated",
    provides="subtractions.disability_income_spouse",
)
def spouse_disability_income_subtraction(context):
    form_line = embedded(
        "5b. Enter SPOUSE’s disability subtraction on 5b, if claiming Filing status 2"
    )
    line_5_instruction = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "Enter the amount of disability income reported as wages (or\npayments in lieu of wages) on your federal return for permanent\nand total disability. On joint returns, each spouse can qualify\nfor the deduction. Individuals can deduct up to $20,000 of\ndisability income as defined under IRC § 22(c)(2)(b)(iii).",
    )
    spouse_line_instruction = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "Spouse, Filing Status 2 Enter SPOUSE’S subtraction on\nLine 5b.",
    )
    age_or_disability_note = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "NOTE: Eligible taxpayers may claim EITHER this disability\nincome subtraction OR the age deduction on Line 4, Form\n763. If you are married filing a joint return, each spouse\nmay claim, if eligible, either an age deduction or disability\nsubtraction. Use the one that benefits you the most.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status != "married_filing_jointly":
        return no_value(evidence=[form_line, spouse_line_instruction])
    spouse_age_deduction = semantic_value(
        context,
        "nonresident_age_deduction_spouse",
        type="money",
        blank="zero",
    )
    if spouse_age_deduction is not None and spouse_age_deduction > dollars(0):
        return no_value(
            evidence=[form_line, spouse_line_instruction, age_or_disability_note]
        )
    disability_income = fact(
        context,
        "subtractions.federal_disability_income_wages_spouse",
        type="money",
        label="Spouse's disability income reported as wages on your federal return",
        description="Spouse's disability income reported as wages (or payments in lieu of wages) on your federal return for permanent and total disability under IRC § 22(c)(2)(b)(iii).",
    )
    if disability_income is None:
        return no_value(
            evidence=[form_line, line_5_instruction, spouse_line_instruction]
        )
    subtraction = min(max(disability_income, dollars(0)), dollars(20000))
    return value(
        subtraction,
        evidence=[
            form_line,
            line_5_instruction,
            spouse_line_instruction,
            age_or_disability_note,
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_13",
    type="money",
    mode="user_entry",
)
def conformity_subtraction(context):
    amount = fact(
        context,
        "subtractions.conformity_subtraction",
        type="money",
        label="Conformity subtraction. See instructions",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "6a. Conformity subtraction. See instructions..............................................................................."
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_14",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_1(context):
    code = fact(
        context,
        "subtractions.other_subtraction_code.subtraction_1",
        type="text",
        label="Other subtractions as provided in instructions: Code",
    )
    return value(
        code,
        evidence=[
            embedded(
                "6b - 6d. Refer to the Form 763 instructions for Other Subtraction Codes."
            ),
            embedded("Code"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_15",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_1(context):
    amount = fact(
        context,
        "subtractions.other_subtraction_amount.subtraction_1",
        type="money",
        label="Other subtractions as provided in instructions: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6b."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_16",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_2(context):
    code = fact(
        context,
        "subtractions.other_subtraction_code.subtraction_2",
        type="text",
        label="Other subtractions as provided in instructions: Code",
    )
    return value(
        code,
        evidence=[
            embedded("Code"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_17",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_2(context):
    amount = fact(
        context,
        "subtractions.other_subtraction_amount.subtraction_2",
        type="money",
        label="Other subtractions as provided in instructions: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6c."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_18",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_3(context):
    code = fact(
        context,
        "subtractions.other_subtraction_code.subtraction_3",
        type="text",
        label="Other subtractions as provided in instructions: Code",
    )
    return value(
        code,
        evidence=[
            embedded("Code"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_19",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_3(context):
    amount = fact(
        context,
        "subtractions.other_subtraction_amount.subtraction_3",
        type="money",
        label="Other subtractions as provided in instructions: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6d."),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_20",
    type="money",
    mode="calculated",
    provides="total_subtractions",
)
def total_subtractions(context):
    line_4 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_5a = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_6a = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_6c = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_19",
        type="money",
        blank="zero",
    )
    schedule_adjs_subtractions = semantic_value(
        context,
        "schedule_adjs.subtractions.total",
        type="money",
        blank="zero",
    )
    if schedule_adjs_subtractions is None:
        schedule_adjs_subtractions = dollars(0)
    total = (
        line_4
        + line_5a
        + line_5b
        + line_6a
        + line_6b
        + line_6c
        + line_6d
        + schedule_adjs_subtractions
    )
    return value(
        total,
        evidence=[
            embedded(
                "Total Subtractions. Add Lines 4, 5a, 5b, and 6a - 6d. Enter here and on Form 763, Line 7....."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0002",
                "Add Lines 4, 5a, 5b, and 6a-6d and enter the amount on Line\n7 and on Form 763, Line 7.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0002",
                "If you have more than 3 subtractions, use the supplemental\nSchedule ADJS to provide the code and amount for\neach subtraction in excess of 3. Enter the total of all\nsubtractions on Line 7 of Schedule 763 ADJ and check\nthe box at the bottom of the form.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_21",
    type="text",
    mode="user_entry",
)
def other_deduction_code_1(context):
    code = fact(
        context,
        "deductions.other_deduction_code.deduction_1",
        type="text",
        label="Other deductions from Virginia adjusted gross income: Code",
    )
    return value(
        code,
        evidence=[
            embedded("Refer to the Form 763 instructions for Deduction Codes."),
            embedded("Code"),
            embedded("8a."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_22",
    type="money",
    mode="user_entry",
)
def other_deduction_amount_1(context):
    amount = fact(
        context,
        "deductions.other_deduction_amount.deduction_1",
        type="money",
        label="Other deductions from Virginia adjusted gross income: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("8a."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_23",
    type="text",
    mode="user_entry",
)
def other_deduction_code_2(context):
    code = fact(
        context,
        "deductions.other_deduction_code.deduction_2",
        type="text",
        label="Other deductions from Virginia adjusted gross income: Code",
    )
    return value(
        code,
        evidence=[
            embedded("8b."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_24",
    type="money",
    mode="user_entry",
)
def other_deduction_amount_2(context):
    amount = fact(
        context,
        "deductions.other_deduction_amount.deduction_2",
        type="money",
        label="Other deductions from Virginia adjusted gross income: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("8b."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_25",
    type="text",
    mode="user_entry",
)
def other_deduction_code_3(context):
    code = fact(
        context,
        "deductions.other_deduction_code.deduction_3",
        type="text",
        label="Other deductions from Virginia adjusted gross income: Code",
    )
    return value(
        code,
        evidence=[
            embedded("8c."),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_1.field_26",
    type="money",
    mode="user_entry",
)
def other_deduction_amount_3(context):
    amount = fact(
        context,
        "deductions.other_deduction_amount.deduction_3",
        type="money",
        label="Other deductions from Virginia adjusted gross income: Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("8c."),
        ],
    )

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_1.field_27', type='money', mode='calculated', provides='total_deductions')
def total_deductions(context):
    line_8a = field(context, 'va.source_documents.2025_schedule_763_adj.page_1.field_22', type='money', blank='zero')
    line_8b = field(context, 'va.source_documents.2025_schedule_763_adj.page_1.field_24', type='money', blank='zero')
    line_8c = field(context, 'va.source_documents.2025_schedule_763_adj.page_1.field_26', type='money', blank='zero')
    schedule_adjs_deductions = semantic_value(context, 'schedule_adjs.deductions.total', type='money', blank='zero')
    if schedule_adjs_deductions is None:
        schedule_adjs_deductions = dollars(0)
    schedule_adjs_deductions_is_loss = semantic_value(context, 'schedule_adjs.deductions.total.is_loss', type='boolean')
    if schedule_adjs_deductions_is_loss:
        total = line_8a + line_8b + line_8c - schedule_adjs_deductions
    else:
        total = line_8a + line_8b + line_8c + schedule_adjs_deductions
    return value(total, evidence=[embedded('Total Deductions. Add Lines 8a - 8c. Enter here and on Form 763, Line 13..............................'), instruction('va.source_documents.2025_form_763_instructions.section_0005', 'Add Lines 8a through 8c and enter on Line 9 and on Form\n763, Line 13.'), instruction('va.source_documents.2025_form_763_instructions.section_0003', 'If you have more than\n3 deductions on Lines 8a-8c of Schedule 763 ADJ, use\nthe supplemental Schedule ADJS to provide the code\nand amount for each deduction in excess of 3. Enter the\ntotal of all subtractions on Line 9 of Schedule 763 ADJ\nand check the box at the bottom of the form.')])

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_1.field_28', type='boolean', mode='calculated', provides='schedule_adjs_attached')
def schedule_adjs_attached(context):
    adjs_additions = semantic_value(context, 'schedule_adjs.additions.total', type='money', blank='zero')
    if adjs_additions is None:
        adjs_additions = dollars(0)
    adjs_subtractions = semantic_value(context, 'schedule_adjs.subtractions.total', type='money', blank='zero')
    if adjs_subtractions is None:
        adjs_subtractions = dollars(0)
    adjs_deductions = semantic_value(context, 'schedule_adjs.deductions.total', type='money', blank='zero')
    if adjs_deductions is None:
        adjs_deductions = dollars(0)
    adjs_deductions_is_loss = semantic_value(context, 'schedule_adjs.deductions.total.is_loss', type='boolean')
    has_adjs = adjs_additions != dollars(0) or adjs_subtractions != dollars(0) or adjs_deductions != dollars(0)
    if adjs_deductions_is_loss:
        has_adjs = True
    evidence_list = [embedded('Use Schedule ADJS if you are claiming more additions, subtractions or deductions than the Schedule'), embedded('Check this box'), instruction('va.source_documents.2025_form_763_instructions.section_0002', 'If you have more than 3 subtractions, use the supplemental\nSchedule ADJS to provide the code and amount for\neach subtraction in excess of 3. Enter the total of all\nsubtractions on Line 7 of Schedule 763 ADJ and check\nthe box at the bottom of the form.'), instruction('va.source_documents.2025_form_763_instructions.section_0003', 'If you have more than\n3 deductions on Lines 8a-8c of Schedule 763 ADJ, use\nthe supplemental Schedule ADJS to provide the code\nand amount for each deduction in excess of 3. Enter the\ntotal of all subtractions on Line 9 of Schedule 763 ADJ\nand check the box at the bottom of the form.')]
    if has_adjs:
        return value(boolean(True), evidence=[embedded('Use Schedule ADJS if you are claiming more additions, subtractions or deductions than the Schedule'), embedded('Check this box'), instruction('va.source_documents.2025_form_763_instructions.section_0002', 'If you have more than 3 subtractions, use the supplemental\nSchedule ADJS to provide the code and amount for\neach subtraction in excess of 3. Enter the total of all\nsubtractions on Line 7 of Schedule 763 ADJ and check\nthe box at the bottom of the form.'), instruction('va.source_documents.2025_form_763_instructions.section_0003', 'If you have more than\n3 deductions on Lines 8a-8c of Schedule 763 ADJ, use\nthe supplemental Schedule ADJS to provide the code\nand amount for each deduction in excess of 3. Enter the\ntotal of all subtractions on Line 9 of Schedule 763 ADJ\nand check the box at the bottom of the form.')])
    return value(boolean(False), evidence=[embedded('Use Schedule ADJS if you are claiming more additions, subtractions or deductions than the Schedule'), embedded('Check this box'), instruction('va.source_documents.2025_form_763_instructions.section_0002', 'If you have more than 3 subtractions, use the supplemental\nSchedule ADJS to provide the code and amount for\neach subtraction in excess of 3. Enter the total of all\nsubtractions on Line 7 of Schedule 763 ADJ and check\nthe box at the bottom of the form.'), instruction('va.source_documents.2025_form_763_instructions.section_0003', 'If you have more than\n3 deductions on Lines 8a-8c of Schedule 763 ADJ, use\nthe supplemental Schedule ADJS to provide the code\nand amount for each deduction in excess of 3. Enter the\ntotal of all subtractions on Line 9 of Schedule 763 ADJ\nand check the box at the bottom of the form.')])

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_2.field_1', type='text', mode='copied')
def page_2_primary_taxpayer_name(context):
    name = field(context, 'va.source_documents.2025_schedule_763_adj.page_1.field_1', type='text')
    if name is None:
        return no_value(evidence=[embedded('Your Name')])
    return value(name, evidence=[embedded('Your Name')])

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_2.field_2', type='text', mode='copied')
def page_2_primary_taxpayer_ssn(context):
    ssn = field(context, 'va.source_documents.2025_schedule_763_adj.page_1.field_2', type='text')
    if ssn is None:
        return no_value(evidence=[embedded('Your SSN')])
    return value(ssn, evidence=[embedded('Your SSN')])

@field_rule(target='va.source_documents.2025_schedule_763_adj.page_2.field_3', type='text', mode='user_entry')
def low_income_credit_taxpayer_name(context):
    name = fact(context, 'low_income_credit.family_member.name.taxpayer', type='text', label='Family VAGI: Yourself - Name')
    return value(name, evidence=[embedded('Family VAGI'), embedded('Name'), embedded('Yourself'), instruction('va.source_documents.2025_form_763_instructions.section_0008', 'Enter your name, Social Security Number and Guideline\nIncome.')])

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_4",
    type="text",
    mode="user_entry",
)
def low_income_credit_taxpayer_ssn_part_1(context):
    ssn_part_1 = fact(
        context,
        "low_income_credit.family_member.ssn_part_1.taxpayer",
        type="text",
        label="Family VAGI: Yourself - Social Security Number (digits 1-3)",
        description="First three digits of your Social Security Number for the Family VAGI table.",
    )
    return value(
        ssn_part_1,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Yourself"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_5",
    type="text",
    mode="user_entry",
)
def low_income_credit_taxpayer_ssn_part_2(context):
    ssn_part_2 = fact(
        context,
        "low_income_credit.family_member.ssn_part_2.taxpayer",
        type="text",
        label="Family VAGI: Yourself - Social Security Number (digits 4-5)",
        description="Middle two digits of your Social Security Number for the Family VAGI table.",
    )
    return value(
        ssn_part_2,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Yourself"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_6",
    type="text",
    mode="user_entry",
)
def low_income_credit_taxpayer_ssn_part_3(context):
    ssn_part_3 = fact(
        context,
        "low_income_credit.family_member.ssn_part_3.taxpayer",
        type="text",
        label="Family VAGI: Yourself - Social Security Number (digits 6-9)",
        description="Last four digits of your Social Security Number for the Family VAGI table.",
    )
    return value(
        ssn_part_3,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Yourself"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_7",
    type="money",
    mode="user_entry",
)
def low_income_credit_taxpayer_guideline_income(context):
    guideline_income = fact(
        context,
        "low_income_credit.family_member.guideline_income.taxpayer",
        type="money",
        label="Family VAGI: Yourself - Guideline Income",
        description="Your Guideline Income for the entire taxable year from the Guideline Income Worksheet in the Form 763 instructions.",
    )
    return value(
        guideline_income,
        evidence=[
            embedded("Family VAGI"),
            embedded("Guideline Income"),
            embedded("Yourself"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_8",
    type="text",
    mode="user_entry",
)
def low_income_credit_spouse_name(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status not in (
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Name"),
                embedded("Spouse"),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
                ),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
                ),
            ]
        )
    spouse_name = fact(
        context,
        "low_income_credit.family_member.name.spouse",
        type="text",
        label="Family VAGI: Spouse - Name",
        description="Your spouse's name for the Family VAGI table (required for Filing Statuses 2, 3, and 4).",
    )
    return value(
        spouse_name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("Spouse"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your spouse’s name, Social Security Number, and\nGuideline Income.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_9",
    type="text",
    mode="user_entry",
)
def low_income_credit_spouse_ssn_part_1(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status not in (
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Social Security Number (SSN)"),
                embedded("Spouse"),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
                ),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
                ),
            ]
        )
    ssn_part_1 = fact(
        context,
        "low_income_credit.family_member.ssn_part_1.spouse",
        type="text",
        label="Family VAGI: Spouse - Social Security Number (digits 1-3)",
        description="First three digits of your spouse's Social Security Number for the Family VAGI table (required for Filing Statuses 2, 3, and 4).",
    )
    return value(
        ssn_part_1,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Spouse"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your spouse’s name, Social Security Number, and\nGuideline Income.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_10",
    type="text",
    mode="user_entry",
)
def low_income_credit_spouse_ssn_part_2(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status not in (
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Social Security Number (SSN)"),
                embedded("Spouse"),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
                ),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
                ),
            ]
        )
    ssn_part_2 = fact(
        context,
        "low_income_credit.family_member.ssn_part_2.spouse",
        type="text",
        label="Family VAGI: Spouse - Social Security Number (digits 4-5)",
        description="Middle two digits of your spouse's Social Security Number for the Family VAGI table (required for Filing Statuses 2, 3, and 4).",
    )
    return value(
        ssn_part_2,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Spouse"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your spouse’s name, Social Security Number, and\nGuideline Income.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_11",
    type="text",
    mode="user_entry",
)
def low_income_credit_spouse_ssn_part_3(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status not in (
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Social Security Number (SSN)"),
                embedded("Spouse"),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
                ),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
                ),
            ]
        )
    ssn_part_3 = fact(
        context,
        "low_income_credit.family_member.ssn_part_3.spouse",
        type="text",
        label="Family VAGI: Spouse - Social Security Number (digits 6-9)",
        description="Last four digits of your spouse's Social Security Number for the Family VAGI table (required for Filing Statuses 2, 3, and 4).",
    )
    return value(
        ssn_part_3,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Spouse"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your spouse’s name, Social Security Number, and\nGuideline Income.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_12",
    type="money",
    mode="user_entry",
)
def low_income_credit_spouse_guideline_income(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status not in (
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Guideline Income"),
                embedded("Spouse"),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
                ),
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0008",
                    "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
                ),
            ]
        )
    guideline_income = fact(
        context,
        "low_income_credit.family_member.guideline_income.spouse",
        type="money",
        label="Family VAGI: Spouse - Guideline Income",
        description="Your spouse's Guideline Income for the entire taxable year from the Guideline Income Worksheet in the Form 763 instructions (required for Filing Statuses 2, 3, and 4).",
    )
    return value(
        guideline_income,
        evidence=[
            embedded("Family VAGI"),
            embedded("Guideline Income"),
            embedded("Spouse"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Filing Statuses 2, 3, and 4 must also complete spouse\ninformation.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter your spouse’s name, Social Security Number, and\nGuideline Income.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "All married taxpayers, regardless of whether filing jointly or\nseparately, must complete this line.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_13",
    type="text",
    mode="user_entry",
)
def low_income_credit_dependent_1_name(context):
    dependent_name = fact(
        context,
        "low_income_credit.family_member.name.dependent_1",
        type="text",
        label="Family VAGI: Dependent 1 - Name",
        description="Name of the first dependent for the Family VAGI table.",
    )
    return value(
        dependent_name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "For Filing Status 3 (Married Filing Separately), also enter the\nname and Social Security Number of your dependents not\nclaimed as an exemption on your return and, if dependents\nhad income, enter the Guideline Income for each dependent.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_14",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_1_dependent_1(context):
    ssn_part_1 = fact(
        context,
        "low_income_credit.family_member.ssn_part_1.dependent_1",
        type="text",
        label="Family VAGI: Dependent 1 - Social Security Number (SSN) (digits 1-3)",
    )
    return value(
        ssn_part_1,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_15",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_2_dependent_1(context):
    ssn_part_2 = fact(
        context,
        "low_income_credit.family_member.ssn_part_2.dependent_1",
        type="text",
        label="Family VAGI: Dependent 1 - Social Security Number (SSN) (digits 4-5)",
    )
    return value(
        ssn_part_2,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_16",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_3_dependent_1(context):
    ssn_part_3 = fact(
        context,
        "low_income_credit.family_member.ssn_part_3.dependent_1",
        type="text",
        label="Family VAGI: Dependent 1 - Social Security Number (SSN) (digits 6-9)",
    )
    return value(
        ssn_part_3,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_17",
    type="money",
    mode="user_entry",
)
def low_income_credit_family_member_guideline_income_dependent_1(context):
    income = fact(
        context,
        "low_income_credit.family_member.guideline_income.dependent_1",
        type="money",
        label="Family VAGI: Dependent 1 - Guideline Income",
    )
    return value(
        income,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_18",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_name_dependent_2(context):
    name = fact(
        context,
        "low_income_credit.family_member.name.dependent_2",
        type="text",
        label="Family VAGI: Dependent 2 - Name",
    )
    return value(
        name,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_19",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_1_dependent_2(context):
    ssn_part_1 = fact(
        context,
        "low_income_credit.family_member.ssn_part_1.dependent_2",
        type="text",
        label="Family VAGI: Dependent 2 - Social Security Number (SSN) (digits 1-3)",
    )
    return value(
        ssn_part_1,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_20",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_2_dependent_2(context):
    ssn_part_2 = fact(
        context,
        "low_income_credit.family_member.ssn_part_2.dependent_2",
        type="text",
        label="Family VAGI: Dependent 2 - Social Security Number (SSN) (digits 4-5)",
    )
    return value(
        ssn_part_2,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_21",
    type="text",
    mode="user_entry",
)
def low_income_credit_family_member_ssn_part_3_dependent_2(context):
    ssn_part_3 = fact(
        context,
        "low_income_credit.family_member.ssn_part_3.dependent_2",
        type="text",
        label="Family VAGI: Dependent 2 - Social Security Number (SSN) (digits 6-9)",
    )
    return value(
        ssn_part_3,
        evidence=[
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_22",
    type="money",
    mode="user_entry",
)
def low_income_credit_family_member_guideline_income_dependent_2(context):
    income = fact(
        context,
        "low_income_credit.family_member.guideline_income.dependent_2",
        type="money",
        label="Family VAGI: Dependent 2 - Guideline Income",
    )
    return value(
        income,
        evidence=[
            embedded("Dependent"),
            embedded("Guideline Income"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0008",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and, if\nany dependents had income, enter the Guideline Income for\neach dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_23",
    type="money",
    mode="calculated",
    provides="low_income_credit.total_family_guideline_income",
)
def low_income_credit_total_family_guideline_income(context):
    form_line = embedded("Enter total Family Guideline Income here.")
    schedule_note = embedded(
        "If more than 4 exemptions, enclose schedule listing the name, SSN, & VAGI."
    )
    total_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0008",
        "Total the Guideline Income Worksheet for each family\nmember (each exemption reported and from any additional\nschedule enclosed).",
    )
    more_room = instruction(
        "va.source_documents.2025_form_763_instructions.section_0008",
        "If more room is needed, enclose a schedule with the name,\nSSN and Guideline Income for each additional dependent.",
    )
    yourself = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_7",
        type="money",
    )
    if yourself is None:
        return no_value(evidence=[form_line, schedule_note, total_rule, more_room])
    spouse = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_12",
        type="money",
    )
    fs_lic = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing joint return",
            "married_filing_separately": "Married, filing separate return",
            "married_spouse_no_income": "Married, spouse has no income from any source",
        },
    )
    if fs_lic in ("married_filing_jointly", "married_filing_separately", "married_spouse_no_income", "2", "3", "4") and spouse is None:
        return no_value(evidence=[form_line, schedule_note, total_rule, more_room])
    spouse_amt = spouse if spouse is not None else dollars(0)
    dependent_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_17",
        type="money",
        blank="zero",
    )
    dependent_2 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_22",
        type="money",
        blank="zero",
    )
    dep_cnt_763 = fact(context, "dependents_count", type="whole_number", label="Number of dependents") or 0
    if dep_cnt_763 > 2:
        additional = fact(
            context,
            "low_income_credit.additional_family_members.guideline_income",
            type="money",
            label="Total Guideline Income of additional family members on enclosed schedule",
            description="If you have more than 4 exemptions, the total Guideline Income of the additional family members listed on the schedule you enclose. Enter 0 if none.",
        ) or dollars(0)
    else:
        additional = dollars(0)
    total = yourself + spouse_amt + dependent_1 + dependent_2 + additional
    return value(total, evidence=[form_line, schedule_note, total_rule, more_room])

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_24",
    type="whole_number",
    mode="calculated",
    provides="low_income_credit.total_table_exemptions",
)
def low_income_credit_total_table_exemptions(context):
    form_line_1 = embedded(
        "Enter the total number of exemptions reported in the table above. Next, go to the Poverty Guidelines"
    )
    form_line_2 = embedded(
        "Table shown in the Form 763 instruction book for this Line to see if you qualify for this credit ........."
    )
    schedule_note = embedded(
        "If more than 4 exemptions, enclose schedule listing the name, SSN, & VAGI."
    )
    line_11_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0008",
        "Enter the total number of exemptions listed on Line 10 and\non any enclosed schedule.",
    )
    table_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0008",
        "Using the number on Line 11 as Eligible Exemptions, compare\nthe dollar amount on Line 10 to the Poverty Guideline below.",
    )

    yourself_name = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_3",
        type="text",
    )
    yourself_ssn_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_4",
        type="text",
    )
    yourself_ssn_2 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_5",
        type="text",
    )
    yourself_ssn_3 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_6",
        type="text",
    )

    spouse_name = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_8",
        type="text",
    )
    spouse_ssn_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_9",
        type="text",
    )
    spouse_ssn_2 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_10",
        type="text",
    )
    spouse_ssn_3 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_11",
        type="text",
    )

    dep_1_name = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_13",
        type="text",
    )
    dep_1_ssn_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_14",
        type="text",
    )
    dep_1_ssn_2 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_15",
        type="text",
    )
    dep_1_ssn_3 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_16",
        type="text",
    )

    dep_2_name = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_18",
        type="text",
    )
    dep_2_ssn_1 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_19",
        type="text",
    )
    dep_2_ssn_2 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_20",
        type="text",
    )
    dep_2_ssn_3 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_21",
        type="text",
    )

    total_exemptions = whole_number(0)
    if (
        (yourself_name is not None and yourself_name != "")
        or (yourself_ssn_1 is not None and yourself_ssn_1 != "")
        or (yourself_ssn_2 is not None and yourself_ssn_2 != "")
        or (yourself_ssn_3 is not None and yourself_ssn_3 != "")
    ):
        total_exemptions = total_exemptions + whole_number(1)

    if (
        (spouse_name is not None and spouse_name != "")
        or (spouse_ssn_1 is not None and spouse_ssn_1 != "")
        or (spouse_ssn_2 is not None and spouse_ssn_2 != "")
        or (spouse_ssn_3 is not None and spouse_ssn_3 != "")
    ):
        total_exemptions = total_exemptions + whole_number(1)

    if (
        (dep_1_name is not None and dep_1_name != "")
        or (dep_1_ssn_1 is not None and dep_1_ssn_1 != "")
        or (dep_1_ssn_2 is not None and dep_1_ssn_2 != "")
        or (dep_1_ssn_3 is not None and dep_1_ssn_3 != "")
    ):
        total_exemptions = total_exemptions + whole_number(1)

    if (
        (dep_2_name is not None and dep_2_name != "")
        or (dep_2_ssn_1 is not None and dep_2_ssn_1 != "")
        or (dep_2_ssn_2 is not None and dep_2_ssn_2 != "")
        or (dep_2_ssn_3 is not None and dep_2_ssn_3 != "")
    ):
        total_exemptions = total_exemptions + whole_number(1)

    additional_count = fact(
        context,
        "low_income_credit.additional_family_members.count",
        type="whole_number",
        label="Number of additional family exemptions on enclosed schedule",
        description="If you have more than 4 exemptions, enter the number of additional dependents listed on the enclosed schedule. Enter 0 if none.",
    )
    if additional_count is not None and additional_count > whole_number(0):
        total_exemptions = total_exemptions + additional_count

    poverty_guideline = lookup(
        context,
        "va.schedule763adj.poverty_guidelines",
        keys=[total_exemptions],
        type="money",
        column="poverty_guideline",
    )
    if poverty_guideline is None:
        return no_value(
            evidence=[
                form_line_1,
                form_line_2,
                schedule_note,
                line_11_rule,
                table_rule,
            ]
        )
    return value(
        total_exemptions,
        evidence=[
            form_line_1,
            form_line_2,
            schedule_note,
            line_11_rule,
            table_rule,
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_25",
    type="whole_number",
    mode="copied",
)
def low_income_credit_qualifying_exemptions(context):
    form_line = embedded(
        "If you qualify, enter the number of personal and dependent exemptions reported on your Form\n763 (see instructions)........................................................................................................................."
    )
    line_11_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0008",
        "Using the number on Line 11 as Eligible Exemptions, compare\nthe dollar amount on Line 10 to the Poverty Guideline below. If\nLine 10 amount is greater than the Poverty Guideline amount,\nyou do not qualify for the Credit for Low-Income Individuals,\nContinue to Line 14.",
    )
    table_row_8 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0009",
        "8*",
    )
    table_note = instruction(
        "va.source_documents.2025_form_763_instructions.section_0009",
        "* For each additional person, spouse and dependent",
    )
    line_12_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "If you are eligible based on the table above, enter the number\nof personal and dependent exemptions from Form 763. Do\nnot include exemptions for age 65 or older and blind.",
    )
    disqualifying_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0006",
        "The Tax Credit for Low-Income or Virginia Earned Income\nCredit may not be claimed if you, your spouse, or any\ndependent claims any of the following:\n• Virginia National Guard subtraction (Subtraction Code\n28);\n• Basic military pay subtraction (Subtraction Code 38);\n• Federal and state employees subtraction for earnings of\n$15,000 or less (Subtraction Code 39);\n• Exemption for blind taxpayers or taxpayers age\n65 and over;\n• the Age Deduction; or\n• You are claimed as a dependent on another\ntaxpayer’s return.",
    )
    separate_returns_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0006",
        "If you and your spouse file separate returns, only one\nspouse may claim the Credit for Low-Income Individuals,\nbut both may claim their proportionate share of the\nVirginia Earned Income Tax Credit.",
    )

    line_11 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_24",
        type="whole_number",
    )
    if line_11 is None or line_11 <= whole_number(0):
        return no_value(
            evidence=[form_line, line_11_rule, table_row_8, table_note, line_12_rule]
        )

    base_guideline = lookup(
        context,
        "va.schedule763adj.poverty_guidelines",
        keys=[line_11],
        type="money",
        column="poverty_guideline",
    )
    if base_guideline is None:
        return no_value(
            evidence=[form_line, line_11_rule, table_row_8, table_note, line_12_rule]
        )

    guideline = base_guideline
    if line_11 > whole_number(8):
        extra_increment = lookup(
            context,
            "va.schedule763adj.poverty_guidelines",
            keys=[line_11],
            type="money",
            column="additional_exemption_increment",
        )
        if extra_increment is not None:
            guideline = guideline + extra_increment * (line_11 - whole_number(8))

    line_10 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_23",
        type="money",
    )
    if line_10 is None or line_10 > guideline:
        return no_value(
            evidence=[form_line, line_11_rule, table_row_8, table_note, line_12_rule]
        )

    age_deduction_taxpayer = semantic_value(
        context,
        "nonresident_age_deduction_taxpayer",
        type="money",
        blank="zero",
    )
    if age_deduction_taxpayer is not None and age_deduction_taxpayer > dollars(0):
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    age_deduction_spouse = semantic_value(
        context,
        "nonresident_age_deduction_spouse",
        type="money",
        blank="zero",
    )
    if age_deduction_spouse is not None and age_deduction_spouse > dollars(0):
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    section_2_exemptions = semantic_value(
        context,
        "personal_exemptions_section_2_total",
        type="whole_number",
        blank="zero",
    )
    if section_2_exemptions is not None and section_2_exemptions > whole_number(0):
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    code_6b = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_14",
        type="text",
    )
    code_6c = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_16",
        type="text",
    )
    code_6d = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_18",
        type="text",
    )
    if (
        code_6b in ("28", "38", "39")
        or code_6c in ("28", "38", "39")
        or code_6d in ("28", "38", "39")
    ):
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    claimed_as_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Claimed as a dependent on another taxpayer's return",
        description="Whether you are claimed as a dependent on another taxpayer's return.",
    )
    if claimed_as_dependent:
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    other_disqualifying_claimed = fact(
        context,
        "low_income_credit_disqualifying_item_claimed",
        type="boolean",
        label="Disqualifying subtraction, exemption, or age deduction claimed",
        description="Whether you, your spouse, or any dependent claimed Subtraction Code 28, 38, or 39 (including on Schedule ADJS), an age 65+ or blind exemption, or the Age Deduction on another return.",
    )
    if other_disqualifying_claimed:
        return no_value(
            evidence=[form_line, table_row_8, disqualifying_rule, line_12_rule]
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status == "married_filing_separately":
        spouse_claiming = fact(
            context,
            "spouse_claiming_low_income_credit_separate_return",
            type="boolean",
            label="Spouse claiming Credit for Low-Income Individuals on a separate return",
            description="When filing separately, whether your spouse is claiming the Credit for Low-Income Individuals on their separate Virginia return.",
        )
        if spouse_claiming:
            return no_value(
                evidence=[form_line, table_row_8, separate_returns_rule, line_12_rule]
            )

    exemptions = semantic_value(
        context,
        "personal_exemptions_section_1_total",
        type="whole_number",
    )
    if exemptions is None:
        return no_value(
            evidence=[form_line, line_11_rule, table_row_8, table_note, line_12_rule]
        )
    return value(
        exemptions,
        evidence=[
            form_line,
            line_11_rule,
            table_row_8,
            table_note,
            line_12_rule,
            disqualifying_rule,
            separate_returns_rule,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_26",
    type="money",
    mode="calculated",
    provides="low_income_credit.credit_based_on_exemptions",
)
def low_income_credit_based_on_exemptions(context):
    form_line = embedded(
        "Multiply Line 12 by $300. Enter the result on Line 13 and proceed to Line 14. If you do not qualify\nfor the Tax Credit for Low-Income Individuals, but claimed an Earned Income Credit on your federal\nreturn, enter $0 and proceed to Line 14............................................................................................."
    )
    line_13_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "Multiply the number of exemptions reported on Line 12 by\n$300. If you do not qualify for the Tax Credit for Low-Income\nIndividuals but claimed an Earned Income Tax Credit on your\nfederal return, enter $0 on Line 13 and proceed to Line 14.",
    )
    line_12 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_25",
        type="whole_number",
    )
    if line_12 is None or line_12 <= whole_number(0):
        return value(dollars(0), evidence=[form_line, line_13_rule])
    return value(line_12 * dollars(300), evidence=[form_line, line_13_rule])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_27",
    type="money",
    mode="user_entry",
)
def low_income_credit_federal_earned_income_credit(context):
    amount = fact(
        context,
        "federal_earned_income_credit_amount",
        type="money",
        label="Earned Income Credit on federal return Amount claimed",
        description="Amount of Earned Income Tax Credit claimed on your federal return. Enter $0 if you did not claim this credit on your federal return.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Enter the amount of Earned Income Credit claimed on your federal return. If you did not claim an\nEarned Income Credit on your federal return, enter $0......................................................................"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0010",
                "Enter the amount of Earned Income Tax Credit claimed on\nyour federal return. If you did not claim this credit on your\nfederal return, enter $0.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_28",
    type="money",
    mode="calculated",
    provides="low_income_credit.twenty_percent_federal_eic",
)
def low_income_credit_twenty_percent_federal_eic(context):
    form_line = embedded(
        "Multiply Line 14 by 20% (.20)............................................................................................................."
    )
    line_15_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "Multiply Line 14 by 20% (.20).",
    )
    disqualifying_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0006",
        "The Tax Credit for Low-Income or Virginia Earned Income\nCredit may not be claimed if you, your spouse, or any\ndependent claims any of the following:\n• Virginia National Guard subtraction (Subtraction Code\n28);\n• Basic military pay subtraction (Subtraction Code 38);\n• Federal and state employees subtraction for earnings of\n$15,000 or less (Subtraction Code 39);\n• Exemption for blind taxpayers or taxpayers age\n65 and over;\n• the Age Deduction; or\n• You are claimed as a dependent on another\ntaxpayer’s return.",
    )
    mfs_eic_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "When a taxpayer using the married filing separately status\ncomputes the Virginia Earned Income Tax Credit, the\ntaxpayer must first determine his proportion of the earned\nincome that was used to qualify for the federal Earned Income\nTax Credit. That proportion must then be multiplied by the\ntotal Virginia Earned Income Tax Credit, which is 20% of the\nfederal Earned Income Tax Credit. The spouse may then\nclaim their proportional share of the credit on their separate\nreturn.",
    )

    line_14 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_27",
        type="money",
        blank="zero",
    )
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[form_line, line_15_rule])

    age_deduction_taxpayer = semantic_value(
        context,
        "nonresident_age_deduction_taxpayer",
        type="money",
        blank="zero",
    )
    if age_deduction_taxpayer is not None and age_deduction_taxpayer > dollars(0):
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    age_deduction_spouse = semantic_value(
        context,
        "nonresident_age_deduction_spouse",
        type="money",
        blank="zero",
    )
    if age_deduction_spouse is not None and age_deduction_spouse > dollars(0):
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    section_2_exemptions = semantic_value(
        context,
        "personal_exemptions_section_2_total",
        type="whole_number",
        blank="zero",
    )
    if section_2_exemptions is not None and section_2_exemptions > whole_number(0):
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    code_6b = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_14",
        type="text",
    )
    code_6c = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_16",
        type="text",
    )
    code_6d = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_1.field_18",
        type="text",
    )
    if (
        code_6b in ("28", "38", "39")
        or code_6c in ("28", "38", "39")
        or code_6d in ("28", "38", "39")
    ):
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    claimed_as_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Claimed as a dependent on another taxpayer's return",
        description="Whether you are claimed as a dependent on another taxpayer's return.",
    )
    if claimed_as_dependent:
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    other_disqualifying_claimed = fact(
        context,
        "low_income_credit_disqualifying_item_claimed",
        type="boolean",
        label="Disqualifying subtraction, exemption, or age deduction claimed",
        description="Whether you, your spouse, or any dependent claimed Subtraction Code 28, 38, or 39 (including on Schedule ADJS), an age 65+ or blind exemption, or the Age Deduction on another return.",
    )
    if other_disqualifying_claimed:
        return value(dollars(0), evidence=[form_line, line_15_rule, disqualifying_rule])

    credit = line_14 * 0.20

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    if filing_status == "married_filing_separately" and credit > dollars(0):
        filer_earned = fact(
            context,
            "primary_federal_eic_qualifying_earned_income",
            type="money",
            label="Your qualifying earned income for federal EIC",
            description="Your portion of the earned income used to qualify for the federal Earned Income Tax Credit.",
        )
        total_earned = fact(
            context,
            "combined_federal_eic_qualifying_earned_income",
            type="money",
            label="Combined qualifying earned income for federal EIC",
            description="Total qualifying earned income used for the federal Earned Income Tax Credit.",
        )
        if filer_earned is None or total_earned is None or total_earned <= dollars(0):
            return value(
                dollars(0),
                evidence=[form_line, line_15_rule, disqualifying_rule, mfs_eic_rule],
            )
        proportion = min(max(filer_earned / total_earned, 0), 1)
        return value(
            round_dollars(credit * proportion),
            evidence=[form_line, line_15_rule, disqualifying_rule, mfs_eic_rule],
        )

    return value(
        round_dollars(credit),
        evidence=[form_line, line_15_rule, disqualifying_rule],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_29",
    type="money",
    mode="calculated",
    provides="low_income_credit.greater_of_exemptions_or_eic",
)
def low_income_credit_greater_of_exemptions_or_eic(context):
    form_line = embedded(
        "Enter the greater of Line 13 or Line 15.............................................................................................."
    )
    line_16_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "Enter the greater of Line 13 or Line 15.",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_28",
        type="money",
        blank="zero",
    )
    return value(max(line_13, line_15), evidence=[form_line, line_16_rule])

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_30",
    type="money",
    mode="calculated",
    provides="low_income_credit.credit_amount",
)
def low_income_credit_amount(context):
    form_line = embedded(
        "Enter here and on Form 763, Line 23 the lesser of the amount on Line 16 above or the amount on\nForm 763, Line 18 reduced by any Credit Paid to Another State computed on Schedule OSC. This\nis your credit amount.........................................................................................................................."
    )
    line_17_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0010",
        "Compare the amount of tax on Form 763, Line 18, reduced by\nany Credit Paid to Another State computed on Schedule OSC,\nto the amount on Schedule 763 ADJ, Line 16. Enter the lower\namount on Line 17. This is your Tax Credit for Low-Income\nIndividuals. Also, enter this amount on Form 763, Line 23.",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_29",
        type="money",
        blank="zero",
    )
    form_763_line_18 = semantic_value(
        context,
        "nonresident_income_tax",
        type="money",
        blank="zero",
    )
    if form_763_line_18 is None:
        form_763_line_18 = dollars(0)
    schedule_osc_credit = semantic_value(
        context,
        "total_credit",
        type="money",
        blank="zero",
    )
    if schedule_osc_credit is None:
        schedule_osc_credit = dollars(0)
    reduced_tax = max(form_763_line_18 - schedule_osc_credit, dollars(0))
    credit_amount = min(max(line_16, dollars(0)), reduced_tax)
    return value(credit_amount, evidence=[form_line, line_17_rule])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_31",
    type="money",
    mode="copied",
)
def addition_to_tax_amount(context):
    form_line = embedded("Addition to tax")
    line_18_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0011",
        "Enter the amount of the addition to tax computed on Form\n760C (for individuals, estates and trusts) or Form 760F (for\nfarmers, fishermen or merchant seamen).",
    )
    is_farmer_fisherman_seaman = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
        description="Whether you are a qualifying farmer, fisherman, or merchant seaman computing addition to tax on Form 760F instead of Form 760C.",
    )
    if is_farmer_fisherman_seaman:
        selected_amount = semantic_value(
            context,
            "addition_to_tax_balance_due",
            type="money",
        )
    else:
        selected_amount = semantic_value(
            context,
            "addition_to_tax",
            type="money",
        )
    if selected_amount is None:
        return no_value(evidence=[form_line, line_18_rule])
    return value(round_dollars(selected_amount), evidence=[form_line, line_18_rule])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_32",
    type="choice",
    mode="choice",
)
def late_filing_penalty_checkbox(context):
    form_line = embedded("Late Filing Penalty")
    penalty_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0011",
        "If you file your return after May 1, 2026, you may owe either\na late filing penalty or an extension penalty.",
    )
    penalty_amount = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_34",
        type="money",
        blank="zero",
    )
    if penalty_amount <= dollars(0):
        return no_value(evidence=[form_line, penalty_rule])
    selected = choice(
        context,
        "addition_to_tax_penalty_interest.penalty_type",
        label="Type of penalty",
        description="Select whether the penalty on Line 19 is a Late Filing Penalty or an Extension Penalty.",
        options={
            "late_filing": "Late Filing Penalty",
            "extension": "Extension Penalty",
        },
    )
    if selected == "late_filing":
        return value("late_filing", evidence=[form_line, penalty_rule])
    return no_value(evidence=[form_line, penalty_rule])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_33",
    type="choice",
    mode="choice",
)
def extension_penalty_checkbox(context):
    form_line = embedded("Extension Penalty")
    penalty_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0011",
        "If you file your return after May 1, 2026, you may owe either\na late filing penalty or an extension penalty.",
    )
    penalty_amount = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_34",
        type="money",
        blank="zero",
    )
    if penalty_amount <= dollars(0):
        return no_value(evidence=[form_line, penalty_rule])
    selected = choice(
        context,
        "addition_to_tax_penalty_interest.penalty_type",
        label="Type of penalty",
        description="Select whether the penalty on Line 19 is a Late Filing Penalty or an Extension Penalty.",
        options={
            "late_filing": "Late Filing Penalty",
            "extension": "Extension Penalty",
        },
    )
    if selected == "extension":
        return value("extension", evidence=[form_line, penalty_rule])
    return no_value(evidence=[form_line, penalty_rule])


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_34",
    type="money",
    mode="user_entry",
)
def penalty_amount_line_19(context):
    penalty = fact(
        context,
        "addition_to_tax_penalty_interest.penalty",
        type="money",
        label="Penalty",
        description="Late filing penalty or extension penalty owed if you file your return after May 1, 2026.",
    )
    return value(
        penalty,
        evidence=[
            embedded("Penalty.................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0011",
                "If you file your return after May 1, 2026, you may owe either\na late filing penalty or an extension penalty.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_35",
    type="money",
    mode="user_entry",
)
def interest_accrued_amount(context):
    amount = fact(
        context,
        "addition_to_tax_penalty_interest.interest",
        type="money",
        label="Interest (accrued on the tax you owe)",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Interest (accrued on the tax you owe)................................................................................................."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0011",
                "If you filed a tax due return after the filing date, even if you\nhad an extension, you are liable for interest on the tax due\namount on Form 763, Line 27, from the due date to the date\nfiled or postmarked.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_763_adj.page_2.field_36",
    type="money",
    mode="calculated",
    provides="addition_to_tax_penalty_interest.total_addition_to_tax_penalty_interest",
)
def total_addition_to_tax_penalty_interest(context):
    line_18 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "va.source_documents.2025_schedule_763_adj.page_2.field_35",
        type="money",
        blank="zero",
    )

    total = line_18 + line_19 + line_20

    return value(
        total,
        evidence=[
            embedded(
                "Total Addition to Tax, Penalty, and Interest (add Lines 18 - 20). Enter here and on Form 763,"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0011",
                "Add Lines 18 through 20. Enter here and on Form 763, Line\n32.",
            ),
        ],
    )
