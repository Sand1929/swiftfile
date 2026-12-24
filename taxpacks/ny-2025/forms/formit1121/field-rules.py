@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def name_as_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def identifying_number_as_shown_on_return(context):
    id_number = fact(
        context,
        "taxpayer_identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(
        id_number,
        evidence=[embedded("Identifying number as shown on return")],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def jurisdiction_name(context):
    name = fact(
        context,
        "jurisdiction_name",
        type="text",
        label="Name of state, local government, or District of Columbia",
        description="Enter the name of the state, local government (including state in which located), or District of Columbia to which tax on the ordinary income part of lump-sum distributions was payable",
    )
    return value(
        name,
        evidence=[
            embedded(
                "1 Enter the name of the state, local government (including state in"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_4",
    type="money",
    mode="calculated",
    provides="tax_imposed_by_jurisdiction",
)
def tax_imposed_by_jurisdiction(context):
    fed_form_4972_line_8 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_5",
        type="money",
    )
    total_income = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_6",
        type="money",
    )
    total_tax = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_7",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0002",
        "If the ordinary income part of a lump-sum distribution is not subject to a separate tax by the above jurisdiction but is included as\n  income under an income tax imposed by the above jurisdiction, determine the amount to be entered above using the following formula:",
    )
    if fed_form_4972_line_8 is None or total_income is None or total_tax is None:
        return no_value(evidence=[source])
    if total_income <= dollars(0):
        return no_value(evidence=[source])
    amount = round_dollars((fed_form_4972_line_8 / total_income) * total_tax)
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_5",
    type="money",
    mode="user_entry",
)
def formula_fed_form_4972_line_8_subject_to_tax(context):
    amount = fact(
        context,
        "formula_fed_form_4972_line_8_subject_to_tax",
        type="money",
        label="Amount from federal Form 4972, line 8 subject to tax by jurisdiction",
        description="Amount from federal Form 4972, line 8 that is subject to tax by the above jurisdiction",
    )
    return value(amount, evidence=[embedded("Amount from federal")])

@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_6",
    type="money",
    mode="user_entry",
)
def formula_total_income_subject_to_tax_by_jurisdiction(context):
    amount = fact(
        context,
        "formula_total_income_subject_to_tax_by_jurisdiction",
        type="money",
        label="Total income subject to tax by the above jurisdiction",
        description="Total income subject to tax by the above jurisdiction",
    )
    return value(amount, evidence=[embedded("Total income subject to tax")])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def formula_total_tax_payable_to_jurisdiction(context):
    amount = fact(
        context,
        "formula_total_tax_payable_to_jurisdiction",
        type="money",
        label="Total tax payable to the above jurisdiction (after any credits, exclusive of prepayments)",
        description="Total tax payable to the above jurisdiction (after any credits, exclusive of prepayments)",
    )
    return value(amount, evidence=[embedded("Total tax payable")])

@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def it230_line_3_subject_to_tax_both_nys_and_other(context):
    amount = fact(
        context,
        "it230_line_3_subject_to_tax_both_nys_and_other",
        type="money",
        label="Amount from Form IT-230, line 3 that is subject to tax by both New York State and the other taxing jurisdiction",
        description="Amount from Form IT-230, line 3 that is subject to tax by both New York State and the other taxing jurisdiction",
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0002",
                "(a) Amount from Form\u202fIT-230,\nline 3 that is subject to tax\nby both New York State and\nthe other taxing jurisdiction",
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_9",
    type="money",
    mode="copied",
)
def it230_line_3(context):
    amount = semantic_value(
        context,
        "amount_from_federal_form_4972_part_iii_line_8",
        type="money",
    )
    if amount is None:
        amount = fact(
            context,
            "it230_line_3",
            type="money",
            label="Amount from Form IT-230, line 3",
            description="Amount from Form IT-230, line 3",
        )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0002",
                "Amount from Form\u202fIT-230,\n$\n.00\nline 3",
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_10",
    type="money",
    mode="copied",
)
def tax_on_lump_sum_distribution_ten_year_option_nys(context):
    amount = semantic_value(
        context,
        "tax_on_lump_sum_distribution_ten_year_option_nys",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0002",
        "New York State\namount from\n$\n.00\n=\nForm\u202fIT-230,\nline 24",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_11",
    type="money",
    mode="calculated",
    provides="credit_allowable",
)
def credit_allowable(context):
    numerator = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_8",
        type="money",
    )
    denominator = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_9",
        type="money",
    )
    multiplier = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_10",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0002",
        "3 The credit against New York State separate tax on lump-sum distributions may not exceed:",
    )
    if numerator is None or denominator is None or multiplier is None:
        return no_value(evidence=[source])
    if denominator <= dollars(0):
        return no_value(evidence=[source])
    amount = round_dollars((numerator / denominator) * multiplier)
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_1.field_12",
    type="money",
    mode="calculated",
    provides="resident_credit_claimed",
)
def resident_credit_claimed(context):
    line_2 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_4",
        type="money",
    )
    line_3 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_1.field_11",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0002",
        "Enter amount from line 2 or line 3, whichever is less",
    )
    if line_2 is None or line_3 is None:
        return no_value(evidence=[source])
    amount = min(line_2, line_3)
    return value(amount, evidence=[source])

