@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_1",
    type="text",
    mode="user_entry",
)
def employer_name(context):
    name = fact(context, "employer_name", type="text", label="Name of employer")
    if name is None:
        return no_value(evidence=[embedded("Name of employer")])
    return value(name, evidence=[embedded("Name of employer")])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_2",
    type="text",
    mode="user_entry",
)
def employer_ssn(context):
    ssn = fact(context, "employer_ssn", type="text", label="Social security number")
    if ssn is None:
        return no_value(evidence=[embedded("Social security number")])
    return value(ssn, evidence=[embedded("Social security number")])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_3",
    type="text",
    mode="user_entry",
)
def employer_ein(context):
    ein = fact(
        context,
        "employer_ein",
        type="text",
        label="Employer identification number (EIN)",
    )
    if ein is None:
        return no_value(evidence=[embedded("Employer identification number (EIN)")])
    return value(ein, evidence=[embedded("Employer identification number (EIN)")])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_4",
    type="choice",
    mode="choice",
)
def paid_household_employee_cash_wages_threshold_yes(context):
    selected = choice(
        context,
        "paid_household_employee_cash_wages_threshold",
        label="Did you pay any one household employee cash wages of $2,800 or more in 2025?",
        options={
            "no": "No. Go to line B.",
            "yes": "Yes. Skip lines B and C and go to line 1.",
        },
    )
    if selected == "yes":
        return value(
            "yes", evidence=[embedded("Yes. Skip lines B and C and go to line 1.")]
        )
    return no_value(
        evidence=[embedded("Yes. Skip lines B and C and go to line 1.")]
    )


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_5",
    type="choice",
    mode="choice",
)
def paid_household_employee_cash_wages_threshold_no(context):
    selected = choice(
        context,
        "paid_household_employee_cash_wages_threshold",
        label="Did you pay any one household employee cash wages of $2,800 or more in 2025?",
        options={
            "no": "No. Go to line B.",
            "yes": "Yes. Skip lines B and C and go to line 1.",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No. Go to line B.")])
    return no_value(evidence=[embedded("No. Go to line B.")])

@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_6",
    type="choice",
    mode="choice",
)
def withheld_federal_income_tax_household_employee_yes(context):
    line_b = embedded("Did you withhold federal income tax during 2025 for any household employee?")
    box = embedded("Yes. Skip line C and go to line 7.")
    skip = embedded("Yes. Skip lines B and C and go to line 1.")
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    if line_a == "yes":
        return no_value(evidence=[skip])
    selected = choice(
        context,
        "withheld_federal_income_tax_household_employee",
        label="Did you withhold federal income tax during 2025 for any household employee?",
        options={
            "no": "No. Go to line C.",
            "yes": "Yes. Skip line C and go to line 7.",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[line_b, box])
    return no_value(evidence=[line_b, box])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_7",
    type="choice",
    mode="choice",
)
def withheld_federal_income_tax_household_employee_no(context):
    line_b = embedded("Did you withhold federal income tax during 2025 for any household employee?")
    box = embedded("No. Go to line C.")
    skip = embedded("Yes. Skip lines B and C and go to line 1.")
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    if line_a == "yes":
        return no_value(evidence=[skip])
    selected = choice(
        context,
        "withheld_federal_income_tax_household_employee",
        label="Did you withhold federal income tax during 2025 for any household employee?",
        options={
            "no": "No. Go to line C.",
            "yes": "Yes. Skip line C and go to line 7.",
        },
    )
    if selected == "no":
        return value("no", evidence=[line_b, box])
    return no_value(evidence=[line_b, box])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_8",
    type="choice",
    mode="choice",
)
def paid_household_employee_quarterly_wages_1000_or_more_no(context):
    line_c = embedded("Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?")
    box = embedded("No. Stop. Don’t file this schedule.")
    go_c = embedded("No. Go to line C.")
    line_a_no = field(context, "federal.source_documents.f1040sh.page_1.field_5", type="choice")
    line_b_no = field(context, "federal.source_documents.f1040sh.page_1.field_7", type="choice")
    if line_a_no != "no" or line_b_no != "no":
        return no_value(evidence=[go_c, line_c])
    selected = choice(
        context,
        "paid_household_employee_quarterly_wages_1000_or_more",
        label="Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?",
        options={
            "no": "No. Stop. Don’t file this schedule.",
            "yes": "Yes. Skip lines 1–9 and go to line 10.",
        },
    )
    if selected == "no":
        return value("no", evidence=[line_c, box])
    return no_value(evidence=[line_c, box])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_9",
    type="choice",
    mode="choice",
)
def paid_household_employee_quarterly_wages_1000_or_more_yes(context):
    line_c = embedded("Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?")
    box = embedded("Yes. Skip lines 1–9 and go to line 10.")
    go_c = embedded("No. Go to line C.")
    line_a_no = field(context, "federal.source_documents.f1040sh.page_1.field_5", type="choice")
    line_b_no = field(context, "federal.source_documents.f1040sh.page_1.field_7", type="choice")
    if line_a_no != "no" or line_b_no != "no":
        return no_value(evidence=[go_c, line_c])
    selected = choice(
        context,
        "paid_household_employee_quarterly_wages_1000_or_more",
        label="Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?",
        options={
            "no": "No. Stop. Don’t file this schedule.",
            "yes": "Yes. Skip lines 1–9 and go to line 10.",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[line_c, box])
    return no_value(evidence=[line_c, box])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_10",
    type="money",
    mode="user_entry",
)
def cash_wages_subject_to_social_security_tax(context):
    label = embedded("Total cash wages subject to social security tax")
    go_line_1 = embedded("Yes. Skip lines B and C and go to line 1.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Enter the total of cash wages (see Cash wages,\nearlier) paid in 2025 to each household employee who\nmeets the $2,800 test, explained earlier.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    if line_a != "yes":
        return no_value(evidence=[go_line_1, label])
    wages = fact(
        context,
        "cash_wages_subject_to_social_security_tax",
        type="money",
        label="Total cash wages subject to social security tax",
        description="Cash wages paid in 2025 to each household employee who meets the $2,800 test, counting only the first $176,100 per employee.",
    )
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_11",
    type="money",
    mode="calculated",
    provides="social_security_tax",
)
def social_security_tax_line_2(context):
    label = embedded("Social security tax. Multiply line 1 by 12.4% (0.124)")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Line 2. Social security tax. Multiply the amount on\nline 1 by 12.4% (0.124). Enter the result on line 2.",
    )
    line_1 = field(context, "federal.source_documents.f1040sh.page_1.field_10", type="money")
    if line_1 is None:
        return no_value(evidence=[label, source])
    return value(round_cents(line_1 * 0.124), evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_12",
    type="money",
    mode="user_entry",
)
def cash_wages_subject_to_medicare_tax(context):
    label = embedded("Total cash wages subject to Medicare tax")
    go_line_1 = embedded("Yes. Skip lines B and C and go to line 1.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Line 3. Total cash wages subject to Medicare tax.\nEnter the total cash wages (see Cash wages, earlier) paid\nin 2025 to each employee who meets the $2,800 test,\nexplained earlier.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    if line_a != "yes":
        return no_value(evidence=[go_line_1, label])
    wages = fact(
        context,
        "cash_wages_subject_to_medicare_tax",
        type="money",
        label="Total cash wages subject to Medicare tax",
        description="Total cash wages paid in 2025 to each household employee who meets the $2,800 test. There is no wage limit for Medicare tax.",
    )
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_13",
    type="money",
    mode="calculated",
    provides="medicare_tax",
)
def medicare_tax_line_4(context):
    label = embedded("Medicare tax. Multiply line 3 by 2.9% (0.029)")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Line 4. Medicare tax. Multiply the amount on line 3 by\n2.9% (0.029). Enter the result on line 4.",
    )
    line_3 = field(context, "federal.source_documents.f1040sh.page_1.field_12", type="money")
    if line_3 is None:
        return no_value(evidence=[label, source])
    return value(round_cents(line_3 * 0.029), evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_14",
    type="money",
    mode="user_entry",
)
def cash_wages_subject_to_additional_medicare_tax_withholding(context):
    label = embedded("Total cash wages subject to Additional Medicare Tax withholding")
    go_line_1 = embedded("Yes. Skip lines B and C and go to line 1.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Enter the total cash wages (see\nCash wages, earlier) paid to each employee in 2025 that\nexceeded $200,000.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    if line_a != "yes":
        return no_value(evidence=[go_line_1, label])
    wages = fact(
        context,
        "cash_wages_subject_to_additional_medicare_tax_withholding",
        type="money",
        label="Total cash wages subject to Additional Medicare Tax withholding",
        description="Total cash wages paid to each household employee in 2025 in excess of $200,000.",
    )
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_15",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_withholding",
)
def additional_medicare_tax_withholding_line_6(context):
    label = embedded("Additional Medicare Tax withholding. Multiply line 5 by 0.9% (0.009)")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Line 6. Additional Medicare Tax withholding. Multiply\nthe amount on line 5 by 0.9% (0.009). Enter the result on\nline 6.",
    )
    line_5 = field(context, "federal.source_documents.f1040sh.page_1.field_14", type="money")
    if line_5 is None:
        return no_value(evidence=[label, source])
    return value(round_cents(line_5 * 0.009), evidence=[label, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_16",
    type="money",
    mode="user_entry",
)
def federal_income_tax_withheld_household_employee_line_7(context):
    label = embedded("Federal income tax withheld, if any")
    skip = embedded("Yes. Skip lines 1–9 and go to line 10.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Line 7. Federal income tax withheld. Enter any federal\nincome tax you withheld from the wages you paid to your\nhousehold employees in 2025.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    line_b_yes = field(context, "federal.source_documents.f1040sh.page_1.field_6", type="choice")
    if line_a != "yes" and line_b_yes != "yes":
        return no_value(evidence=[skip, label])
    withheld = fact(
        context,
        "federal_income_tax_withheld_household_employee",
        type="money",
        label="Federal income tax withheld from household employees",
        description="Any federal income tax you withheld from the wages you paid to your household employees in 2025.",
    )
    if withheld is None:
        return no_value(evidence=[label, source])
    return value(withheld, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_17",
    type="money",
    mode="calculated",
    provides="total_social_security_medicare_and_federal_income_taxes",
)
def total_social_security_medicare_and_federal_income_taxes_line_8(context):
    label = embedded("Total social security, Medicare, and federal income taxes. Add lines 2, 4, 6, and 7")
    skip = embedded("Yes. Skip lines 1–9 and go to line 10.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "Add lines 2, 4, 6, and 7. Enter the result on\nline 8.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    line_b_yes = field(context, "federal.source_documents.f1040sh.page_1.field_6", type="choice")
    if line_a != "yes" and line_b_yes != "yes":
        return no_value(evidence=[skip, label])
    line_2 = field(context, "federal.source_documents.f1040sh.page_1.field_11", type="money", blank="zero")
    line_4 = field(context, "federal.source_documents.f1040sh.page_1.field_13", type="money", blank="zero")
    line_6 = field(context, "federal.source_documents.f1040sh.page_1.field_15", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040sh.page_1.field_16", type="money", blank="zero")
    sdi_withheld = fact(
        context,
        "state_disability_plan_ss_medicare_withheld",
        type="money",
        label="Employee share of social security and Medicare taxes withheld by a state disability plan (if any)",
    ) or dollars(0)
    return value(max(dollars(0), line_2 + line_4 + line_6 + line_7 - sdi_withheld), evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_18",
    type="choice",
    mode="choice",
)
def paid_household_employee_quarterly_wages_line_9_yes(context):
    box = embedded("Yes. Go to line 10.")
    skip = embedded("Yes. Skip lines 1–9 and go to line 10.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "If the total for any quarter in 2024 or 2025 is $1,000 or\nmore, check “Yes” and complete Schedule H, Part II.",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    line_b_yes = field(context, "federal.source_documents.f1040sh.page_1.field_6", type="choice")
    if line_a != "yes" and line_b_yes != "yes":
        return no_value(evidence=[skip, box])
    selected = choice(
        context,
        "paid_household_employee_quarterly_wages_1000_or_more_line_9",
        label="Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?",
        options={
            "no": "No. Stop. Include the amount from line 8 above on Schedule 2 (Form 1040), line 9.",
            "yes": "Yes. Go to line 10.",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[box, source])
    return no_value(evidence=[box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_1.field_19",
    type="choice",
    mode="choice",
)
def paid_household_employee_quarterly_wages_line_9_no(context):
    box = embedded("No. Stop. Include the amount from line 8 above on Schedule 2 (Form 1040), line 9. If you’re not required to file Form 1040,")
    skip = embedded("Yes. Skip lines 1–9 and go to line 10.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0014",
        "If the total for any quarter in 2024 or 2025 is not $1,000\nor more, check “No,” stop here, and include the amount",
    )
    line_a = field(context, "federal.source_documents.f1040sh.page_1.field_4", type="choice")
    line_b_yes = field(context, "federal.source_documents.f1040sh.page_1.field_6", type="choice")
    if line_a != "yes" and line_b_yes != "yes":
        return no_value(evidence=[skip, box])
    selected = choice(
        context,
        "paid_household_employee_quarterly_wages_1000_or_more_line_9",
        label="Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?",
        options={
            "no": "No. Stop. Include the amount from line 8 above on Schedule 2 (Form 1040), line 9.",
            "yes": "Yes. Go to line 10.",
        },
    )
    if selected == "no":
        return value("no", evidence=[box, source])
    return no_value(evidence=[box, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_1",
    type="choice",
    mode="choice",
)
def paid_unemployment_contributions_one_state_yes(context):
    question = embedded("Did you pay unemployment contributions to only one state? If you paid contributions to a credit reduction")
    box = embedded("Yes")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Lines 10 through 12. Answer the questions on lines 10\nthrough 12 to see if you should complete Section A or\nSection B of Part II.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "paid_unemployment_contributions_one_state",
        label="Did you pay unemployment contributions to only one state?",
        description="If you paid contributions to a credit reduction state, answer No.",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_2",
    type="choice",
    mode="choice",
)
def paid_unemployment_contributions_one_state_no(context):
    question = embedded("Did you pay unemployment contributions to only one state? If you paid contributions to a credit reduction")
    box = embedded("No")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Lines 10 through 12. Answer the questions on lines 10\nthrough 12 to see if you should complete Section A or\nSection B of Part II.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "paid_unemployment_contributions_one_state",
        label="Did you pay unemployment contributions to only one state?",
        description="If you paid contributions to a credit reduction state, answer No.",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_3",
    type="choice",
    mode="choice",
)
def paid_all_state_unemployment_contributions_by_deadline_yes(context):
    question = embedded("Did you pay all state unemployment contributions for 2025 by April 15, 2026? Fiscal year filers, see instructions")
    box = embedded("Yes")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Fiscal year filers. If you paid all state unemployment\ncontributions for 2025 by the due date of your return (not\nincluding extensions), check the “Yes” box on line 11.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "paid_all_state_unemployment_contributions_by_deadline",
        label="Did you pay all state unemployment contributions for 2025 by April 15, 2026?",
        description="Fiscal year filers: answer Yes if you paid all 2025 state contributions by the due date of your return (not including extensions).",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_4",
    type="choice",
    mode="choice",
)
def paid_all_state_unemployment_contributions_by_deadline_no(context):
    question = embedded("Did you pay all state unemployment contributions for 2025 by April 15, 2026? Fiscal year filers, see instructions")
    box = embedded("No")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Check the “No” box if you didn't pay all of your state\ncontributions by the due date of your return.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "paid_all_state_unemployment_contributions_by_deadline",
        label="Did you pay all state unemployment contributions for 2025 by April 15, 2026?",
        description="Fiscal year filers: answer Yes if you paid all 2025 state contributions by the due date of your return (not including extensions).",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_5",
    type="choice",
    mode="choice",
)
def all_wages_taxable_futa_taxable_state_unemployment_tax_yes(context):
    question = embedded("Were all wages that are taxable for FUTA tax also taxable for your state’s unemployment tax?")
    box = embedded("Yes")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Lines 10 through 12. Answer the questions on lines 10\nthrough 12 to see if you should complete Section A or\nSection B of Part II.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "all_wages_taxable_futa_taxable_state_unemployment_tax",
        label="Were all wages taxable for FUTA tax also taxable for your state's unemployment tax?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_6",
    type="choice",
    mode="choice",
)
def all_wages_taxable_futa_taxable_state_unemployment_tax_no(context):
    question = embedded("Were all wages that are taxable for FUTA tax also taxable for your state’s unemployment tax?")
    box = embedded("No")
    source = instruction(
        "federal.source_documents.i1040sh.section_0015",
        "Lines 10 through 12. Answer the questions on lines 10\nthrough 12 to see if you should complete Section A or\nSection B of Part II.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "all_wages_taxable_futa_taxable_state_unemployment_tax",
        label="Were all wages taxable for FUTA tax also taxable for your state's unemployment tax?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_7",
    type="text",
    mode="user_entry",
)
def state_paid_unemployment_contributions_line_13(context):
    label = embedded("Name of the state where you paid unemployment contributions")
    next_step = embedded("If you checked the “Yes” box on all the lines above, complete Section A.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0016",
        "Enter the two-letter abbreviation of\nthe name of the state (or the District of Columbia, Puerto\nRico, or the U.S. Virgin Islands) to which you paid\nunemployment contributions.",
    )
    line_10 = field(context, "federal.source_documents.f1040sh.page_2.field_1", type="choice")
    line_11 = field(context, "federal.source_documents.f1040sh.page_2.field_3", type="choice")
    line_12 = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    if line_10 != "yes" or line_11 != "yes" or line_12 != "yes":
        return no_value(evidence=[next_step, label])
    state = fact(
        context,
        "state_paid_unemployment_contributions",
        type="text",
        label="State where you paid unemployment contributions (two-letter abbreviation)",
        description="Two-letter postal abbreviation of the state, District of Columbia, Puerto Rico, or U.S. Virgin Islands to which you paid unemployment contributions.",
    )
    if state is None:
        return no_value(evidence=[label, source])
    return value(state, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_8",
    type="money",
    mode="user_entry",
)
def contributions_paid_to_state_unemployment_fund_line_14(context):
    label = embedded("Contributions paid to your state unemployment fund")
    next_step = embedded("If you checked the “Yes” box on all the lines above, complete Section A.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0016",
        "Enter the total of contributions (defined\nearlier) you paid to your state unemployment fund for\n2025.",
    )
    line_10 = field(context, "federal.source_documents.f1040sh.page_2.field_1", type="choice")
    line_11 = field(context, "federal.source_documents.f1040sh.page_2.field_3", type="choice")
    line_12 = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    if line_10 != "yes" or line_11 != "yes" or line_12 != "yes":
        return no_value(evidence=[next_step, label])
    contributions = fact(
        context,
        "contributions_paid_to_state_unemployment_fund",
        type="money",
        label="Contributions paid to your state unemployment fund for 2025",
        description="Total required contributions paid to your state unemployment fund for 2025, excluding amounts deducted from employees' pay, penalties, interest, special administrative taxes, and voluntary contributions.",
    )
    if contributions is None:
        return no_value(evidence=[label, source])
    return value(contributions, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_9",
    type="money",
    mode="user_entry",
)
def cash_wages_subject_to_futa_tax_line_15(context):
    label = embedded("Total cash wages subject to FUTA tax")
    next_step = embedded("If you checked the “Yes” box on all the lines above, complete Section A.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0016",
        "Line 15. Total cash wages subject to FUTA tax. Enter\nthe total of cash wages (see Cash wages, earlier) you paid\nin 2025 to each household employee, including\nemployees paid less than $1,000.",
    )
    line_10 = field(context, "federal.source_documents.f1040sh.page_2.field_1", type="choice")
    line_11 = field(context, "federal.source_documents.f1040sh.page_2.field_3", type="choice")
    line_12 = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    if line_10 != "yes" or line_11 != "yes" or line_12 != "yes":
        return no_value(evidence=[next_step, label])
    wages = fact(
        context,
        "cash_wages_subject_to_futa_tax",
        type="money",
        label="Total cash wages subject to FUTA tax",
        description="Cash wages paid in 2025 to each household employee (excluding your spouse, your child under age 21, and your parent), counting only the first $7,000 paid to each employee.",
    )
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_10",
    type="money",
    mode="calculated",
    provides="futa_tax_section_a",
)
def futa_tax_section_a(context):
    gate = embedded(
        "If you checked the “Yes” box on all the lines above, complete Section A."
    )
    source = instruction(
        "federal.source_documents.i1040sh.section_0016",
        "Line 16. FUTA tax. Multiply the wages on line 15 by\n0.6% (0.006). Enter the result on line 16.",
    )
    label = embedded(
        "FUTA tax. Multiply line 15 by 0.6% (0.006). Enter the result here, skip Section B, and go to line 25"
    )
    line_10 = field(context, "federal.source_documents.f1040sh.page_2.field_1", type="choice")
    line_11 = field(context, "federal.source_documents.f1040sh.page_2.field_3", type="choice")
    line_12 = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    if line_10 != "yes" or line_11 != "yes" or line_12 != "yes":
        return no_value(evidence=[gate])
    line_15 = field(
        context,
        "federal.source_documents.f1040sh.page_2.field_9",
        type="money",
    )
    if line_15 is None:
        return no_value(evidence=[gate, source, label])
    return value(round_cents(line_15 * 0.006), evidence=[gate, source, label])

@field_rule(target="federal.source_documents.f1040sh.page_2.field_11", type="text", mode="user_entry")
def state_name_row_1(context):
    label = embedded("Name of state")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "You must complete columns (a), (b), and (h), even if\nyou weren't given an experience rate.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    name = fact(context, "state_name.row_1", type="text", label="Line 17 row 1: name of state",
                description="State to whose unemployment fund you paid contributions (first rate period row).")
    if name is None:
        return no_value(evidence=[label, source])
    return value(name, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_12", type="money", mode="user_entry")
def state_taxable_wages_row_1(context):
    label = embedded("Taxable wages")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Column (b). Taxable wages. Enter the taxable wages\non which you must pay taxes to the unemployment fund of\nthe state shown in column (a).")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    wages = fact(context, "state_taxable_wages.row_1", type="money", label="Line 17 row 1: state taxable wages",
                 description="Taxable wages (as defined in the state act) on which you must pay state unemployment tax. If your experience rate is 0%, enter the wages you would have paid tax on.")
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_13", type="date", mode="user_entry")
def state_experience_rate_period_from_row_1(context):
    label = embedded("From")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate for only part of the year, or the\nrate changed during the year, you must complete a\nseparate line for each rate period.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    d = fact(context, "state_experience_rate_period_from.row_1", type="date", label="Line 17 row 1: experience rate period start date")
    if d is None:
        return no_value(evidence=[label, source])
    return value(d, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_14", type="date", mode="user_entry")
def state_experience_rate_period_to_row_1(context):
    label = embedded("To")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate for only part of the year, or the\nrate changed during the year, you must complete a\nseparate line for each rate period.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    d = fact(context, "state_experience_rate_period_to.row_1", type="date", label="Line 17 row 1: experience rate period end date")
    if d is None:
        return no_value(evidence=[label, source])
    return value(d, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_15", type="rate", mode="user_entry")
def state_experience_rate_row_1(context):
    label = embedded("experience")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Your state will provide the experience rate. If you don't\nknow your rate, contact your state unemployment tax\nagency.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    r = fact(context, "state_experience_rate.row_1", type="rate", label="Line 17 row 1: state experience rate",
             description="Experience rate your state assigned for this rate period (leave blank if none was given).")
    if r is None:
        return no_value(evidence=[label, source])
    return value(r, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_16", type="money", mode="calculated", provides="taxable_wages_multiplied_by_054_row_1")
def taxable_wages_times_054_row_1(context):
    label = embedded("by 0.054")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate of less than\n5.4%, you must complete all columns.")
    wages = field(context, "federal.source_documents.f1040sh.page_2.field_12", type="money")
    rate = field(context, "federal.source_documents.f1040sh.page_2.field_15", type="rate")
    if wages is None or rate is None or rate >= 0.054:
        return no_value(evidence=[label, source])
    return value(round_cents(wages * 0.054), evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_17", type="money", mode="calculated", provides="taxable_wages_multiplied_by_state_experience_rate_row_1")
def taxable_wages_times_experience_rate_row_1(context):
    label = embedded("by col. (d)")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate of less than\n5.4%, you must complete all columns.")
    wages = field(context, "federal.source_documents.f1040sh.page_2.field_12", type="money")
    rate = field(context, "federal.source_documents.f1040sh.page_2.field_15", type="rate")
    if wages is None or rate is None or rate >= 0.054:
        return no_value(evidence=[label, source])
    return value(round_cents(wages * rate), evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_18", type="money", mode="calculated", provides="futa_additional_credit_row_1")
def futa_additional_credit_row_1(context):
    label = embedded("Subtract col. (f)")
    label2 = embedded("If zero or less,")
    col_e = field(context, "federal.source_documents.f1040sh.page_2.field_16", type="money")
    col_f = field(context, "federal.source_documents.f1040sh.page_2.field_17", type="money")
    if col_e is None or col_f is None:
        return no_value(evidence=[label, label2])
    return value(max(col_e - col_f, dollars(0)), evidence=[label, label2])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_19", type="money", mode="user_entry")
def state_unemployment_contributions_paid_row_1(context):
    label = embedded("Contributions")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Enter the total contributions\n(defined earlier) you paid to the state unemployment fund\nfor 2025 by April 15, 2026.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    amt = fact(context, "state_unemployment_contributions_paid.row_1", type="money", label="Line 17 row 1: contributions paid to state unemployment fund",
               description="Total contributions you paid to this state's unemployment fund for 2025 by April 15, 2026 (fiscal year filers: by the return due date, not including extensions).")
    if amt is None:
        return no_value(evidence=[label, source])
    return value(amt, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_20", type="text", mode="user_entry")
def state_name_row_2(context):
    label = embedded("Name of state")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "You must complete columns (a), (b), and (h), even if\nyou weren't given an experience rate.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    name = fact(context, "state_name.row_2", type="text", label="Line 17 row 2: name of state",
                description="State for the second line 17 row (another state or another rate period); leave blank if not needed.")
    if name is None:
        return no_value(evidence=[label, source])
    return value(name, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_21", type="money", mode="user_entry")
def state_taxable_wages_row_2(context):
    label = embedded("Taxable wages")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Column (b). Taxable wages. Enter the taxable wages\non which you must pay taxes to the unemployment fund of\nthe state shown in column (a).")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    wages = fact(context, "state_taxable_wages.row_2", type="money", label="Line 17 row 2: state taxable wages",
                 description="Taxable wages (as defined in the state act) for the second line 17 row.")
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_22", type="date", mode="user_entry")
def state_experience_rate_period_from_row_2(context):
    label = embedded("From")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate for only part of the year, or the\nrate changed during the year, you must complete a\nseparate line for each rate period.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    d = fact(context, "state_experience_rate_period_from.row_2", type="date", label="Line 17 row 2: experience rate period start date")
    if d is None:
        return no_value(evidence=[label, source])
    return value(d, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_23", type="date", mode="user_entry")
def state_experience_rate_period_to_row_2(context):
    label = embedded("To")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate for only part of the year, or the\nrate changed during the year, you must complete a\nseparate line for each rate period.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    d = fact(context, "state_experience_rate_period_to.row_2", type="date", label="Line 17 row 2: experience rate period end date")
    if d is None:
        return no_value(evidence=[label, source])
    return value(d, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_24", type="rate", mode="user_entry")
def state_experience_rate_row_2(context):
    label = embedded("experience")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Your state will provide the experience rate. If you don't\nknow your rate, contact your state unemployment tax\nagency.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    r = fact(context, "state_experience_rate.row_2", type="rate", label="Line 17 row 2: state experience rate",
             description="Experience rate your state assigned for the second row's rate period (leave blank if none was given).")
    if r is None:
        return no_value(evidence=[label, source])
    return value(r, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_25", type="money", mode="calculated", provides="taxable_wages_multiplied_by_054_row_2")
def taxable_wages_times_054_row_2(context):
    label = embedded("by 0.054")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate of less than\n5.4%, you must complete all columns.")
    wages = field(context, "federal.source_documents.f1040sh.page_2.field_21", type="money")
    rate = field(context, "federal.source_documents.f1040sh.page_2.field_24", type="rate")
    if wages is None or rate is None or rate >= 0.054:
        return no_value(evidence=[label, source])
    return value(round_cents(wages * 0.054), evidence=[label, source])

@field_rule(target="federal.source_documents.f1040sh.page_2.field_26", type="money", mode="calculated", provides="taxable_wages_multiplied_by_state_experience_rate_row_2")
def taxable_wages_times_experience_rate_row_2(context):
    label = embedded("Multiply col. (b)")
    label2 = embedded("by col. (d)")
    source = instruction("federal.source_documents.i1040sh.section_0017", "If you were given a rate of less than\n5.4%, you must complete all columns.")
    wages = field(context, "federal.source_documents.f1040sh.page_2.field_21", type="money")
    rate = field(context, "federal.source_documents.f1040sh.page_2.field_24", type="rate")
    if wages is None or rate is None or rate >= 0.054:
        return no_value(evidence=[label, label2, source])
    return value(round_cents(wages * rate), evidence=[label, label2, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_27", type="money", mode="calculated", provides="futa_additional_credit_row_2")
def futa_additional_credit_row_2(context):
    label = embedded("Subtract col. (f)")
    label2 = embedded("If zero or less,")
    col_e = field(context, "federal.source_documents.f1040sh.page_2.field_25", type="money")
    col_f = field(context, "federal.source_documents.f1040sh.page_2.field_26", type="money")
    if col_e is None or col_f is None:
        return no_value(evidence=[label, label2])
    return value(max(col_e - col_f, dollars(0)), evidence=[label, label2])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_28", type="money", mode="user_entry")
def state_unemployment_contributions_paid_row_2(context):
    label = embedded("Contributions")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Enter the total contributions\n(defined earlier) you paid to the state unemployment fund\nfor 2025 by April 15, 2026.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    amt = fact(context, "state_unemployment_contributions_paid.row_2", type="money",
               label="Line 17 row 2: contributions paid to state unemployment fund",
               description="Total contributions you paid to the second row's state unemployment fund for 2025 by April 15, 2026 (fiscal year filers: by the return due date, not including extensions). Leave blank if the row is not used.")
    if amt is None:
        return no_value(evidence=[label, source])
    return value(amt, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_29", type="money", mode="calculated", provides="futa_additional_credit_total")
def futa_additional_credit_total_line_18(context):
    label = embedded("Totals")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 18. Totals. Add the amounts in columns (g) and (h)\nseparately and enter the totals in the spaces provided.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    g1 = field(context, "federal.source_documents.f1040sh.page_2.field_18", type="money", blank="zero")
    g2 = field(context, "federal.source_documents.f1040sh.page_2.field_27", type="money", blank="zero")
    return value(g1 + g2, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_30", type="money", mode="calculated", provides="state_unemployment_contributions_paid_total")
def state_unemployment_contributions_paid_total_line_18(context):
    label = embedded("Totals")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 18. Totals. Add the amounts in columns (g) and (h)\nseparately and enter the totals in the spaces provided.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    h1 = field(context, "federal.source_documents.f1040sh.page_2.field_19", type="money", blank="zero")
    h2 = field(context, "federal.source_documents.f1040sh.page_2.field_28", type="money", blank="zero")
    return value(h1 + h2, evidence=[label, source])

@field_rule(target="federal.source_documents.f1040sh.page_2.field_31", type="money", mode="calculated", provides="total_state_contributions_and_additional_credit")
def total_state_contributions_and_additional_credit_line_19(context):
    label = embedded("Add columns (g) and (h) of line 18")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 19. Add columns (g) and (h) of line 18. Add the\namounts shown in columns (g) and (h) of line 18. Enter the\ntotal on line 19.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    col_g = field(context, "federal.source_documents.f1040sh.page_2.field_29", type="money", blank="zero")
    col_h = field(context, "federal.source_documents.f1040sh.page_2.field_30", type="money", blank="zero")
    return value(col_g + col_h, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_32", type="money", mode="user_entry")
def cash_wages_subject_to_futa_tax_line_20(context):
    label = embedded("Total cash wages subject to FUTA tax (see the line 15 instructions)")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 20. Total cash wages subject to FUTA tax. Enter\nthe total cash wages subject to FUTA tax.")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    wages = fact(
        context,
        "cash_wages_subject_to_futa_tax",
        type="money",
        label="Total cash wages subject to FUTA tax",
        description="Cash wages paid in 2025 to each household employee (excluding your spouse, your child under age 21, and your parent), counting only the first $7,000 paid to each employee.",
    )
    if wages is None:
        return no_value(evidence=[label, source])
    return value(wages, evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_33", type="money", mode="calculated", provides="futa_tax_before_credit")
def futa_tax_before_credit_line_21(context):
    label = embedded("Multiply line 20 by 6.0% (0.06)")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 21. Multiply line 20 by 6.0% (0.06). Multiply the\nwages on line 20 by 6.0% (0.06). Enter the result on\nline 21.")
    line_20 = field(context, "federal.source_documents.f1040sh.page_2.field_32", type="money")
    if line_20 is None:
        return no_value(evidence=[label, source])
    return value(round_cents(line_20 * 0.06), evidence=[label, source])


@field_rule(target="federal.source_documents.f1040sh.page_2.field_34", type="money", mode="calculated", provides="maximum_futa_credit")
def maximum_futa_credit_line_22(context):
    label = embedded("Multiply line 20 by 5.4% (0.054)")
    source = instruction("federal.source_documents.i1040sh.section_0017", "Line 22. Multiply line 20 by 5.4% (0.054). Multiply the\nwages on line 20 by 5.4% (0.054). Enter the result on\nline 22.")
    line_20 = field(context, "federal.source_documents.f1040sh.page_2.field_32", type="money")
    if line_20 is None:
        return no_value(evidence=[label, source])
    return value(round_cents(line_20 * 0.054), evidence=[label, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_35",
    type="boolean",
    mode="calculated",
    provides="paid_state_unemployment_contributions_late_or_credit_reduction",
)
def line_23_late_or_credit_reduction_checkbox(context):
    label = embedded("(If you paid state unemployment contributions late or you’re in a credit reduction state, see instructions and check here)")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    late_def = instruction(
        "federal.source_documents.i1040sh.section_0017",
        "You paid state unemployment\ncontributions late if you paid any state contributions after\nthe due date for filing Form 1040, 1040-SR, or 1040-SS\n(not including extensions).",
    )
    reduction_def = instruction(
        "federal.source_documents.i1040sh.section_0017",
        "state if you’re a household employer in a state which has\nan amount greater than zero",
    )
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    late = dollars(0)
    if l11 == "no":
        late_answer = fact(
            context,
            "contributions_paid_to_state_after_due_date",
            type="money",
            label="State unemployment contributions paid after the Form 1040 due date",
            description="Total 2025 contributions paid to the state(s) after the Form 1040 or 1040-SR due date (not including extensions) (Worksheet 1, line 4).",
        )
        if late_answer is not None:
            late = late_answer
    in_reduction_state = False
    s1 = field(context, "federal.source_documents.f1040sh.page_2.field_11", type="text")
    if s1 is not None:
        a1 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s1], type="text", column="postal_abbreviation")
        abbr1 = a1 if a1 is not None else s1
        r1 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr1], type="rate", column="reduction_rate")
        if r1 is not None and r1 > 0:
            in_reduction_state = True
    s2 = field(context, "federal.source_documents.f1040sh.page_2.field_20", type="text")
    if s2 is not None:
        a2 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s2], type="text", column="postal_abbreviation")
        abbr2 = a2 if a2 is not None else s2
        r2 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr2], type="rate", column="reduction_rate")
        if r2 is not None and r2 > 0:
            in_reduction_state = True
    s3 = field(context, "federal.source_documents.f1040sh.page_2.field_7", type="text")
    if s3 is not None:
        a3 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s3], type="text", column="postal_abbreviation")
        abbr3 = a3 if a3 is not None else s3
        r3 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr3], type="rate", column="reduction_rate")
        if r3 is not None and r3 > 0:
            in_reduction_state = True
    if late > dollars(0) or in_reduction_state:
        return value(boolean(True), evidence=[label, late_def, reduction_def])
    return value(boolean(False), evidence=[label, late_def, reduction_def])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_36",
    type="money",
    mode="calculated",
    provides="allowable_futa_credit",
)
def line_23_allowable_futa_credit(context):
    label = embedded("Enter the smaller of line 19 or line 22.")
    gate = instruction("federal.source_documents.i1040sh.section_0017", "Complete lines 17 through 24 only if you checked")
    base = instruction(
        "federal.source_documents.i1040sh.section_0017",
        "Line 23. Enter the smaller of line 19 or line 22. Enter\nthe smaller of line 19 or line 22.",
    )
    ws1 = instruction("federal.source_documents.i1040sh.section_0021", "Multiply line 5 by 90% (0.90)")
    ws1_out = instruction("federal.source_documents.i1040sh.section_0021", "Enter the smaller of the amount on line 1 or line 7")
    ws2_rate = instruction(
        "federal.source_documents.i1040sh.section_0024",
        "For each state with a credit reduction rate greater than zero, enter\nthe FUTA taxable wages, multiply by the reduction rate, and then enter the credit reduction amount.",
    )
    ws2_out = instruction(
        "federal.source_documents.i1040sh.section_0024",
        "Subtract line 4 of this Worksheet 2 from line 1 of this Worksheet 2 and enter the result here and on\nSchedule H, line 23.",
    )
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    line_22 = field(context, "federal.source_documents.f1040sh.page_2.field_34", type="money")
    if line_22 is None:
        return no_value(evidence=[label, base])
    line_19 = field(context, "federal.source_documents.f1040sh.page_2.field_31", type="money", blank="zero")

    late = dollars(0)
    if l11 == "no":
        late_answer = fact(
            context,
            "contributions_paid_to_state_after_due_date",
            type="money",
            label="State unemployment contributions paid after the Form 1040 due date",
            description="Total 2025 contributions paid to the state(s) after the Form 1040 or 1040-SR due date (not including extensions) (Worksheet 1, line 4).",
        )
        if late_answer is not None:
            late = late_answer
    if late > dollars(0):
        ws1_line3 = max(line_22 - line_19, dollars(0))
        ws1_line5 = min(ws1_line3, late)
        ws1_line6 = round_cents(ws1_line5 * 0.90)
        ws1_line7 = line_19 + ws1_line6
        ws2_line1 = min(line_22, ws1_line7)
    else:
        ws2_line1 = min(line_19, line_22)

    abbr1 = None
    s1 = field(context, "federal.source_documents.f1040sh.page_2.field_11", type="text")
    if s1 is not None:
        a1 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s1], type="text", column="postal_abbreviation")
        abbr1 = a1 if a1 is not None else s1
    abbr2 = None
    s2 = field(context, "federal.source_documents.f1040sh.page_2.field_20", type="text")
    if s2 is not None:
        a2 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s2], type="text", column="postal_abbreviation")
        abbr2 = a2 if a2 is not None else s2
    abbr3 = None
    s3 = field(context, "federal.source_documents.f1040sh.page_2.field_7", type="text")
    if s3 is not None:
        a3 = lookup(context, "federal.scheduleh.state_postal_abbreviations", keys=[s3], type="text", column="postal_abbreviation")
        abbr3 = a3 if a3 is not None else s3
    if abbr2 is not None and abbr2 == abbr1:
        abbr2 = None
    if abbr3 is not None and (abbr3 == abbr1 or abbr3 == abbr2):
        abbr3 = None
    state_count = 0
    if abbr1 is not None:
        state_count = state_count + 1
    if abbr2 is not None:
        state_count = state_count + 1
    if abbr3 is not None:
        state_count = state_count + 1
    line_20 = field(context, "federal.source_documents.f1040sh.page_2.field_32", type="money", blank="zero")

    l12_yes = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    total_reduction = dollars(0)
    if abbr1 is not None:
        r1 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr1], type="rate", column="reduction_rate")
        if r1 is not None and r1 > 0:
            if state_count == 1 and l12_yes == "yes":
                w1 = line_20
            else:
                w1 = fact(
                    context,
                    "credit_reduction_state_futa_wages.row_1",
                    type="money",
                    label="FUTA taxable wages paid in the line 17 row 1 state (excluding wages excluded from state unemployment tax)",
                    description="FUTA taxable wages (not state unemployment wages) paid in the state shown on line 17, row 1, for Worksheet 2, line 3.",
                )
                if w1 is None:
                    w1 = dollars(0)
            total_reduction = total_reduction + round_cents(w1 * r1)
    if abbr2 is not None:
        r2 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr2], type="rate", column="reduction_rate")
        if r2 is not None and r2 > 0:
            if state_count == 1 and l12_yes == "yes":
                w2 = line_20
            else:
                w2 = fact(
                    context,
                    "credit_reduction_state_futa_wages.row_2",
                    type="money",
                    label="FUTA taxable wages paid in the line 17 row 2 state (excluding wages excluded from state unemployment tax)",
                    description="FUTA taxable wages (not state unemployment wages) paid in the state shown on line 17, row 2, for Worksheet 2, line 3.",
                )
                if w2 is None:
                    w2 = dollars(0)
            total_reduction = total_reduction + round_cents(w2 * r2)
    if abbr3 is not None:
        r3 = lookup(context, "federal.scheduleh.worksheet_2", keys=[abbr3], type="rate", column="reduction_rate")
        if r3 is not None and r3 > 0:
            if state_count == 1 and l12_yes == "yes":
                w3 = line_20
            else:
                w3 = fact(
                    context,
                    "credit_reduction_state_futa_wages.line_13",
                    type="money",
                    label="FUTA taxable wages paid in the line 13 state (excluding wages excluded from state unemployment tax)",
                    description="FUTA taxable wages (not state unemployment wages) paid in the state shown on line 13, for Worksheet 2, line 3.",
                )
                if w3 is None:
                    w3 = dollars(0)
            total_reduction = total_reduction + round_cents(w3 * r3)

    result = max(ws2_line1 - total_reduction, dollars(0))
    return value(result, evidence=[label, base, ws1, ws1_out, ws2_rate, ws2_out])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_37",
    type="money",
    mode="calculated",
    provides="futa_tax_section_b",
)
def futa_tax_section_b_line_24(context):
    label = embedded("FUTA tax. Subtract line 23 from line 21. Enter the result here and go to line 25")
    gate = instruction(
        "federal.source_documents.i1040sh.section_0017",
        "Complete lines 17 through 24 only if you checked\na “No” box on line 10, 11, or 12.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[gate, label])
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_2", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_4", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_6", type="choice")
    if l10 != "no" and l11 != "no" and l12 != "no":
        return no_value(evidence=[gate, label])
    line_21 = field(context, "federal.source_documents.f1040sh.page_2.field_33", type="money")
    if line_21 is None:
        return no_value(evidence=[gate, label])
    line_23 = field(context, "federal.source_documents.f1040sh.page_2.field_36", type="money", blank="zero")
    return value(line_21 - line_23, evidence=[gate, label])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_38",
    type="money",
    mode="calculated",
    provides="total_social_security_medicare_and_federal_income_taxes_line_25",
)
def line_25_amount_from_line_8(context):
    label = embedded("Enter the amount from line 8. If you checked the “Yes” box on line C of page 1, enter -0-")
    source = instruction(
        "federal.source_documents.i1040sh.section_0018",
        "Line 25. Enter the amount from line 8. Enter the\namount from line 8. If there is no entry on line 8, enter -0-.",
    )
    line_a_no = field(context, "federal.source_documents.f1040sh.page_1.field_5", type="choice")
    line_b_no = field(context, "federal.source_documents.f1040sh.page_1.field_7", type="choice")
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9_yes = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9_yes != "yes":
        return no_value(evidence=[label, source])
    if line_a_no == "no" and line_b_no == "no" and line_c == "yes":
        return value(dollars(0), evidence=[label])
    line_8 = field(context, "federal.source_documents.f1040sh.page_1.field_17", type="money", blank="zero")
    return value(line_8, evidence=[label, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_39",
    type="money",
    mode="calculated",
    provides="total_household_employment_taxes",
)
def total_household_employment_taxes_line_26(context):
    label = embedded("Add line 16 (or line 24) and line 25")
    source = instruction(
        "federal.source_documents.i1040sh.section_0018",
        "Line 26. Add line 16 (or line 24) and line 25. Add the\namounts on lines 16 and 25.",
    )
    section_b = instruction(
        "federal.source_documents.i1040sh.section_0018",
        "If you were required to\ncomplete Section B of Part II, add the amounts on lines 24\nand 25 and enter the total on line 26.",
    )
    line_c = field(context, "federal.source_documents.f1040sh.page_1.field_9", type="choice")
    line_9 = field(context, "federal.source_documents.f1040sh.page_1.field_18", type="choice")
    if line_c != "yes" and line_9 != "yes":
        return no_value(evidence=[label, source])
    line_25 = field(context, "federal.source_documents.f1040sh.page_2.field_38", type="money", blank="zero")
    l10 = field(context, "federal.source_documents.f1040sh.page_2.field_1", type="choice")
    l11 = field(context, "federal.source_documents.f1040sh.page_2.field_3", type="choice")
    l12 = field(context, "federal.source_documents.f1040sh.page_2.field_5", type="choice")
    if l10 == "yes" and l11 == "yes" and l12 == "yes":
        line_16 = field(context, "federal.source_documents.f1040sh.page_2.field_10", type="money", blank="zero")
        return value(line_16 + line_25, evidence=[label, source])
    line_24 = field(context, "federal.source_documents.f1040sh.page_2.field_37", type="money", blank="zero")
    return value(line_24 + line_25, evidence=[label, section_b])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_40",
    type="choice",
    mode="choice",
)
def required_to_file_form_1040_yes(context):
    question = embedded("Are you required to file Form 1040?")
    box = embedded("Yes. Stop. Include the amount from line 26 above on Schedule 2 (Form 1040), line 9. Don’t complete Part IV below.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0018",
        "Line 27. Are you required to file Form 1040? Follow\nthe instructions in the following chart.",
    )
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_c_no == "no" or line_9_no == "no":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "required_to_file_form_1040",
        label="Are you required to file Form 1040?",
        options={
            "no": "No. You may have to complete Part IV.",
            "yes": "Yes. Include the amount from line 26 on Schedule 2 (Form 1040), line 9.",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_41",
    type="choice",
    mode="choice",
)
def required_to_file_form_1040_no(context):
    question = embedded("Are you required to file Form 1040?")
    box = embedded("No. You may have to complete Part IV. See instructions for details.")
    source = instruction(
        "federal.source_documents.i1040sh.section_0018",
        "If you don't file any of the above forms, complete\nSchedule H, Part IV, and follow the instructions under\nWhen and Where To File, earlier.",
    )
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_c_no == "no" or line_9_no == "no":
        return no_value(evidence=[question, source])
    selected = choice(
        context,
        "required_to_file_form_1040",
        label="Are you required to file Form 1040?",
        options={
            "no": "No. You may have to complete Part IV.",
            "yes": "Yes. Include the amount from line 26 on Schedule 2 (Form 1040), line 9.",
        },
    )
    if selected == "no":
        return value("no", evidence=[question, box, source])
    return no_value(evidence=[question, box, source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_42",
    type="text",
    mode="user_entry",
)
def employer_street_address(context):
    source = embedded(
        "Address (number and street) or P.O. box if mail isn’t delivered to street address"
    )
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    address = fact(
        context,
        "employer_street_address",
        type="text",
        label="Address (number and street) or P.O. box if mail isn’t delivered to street address",
    )
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_43",
    type="text",
    mode="user_entry",
)
def employer_apt_room_or_suite_no(context):
    source = embedded("Apt., room, or suite no.")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    apt = fact(
        context,
        "employer_apt_room_or_suite_no",
        type="text",
        label="Apt., room, or suite no.",
    )
    if apt is None:
        return no_value(evidence=[source])
    return value(apt, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_44",
    type="text",
    mode="user_entry",
)
def employer_city(context):
    source = embedded("City, town, or post office")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    city = fact(
        context,
        "employer_city",
        type="text",
        label="City, town, or post office",
    )
    if city is None:
        return no_value(evidence=[source])
    return value(city, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_45",
    type="text",
    mode="user_entry",
)
def employer_state(context):
    source = embedded("State")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    state = fact(
        context,
        "employer_state",
        type="text",
        label="State",
    )
    if state is None:
        return no_value(evidence=[source])
    return value(state, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_46",
    type="text",
    mode="user_entry",
)
def employer_zip_code(context):
    source = embedded("ZIP code")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    zip_code = fact(
        context,
        "employer_zip_code",
        type="text",
        label="ZIP code",
    )
    if zip_code is None:
        return no_value(evidence=[source])
    return value(zip_code, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_47",
    type="text",
    mode="user_entry",
)
def preparer_name(context):
    source = embedded("Preparer’s name")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    name = fact(
        context,
        "preparer_name",
        type="text",
        label="Preparer’s name",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_48",
    type="boolean",
    mode="user_entry",
)
def preparer_self_employed(context):
    source = embedded("self-employed")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    checked = fact(
        context,
        "preparer_self_employed",
        type="boolean",
        label="Check if self-employed",
    )
    if checked is None:
        return no_value(evidence=[source])
    return value(checked, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_49",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    source = embedded("PTIN")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="PTIN",
    )
    if ptin is None:
        return no_value(evidence=[source])
    return value(ptin, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_50",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    source = embedded("Firm’s name")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name",
    )
    if firm_name is None:
        return no_value(evidence=[source])
    return value(firm_name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_51",
    type="text",
    mode="user_entry",
)
def preparer_firm_address(context):
    source = embedded("Firm’s address")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    address = fact(
        context,
        "preparer_firm_address",
        type="text",
        label="Firm’s address",
    )
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_52",
    type="text",
    mode="user_entry",
)
def preparer_firm_ein(context):
    source = embedded("Firm’s EIN")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    ein = fact(
        context,
        "preparer_firm_ein",
        type="text",
        label="Firm’s EIN",
    )
    if ein is None:
        return no_value(evidence=[source])
    return value(ein, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040sh.page_2.field_53",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    source = embedded("Phone no.")
    line_c_no = field(context, "federal.source_documents.f1040sh.page_1.field_8", type="choice")
    line_27_yes = field(context, "federal.source_documents.f1040sh.page_2.field_40", type="choice")
    if line_c_no == "no" or line_27_yes == "yes":
        return no_value(evidence=[source])
    line_27_no = field(context, "federal.source_documents.f1040sh.page_2.field_41", type="choice")
    line_9_no = field(context, "federal.source_documents.f1040sh.page_1.field_19", type="choice")
    if line_27_no != "no":
        if line_9_no != "no":
            return no_value(evidence=[source])
        req_1040 = choice(
            context,
            "required_to_file_form_1040",
            label="Are you required to file Form 1040, 1040-SR, 1040-SS, 1040-NR, or 1041?",
            options={"no": "No", "yes": "Yes"},
        )
        if req_1040 != "no":
            return no_value(evidence=[source])
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Phone no.",
    )
    if phone is None:
        return no_value(evidence=[source])
    return value(phone, evidence=[source])
