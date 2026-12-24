@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context, "taxpayer_first_name", type="text", label="First Name"
    )
    if first_name is None:
        return no_value(evidence=[embedded("First Name")])
    return value(first_name, evidence=[embedded("First Name")])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    mi = fact(
        context, "taxpayer_middle_initial", type="text", label="MI"
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context, "taxpayer_last_name", type="text", label="Last Name"
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_4",
    type="money",
    mode="copied",
)
def taxable_net_income(context):
    net_income = semantic_value(
        context, "nonresident_taxable_net_income", type="money"
    )
    if net_income is None:
        net_income = semantic_value(
            context, "local_nonresident_taxable_net_income", type="money"
        )
    ev = embedded(
        "1. Enter Taxable net income from Form 505, Line 31 (or Form 515, Line 32)."
    )
    if net_income is None:
        return no_value(evidence=[ev])
    return value(net_income, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_5",
    type="money",
    mode="calculated",
    provides="tax_before_modifications",
)
def tax_before_modifications(context):
    ev = instruction(
        "md.source_documents.2025_form_505nr.section_0006",
        "Find the income range in the tax table that\n"
        "applies to the amount on Line 1 of Form 505NR.\n"
        "Find the Maryland tax corresponding to your\n"
        "income range. Enter the tax amount from the tax\n"
        "table. If your taxable income on Line 1 is $50,000\n"
        "or more, use the Maryland Tax Computation\n"
        "Worksheet schedules at the end of the tax table.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_4",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[ev])
    if line_1 <= dollars(0):
        return value(dollars(0), evidence=[ev])
    if line_1 < dollars(50000):
        tbl_tax = lookup(
            context,
            "md.form505.tax_table",
            keys=[line_1],
            type="money",
            column="tax",
        )
        if tbl_tax is None:
            return no_value(evidence=[ev])
        return value(tbl_tax, evidence=[ev])

    fs = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if fs is None:
        return no_value(evidence=[ev])
    lookup_income = dollars(50001) if line_1 < dollars(50001) else line_1
    sub_amt = lookup(
        context,
        "md.form505.tax_computation_worksheet",
        keys=[fs, lookup_income],
        type="money",
        column="subtraction_amount",
    )
    mul_rate = lookup(
        context,
        "md.form505.tax_computation_worksheet",
        keys=[fs, lookup_income],
        type="rate",
        column="multiplication_amount",
    )
    add_amt = lookup(
        context,
        "md.form505.tax_computation_worksheet",
        keys=[fs, lookup_income],
        type="money",
        column="addition_amount",
    )
    if sub_amt is None or mul_rate is None or add_amt is None:
        return no_value(evidence=[ev])
    tax = round_dollars((line_1 - sub_amt) * mul_rate + add_amt)
    return value(tax, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_6",
    type="money",
    mode="copied",
)
def federal_adjusted_gross_income_line_3(context):
    ev = embedded(
        "3. Enter your federal adjusted gross income from Form 505\n"
        "(or Form 515), Line 17 (Column 1)."
    )
    fagi = semantic_value(
        context, "adjusted_gross_income_federal", type="money"
    )
    if fagi is None:
        fagi = semantic_value(
            context, "adjusted_gross_income_federal_form_515", type="money"
        )
    if fagi is None:
        fagi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income",
            description="Federal adjusted gross income from Form 505 or Form 515, Line 17 (Column 1)",
        )
    if fagi is None:
        return no_value(evidence=[ev])
    return value(fagi, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_7",
    type="money",
    mode="user_entry",
)
def earned_income_line_3a(context):
    ev = embedded("3a. Earned Income (See instructions. ).")
    earned_inc = fact(
        context,
        "earned_income",
        type="money",
        label="Earned income",
        description="Earned income including wages, salaries, tips, professional fees, and taxable scholarships",
    )
    if earned_inc is None:
        return no_value(evidence=[ev])
    return value(earned_inc, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_8",
    type="money",
    mode="copied",
)
def fagi_plus_additions_line_4(context):
    ev = embedded(
        "4. Enter your federal adjusted gross income plus additions from Form 505 (or 515) Line 21."
    )
    amount = semantic_value(
        context, "total_federal_agi_and_maryland_additions", type="money"
    )
    if amount is None:
        amount = semantic_value(
            context, "form_515_total_federal_agi_and_maryland_additions", type="money"
        )
    if amount is None:
        amount = fact(
            context,
            "fagi_plus_additions",
            type="money",
            label="Federal adjusted gross income plus additions",
            description="Federal adjusted gross income plus additions from Form 505 (or 515) Line 21",
        )
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_9",
    type="money",
    mode="user_entry",
)
def taxable_military_income_nonresident_line_5(context):
    ev = embedded(
        "5. Enter the Taxable Military Income of a Nonresident from Line 22 of Form 505."
    )
    military_inc = fact(
        context,
        "taxable_military_income_nonresident",
        type="money",
        label="Taxable Military Income of Nonresident",
        description="Taxable military income of a nonresident from Line 22 of Form 505",
    )
    if military_inc is None:
        return no_value(evidence=[ev])
    return value(military_inc, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_10",
    type="money",
    mode="copied",
)
def subtractions_line_6a(context):
    ev = embedded(
        "6a. Enter your subtractions from Line 23 of Form 505 or Form 515."
    )
    subtractions_amt = semantic_value(
        context, "nonresident_total_subtractions", type="money"
    )
    if subtractions_amt is None:
        subtractions_amt = semantic_value(
            context, "total_subtractions_from_income", type="money"
        )
    if subtractions_amt is None:
        subtractions_amt = semantic_value(
            context, "subtractions.total_subtractions", type="money"
        )
    if subtractions_amt is None:
        subtractions_amt = fact(
            context,
            "subtractions",
            type="money",
            label="Subtractions from Line 23 of Form 505 or Form 515",
            description="Enter your subtractions from Line 23 of Form 505 or Form 515",
        )
    if subtractions_amt is None:
        return no_value(evidence=[ev])
    return value(subtractions_amt, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_11",
    type="money",
    mode="user_entry",
)
def non_maryland_income_line_6b(context):
    ev = embedded(
        "6b. Enter non-Maryland income from Form 505 (or 515) not included on Lines 5\n"
        "or 6a of this form (See instructions. )."
    )
    income = fact(
        context,
        "non_maryland_income",
        type="money",
        label="Non-Maryland income",
        description="Enter non-Maryland income from Form 505 (or 515) not included on Lines 5 or 6a of this form",
    )
    if income is None:
        income = semantic_value(
            context, "adjusted_gross_income_non_maryland", type="money"
        )
    if income is None:
        income = semantic_value(
            context, "adjusted_gross_income_non_maryland_form_515", type="money"
        )
    if income is None:
        return no_value(evidence=[ev])
    return value(income, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_12",
    type="money",
    mode="calculated",
    provides="non_maryland_income_and_subtractions_total",
)
def non_maryland_income_and_subtractions_total_line_7(context):
    ev = embedded("7. Add Lines 5 through 6b")
    line_5 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_6a = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_11",
        type="money",
        blank="zero",
    )
    total = line_5 + line_6a + line_6b
    return value(total, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_13",
    type="money",
    mode="calculated",
    provides="nonresident_maryland_adjusted_gross_income",
)
def maryland_adjusted_gross_income_line_8(context):
    ev = embedded(
        "8. Maryland Adjusted Gross Income. Subtract Line 7 from Line 4."
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_8",
        type="money",
    )
    line_7 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_12",
        type="money",
        blank="zero",
    )
    if line_4 is None:
        return no_value(evidence=[ev])
    return value(line_4 - line_7, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_14",
    type="text",
    mode="calculated",
    provides="maryland_income_factor_integer_part",
)
def maryland_income_factor_integer_part(context):
    ev = embedded(
        "9. Maryland Income Factor. Divide Line 8 by Line 3. The factor cannot exceed 1. 000000 and\n"
        "cannot be less than 0. If Line 8 is 0 or less, the factor is 0. If Line 8 is greater than 0 and\n"
        "Line 3 is 0 or less, the factor is 1. 000000"
    )
    c_10 = embedded("10. Deduction amount.")
    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_6",
        type="money",
    )
    if line_8 is None or line_3 is None:
        return no_value(evidence=[ev])
    if line_8 <= dollars(0):
        return value(text("0"), evidence=[ev])
    if line_3 <= dollars(0) or line_8 >= line_3:
        return value(text("1"), evidence=[ev])
    ten = 10
    scale = ten * ten * ten * ten * ten * ten
    scaled = round_rate((line_8 / line_3) * scale, 0)
    if scaled >= scale:
        return value(text("1"), evidence=[ev, c_10])
    return value(text("0"), evidence=[ev, c_10])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_15",
    type="text",
    mode="calculated",
    provides="maryland_income_factor_decimal_part",
)
def maryland_income_factor_decimal_part(context):
    ev = embedded(
        "9. Maryland Income Factor. Divide Line 8 by Line 3. The factor cannot exceed 1. 000000 and\n"
        "cannot be less than 0. If Line 8 is 0 or less, the factor is 0. If Line 8 is greater than 0 and\n"
        "Line 3 is 0 or less, the factor is 1. 000000"
    )
    c_10 = embedded("10. Deduction amount.")
    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_6",
        type="money",
    )
    if line_8 is None or line_3 is None:
        return no_value(evidence=[ev])
    if line_8 <= dollars(0) or line_3 <= dollars(0) or line_8 >= line_3:
        return value(text("000000"), evidence=[ev])
    ten = 10
    scale = ten * ten * ten * ten * ten * ten
    scaled = round_rate((line_8 / line_3) * scale, 0)
    if scaled >= scale:
        return value(text("000000"), evidence=[ev, c_10])
    dec_val = whole_number(scaled)
    d1 = digit(dec_val, 1, 6)
    d2 = digit(dec_val, 2, 6)
    d3 = digit(dec_val, 3, 6)
    d4 = digit(dec_val, 4, 6)
    d5 = digit(dec_val, 5, 6)
    d6 = digit(dec_val, 6, 6)
    return value(text(d1 + d2 + d3 + d4 + d5 + d6), evidence=[ev, c_10])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_16",
    type="money",
    mode="calculated",
    provides="apportioned_standard_deduction_amount",
)
def apportioned_standard_deduction_amount_line_10a(context):
    ev = instruction(
        "md.source_documents.2025_form_505nr.section_0007",
        "Line 10a. If you are using the standard deduction, multiply the\n\n"
        "standard deduction on Form 505, Line 26a, by the\n"
        "Maryland Income Factor (Line 9) and enter on Line 10a.",
    )
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "itemized": "Itemized deductions",
            "standard": "Standard deduction",
        },
    )
    if method == "itemized":
        return no_value(evidence=[ev])

    std_ded = semantic_value(
        context, "standard_deduction_amount", type="money"
    )
    if std_ded is None:
        std_ded = semantic_value(
            context, "nonresident_deduction_amount", type="money"
        )
    if std_ded is None:
        return no_value(evidence=[ev])

    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_6",
        type="money",
    )
    if line_8 is None or line_3 is None:
        return no_value(evidence=[ev])

    if line_8 <= dollars(0):
        factor = 0
    elif line_3 <= dollars(0) or line_8 >= line_3:
        factor = 1
    else:
        factor = round_rate(line_8 / line_3, 6)

    apportioned = round_dollars(std_ded * factor)
    return value(apportioned, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_17",
    type="money",
    mode="calculated",
    provides="itemized_deductions_amount",
)
def itemized_deductions_amount_line_10b(context):
    ev = instruction(
        "md.source_documents.2025_form_505nr.section_0009",
        "Line 10b. If you are itemizing your deductions, multiply the\n\n"
        "deduction on Form 505, Line 26e by the Maryland\n"
        "Income Factor (Line 9) and enter on Line 10b.",
    )
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "itemized": "Itemized deductions",
            "standard": "Standard deduction",
        },
    )
    if method == "standard":
        return no_value(evidence=[ev])

    itemized_ded = semantic_value(
        context, "net_itemized_deductions", type="money"
    )
    if itemized_ded is None:
        itemized_ded = semantic_value(
            context, "nonresident_deduction_amount", type="money"
        )
    if itemized_ded is None:
        return no_value(evidence=[ev])

    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_6",
        type="money",
    )
    if line_8 is None or line_3 is None:
        return no_value(evidence=[ev])

    if line_8 <= dollars(0):
        factor = 0
    elif line_3 <= dollars(0) or line_8 >= line_3:
        factor = 1
    else:
        factor = round_rate(line_8 / line_3, 6)

    apportioned = round_dollars(itemized_ded * factor)
    return value(apportioned, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_18",
    type="money",
    mode="calculated",
    provides="maryland_net_income",
)
def maryland_net_income_line_11(context):
    ev = instruction(
        "md.source_documents.2025_form_505nr.section_0011",
        "Line 11.\n"
        "If you are using the standard deduction, subtract\n"
        "Line 10a from Line 8. If you are using itemized\n"
        "deductions, subtract Line 10b from Line 8.",
    )
    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[ev])

    line_10a = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_16",
        type="money",
    )
    line_10b = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_17",
        type="money",
    )
    if line_10a is not None:
        deduction = line_10a
    elif line_10b is not None:
        deduction = line_10b
    else:
        deduction = dollars(0)

    return value(line_8 - deduction, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_19",
    type="money",
    mode="calculated",
    provides="maryland_exemption_amount",
)
def exemption_amount_line_12(context):
    ev = embedded(
        "12. Exemption amount. Multiply the total exemption amount on Form 505, Line 28\n"
        "(or Form 515, Line 29) by Line 9. . . . . . . . . . . . . . . . . . . . . . . . 12."
    )
    instr = instruction(
        "md.source_documents.2025_form_505nr.section_0013",
        "Line 12.\n"
        "Multiply the total exemption amount on Form 505\n"
        "or Form 515, Line 29 by the factor on Line 9.",
    )
    total_exemption = semantic_value(
        context, "total_exemption_amount", type="money"
    )
    if total_exemption is None:
        total_exemption = semantic_value(
            context, "total_allowable_exemption_amount", type="money"
        )
    if total_exemption is None:
        return no_value(evidence=[ev, instr])

    line_8 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_13",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_6",
        type="money",
    )
    if line_8 is None or line_3 is None:
        return no_value(evidence=[ev, instr])

    if line_8 <= dollars(0):
        factor = 0
    elif line_3 <= dollars(0) or line_8 >= line_3:
        factor = 1
    else:
        factor = round_rate(line_8 / line_3, 6)

    apportioned = round_dollars(total_exemption * factor)
    return value(apportioned, evidence=[ev, instr])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_20",
    type="money",
    mode="calculated",
    provides="maryland_taxable_net_income",
)
def maryland_taxable_net_income_line_13(context):
    ev = embedded(
        "13. Maryland Taxable Net Income (Subtract Line 12 from Line 11. ). . . . . . . . . . . . . 13."
    )
    instr = instruction(
        "md.source_documents.2025_form_505nr.section_0015",
        "Line 13.\n"
        "Subtract Line 12 from Line 11. This is your\n"
        "Maryland taxable net income.",
    )
    line_11 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_18",
        type="money",
    )
    line_12 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_19",
        type="money",
        blank="zero",
    )
    if line_11 is None:
        return no_value(evidence=[ev, instr])
    return value(max(dollars(0), line_11 - line_12), evidence=[ev, instr])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_21",
    type="money",
    mode="copied",
)
def tax_amount_line_14(context):
    ev = embedded(
        "14. Enter the tax amount from Line 2 of this form. . . . . . . . . . . . . . 14."
    )
    instr = instruction(
        "md.source_documents.2025_form_505nr.section_0017",
        "Line 14.\nEnter the tax from Line 2 of this form.",
    )
    tax = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_5",
        type="money",
    )
    if tax is None:
        return no_value(evidence=[ev, instr])
    return value(tax, evidence=[ev, instr])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_22",
    type="text",
    mode="calculated",
    provides="maryland_nonresident_factor_integer_part",
)
def maryland_nonresident_factor_integer_part_line_15(context):
    ev = embedded(
        "15. Maryland Nonresident factor: Divide the amount on Line 13 on this form by Line 1.\n"
        "If more than 1. 000000, enter 1. 000000. If 0 or less, the factor is 0. . . . . . . . . . . 15."
    )
    c_10 = embedded("10. Deduction amount.")
    line_13 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_20",
        type="money",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_4",
        type="money",
    )
    if line_13 is None or line_1 is None:
        return no_value(evidence=[ev])
    if line_13 <= dollars(0) or line_1 <= dollars(0):
        return value(text("0"), evidence=[ev])
    if line_13 >= line_1:
        return value(text("1"), evidence=[ev])
    ten = 10
    scale = ten * ten * ten * ten * ten * ten
    scaled = round_rate((line_13 / line_1) * scale, 0)
    if scaled >= scale:
        return value(text("1"), evidence=[ev, c_10])
    return value(text("0"), evidence=[ev, c_10])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_23",
    type="text",
    mode="calculated",
    provides="maryland_nonresident_factor_decimal_part",
)
def maryland_nonresident_factor_decimal_part_line_15(context):
    ev = embedded(
        "15. Maryland Nonresident factor: Divide the amount on Line 13 on this form by Line 1.\n"
        "If more than 1. 000000, enter 1. 000000. If 0 or less, the factor is 0. . . . . . . . . . . 15."
    )
    c_10 = embedded("10. Deduction amount.")
    line_13 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_20",
        type="money",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_4",
        type="money",
    )
    if line_13 is None or line_1 is None:
        return no_value(evidence=[ev])
    if line_13 <= dollars(0) or line_1 <= dollars(0) or line_13 >= line_1:
        return value(text("000000"), evidence=[ev])
    ten = 10
    scale = ten * ten * ten * ten * ten * ten
    scaled = round_rate((line_13 / line_1) * scale, 0)
    if scaled >= scale:
        return value(text("000000"), evidence=[ev, c_10])
    dec_val = whole_number(scaled)
    d1 = digit(dec_val, 1, 6)
    d2 = digit(dec_val, 2, 6)
    d3 = digit(dec_val, 3, 6)
    d4 = digit(dec_val, 4, 6)
    d5 = digit(dec_val, 5, 6)
    d6 = digit(dec_val, 6, 6)
    return value(text(d1 + d2 + d3 + d4 + d5 + d6), evidence=[ev, c_10])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_24",
    type="money",
    mode="calculated",
    provides="maryland_nonresident_tax",
)
def maryland_nonresident_tax_line_16(context):
    ev = embedded(
        "16. Maryland Tax. Multiply Line 14 by Line 15. Enter this amount on Form 505, Line 32a\n"
        "(Form 515, Line 33). . . . . . . . . . . . . . . . . . . . . . . 16."
    )
    instr = instruction(
        "md.source_documents.2025_form_505nr.section_0021",
        "Multiply Line 14 by Line 15 to arrive at your\n"
        "Maryland tax. Enter this amount on Line 16 and\n"
        "on Form 505, Line 32a or Form 515, Line 33.",
    )
    line_14 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_21",
        type="money",
    )
    line_13 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_20",
        type="money",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_4",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[ev, instr])
    if line_14 == dollars(0):
        return value(dollars(0), evidence=[ev, instr])
    if line_13 is None or line_1 is None:
        return no_value(evidence=[ev, instr])

    if line_13 <= dollars(0) or line_1 <= dollars(0):
        factor = 0
    elif line_13 >= line_1:
        factor = 1
    else:
        factor = round_rate(line_13 / line_1, 6)

    tax = round_dollars(line_14 * factor)
    return value(tax, evidence=[ev, instr])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_25",
    type="money",
    mode="calculated",
    provides="local_income_tax",
)
def local_income_tax_line_18(context):
    ev = embedded(
        "18. Local Income Tax. Multiply Line 13 of this form by the local rate of the Maryland county\n"
        "(or Baltimore City) where you are employed. Enter this amount on Form 515, Line 39.\n"
        "If Line 13 is 0 or less, enter 0 . . . . . . . . . . . . . . . . . . 18."
    )
    line_13 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_20",
        type="money",
    )
    if line_13 is None:
        return no_value(evidence=[ev])

    rate = semantic_value(context, "form_515_local_tax_rate", type="rate")
    if rate is None:
        rate = semantic_value(context, "local_tax_rate", type="rate")
    if rate is None:
        rate = fact(
            context,
            "local_tax_rate",
            type="rate",
            label="Local tax rate",
            description="Local income tax rate of the Maryland county or Baltimore City where you are employed",
        )
    if rate is None:
        return no_value(evidence=[ev])

    if line_13 <= dollars(0):
        return value(dollars(0), evidence=[ev])

    return value(round_dollars(line_13 * rate), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_26",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number",
        description="Taxpayer Identification Number / Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_27",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(first_name, evidence=[embedded("Spouse's First Name")])


@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_28",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
        description="Spouse's middle initial",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(
    target="md.source_documents.2025_form_505nr.page_1.field_29",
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
    target="md.source_documents.2025_form_505nr.page_1.field_30",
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
    target="md.source_documents.2025_form_505nr.page_1.field_31",
    type="money",
    mode="calculated",
    provides="special_nonresident_tax",
)
def special_nonresident_tax_line_17(context):
    ev = embedded(
        "17. Special nonresident tax. Multiply Line 13 of this form by 0. 0225. Enter this amount\n"
        "on Form 505, Line 32b. If Line 13 is 0 or less, enter 0. . . . . . . . . . . . . . . . 17."
    )
    instr = instruction(
        "md.source_documents.2025_form_505nr.section_0023",
        "Multiply Line 13 by 0. 0225. Enter this amount on\n"
        "Line 17 and on Form 505, Line 32b. If Line 13 is\n"
        "0 or less, enter 0.",
    )
    line_13 = field(
        context,
        "md.source_documents.2025_form_505nr.page_1.field_20",
        type="money",
    )
    if line_13 is None:
        return no_value(evidence=[ev, instr])
    if line_13 <= dollars(0):
        return value(dollars(0), evidence=[ev, instr])
    return value(round_dollars(line_13 * 0.0225), evidence=[ev, instr])