@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def canadian_province_name(context):
    name = fact(
        context,
        "canadian_province_name",
        type="text",
        label="Name of Canadian province",
        description="Enter the name of the province of Canada where tax was paid:",
    )
    return value(
        name,
        evidence=[
            embedded("5 Enter the name of the province of Canada where tax was paid:")
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_2",
    type="money",
    mode="calculated",
    provides="tax_imposed_by_canadian_province",
)
def tax_imposed_by_canadian_province(context):
    fed_form_4972_line_8 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_3",
        type="money",
    )
    total_income = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_4",
        type="money",
    )
    total_tax = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_5",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0003",
        "If the ordinary income part of a lump-sum distribution is not subject to a separate tax by a Canadian province\nbut is included as income under an income tax imposed by the province, determine the amount to be entered\nabove using the following formula:",
    )
    if fed_form_4972_line_8 is None or total_income is None or total_tax is None:
        return no_value(evidence=[source])
    if total_income <= dollars(0):
        return no_value(evidence=[source])
    amount = round_dollars((fed_form_4972_line_8 / total_income) * total_tax)
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def formula_canadian_fed_form_4972_line_8_subject_to_tax(context):
    amount = fact(
        context,
        "formula_canadian_fed_form_4972_line_8_subject_to_tax",
        type="money",
        label="Amount from federal Form 4972, line 8 subject to tax by Canadian province",
        description="Amount from federal Form 4972, line 8 that is subject to tax by the above Canadian province",
    )
    return value(amount, evidence=[embedded("Amount from federal")])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def formula_canadian_total_income_subject_to_tax(context):
    amount = fact(
        context,
        "formula_canadian_total_income_subject_to_tax",
        type="money",
        label="Total income subject to tax by the above Canadian province",
        description="Total income subject to tax by the above Canadian province",
    )
    return value(amount, evidence=[embedded("Total income subject to tax by")])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def formula_canadian_total_tax_payable(context):
    amount = fact(
        context,
        "formula_canadian_total_tax_payable",
        type="money",
        label="Total tax payable to the above Canadian province (after any credits, exclusive of prepayments)",
        description="Total tax payable to the above Canadian province (after any credits, exclusive of prepayments)",
    )
    return value(amount, evidence=[embedded("Total tax payable to")])

@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def fed_form_1116_line_8_canadian_province(context):
    amount = fact(
        context,
        "fed_form_1116_line_8_canadian_province",
        type="money",
        label="Amount from federal Form 1116, Part II, line 8",
        description="Enter the amount from federal Form 1116, Part II, line 8, that pertains to the separate tax on lump-sum distributions paid to the above province",
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0003",
                "7 Enter the amount from federal Form\u202f1116, Part II, line 8, that pertains to the separate tax on lump-sum\n\u2003 distributions paid to the above province......................................................................................................... 7",
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="canadian_tax_not_claimed_federal_credit",
)
def canadian_tax_not_claimed_federal_credit(context):
    line_6 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0003",
        "8 Portion of the Canadian province’s separate tax on lump-sum distributions not claimed as a credit for\n\u2003 federal purposes (subtract line 7 from line 6)...................................................................................................... 8",
    )
    if line_6 is None:
        return no_value(evidence=[source])
    amount = line_6 - line_7
    return value(amount, evidence=[source])

@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def it230_line_3_subject_to_tax_both_nys_and_canadian_province(context):
    amount = fact(
        context,
        "it230_line_3_subject_to_tax_both_nys_and_canadian_province",
        type="money",
        label="Amount from Form IT-230, line 3 that is subject to tax by both New York State and the above Canadian province",
        description="Amount from Form IT-230, line 3 that is subject to tax by both New York State and the above Canadian province",
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0003",
                "(a) Amount from Form\u202fIT-230,\nline 3 that is subject to tax by\nboth New York State and the\nabove Canadian province",
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_9",
    type="money",
    mode="copied",
)
def canadian_credit_it230_line_3(context):
    amount = semantic_value(
        context,
        "amount_from_federal_form_4972_part_iii_line_8",
        type="money",
    )
    if amount is None:
        amount = fact(
            context,
            "canadian_credit_it230_line_3",
            type="money",
            label="Amount from Form IT-230, line 3",
            description="Amount from Form IT-230, line 3",
        )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0003",
                "Amount from Form\u202fIT-230, $\n.00\nline 3",
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_10",
    type="money",
    mode="copied",
)
def canadian_credit_it230_line_24(context):
    amount = semantic_value(
        context,
        "tax_on_lump_sum_distribution_ten_year_option_nys",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0003",
        "New York State\namount from\n$\n\nForm IT-230,\nline 24",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="canadian_credit_allowable",
)
def canadian_credit_allowable(context):
    numerator = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_8",
        type="money",
    )
    denominator = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_9",
        type="money",
    )
    multiplier = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_10",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0003",
        "9 The credit against New York State separate tax on lump-sum distributions may not exceed:",
    )
    if numerator is None or denominator is None or multiplier is None:
        return no_value(evidence=[source])
    if denominator <= dollars(0):
        return no_value(evidence=[source])
    amount = round_dollars((numerator / denominator) * multiplier)
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it112_1_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="canadian_resident_credit_claimed",
)
def canadian_resident_credit_claimed(context):
    line_8 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_7",
        type="money",
    )
    line_9 = field(
        context,
        "ny.source_documents.it112_1_2025_fill_in.page_2.field_11",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it112_1_2025_fill_in.section_0003",
        "Enter the amount from line 8 or line 9, whichever is less",
    )
    if line_8 is None or line_9 is None:
        return no_value(evidence=[source])
    amount = min(line_8, line_9)
    return value(amount, evidence=[source])
