@field_rule(target="md.source_documents.2025_form_502up.page_1.field_1", type="text", mode="user_entry")
def page_1_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer first name")
    if first_name is None:
        return no_value(evidence=[embedded("First Name")])
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_2", type="text", mode="user_entry")
def page_1_taxpayer_middle_initial(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer middle initial")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_3", type="text", mode="user_entry")
def page_1_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_4", type="text", mode="user_entry")
def page_1_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer Social Security number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_5", type="text", mode="user_entry")
def page_1_spouse_first_name(context):
    spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
    if spouse_first is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(spouse_first, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_6", type="text", mode="user_entry")
def page_1_spouse_middle_initial(context):
    spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    if spouse_mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(spouse_mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_7", type="text", mode="user_entry")
def page_1_spouse_last_name(context):
    spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
    if spouse_last is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(spouse_last, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_502up.page_1.field_8", type="text", mode="user_entry")
def page_1_spouse_ssn(context):
    spouse_ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security number")
    if spouse_ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(spouse_ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_9",
    type="money",
    mode="calculated",
    provides="md.form502up.total_maryland_income",
)
def page_1_total_maryland_income(context):
    form_ev = embedded("Total Maryland income (from Line 16 of Form 502 or Line 8 of Form 505NR)")
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "Enter your Maryland adjusted gross income from Line 16 of\nForm 502 or Line 8 of Form 505NR. Alternatively, if you itemize\ndeductions, you may elect to enter taxable net income from\nLine 20 of Form 502 or net income from Line 11 of Form\n505NR.",
    )
    deduction_method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={"itemized": "Itemized deduction", "standard": "Standard deduction"},
    )
    use_alternative = False
    if deduction_method == "itemized":
        elect_alt = election(
            context,
            "md.form502up.elect_taxable_net_income",
            label="Elect to enter taxable net income (Form 502) or net income (Form 505NR) on Line 1?",
            description="If you itemize deductions, you may elect to enter taxable net income from Line 20 of Form 502 or net income from Line 11 of Form 505NR instead of Maryland adjusted gross income.",
        )
        if elect_alt is True:
            use_alternative = True
    if use_alternative:
        form_502_taxable_net_income = semantic_value(context, "taxable_net_income", type="money")
        if form_502_taxable_net_income is not None:
            return value(form_502_taxable_net_income, evidence=[form_ev, inst_ev])
        form_505nr_net_income = semantic_value(context, "maryland_net_income", type="money")
        if form_505nr_net_income is not None:
            return value(form_505nr_net_income, evidence=[form_ev, inst_ev])
        return no_value(evidence=[form_ev, inst_ev])
    form_502_agi = semantic_value(context, "maryland_adjusted_gross_income", type="money")
    if form_502_agi is not None:
        return value(form_502_agi, evidence=[form_ev, inst_ev])
    form_505nr_agi = semantic_value(context, "nonresident_maryland_adjusted_gross_income", type="money")
    if form_505nr_agi is not None:
        return value(form_505nr_agi, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_10",
    type="money",
    mode="calculated",
    provides="md.form502up.maryland_and_local_tax",
)
def page_1_maryland_and_local_tax(context):
    form_ev = embedded("2025 Maryland and local tax (from Line 34 of Form 502 or Line 37 of Form 505)")
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "Enter the amount specified from your 2025 Form 502 or 505.",
    )
    tax_502 = semantic_value(context, "total_maryland_and_local_tax", type="money")
    if tax_502 is not None:
        return value(tax_502, evidence=[form_ev, inst_ev])
    tax_505 = semantic_value(context, "nonresident_maryland_tax_after_credits", type="money")
    if tax_505 is not None:
        return value(tax_505, evidence=[form_ev, inst_ev])
    tax_515 = semantic_value(context, "form_515_total_maryland_and_local_tax", type="money")
    if tax_515 is not None:
        attach_ev = embedded("ATTACH THIS FORM TO FORM 502, 505 or 515.")
        return value(tax_515, evidence=[form_ev, attach_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_11",
    type="money",
    mode="copied",
)
def page_1_refundable_earned_income_credit(context):
    form_ev = embedded("3.Refundable earned income credit (from Line 44 of Form 502) .......3.00")
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "Lines 2-4\nEnter the amount specified from your 2025 Form 502 or 505.",
    )
    credit = semantic_value(context, "refundable_earned_income_credit", type="money")
    if credit is not None:
        return value(credit, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_12",
    type="money",
    mode="copied",
)
def page_1_refundable_income_tax_credits(context):
    form_ev = embedded(
        "4.Refundable income tax credits (from Line 45 of Form 502 or Line 48 of\nForm 505) ...........................................4.00"
    )
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "Lines 2-4\nEnter the amount specified from your 2025 Form 502 or 505.",
    )
    credits = semantic_value(context, "part_cc_total_refundable_credits", type="money")
    if credits is not None:
        return value(credits, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_13",
    type="money",
    mode="calculated",
    provides="md.form502up.tax_preference_items",
)
def page_1_total_tax_developed_on_tax_preference_items(context):
    form_ev = embedded("5.Total tax developed on tax preference items ...................5.00")
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "Line 5\nMultiply the amount on Line 5 of Form 502TP by the highest\nstate rate used on your tax return. Add to this result the\namount on Line 5 of Form 502TP multiplied by your local (or\nspecial nonresident) tax rate.",
    )
    tp_items = semantic_value(context, "taxable_tax_preference_items", type="money")
    if tp_items is None or tp_items == dollars(0):
        return no_value(evidence=[form_ev, inst_ev])
    state_rate = fact(
        context,
        "md.form502up.highest_state_tax_rate",
        type="rate",
        label="Highest state rate used on your tax return",
        description="The highest state rate used on your tax return for Line 5 of Form 502UP.",
    )
    local_rate = semantic_value(context, "local_tax_rate", type="rate")
    if local_rate is None:
        local_rate = semantic_value(context, "form_515_local_tax_rate", type="rate")
    if local_rate is None:
        local_rate = fact(
            context,
            "md.form502up.local_or_special_nonresident_tax_rate",
            type="rate",
            label="Local or special nonresident tax rate",
            description="Your local (or special nonresident) tax rate for Line 5 of Form 502UP.",
        )
    if state_rate is None or local_rate is None:
        return no_value(evidence=[form_ev, inst_ev])
    tax = round_dollars(tp_items * state_rate) + round_dollars(tp_items * local_rate)
    return value(tax, evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_14",
    type="money",
    mode="calculated",
    provides="md.form502up.total_refundable_credits_and_tax_preference",
)
def page_1_total_refundable_credits_and_tax_preference(context):
    ev = embedded("6.Total (Add Lines 3, 4 and 5) .................................................6.00")
    line_2 = field(context, "md.source_documents.2025_form_502up.page_1.field_10", type="money")
    line_3 = field(context, "md.source_documents.2025_form_502up.page_1.field_11", type="money", blank="zero")
    line_4 = field(context, "md.source_documents.2025_form_502up.page_1.field_12", type="money", blank="zero")
    line_5 = field(context, "md.source_documents.2025_form_502up.page_1.field_13", type="money", blank="zero")
    if line_2 is None and line_3 == dollars(0) and line_4 == dollars(0) and line_5 == dollars(0):
        return no_value(evidence=[ev])
    return value(line_3 + line_4 + line_5, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_15",
    type="money",
    mode="calculated",
    provides="md.form502up.balance_tax_minus_credits",
)
def page_1_balance_tax_minus_credits(context):
    ev = embedded("7.Balance (Subtract Line 6 from Line 2) ...........................................7.00")
    line_2 = field(context, "md.source_documents.2025_form_502up.page_1.field_10", type="money")
    line_6 = field(context, "md.source_documents.2025_form_502up.page_1.field_14", type="money", blank="zero")
    if line_2 is None:
        return no_value(evidence=[ev])
    balance = line_2 - line_6
    if balance < dollars(0):
        return value(dollars(0), evidence=[ev])
    return value(balance, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_16",
    type="money",
    mode="calculated",
    provides="md.form502up.tax_times_90_pct",
)
def page_1_tax_times_90_pct(context):
    line_7 = field(context, "md.source_documents.2025_form_502up.page_1.field_15", type="money")
    ev = embedded("8.Multiply Line 7 by 90% (.90) .................................................8.00")
    if line_7 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_7 * 0.90), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_17",
    type="money",
    mode="user_entry",
)
def page_1_prior_year_tax(context):
    tax = fact(
        context,
        "md.form502up.prior_year_tax",
        type="money",
        label="2024 tax",
        description="2024 tax: Enter Line 34 of 2024 Form 502 or Line 37 of 2024 Form 505",
    )
    ev = embedded(
        "9.a. 2024 tax: Enter Line 34 of 2024 Form 502\n"
        "or Line 37 of 2024 Form 505 (See Instructions.). ...............................9a.00"
    )
    if tax is None:
        return no_value(evidence=[ev])
    return value(tax, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_18",
    type="money",
    mode="calculated",
    provides="md.form502up.prior_year_tax_times_110_pct",
)
def page_1_prior_year_tax_times_110_pct(context):
    line_9a = field(context, "md.source_documents.2025_form_502up.page_1.field_17", type="money")
    ev = embedded("b.Multiply Line 9a by 110% (1.10) ...........................................9b.00")
    if line_9a is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_9a * 1.10), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_19",
    type="money",
    mode="calculated",
    provides="md.form502up.minimum_tax_required",
)
def page_1_minimum_tax_required(context):
    line_8 = field(context, "md.source_documents.2025_form_502up.page_1.field_16", type="money")
    line_9b = field(context, "md.source_documents.2025_form_502up.page_1.field_18", type="money")
    ev = embedded(
        "10.Minimum withholding and/or estimated tax required (Enter the lesser of Line 8 or 9b.\n"
        "If first-time filer, enter Line 8) ...............................................10.00"
    )
    if line_8 is None:
        return no_value(evidence=[ev])
    if line_9b is None:
        return value(line_8, evidence=[ev])
    return value(min(line_8, line_9b), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_20",
    type="money",
    mode="calculated",
    provides="md.form502up.earnings_per_period.period_2",
)
def page_1_earnings_per_period_2(context):
    form_ev = embedded("2nd Period")
    line_ev = embedded(
        "11. Divide total Maryland income on Line 1 into\nearnings per period (See Instructions.) .11.00000000"
    )
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "If your income was received\nevenly throughout the year, enter one-fourth of Line 1 in\ncolumn 1, one-half of Line 1 in column 2, three-fourths of Line\n1 in column 3 and an amount equal to Line 1 in column 4.",
    )
    line_1 = field(context, "md.source_documents.2025_form_502up.page_1.field_9", type="money")
    if line_1 is None:
        return no_value(evidence=[form_ev, line_ev, inst_ev])
    return value(round_dollars(line_1 / 2), evidence=[form_ev, line_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_21",
    type="money",
    mode="calculated",
    provides="md.form502up.earnings_per_period.period_1",
)
def page_1_earnings_per_period_1(context):
    form_ev = embedded("1st Period")
    line_ev = embedded(
        "11. Divide total Maryland income on Line 1 into\nearnings per period (See Instructions.) .11.00000000"
    )
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "If your income was received\nevenly throughout the year, enter one-fourth of Line 1 in\ncolumn 1, one-half of Line 1 in column 2, three-fourths of Line\n1 in column 3 and an amount equal to Line 1 in column 4.",
    )
    line_1 = field(context, "md.source_documents.2025_form_502up.page_1.field_9", type="money")
    if line_1 is None:
        return no_value(evidence=[form_ev, line_ev, inst_ev])
    return value(round_dollars(line_1 / 4), evidence=[form_ev, line_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_22",
    type="money",
    mode="calculated",
    provides="md.form502up.earnings_per_period.period_3",
)
def page_1_earnings_per_period_3(context):
    form_ev = embedded("3rd Period")
    line_ev = embedded(
        "11. Divide total Maryland income on Line 1 into\nearnings per period (See Instructions.) .11.00000000"
    )
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "If your income was received\nevenly throughout the year, enter one-fourth of Line 1 in\ncolumn 1, one-half of Line 1 in column 2, three-fourths of Line\n1 in column 3 and an amount equal to Line 1 in column 4.",
    )
    line_1 = field(context, "md.source_documents.2025_form_502up.page_1.field_9", type="money")
    if line_1 is None:
        return no_value(evidence=[form_ev, line_ev, inst_ev])
    return value(round_dollars(line_1 * 3 / 4), evidence=[form_ev, line_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502up.page_1.field_23",
    type="money",
    mode="calculated",
    provides="md.form502up.earnings_per_period.period_4",
)
def page_1_earnings_per_period_4(context):
    form_ev = embedded("4th Period")
    line_ev = embedded(
        "11. Divide total Maryland income on Line 1 into\nearnings per period (See Instructions.) .11.00000000"
    )
    inst_ev = instruction(
        "md.source_documents.2025_form_502up.section_0003",
        "If your income was received\nevenly throughout the year, enter one-fourth of Line 1 in\ncolumn 1, one-half of Line 1 in column 2, three-fourths of Line\n1 in column 3 and an amount equal to Line 1 in column 4.",
    )
    line_1 = field(context, "md.source_documents.2025_form_502up.page_1.field_9", type="money")
    if line_1 is None:
        return no_value(evidence=[form_ev, line_ev, inst_ev])
    return value(line_1, evidence=[form_ev, line_ev, inst_ev])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_24', type='rate', mode='calculated', provides='md.form502up.percent_per_period_3')
def page_1_percent_per_period_3(context):
    line_1 = field(context, 'md.source_documents.2025_form_502up.page_1.field_9', type='money')
    line_11 = field(context, 'md.source_documents.2025_form_502up.page_1.field_22', type='money')
    ev = [embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('3rd Period')]
    if line_1 is None or line_11 is None:
        return no_value(evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('3rd Period')])
    if line_1 <= 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('3rd Period')])
    rate = line_11 / line_1
    if rate < 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('3rd Period')])
    return value(rate, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('3rd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_25', type='rate', mode='calculated', provides='md.form502up.percent_per_period_1')
def page_1_percent_per_period_1(context):
    line_1 = field(context, 'md.source_documents.2025_form_502up.page_1.field_9', type='money')
    line_11 = field(context, 'md.source_documents.2025_form_502up.page_1.field_21', type='money')
    ev = [embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('1st Period')]
    if line_1 is None or line_11 is None:
        return no_value(evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('1st Period')])
    if line_1 <= 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('1st Period')])
    rate = line_11 / line_1
    if rate < 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('1st Period')])
    return value(rate, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('1st Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_26', type='rate', mode='calculated', provides='md.form502up.percent_per_period_2')
def page_1_percent_per_period_2(context):
    line_1 = field(context, 'md.source_documents.2025_form_502up.page_1.field_9', type='money')
    line_11 = field(context, 'md.source_documents.2025_form_502up.page_1.field_20', type='money')
    ev = [embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('2nd Period')]
    if line_1 is None or line_11 is None:
        return no_value(evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('2nd Period')])
    if line_1 <= 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('2nd Period')])
    rate = line_11 / line_1
    if rate < 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('2nd Period')])
    return value(rate, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('2nd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_27', type='rate', mode='calculated', provides='md.form502up.percent_per_period_4')
def page_1_percent_per_period_4(context):
    line_1 = field(context, 'md.source_documents.2025_form_502up.page_1.field_9', type='money')
    line_11 = field(context, 'md.source_documents.2025_form_502up.page_1.field_23', type='money')
    ev = [embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('4th Period')]
    if line_1 is None or line_11 is None:
        return no_value(evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('4th Period')])
    if line_1 <= 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('4th Period')])
    rate = line_11 / line_1
    if rate < 0:
        return value(0, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('4th Period')])
    return value(rate, evidence=[embedded('12.Divide earnings per period on Line 11 by\nthe amount on Line 1 to\ndetermine the percent per period.\nIf less than zero, enter zero. .........12.'), embedded('4th Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_28', type='money', mode='calculated', provides='md.form502up.payments_required_period_1')
def page_1_payments_required_period_1(context):
    line_10 = field(context, 'md.source_documents.2025_form_502up.page_1.field_19', type='money')
    line_12 = field(context, 'md.source_documents.2025_form_502up.page_1.field_25', type='rate')
    ev = [embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('1st Period')]
    if line_10 is None or line_12 is None:
        return no_value(evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('1st Period')])
    return value(round_dollars(line_10 * line_12), evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('1st Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_29', type='money', mode='calculated', provides='md.form502up.payments_required_period_2')
def page_1_payments_required_period_2(context):
    line_10 = field(context, 'md.source_documents.2025_form_502up.page_1.field_19', type='money')
    line_12 = field(context, 'md.source_documents.2025_form_502up.page_1.field_26', type='rate')
    ev = [embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('2nd Period')]
    if line_10 is None or line_12 is None:
        return no_value(evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('2nd Period')])
    return value(round_dollars(line_10 * line_12), evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('2nd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_30', type='money', mode='calculated', provides='md.form502up.payments_required_period_3')
def page_1_payments_required_period_3(context):
    line_10 = field(context, 'md.source_documents.2025_form_502up.page_1.field_19', type='money')
    line_12 = field(context, 'md.source_documents.2025_form_502up.page_1.field_24', type='rate')
    ev = [embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('3rd Period')]
    if line_10 is None or line_12 is None:
        return no_value(evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('3rd Period')])
    return value(round_dollars(line_10 * line_12), evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('3rd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_31', type='money', mode='calculated', provides='md.form502up.payments_required_period_4')
def page_1_payments_required_period_4(context):
    line_10 = field(context, 'md.source_documents.2025_form_502up.page_1.field_19', type='money')
    line_12 = field(context, 'md.source_documents.2025_form_502up.page_1.field_27', type='rate')
    c1 = semantic_value(context, 'code_number_1', type='text')
    c2 = semantic_value(context, 'code_number_2', type='text')
    c3 = semantic_value(context, 'code_number_3', type='text')
    if c1 == '300' or c2 == '300' or c3 == '300':
        farmer_ev = [instruction('md.source_documents.2025_form_502up.section_0004', 'Enter the amount from Line 10 on Line 13, column\n4 and complete the rest of the form. Only column 4 will have entries.')]
        if line_10 is None:
            return no_value(evidence=[instruction('md.source_documents.2025_form_502up.section_0004', 'Enter the amount from Line 10 on Line 13, column\n4 and complete the rest of the form. Only column 4 will have entries.')])
        return value(line_10, evidence=[instruction('md.source_documents.2025_form_502up.section_0004', 'Enter the amount from Line 10 on Line 13, column\n4 and complete the rest of the form. Only column 4 will have entries.')])
    ev = [embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('4th Period')]
    if line_10 is None or line_12 is None:
        return no_value(evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('4th Period')])
    return value(round_dollars(line_10 * line_12), evidence=[embedded('13.Payments required. Multiply the amount'), embedded('on Line 10 by the percent on Line 12 for'), embedded('each period.'), embedded('4th Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_32', type='money', mode='calculated')
def page_1_estimated_tax_paid_period_1(context):
    ev = [embedded('14.Estimated tax paid and tax withheld'), embedded('per period (See Instructions.)'), embedded('1st Period')]
    amount = fact(context, 'md.form502up.estimated_tax_paid_and_withheld.period_1', type='money', label='Estimated tax paid and tax withheld per period - 1st Period', description='Estimated tax paid and tax withheld per period (See Instructions.) - 1st Period')
    if amount is not None:
        return value(amount, evidence=ev)
    wh_d = fact(context, 'total_maryland_and_local_tax_withheld.dollars', type='whole_number', label='Total Maryland and local tax withheld (dollars)')
    wh_c = fact(context, 'total_maryland_and_local_tax_withheld.cents', type='whole_number', label='Total Maryland and local tax withheld (cents)')
    est_502 = fact(context, 'estimated_tax_payments_and_extension_payments.dollars', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (dollars)')
    wh_505 = fact(context, 'total_maryland_tax_withheld.dollars', type='money', label='Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).')
    est_505 = fact(context, 'estimated_tax_payments_and_credits.dollars', type='whole_number', label='2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request')
    paid = (
        (dollars(wh_d) if wh_d is not None else dollars(0))
        + (cents(wh_c) if wh_c is not None else dollars(0))
        + (est_502 if est_502 is not None else dollars(0))
        + (wh_505 if wh_505 is not None else dollars(0))
        + (dollars(est_505) if est_505 is not None else dollars(0))
    )
    if paid > dollars(0):
        return value(round_cents(paid * 0.25), evidence=ev)
    return no_value(evidence=ev)

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_33', type='money', mode='calculated')
def page_1_estimated_tax_paid_period_2(context):
    ev = [embedded('14.Estimated tax paid and tax withheld'), embedded('per period (See Instructions.)'), embedded('2nd Period')]
    amount = fact(context, 'md.form502up.estimated_tax_paid_and_withheld.period_2', type='money', label='Estimated tax paid and tax withheld per period - 2nd Period', description='Estimated tax paid and tax withheld per period (See Instructions.) - 2nd Period')
    if amount is not None:
        return value(amount, evidence=ev)
    wh_d = fact(context, 'total_maryland_and_local_tax_withheld.dollars', type='whole_number', label='Total Maryland and local tax withheld (dollars)')
    wh_c = fact(context, 'total_maryland_and_local_tax_withheld.cents', type='whole_number', label='Total Maryland and local tax withheld (cents)')
    est_502 = fact(context, 'estimated_tax_payments_and_extension_payments.dollars', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (dollars)')
    wh_505 = fact(context, 'total_maryland_tax_withheld.dollars', type='money', label='Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).')
    est_505 = fact(context, 'estimated_tax_payments_and_credits.dollars', type='whole_number', label='2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request')
    paid = (
        (dollars(wh_d) if wh_d is not None else dollars(0))
        + (cents(wh_c) if wh_c is not None else dollars(0))
        + (est_502 if est_502 is not None else dollars(0))
        + (wh_505 if wh_505 is not None else dollars(0))
        + (dollars(est_505) if est_505 is not None else dollars(0))
    )
    if paid > dollars(0):
        return value(round_cents(paid * 0.50), evidence=ev)
    return no_value(evidence=ev)

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_34', type='money', mode='calculated')
def page_1_estimated_tax_paid_period_3(context):
    ev = [embedded('14.Estimated tax paid and tax withheld'), embedded('per period (See Instructions.)'), embedded('3rd Period')]
    amount = fact(context, 'md.form502up.estimated_tax_paid_and_withheld.period_3', type='money', label='Estimated tax paid and tax withheld per period - 3rd Period', description='Estimated tax paid and tax withheld per period (See Instructions.) - 3rd Period')
    if amount is not None:
        return value(amount, evidence=ev)
    wh_d = fact(context, 'total_maryland_and_local_tax_withheld.dollars', type='whole_number', label='Total Maryland and local tax withheld (dollars)')
    wh_c = fact(context, 'total_maryland_and_local_tax_withheld.cents', type='whole_number', label='Total Maryland and local tax withheld (cents)')
    est_502 = fact(context, 'estimated_tax_payments_and_extension_payments.dollars', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (dollars)')
    wh_505 = fact(context, 'total_maryland_tax_withheld.dollars', type='money', label='Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).')
    est_505 = fact(context, 'estimated_tax_payments_and_credits.dollars', type='whole_number', label='2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request')
    paid = (
        (dollars(wh_d) if wh_d is not None else dollars(0))
        + (cents(wh_c) if wh_c is not None else dollars(0))
        + (est_502 if est_502 is not None else dollars(0))
        + (wh_505 if wh_505 is not None else dollars(0))
        + (dollars(est_505) if est_505 is not None else dollars(0))
    )
    if paid > dollars(0):
        return value(round_cents(paid * 0.75), evidence=ev)
    return no_value(evidence=ev)

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_35', type='money', mode='calculated')
def page_1_estimated_tax_paid_period_4(context):
    ev = [embedded('14.Estimated tax paid and tax withheld'), embedded('per period (See Instructions.)'), embedded('4th Period')]
    amount = fact(context, 'md.form502up.estimated_tax_paid_and_withheld.period_4', type='money', label='Estimated tax paid and tax withheld per period - 4th Period', description='Estimated tax paid and tax withheld per period (See Instructions.) - 4th Period')
    if amount is not None:
        return value(amount, evidence=ev)
    wh_d = fact(context, 'total_maryland_and_local_tax_withheld.dollars', type='whole_number', label='Total Maryland and local tax withheld (dollars)')
    wh_c = fact(context, 'total_maryland_and_local_tax_withheld.cents', type='whole_number', label='Total Maryland and local tax withheld (cents)')
    est_502 = fact(context, 'estimated_tax_payments_and_extension_payments.dollars', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (dollars)')
    wh_505 = fact(context, 'total_maryland_tax_withheld.dollars', type='money', label='Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).')
    est_505 = fact(context, 'estimated_tax_payments_and_credits.dollars', type='whole_number', label='2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request')
    paid = (
        (dollars(wh_d) if wh_d is not None else dollars(0))
        + (cents(wh_c) if wh_c is not None else dollars(0))
        + (est_502 if est_502 is not None else dollars(0))
        + (wh_505 if wh_505 is not None else dollars(0))
        + (dollars(est_505) if est_505 is not None else dollars(0))
    )
    if paid > dollars(0):
        return value(paid, evidence=ev)
    return no_value(evidence=ev)

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_36', type='money', mode='calculated', provides='md.form502up.underpayment_per_period_1')
def page_1_underpayment_period_1(context):
    line_13 = field(context, 'md.source_documents.2025_form_502up.page_1.field_28', type='money')
    line_14 = field(context, 'md.source_documents.2025_form_502up.page_1.field_32', type='money', blank='zero')
    ev = [embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('1st Period')]
    if line_13 is None:
        return no_value(evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('1st Period')])
    diff = line_13 - line_14
    if diff < dollars(0):
        return value(dollars(0), evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('1st Period')])
    return value(diff, evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('1st Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_37', type='money', mode='calculated', provides='md.form502up.underpayment_per_period_2')
def page_1_underpayment_period_2(context):
    line_13 = field(context, 'md.source_documents.2025_form_502up.page_1.field_29', type='money')
    line_14 = field(context, 'md.source_documents.2025_form_502up.page_1.field_33', type='money', blank='zero')
    ev = [embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('2nd Period')]
    if line_13 is None:
        return no_value(evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('2nd Period')])
    diff = line_13 - line_14
    if diff < dollars(0):
        return value(dollars(0), evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('2nd Period')])
    return value(diff, evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('2nd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_38', type='money', mode='calculated', provides='md.form502up.underpayment_per_period_3')
def page_1_underpayment_period_3(context):
    line_13 = field(context, 'md.source_documents.2025_form_502up.page_1.field_30', type='money')
    line_14 = field(context, 'md.source_documents.2025_form_502up.page_1.field_34', type='money', blank='zero')
    ev = [embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('3rd Period')]
    if line_13 is None:
        return no_value(evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('3rd Period')])
    diff = line_13 - line_14
    if diff < dollars(0):
        return value(dollars(0), evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('3rd Period')])
    return value(diff, evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('3rd Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_39', type='money', mode='calculated', provides='md.form502up.underpayment_per_period_4')
def page_1_underpayment_period_4(context):
    line_13 = field(context, 'md.source_documents.2025_form_502up.page_1.field_31', type='money')
    line_14 = field(context, 'md.source_documents.2025_form_502up.page_1.field_35', type='money', blank='zero')
    ev = [embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('4th Period')]
    if line_13 is None:
        return no_value(evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('4th Period')])
    diff = line_13 - line_14
    if diff < dollars(0):
        return value(dollars(0), evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('4th Period')])
    return value(diff, evidence=[embedded('15.Underpayment per period (subtract Line 14'), embedded('from Line 13). If less than zero, enter zero.'), embedded('4th Period')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_40', type='money', mode='calculated', provides='md.form502up.interest_per_period_1')
def page_1_interest_period_1(context):
    line_15 = field(context, 'md.source_documents.2025_form_502up.page_1.field_36', type='money')
    ev = [embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0192'), embedded('1st Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')]
    if line_15 is None:
        return no_value(evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0192'), embedded('1st Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])
    return value(round_dollars(line_15 * 0.0192), evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0192'), embedded('1st Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_41', type='money', mode='calculated', provides='md.form502up.interest_per_period_2')
def page_1_interest_period_2(context):
    line_15 = field(context, 'md.source_documents.2025_form_502up.page_1.field_37', type='money')
    ev = [embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0289'), embedded('2nd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')]
    if line_15 is None:
        return no_value(evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0289'), embedded('2nd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])
    return value(round_dollars(line_15 * 0.0289), evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0289'), embedded('2nd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_42', type='money', mode='calculated', provides='md.form502up.interest_per_period_3')
def page_1_interest_period_3(context):
    line_15 = field(context, 'md.source_documents.2025_form_502up.page_1.field_38', type='money')
    ev = [embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0381'), embedded('3rd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')]
    if line_15 is None:
        return no_value(evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0381'), embedded('3rd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])
    return value(round_dollars(line_15 * 0.0381), evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0381'), embedded('3rd Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_43', type='money', mode='calculated', provides='md.form502up.interest_per_period_4')
def page_1_interest_period_4(context):
    line_15 = field(context, 'md.source_documents.2025_form_502up.page_1.field_39', type='money')
    ev = [embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0266'), embedded('4th Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')]
    if line_15 is None:
        return no_value(evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0266'), embedded('4th Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])
    return value(round_dollars(line_15 * 0.0266), evidence=[embedded('Multiply underpayment on Line 15 by the'), embedded('factor on Line 16 for each period'), embedded('0.0266'), embedded('4th Period'), instruction('md.source_documents.2025_form_502up.section_0003', 'Using the factors on Line 16 or the adjusted factor described\nabove, determine the amount of interest due for each quarter\nand enter the amounts in the appropriate columns.')])

@field_rule(target='md.source_documents.2025_form_502up.page_1.field_44', type='money', mode='calculated', provides='md.form502up.total_interest')
def page_1_total_interest(context):
    ev = [embedded('18.Interest. Add amounts on Line 17. Place'), instruction('md.source_documents.2025_form_502up.section_0003', 'Add all interest amounts in columns 1 through 4 on Line 17.\nEnter the total interest on the appropriate line of your tax return.')]
    # Exception A: Tax liability (Line 2 - Lines 3 & 4) minus total withholding <= $500 -> exempt ($0)
    tax_l2 = field(context, 'md.source_documents.2025_form_502up.page_1.field_10', type='money')
    if tax_l2 is not None:
        eic_l3 = field(context, 'md.source_documents.2025_form_502up.page_1.field_11', type='money', blank='zero')
        ref_l4 = field(context, 'md.source_documents.2025_form_502up.page_1.field_12', type='money', blank='zero')
        p4_paid = field(context, 'md.source_documents.2025_form_502up.page_1.field_35', type='money', blank='zero')
        if (tax_l2 - eic_l3 - ref_l4 - p4_paid) <= dollars(500):
            return value(dollars(0), evidence=ev)
    p1 = field(context, 'md.source_documents.2025_form_502up.page_1.field_40', type='money')
    p2 = field(context, 'md.source_documents.2025_form_502up.page_1.field_41', type='money')
    p3 = field(context, 'md.source_documents.2025_form_502up.page_1.field_42', type='money')
    p4 = field(context, 'md.source_documents.2025_form_502up.page_1.field_43', type='money')
    if tax_l2 is None and p1 is None and p2 is None and p3 is None and p4 is None:
        return no_value(evidence=ev)
    return value(
        (p1 or dollars(0)) + (p2 or dollars(0)) + (p3 or dollars(0)) + (p4 or dollars(0)),
        evidence=ev,
    )
