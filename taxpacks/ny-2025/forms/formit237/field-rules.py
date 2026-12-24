@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_field(context):
    val = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    if val is None:
        return no_value(evidence=[embedded("Your name as shown on return")])
    return value(val, evidence=[embedded("Your name as shown on return")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn_field(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def spouse_name_field(context):
    val = fact(context, "spouse_name", type="text", label="Spouse’s name as shown on income tax return, if applicable")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s name")])
    return value(val, evidence=[embedded("Spouse’s name")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def spouse_ssn_field(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s Social Security number")])
    return value(val, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def schedule_a_property_1_address(context):
    val = fact(
        context,
        "property_address.property_1",
        type="text",
        label="Schedule A – Property information A – Address of property (street, city, state, ZIP) 1",
    )
    if val is None:
        return no_value(evidence=[embedded("A – Address of property")])
    return value(val, evidence=[embedded("A – Address of property")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def schedule_a_property_1_project_number(context):
    val = fact(
        context,
        "project_number.property_1",
        type="text",
        label="Schedule A – Property information B – Project number 1",
    )
    if val is None:
        return no_value(evidence=[embedded("B – Project number")])
    return value(val, evidence=[embedded("B – Project number")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_7", type="date", mode="user_entry")
def schedule_a_property_1_date(context):
    val = fact(
        context,
        "certification_or_purchase_date.property_1",
        type="date",
        label="Schedule A – Property information C – Date of final certification or date of purchase 1",
    )
    if val is None:
        return no_value(evidence=[embedded("C – Date of final")])
    return value(val, evidence=[embedded("C – Date of final")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def schedule_a_property_2_address(context):
    val = fact(
        context,
        "property_address.property_2",
        type="text",
        label="Schedule A – Property information A – Address of property (street, city, state, ZIP) 2",
    )
    if val is None:
        return no_value(evidence=[embedded("A – Address of property")])
    return value(val, evidence=[embedded("A – Address of property")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def schedule_a_property_2_project_number(context):
    val = fact(
        context,
        "project_number.property_2",
        type="text",
        label="Schedule A – Property information B – Project number 2",
    )
    if val is None:
        return no_value(evidence=[embedded("B – Project number")])
    return value(val, evidence=[embedded("B – Project number")])

@field_rule(target="ny.source_documents.it237_2025_fill_in.page_1.field_10", type="date", mode="user_entry")
def schedule_a_property_2_date(context):
    val = fact(
        context,
        "certification_or_purchase_date.property_2",
        type="date",
        label="Schedule A – Property information C – Date of final certification or date of purchase 2",
    )
    if val is None:
        return no_value(evidence=[embedded("C – Date of final")])
    return value(val, evidence=[embedded("C – Date of final")])

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule_b_property_1_qualified_expenditures(context):
    val = fact(
        context,
        "qualified_rehabilitation_expenditures.property_1",
        type="money",
        label="Schedule B – Calculation of credit Property 1 A – Qualified rehabilitation expenditures",
    )
    if val is None:
        return no_value(evidence=[embedded("A – Qualified rehabilitation")])
    return value(val, evidence=[embedded("A – Qualified rehabilitation")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_12",
    type="money",
    mode="calculated",
    provides="rehabilitation_expenditures_tentative_credit_property_1",
)
def schedule_b_property_1_tentative_credit(context):
    col_a = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_11",
        type="money",
    )
    if col_a is None:
        return no_value(evidence=[embedded("column A by 20% (0.2)")])
    tentative_credit = round_dollars(col_a * 0.2)
    return value(tentative_credit, evidence=[embedded("column A by 20% (0.2)")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_13",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_limited_property_1",
)
def schedule_b_property_1_credit_limited(context):
    col_b = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_12",
        type="money",
    )
    if col_b is None:
        return no_value(evidence=[embedded("or 25,000 for each property")])
    limit = dollars(25000)
    credit = min(col_b, limit)
    return value(
        credit,
        evidence=[
            embedded("or 25,000 for each property"),
            instruction(
                "ny.source_documents.it237i_2025.section_0007",
                "Most taxpayers should enter the lesser of $25,000 or the\ncolumn B amount.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_b_property_1_spouse_share(context):
    val = fact(
        context,
        "spouse_share_rehabilitation_credit.property_1",
        type="money",
        label="Schedule B – Calculation of credit Property 1 D – Married filing jointly only: spouse’s share of column B",
    )
    if val is None:
        return no_value(evidence=[embedded("spouse’s share of column B")])
    return value(val, evidence=[embedded("spouse’s share of column B")])

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def schedule_b_property_2_qualified_expenditures(context):
    val = fact(
        context,
        "qualified_rehabilitation_expenditures.property_2",
        type="money",
        label="Schedule B – Calculation of credit Property 2 A – Qualified rehabilitation expenditures",
    )
    if val is None:
        return no_value(evidence=[embedded("A – Qualified rehabilitation")])
    return value(val, evidence=[embedded("A – Qualified rehabilitation")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_16",
    type="money",
    mode="calculated",
    provides="rehabilitation_expenditures_tentative_credit_property_2",
)
def schedule_b_property_2_tentative_credit(context):
    col_a = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_15",
        type="money",
    )
    if col_a is None:
        return no_value(evidence=[embedded("column A by 20% (0.2)")])
    tentative_credit = round_dollars(col_a * 0.2)
    return value(tentative_credit, evidence=[embedded("column A by 20% (0.2)")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_17",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_limited_property_2",
)
def schedule_b_property_2_credit_limited(context):
    col_b = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_16",
        type="money",
    )
    if col_b is None:
        return no_value(evidence=[embedded("or 25,000 for each property")])
    limit = dollars(25000)
    credit = min(col_b, limit)
    return value(
        credit,
        evidence=[
            embedded("or 25,000 for each property"),
            instruction(
                "ny.source_documents.it237i_2025.section_0007",
                "Most taxpayers should enter the lesser of $25,000 or the\ncolumn B amount.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_b_property_2_spouse_share(context):
    val = fact(
        context,
        "spouse_share_rehabilitation_credit.property_2",
        type="money",
        label="Schedule B – Calculation of credit Property 2 D – Married filing jointly only: spouse’s share of column B",
    )
    if val is None:
        return no_value(evidence=[embedded("spouse’s share of column B")])
    return value(val, evidence=[embedded("spouse’s share of column B")])

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_column_c_total",
)
def schedule_b_line_1_column_c(context):
    p1 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_13",
        type="money",
    )
    p2 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_17",
        type="money",
    )
    if p1 is None and p2 is None:
        return no_value(evidence=[embedded("1 Total column C amounts and total column D amounts")])
    total = (p1 or dollars(0)) + (p2 or dollars(0))
    return value(total, evidence=[embedded("1 Total column C amounts and total column D amounts")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_20",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_column_d_total",
)
def schedule_b_line_1_column_d(context):
    p1 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_14",
        type="money",
    )
    p2 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_18",
        type="money",
    )
    if p1 is None and p2 is None:
        return no_value(evidence=[embedded("1 Total column C amounts and total column D amounts")])
    total = (p1 or dollars(0)) + (p2 or dollars(0))
    return value(total, evidence=[embedded("1 Total column C amounts and total column D amounts")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_21",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_lesser_line_1_or_2_column_c",
)
def schedule_b_line_3_column_c(context):
    line_1_c = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_19",
        type="money",
    )
    if line_1_c is None:
        return no_value(evidence=[embedded("3 Enter the lesser of line 1 or line 2")])
    limit = dollars(25000)
    res = min(line_1_c, limit)
    return value(
        res,
        evidence=[
            embedded("3 Enter the lesser of line 1 or line 2"),
            embedded("25000.00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_22",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_lesser_line_1_or_2_column_d",
)
def schedule_b_line_3_column_d(context):
    line_1_d = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_20",
        type="money",
    )
    if line_1_d is None:
        return no_value(evidence=[embedded("3 Enter the lesser of line 1 or line 2")])
    limit = dollars(25000)
    res = min(line_1_d, limit)
    return value(
        res,
        evidence=[
            embedded("3 Enter the lesser of line 1 or line 2"),
            embedded("25000.00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_23",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_current_year",
)
def schedule_b_line_4_credit_current_year(context):
    line_3_c = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_21",
        type="money",
    )
    line_3_d = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_22",
        type="money",
    )
    if line_3_c is None and line_3_d is None:
        return no_value(
            evidence=[
                embedded("4 Current year historic homeownership rehabilitation credit"),
                embedded("(add line 3, column C and line 3, column D)"),
            ]
        )
    total = (line_3_c or dollars(0)) + (line_3_d or dollars(0))
    return value(
        total,
        evidence=[
            embedded("4 Current year historic homeownership rehabilitation credit"),
            embedded("(add line 3, column C and line 3, column D)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_carryover(context):
    val = fact(
        context,
        "rehabilitation_credit_carryover_prior_year",
        type="money",
        label="5 Enter the carryover credit from last year’s Form IT-237, line 14",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("5 Enter the carryover credit from last year’s Form IT-237, line 14")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("5 Enter the carryover credit from last year’s Form IT-237, line 14")
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_25",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_total_before_recapture",
)
def schedule_b_line_6_total_before_recapture(context):
    line_4 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_23",
        type="money",
    )
    line_5 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_24",
        type="money",
    )
    if line_4 is None and line_5 is None:
        return no_value(evidence=[embedded("6 Add lines 4 and 5")])
    total = (line_4 or dollars(0)) + (line_5 or dollars(0))
    return value(total, evidence=[embedded("6 Add lines 4 and 5")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_26",
    type="money",
    mode="copied",
)
def schedule_b_line_7_recapture(context):
    val = fact(
        context,
        "rehabilitation_credit_recapture_amount",
        type="money",
        label="7 Enter recapture amount from line 15",
    )
    if val is None:
        return no_value(evidence=[embedded("7 Enter recapture amount from line 15")])
    return value(val, evidence=[embedded("7 Enter recapture amount from line 15")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_27",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_total",
)
def schedule_b_line_8_total_credit(context):
    line_6 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_25",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_26",
        type="money",
    )
    if line_6 is None and line_7 is None:
        return no_value(
            evidence=[
                embedded("8 Total credit (If line 7 is less than line 6, subtract line 7 from line 6; leave line 9 blank and continue with Part 2.")
            ]
        )
    l6 = line_6 or dollars(0)
    l7 = line_7 or dollars(0)
    if l7 <= l6:
        return value(
            l6 - l7,
            evidence=[
                embedded("8 Total credit (If line 7 is less than line 6, subtract line 7 from line 6; leave line 9 blank and continue with Part 2.")
            ],
        )
    return no_value(
        evidence=[
            embedded("If line 7 is more than line 6, do not enter an amount on line 8; go to line 9.)")
        ]
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_net_recapture",
)
def schedule_b_line_9_net_recapture(context):
    line_6 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_25",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_26",
        type="money",
    )
    if line_6 is None and line_7 is None:
        return no_value(
            evidence=[
                embedded("9 Net recapture amount (subtract line 6 from line 7; see instructions)")
            ]
        )
    l6 = line_6 or dollars(0)
    l7 = line_7 or dollars(0)
    if l7 > l6:
        return value(
            l7 - l6,
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0007",
                    "If line 7 is greater than line 6, subtract line 6 from line 7. This is\nyour net historic homeownership rehabilitation credit recapture.",
                ),
                embedded("9 Net recapture amount (subtract line 6 from line 7; see instructions)"),
            ],
        )
    return no_value(
        evidence=[
            embedded("leave line 9 blank and continue with Part 2.")
        ]
    )

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_29",
    type="money",
    mode="calculated",
    provides="tax_due_before_credits",
)
def schedule_b_line_10_tax_due_before_credits(context):
    it201_tax = semantic_value(context, "nys_tax", type="money")
    it203_tax = semantic_value(context, "allocated_new_york_state_tax", type="money")
    if it201_tax is not None:
        att = semantic_value(
            context,
            "other_nys_taxes_lines_19_and_20",
            type="money",
            blank="zero",
        )
        total = it201_tax + (att or dollars(0))
        return value(
            total,
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0008",
                    "Form IT-201 filers: Enter the tax from Form IT-201, line 39, plus\nany amount from Form IT-201-ATT, line 21.",
                )
            ],
        )
    if it203_tax is not None:
        att = semantic_value(
            context,
            "other_nys_taxes_lines_18_and_19",
            type="money",
            blank="zero",
        )
        total = it203_tax + (att or dollars(0))
        return value(
            total,
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0008",
                    "Form IT-203 filers: Enter the tax from Form IT-203, line 46, plus\nany amount from Form IT-203-ATT, line 20.",
                )
            ],
        )
    return no_value(
        evidence=[
            embedded("10 Tax due before credits (see instructions)")
        ]
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_30",
    type="money",
    mode="calculated",
    provides="other_credits_applied_before_credit",
)
def schedule_b_line_11_other_credits(context):
    hh_201 = semantic_value(context, "nys_household_credit", type="money")
    nonref_201 = semantic_value(
        context,
        "total_other_nonrefundable_noncarryover_credits",
        type="money",
    )
    hh_203 = semantic_value(context, "it203_nys_household_credit", type="money")
    nonref_203 = semantic_value(
        context,
        "total_other_nonrefundable_non_carryover_credits",
        type="money",
    )
    if hh_201 is not None or nonref_201 is not None:
        total = (hh_201 or dollars(0)) + (nonref_201 or dollars(0))
        return value(
            total,
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0008",
                    "If you are applying any credits against the tax before this credit,\nenter those amounts here.",
                )
            ],
        )
    if hh_203 is not None or nonref_203 is not None:
        total = (hh_203 or dollars(0)) + (nonref_203 or dollars(0))
        return value(
            total,
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0008",
                    "If you are applying any credits against the tax before this credit,\nenter those amounts here.",
                )
            ],
        )
    return no_value(
        evidence=[
            embedded("11 Other credits that you applied before this credit (see instructions)")
        ]
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_31",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_tax_less_other_credits",
)
def schedule_b_line_12_tax_less_other_credits(context):
    line_10 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_29",
        type="money",
    )
    if line_10 is None:
        return no_value(evidence=[embedded("12 Subtract line 11 from line 10")])
    line_11 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_30",
        type="money",
        blank="zero",
    )
    res = max(dollars(0), line_10 - line_11)
    return value(res, evidence=[embedded("12 Subtract line 11 from line 10")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_32",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_applied",
)
def schedule_b_line_13_credit_applied(context):
    line_8 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_27",
        type="money",
    )
    line_12 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_31",
        type="money",
    )
    if line_8 is None or line_12 is None:
        return no_value(
            evidence=[
                embedded("13 Enter the amount from line 8 or line 12, whichever is less (see instructions)")
            ]
        )
    applied = min(line_8, line_12)
    return value(
        applied,
        evidence=[
            embedded("13 Enter the amount from line 8 or line 12, whichever is less (see instructions)")
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_33",
    type="money",
    mode="calculated",
    provides="rehabilitation_credit_carryover_next_year",
)
def schedule_b_line_14_carryover_next_year(context):
    line_8 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_27",
        type="money",
    )
    if line_8 is None:
        return no_value(
            evidence=[
                embedded("14 Amount of credit available for carryover to next year (subtract line 13 from line 8)")
            ]
        )
    line_13 = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_32",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_8 - line_13)
    return value(
        carryover,
        evidence=[
            embedded("14 Amount of credit available for carryover to next year (subtract line 13 from line 8)")
        ],
    )

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def part_3_recapture_project_number(context):
    val = fact(
        context,
        "recapture_project_number",
        type="text",
        label="Part 3 – NYS recapture of credit A – Project number",
    )
    if val is None:
        return no_value(evidence=[embedded("A – Project number")])
    return value(val, evidence=[embedded("A – Project number")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_35",
    type="whole_number",
    mode="user_entry",
)
def part_3_recapture_months_qualified(context):
    val = fact(
        context,
        "recapture_months_qualified",
        type="whole_number",
        label="Part 3 – NYS recapture of credit B – Number of months home qualified for the credit",
    )
    if val is None:
        return no_value(evidence=[embedded("B – Number of")])
    return value(val, evidence=[embedded("B – Number of")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_36",
    type="whole_number",
    mode="calculated",
    provides="recapture_months_unqualified",
)
def part_3_recapture_months_unqualified(context):
    col_b = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_35",
        type="whole_number",
    )
    if col_b is None:
        return no_value(evidence=[embedded("C – (24 - B)")])
    res = 24 - col_b
    return value(res, evidence=[embedded("C – (24 - B)")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_37",
    type="rate",
    mode="calculated",
    provides="recapture_percentage",
)
def part_3_recapture_percentage(context):
    col_c = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_36",
        type="whole_number",
    )
    if col_c is None:
        return no_value(evidence=[embedded("D – (C ÷ 24)")])
    res = round_rate(min(max(col_c, 0), 24) / 24, 4)
    return value(
        res,
        evidence=[
            embedded("D – (C ÷ 24)"),
            instruction(
                "ny.source_documents.it237i_2025.section_0009",
                "Divide the column C amount by 24 and round the result to the\nfourth decimal place.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def part_3_recapture_credit_allowed(context):
    val = fact(
        context,
        "recapture_credit_allowed",
        type="money",
        label="Part 3 – NYS recapture of credit E – Enter amount of credit allowed (see instructions)",
    )
    if val is None:
        return no_value(evidence=[embedded("E – Enter amount of credit")])
    return value(val, evidence=[embedded("E – Enter amount of credit")])

@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_39",
    type="money",
    mode="calculated",
    provides="recapture_amount",
)
def part_3_recapture_amount(context):
    col_d = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_37",
        type="rate",
    )
    col_e = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_38",
        type="money",
    )
    if col_d is None or col_e is None:
        return no_value(evidence=[embedded("(D × E)")])
    res = round_dollars(col_d * col_e)
    return value(res, evidence=[embedded("(D × E)")])


@field_rule(
    target="ny.source_documents.it237_2025_fill_in.page_1.field_40",
    type="money",
    mode="copied",
)
def line_15_amount_to_be_recaptured(context):
    val = field(
        context,
        "ny.source_documents.it237_2025_fill_in.page_1.field_39",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("15 Amount to be recaptured (from column F; enter here and on line 7)")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("15 Amount to be recaptured (from column F; enter here and on line 7)")
        ],
    )
