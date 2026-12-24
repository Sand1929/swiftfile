@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def names_as_shown_on_return(context):
    names = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Names as shown on return",
        description="Name as shown on income tax return or sales and use tax return",
    )
    return value(names, evidence=[embedded("Names as shown on return")])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def your_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
        description="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def claiming_at_least_one_dependent_yes(context):
    selected = choice(
        context,
        "claiming_at_least_one_dependent",
        label="A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I?",
        description="A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? ....................... A"), embedded("Yes")])
    return no_value(evidence=[embedded("A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? ....................... A"), embedded("Yes")])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def claiming_at_least_one_dependent_no(context):
    selected = choice(
        context,
        "claiming_at_least_one_dependent",
        label="A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I?",
        description="A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? No",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? ....................... A"), embedded("No")])
    return no_value(evidence=[embedded("A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I? ....................... A"), embedded("No")])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def tax_amount_is_zero_yes(context):
    selected = choice(
        context,
        "tax_amount_is_zero",
        label="B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero?",
        description="B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? ........................................... B"),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? ........................................... B"),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def tax_amount_is_zero_no(context):
    selected = choice(
        context,
        "tax_amount_is_zero",
        label="B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero?",
        description="B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? No",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? ........................................... B"),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero? ........................................... B"),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def federal_agi_exceeds_threshold_by_more_than_5000_yes(context):
    selected = choice(
        context,
        "federal_agi_exceeds_threshold_by_more_than_5000",
        label="C Does your federal adjusted gross income exceed your applicable income threshold by more than $5,000?",
        description="C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount"),
            embedded("column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) . C"),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount"),
        embedded("column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) . C"),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def federal_agi_exceeds_threshold_by_more_than_5000_no(context):
    selected = choice(
        context,
        "federal_agi_exceeds_threshold_by_more_than_5000",
        label="C Does your federal adjusted gross income exceed your applicable income threshold by more than $5,000?",
        description="C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) No",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount"),
            embedded("column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) . C"),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount"),
        embedded("column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2) . C"),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_9", type="choice", mode="choice")
def investment_income_greater_than_10000_yes(context):
    selected = choice(
        context,
        "investment_income_greater_than_10000",
        label="D Is your investment income greater than $10,000?",
        description="D Is your investment income greater than $10,000? (see instructions) Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("D Is your investment income greater than $10,000? (see instructions) ........................................................... D"),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("D Is your investment income greater than $10,000? (see instructions) ........................................................... D"),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_10", type="choice", mode="choice")
def investment_income_greater_than_10000_no(context):
    selected = choice(
        context,
        "investment_income_greater_than_10000",
        label="D Is your investment income greater than $10,000?",
        description="D Is your investment income greater than $10,000? (see instructions) No",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("D Is your investment income greater than $10,000? (see instructions) ........................................................... D"),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("D Is your investment income greater than $10,000? (see instructions) ........................................................... D"),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_11", type="choice", mode="choice")
def claiming_ptet_credit_yes(context):
    selected = choice(
        context,
        "claiming_ptet_credit",
        label="E Are you claiming New York City or New York State pass-through entity tax credit (NYC or NYS PTET)?",
        description="E Are you claiming New York City or New York State pass-through entity tax credit (NYC or NYS PTET)? Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("E Are you claiming New York City or New York State pass-through entity tax credit"),
            embedded("(NYC or NYS PTET)?"),
            embedded("E"),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("E Are you claiming New York City or New York State pass-through entity tax credit"),
        embedded("(NYC or NYS PTET)?"),
        embedded("E"),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_12", type="choice", mode="choice")
def claiming_ptet_credit_no(context):
    selected = choice(
        context,
        "claiming_ptet_credit",
        label="E Are you claiming New York City or New York State pass-through entity tax credit (NYC or NYS PTET)?",
        description="E Are you claiming New York City or New York State pass-through entity tax credit (NYC or NYS PTET)? No",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("E Are you claiming New York City or New York State pass-through entity tax credit"),
            embedded("(NYC or NYS PTET)?"),
            embedded("E"),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("E Are you claiming New York City or New York State pass-through entity tax credit"),
        embedded("(NYC or NYS PTET)?"),
        embedded("E"),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it270_2025_fill_in.page_1.field_13", type="money", mode="copied")
def federal_adjusted_gross_income_line_1(context):
    fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi is None:
        fagi = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")
    if fagi is None:
        fagi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income",
            description="Federal adjusted gross income (from Form IT-201, line 19 or Form IT-203, line 19, Federal amount column)",
        )
    if fagi is None:
        return no_value(evidence=[
            embedded("1 Federal adjusted gross income (from Form IT-201, line 19 or Form IT-203, line 19, Federal amount column)....."),
            embedded("1"),
        ])
    return value(fagi, evidence=[
        embedded("1 Federal adjusted gross income (from Form IT-201, line 19 or Form IT-203, line 19, Federal amount column)....."),
        embedded("1"),
    ])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_14",
    type="money",
    mode="calculated",
    provides="applicable_income_threshold",
)
def applicable_income_threshold_line_2(context):
    emb = embedded("2 Enter your applicable income threshold amount based on your filing status and number of")
    emb_dep = embedded("dependents (see instructions)")
    instr = instruction("ny.source_documents.it270i_2025.section_0006", "Line 2: Income thresholds table")

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status from your tax return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    num_dependents = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependents",
        description="Number of dependents claimed on Form IT-201, item H or Form IT-203, item I",
    )

    if status is None or num_dependents is None:
        return no_value(evidence=[emb, emb_dep, instr])

    if status == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif status == "married_filing_separately":
        table_status = "married_filing_separately"
    else:
        table_status = status

    threshold = lookup(
        context,
        "ny.formit270.income_thresholds",
        keys=[table_status, num_dependents],
        type="money",
        column="income_threshold",
    )
    if threshold is None:
        return no_value(evidence=[emb, emb_dep, instr])

    return value(threshold, evidence=[emb, emb_dep, instr])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="income_exceeding_threshold",
)
def income_exceeding_threshold_line_3(context):
    line_1 = field(context, "ny.source_documents.it270_2025_fill_in.page_1.field_13", type="money")
    line_2 = field(context, "ny.source_documents.it270_2025_fill_in.page_1.field_14", type="money")

    cite_question = embedded("3 Is the amount on line 1 less than or equal to line 2?")
    cite_line = embedded("3")
    cite_yes = embedded("If yes, enter 0")
    cite_no = embedded("If no, subtract line 2 from line 1 and enter the result")

    if line_1 is None or line_2 is None:
        return no_value(evidence=[cite_question, cite_line])

    if line_1 <= line_2:
        return value(dollars(0), evidence=[cite_question, cite_line, cite_yes])

    return value(line_1 - line_2, evidence=[cite_question, cite_line, cite_no])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_16",
    type="money",
    mode="calculated",
    provides="five_thousand_less_excess_income",
)
def five_thousand_less_excess_income_line_4(context):
    line_3 = field(context, "ny.source_documents.it270_2025_fill_in.page_1.field_15", type="money")

    cite_line_4 = embedded("4 Subtract line 3 from $5,000 and enter the result")
    cite_num = embedded("4")
    cite_stop = embedded("If the result is more than $5,000, stop; you do not qualify for this credit.")

    if line_3 is None:
        return no_value(evidence=[cite_line_4, cite_num])

    if line_3 > dollars(5000):
        return no_value(evidence=[cite_line_4, cite_stop])

    return value(dollars(5000) - line_3, evidence=[cite_line_4, cite_num])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_17",
    type="rate",
    mode="calculated",
    provides="credit_percentage",
)
def credit_percentage_line_5(context):
    line_4 = field(context, "ny.source_documents.it270_2025_fill_in.page_1.field_16", type="money")

    cite_line_5 = embedded("5 Divide line 4 by 5,000 and enter the percentage (as a decimal rounded to the fourth decimal place)")
    cite_num = embedded("5")
    cite_5000 = embedded("4 Subtract line 3 from $5,000 and enter the result")

    if line_4 is None:
        return no_value(evidence=[cite_line_5, cite_num])

    ratio = line_4 / dollars(5000)
    return value(round_rate(ratio, 4), evidence=[cite_line_5, cite_num, cite_5000])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_18",
    type="money",
    mode="copied",
)
def nyc_tax_amount_line_6(context):
    tax_amount = semantic_value(context, "nyc_tax_after_nonrefundable_credits", type="money")
    if tax_amount is None:
        tax_amount = fact(
            context,
            "nyc_tax_amount",
            type="money",
            label="Enter the amount from Form IT-201, line 54 or Form IT-203, line 52(a)",
            description="Amount from Form IT-201, line 54 or Form IT-203, line 52(a)",
        )
    if tax_amount is None:
        return no_value(evidence=[
            embedded("6 Enter the amount from Form IT-201, line 54 or Form IT-203, line 52(a)"),
            embedded("6"),
        ])
    return value(tax_amount, evidence=[
        embedded("6 Enter the amount from Form IT-201, line 54 or Form IT-203, line 52(a)"),
        embedded("6"),
    ])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_19",
    type="money",
    mode="copied",
)
def refundable_nyc_child_and_dependent_care_credit_line_7(context):
    credit = semantic_value(context, "nyc_refundable_child_and_dependent_care_credit", type="money")
    if credit is None:
        credit = fact(
            context,
            "refundable_nyc_child_and_dependent_care_credit",
            type="money",
            label="Refundable NYC child and dependent care credit",
            description="Refundable NYC child and dependent care credit (from Form IT-216, line 24 or 28)",
        )
    if credit is None:
        return no_value(evidence=[
            embedded("7 Refundable NYC child and dependent care credit (from Form IT-216, line 24 or 28)"),
            embedded("7"),
        ])
    return value(credit, evidence=[
        embedded("7 Refundable NYC child and dependent care credit (from Form IT-216, line 24 or 28)"),
        embedded("7"),
    ])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_20",
    type="money",
    mode="copied",
)
def nyc_earned_income_credit_line_8(context):
    credit = semantic_value(context, "it215_nyc_eic", type="money")
    if credit is None:
        credit = fact(
            context,
            "nyc_earned_income_credit",
            type="money",
            label="NYC earned income credit",
            description="NYC earned income credit (from Form IT-215, line 27 or Form IT-209, line 45)",
        )
    if credit is None:
        return no_value(evidence=[
            embedded("8 NYC earned income credit (from Form IT-215, line 27 or Form IT-209, line 45)"),
            embedded("8"),
        ])
    return value(credit, evidence=[
        embedded("8 NYC earned income credit (from Form IT-215, line 27 or Form IT-209, line 45)"),
        embedded("8"),
    ])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_21",
    type="money",
    mode="calculated",
    provides="total_nyc_child_care_and_earned_income_credit",
)
def total_nyc_child_care_and_earned_income_credit_line_9(context):
    line_7 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_8, evidence=[embedded("9 Add lines 7 and 8")])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_22",
    type="money",
    mode="calculated",
    provides="nyc_tax_less_credits",
)
def nyc_tax_less_credits_line_10(context):
    line_6 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_18",
        type="money",
    )
    line_9 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_21",
        type="money",
        blank="zero",
    )
    emb = embedded("10 Subtract line 9 from line 6 (see instructions)")
    instr = instruction(
        "ny.source_documents.it270i_2025.section_0006",
        "Line 10: If the amount is 0 or less, you are not eligible to claim\nNew York City income tax elimination credit. Do not complete\nthis form or submit it with your return.",
    )

    if line_6 is None:
        return no_value(evidence=[emb])

    result = line_6 - line_9
    if result <= dollars(0):
        return no_value(evidence=[emb, instr])

    return value(result, evidence=[emb])

@field_rule(
    target="ny.source_documents.it270_2025_fill_in.page_1.field_23",
    type="money",
    mode="calculated",
    provides="it270_nyc_income_tax_elimination_credit",
)
def nyc_income_tax_elimination_credit_line_11(context):
    line_10 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_5 = field(
        context,
        "ny.source_documents.it270_2025_fill_in.page_1.field_17",
        type="rate",
    )
    emb = embedded("11 NYC Income Tax Elimination credit (multiply line 10 by line 5; see instructions)")
    instr = instruction(
        "ny.source_documents.it270i_2025.section_0006",
        "Line 11: Enter the amount from line 11 on Form IT-201, line 70a,\nor Form IT-203, line 60b.",
    )

    if line_10 is None or line_5 is None:
        return no_value(evidence=[emb])

    credit = round_dollars(line_10 * line_5)
    return value(credit, evidence=[emb, instr])
