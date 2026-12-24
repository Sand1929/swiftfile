@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def it219_names_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def it219_taxpayer_tin(context):
    tin = fact(
        context,
        "taxpayer_tin",
        type="text",
        label="Taxpayer identification number (SSN or EIN)",
    )
    return value(tin, evidence=[embedded("Taxpayer identification number (SSN or EIN)")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def it219_partnership_name(context):
    p_name = fact(
        context,
        "partnership_name",
        type="text",
        label="Name of partnership (as shown on Form NYC-204)",
    )
    return value(p_name, evidence=[embedded("Name of partnership (as shown on Form NYC-204)")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_4",
    type="date",
    mode="user_entry",
)
def it219_partnership_year_end_date(context):
    year_end = fact(
        context,
        "partnership_tax_year_end_date",
        type="date",
        label="Partnership year end (from Form NYC-204)",
    )
    return value(year_end, evidence=[embedded("Partnership year end (from Form NYC-204)")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def it219_partnership_ein(context):
    ein = fact(
        context,
        "partnership_ein",
        type="text",
        label="Partnership EIN",
    )
    return value(ein, evidence=[embedded("Partnership EIN")])

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_6",
    type="money",
    mode="user_entry",
)
def it219_nyc_204_line_23(context):
    amt = fact(
        context,
        "nyc_204_line_23_tax_amount",
        type="money",
        label="Enter the amount from Form NYC-204, line 23",
    )
    return value(amt, evidence=[embedded("1 Enter the amount from Form NYC-204, line 23")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def it219_nyc_204_line_20(context):
    amt = fact(
        context,
        "nyc_204_line_20_tax_amount",
        type="money",
        label="Enter the amount from Form NYC-204, line 20",
    )
    return value(amt, evidence=[embedded("2 Enter the amount from Form NYC-204, line 20")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_8",
    type="money",
    mode="calculated",
    provides="partner_ubt_tax_before_distributive_share",
)
def it219_line_3_add_lines_1_and_2(context):
    line_1 = field(context, "ny.source_documents.it219_2025_fill_in.page_1.field_6", type="money")
    line_2 = field(context, "ny.source_documents.it219_2025_fill_in.page_1.field_7", type="money")
    ev = embedded("3 Add lines 1 and 2")
    if line_1 is None and line_2 is None:
        return no_value(evidence=[ev])
    val_1 = field(context, "ny.source_documents.it219_2025_fill_in.page_1.field_6", type="money", blank="zero")
    val_2 = field(context, "ny.source_documents.it219_2025_fill_in.page_1.field_7", type="money", blank="zero")
    return value(val_1 + val_2, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_9",
    type="rate",
    mode="user_entry",
)
def it219_partner_distributive_share_percentage(context):
    pct = fact(
        context,
        "partner_distributive_share_percentage",
        type="rate",
        label="Enter your percentage of total distributive shares from Form NYC-204, Schedule C, column I. Enter amount as a decimal and round to the fourth decimal place (for example, 17.5% = .1750)",
    )
    return value(
        pct,
        evidence=[
            embedded("4 Enter your percentage of total distributive shares from Form NYC-204, Schedule C, column I."),
            embedded("Enter amount as a decimal and round to the fourth decimal place (for example, 17.5% = .1750)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_10",
    type="money",
    mode="calculated",
    provides="partner_share_ubt_tax",
)
def it219_line_5_partner_share_ubt_tax(context):
    line_3 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_8",
        type="money",
    )
    line_4 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_9",
        type="rate",
    )
    if line_3 is None or line_4 is None:
        partnership_provided = election(
            context,
            "partnership_provided_ubt_share",
            label="Did your partnership compute and provide your share of the New York City UBT?",
        )
        if partnership_provided:
            stmt_amt = record(
                context,
                "partnership_share_ubt_from_statement",
                type="money",
                label="Your share of the New York City UBT from partnership statement",
            )
            return value(
                stmt_amt,
                evidence=[
                    instruction(
                        "ny.source_documents.it219i_2025.section_0007",
                        "Note: If your partnership computes and provides to you your\nshare of the UBT, skip lines 1 through 4 and enter that amount\non line 5.",
                    )
                ],
            )
        return no_value(
            evidence=[
                embedded(
                    "5 Multiply line 3 by line 4 (if more than one business or are a part-year resident, see instructions)"
                )
            ]
        )

    is_part_year = fact(
        context,
        "is_part_year_nyc_resident",
        type="boolean",
        label="Were you a part-year New York City resident?",
    )
    if is_part_year:
        nyc_days = fact(
            context,
            "nyc_resident_days",
            type="whole_number",
            label="Number of days during the tax year that you were a New York City resident",
        )
        is_fiscal = fact(
            context,
            "is_fiscal_year_filer",
            type="boolean",
            label="Are you a fiscal-year filer?",
        )
        cite_365 = instruction(
            "ny.source_documents.it219i_2025.section_0009",
            "Calendar year filers: Enter 365",
        )
        if is_fiscal:
            tax_period_days = fact(
                context,
                "ubt_allocation_fiscal_year_tax_period_days",
                type="whole_number",
                label="Number of days from the date your fiscal year began until the end of the calendar year",
            )
            cite_days = instruction(
                "ny.source_documents.it219i_2025.section_0009",
                "Fiscal-year filers: Enter the actual number of days from the date your",
            )
        else:
            tax_period_days = 365
            cite_days = cite_365

        if nyc_days is None or tax_period_days is None or tax_period_days <= 0:
            return no_value(evidence=[cite_days])
        ws_line_3 = line_3 * line_4
        ws_line_6 = round_rate(min(max(nyc_days, 0), tax_period_days) / tax_period_days, 4)
        ws_line_7 = round_dollars(ws_line_3 * ws_line_6)
        return value(
            ws_line_7,
            evidence=[
                instruction(
                    "ny.source_documents.it219i_2025.section_0007",
                    "Part-year residents: If you are a member of a partnership\nthat is subject to the New York City UBT, you must complete\nthe Part-year resident UBT allocation worksheet below for the\namount to enter on Form IT-219, Part 1, line 5.",
                ),
                instruction(
                    "ny.source_documents.it219i_2025.section_0008",
                    "1 Amount from Form IT-219, Part 1, line 3",
                ),
                instruction(
                    "ny.source_documents.it219i_2025.section_0008",
                    "2 Amount from Form IT-219, Part 1, line 4",
                ),
                instruction(
                    "ny.source_documents.it219i_2025.section_0008",
                    "3 Multiply line 1 by line 2",
                ),
                instruction(
                    "ny.source_documents.it219i_2025.section_0008",
                    "5 Tax period (see worksheet instructions below)",
                ),
                cite_days,
                cite_365,
                instruction(
                    "ny.source_documents.it219i_2025.section_0008",
                    "Multiply line 3 by line 6.",
                ),
            ],
        )

    return value(
        round_dollars(line_3 * line_4),
        evidence=[
            embedded(
                "5 Multiply line 3 by line 4 (if more than one business or are a part-year resident, see instructions)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def it219_line_6_individual_ubt_tax_amount(context):
    amt = fact(
        context,
        "individual_ubt_tax_amount",
        type="money",
        label="Resident individual: Enter the amount from Form NYC-202, line 21, or Form NYC-202S, line 8 Part-year resident individual: Enter the amount from Worksheet A, line 5 (on back; see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded("6 Resident individual: Enter the amount from Form NYC-202, line 21, or Form NYC-202S, line 8"),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def it219_estate_or_trust_name(context):
    name = fact(
        context,
        "estate_or_trust_name",
        type="text",
        label="Name of estate or trust",
    )
    return value(name, evidence=[embedded("Name of estate or trust")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def it219_estate_or_trust_ein(context):
    ein = fact(
        context,
        "estate_or_trust_ein",
        type="text",
        label="Employer identification number (EIN)",
    )
    return value(ein, evidence=[embedded("Employer identification number (EIN)")])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def it219_beneficiary_share_ubt_tax(context):
    amt = fact(
        context,
        "beneficiary_share_ubt_tax",
        type="money",
        label="Beneficiary – Enter your share of New York City unincorporated business taxes imposed on the estate or trust (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded("7 Beneficiary – Enter your share of New York City unincorporated business taxes imposed"),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_ubt_taxes",
)
def it219_line_8_total_ubt_taxes(context):
    fiduciary_amt = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_29",
        type="money",
    )
    if fiduciary_amt is not None:
        return value(
            fiduciary_amt,
            evidence=[
                embedded(
                    "8 Fiduciaries: Enter the amount from Schedule A, Fiduciary line, column D (on back; see instr.)"
                )
            ],
        )

    line_5 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_10",
        type="money",
    )
    line_6 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_11",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_14",
        type="money",
    )
    ev_others = embedded("All others: Add lines 5, 6, and 7 (partners, see instructions)")
    if line_5 is None and line_6 is None and line_7 is None:
        return no_value(evidence=[ev_others])

    val_5 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_10",
        type="money",
        blank="zero",
    )
    val_6 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    val_7 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    return value(val_5 + val_6 + val_7, evidence=[ev_others])

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_16",
    type="money",
    mode="copied",
)
def it219_line_9_nyc_taxable_income(context):
    # Form IT-219 Line 9: part-year NYC residents use Form IT-360.1; full-year NYC residents use IT-201 Line 47.
    taxable_income = semantic_value(
        context,
        "nyc_taxable_income",
        type="money",
    )
    if taxable_income is None:
        taxable_income = fact(
            context,
            "nyc_taxable_income",
            type="money",
            label="New York City taxable income",
            description="New York City taxable income from Form IT-201, line 47 when Form IT-360.1 is not attached.",
        )
    ev = embedded("9 Enter your taxable income from:")
    if taxable_income is None:
        return no_value(evidence=[ev])
    return value(taxable_income, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_17",
    type="rate",
    mode="calculated",
    provides="nyc_ubt_credit_factor",
)
def it219_line_10_nyc_ubt_credit_factor(context):
    line_9 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_16",
        type="money",
    )
    if line_9 is None:
        return no_value(
            evidence=[
                embedded("10 If line 9 above is:"),
            ]
        )
    if line_9 <= dollars(42000):
        return value(
            1.0,
            evidence=[
                embedded("– $42,000 or less, enter 1.000 (100%)"),
            ],
        )
    if line_9 >= dollars(142000):
        return value(
            0.23,
            evidence=[
                embedded(
                    "– $142,000 or more, enter .230 (23%)........................................................................................... 10"
                ),
            ],
        )
    ws_b_factor = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_10",
        type="rate",
    )
    ev_ws = embedded("– more than $42,000, but less than $142,000, complete Worksheet B (on back)")
    if ws_b_factor is None:
        # N.Y. Tax Law § 1310(d) / Form IT-219 Worksheet B sliding credit factor ($42k -> 100%, $142k -> 23%)
        ws_b_factor = round_rate(1 - (((line_9 - dollars(42000)) / dollars(100000)) * 77 / 100), 4)
    return value(ws_b_factor, evidence=[ev_ws])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_18",
    type="money",
    mode="calculated",
    provides="nyc_ubt_credit_tentative",
)
def it219_line_11_nyc_ubt_credit_tentative(context):
    line_8 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_15",
        type="money",
    )
    line_10 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_17",
        type="rate",
    )
    ev = embedded(
        "11 Multiply line 8 by line 10. New York City resident individuals – Continue on line 12 below."
    )
    if line_8 is None or line_10 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_8 * line_10), evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="nyc_resident_tax_less_household_credit",
)
def it219_line_12_nyc_resident_tax_less_household_credit(context):
    it201_line_49 = semantic_value(
        context,
        "nyc_resident_tax_after_household_credit",
        type="money",
    )
    ev = instruction(
        "ny.source_documents.it219i_2025.section_0012",
        "Enter the amount from Form IT-201, Resident Income Tax\nReturn, line 49.",
    )
    if it201_line_49 is None:
        return no_value(evidence=[ev])
    return value(it201_line_49, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_20",
    type="money",
    mode="copied",
)
def it219_line_13_it201att_line_32(context):
    amt = semantic_value(
        context,
        "it201att_line_32_nyc_separate_tax_lump_sum",
        type="money",
    )
    if amt is None:
        amt = semantic_value(
            context,
            "tax_on_lump_sum_distribution_ten_year_option_nyc",
            type="money",
        )
    if amt is None:
        amt = fact(
            context,
            "nyc_other_taxes_it201att_32",
            type="money",
            label="Amount from Form IT-201-ATT, line 32",
        )
    return value(
        amt,
        evidence=[
            embedded(
                "13 Amount from Form IT-201-ATT, line 32 ......................................................................................... 13"
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_21",
    type="money",
    mode="copied",
)
def it219_line_14_it201att_line_33(context):
    amt = semantic_value(
        context,
        "it201att_line_33_nyc_capital_gain_lump_sum",
        type="money",
    )
    if amt is None:
        amt = semantic_value(
            context,
            "capital_gain_tax_nyc",
            type="money",
        )
    if amt is None:
        amt = fact(
            context,
            "nyc_other_taxes_it201att_33",
            type="money",
            label="Amount from Form IT-201-ATT, line 33",
        )
    return value(
        amt,
        evidence=[
            embedded("14 Amount from Form IT-201-ATT, line 33"),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_22",
    type="money",
    mode="calculated",
    provides="nyc_resident_tax_plus_other_taxes",
)
def it219_line_15_add_lines_12_13_14(context):
    line_12 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_19",
        type="money",
    )
    line_13 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_20",
        type="money",
    )
    line_14 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_21",
        type="money",
    )
    ev = embedded("15 Add lines 12, 13, and 14")
    if line_12 is None and line_13 is None and line_14 is None:
        return no_value(evidence=[ev])
    val_12 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_19",
        type="money",
        blank="zero",
    )
    val_13 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    val_14 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_21",
        type="money",
        blank="zero",
    )
    return value(val_12 + val_13 + val_14, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_1.field_23",
    type="money",
    mode="calculated",
    provides="nyc_ubt_credit_allowed",
)
def it219_line_16_lesser_line_11_or_15(context):
    line_11 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_18",
        type="money",
    )
    line_15 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_1.field_22",
        type="money",
    )
    ev = embedded(
        "16 Enter the lesser of line 11 or 15, and transfer the amount to Form IT-201-ATT, line 8"
    )
    if line_11 is None or line_15 is None:
        return no_value(evidence=[ev])
    return value(min(line_11, line_15), evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_1",
    type="money",
    mode="user_entry",
)
def it219_worksheet_a_line_1(context):
    amt = fact(
        context,
        "worksheet_a_ubt_tax",
        type="money",
        label="Enter the amount from Form NYC-202, line 21, Form NYC-202EIN, line 21, or Form NYC-202S, line 8",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "1 Enter the amount from Form NYC-202, line 21, Form NYC-202EIN, line 21, or Form NYC-202S, line 8"
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def it219_worksheet_a_line_2(context):
    amt = semantic_value(
        context,
        "business_income_loss_nyc_resident_period",
        type="money",
    )
    if amt is None:
        amt = fact(
            context,
            "worksheet_a_resident_period_income",
            type="money",
            label="Individuals: Enter the amount from Form IT-360.1, line 6, column B Trusts: Enter the amount from Form IT-205-A, Schedule 4, line 16, column C (see instructions)",
        )
    return value(
        amt,
        evidence=[
            embedded("2 Individuals: Enter the amount from Form IT-360.1, line 6, column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_3",
    type="money",
    mode="copied",
)
def it219_worksheet_a_line_3(context):
    amt = semantic_value(
        context,
        "business_income_loss_all_sources",
        type="money",
    )
    if amt is None:
        amt = fact(
            context,
            "worksheet_a_total_period_income",
            type="money",
            label="Individuals: Enter the amount from Form IT-360.1, line 6, column A Trusts: Enter the amount from Form IT-205-A, Schedule 4, line 16, column A (see instructions)",
        )
    return value(
        amt,
        evidence=[
            embedded("3 Individuals: Enter the amount from Form IT-360.1, line 6, column A"),
        ],
    )

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_4",
    type="rate",
    mode="calculated",
    provides="worksheet_a_resident_income_percentage",
)
def it219_worksheet_a_line_4(context):
    line_2 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_3 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_3",
        type="money",
    )
    ev = embedded(
        "4 Divide line 2 by line 3 and round the result to the fourth decimal place"
    )
    if line_2 is None or line_3 is None or line_3 == 0:
        return no_value(evidence=[ev])
    ratio = round_rate(line_2 / line_3, 4)
    return value(ratio, evidence=[ev])

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_5",
    type="money",
    mode="calculated",
    provides="worksheet_a_part_year_resident_tax",
)
def it219_worksheet_a_line_5(context):
    line_1 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_1",
        type="money",
    )
    line_4 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_4",
        type="rate",
    )
    ev = embedded(
        "5 Multiply line 1 by line 4. This is the part-year resident tax imposed on the unincorporated business."
    )
    if line_1 is None or line_4 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_1 * line_4), evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_6",
    type="money",
    mode="copied",
)
def it219_worksheet_b_line_2(context):
    amt = fact(
        context,
        "worksheet_b_taxable_income",
        type="money",
        label="Enter your taxable income from the front page, line 9",
    )
    ev = embedded("2 Enter your taxable income from the front page, line 9")
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="worksheet_b_taxable_income_excess",
)
def it219_worksheet_b_line_4(context):
    line_2 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_6",
        type="money",
    )
    ev = embedded("4 Subtract line 3 from line 2")
    if line_2 is None:
        return no_value(evidence=[ev])
    base_amount = dollars(42000)
    ev_base = embedded("3 Base amount...........................................................................................................................	3 $42,000.00")
    if line_2 <= base_amount:
        return value(dollars(0), evidence=[ev, ev_base])
    return value(line_2 - base_amount, evidence=[ev, ev_base])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_8",
    type="rate",
    mode="calculated",
    provides="worksheet_b_excess_income_ratio",
)
def it219_worksheet_b_line_5(context):
    line_4 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_7",
        type="money",
    )
    ev = embedded(
        "5 Divide line 4 by $100,000 and round to the third decimal place"
    )
    if line_4 is None:
        return no_value(evidence=[ev])
    ratio = round_rate(min(max(line_4 / dollars(100000), 0), 1), 3)
    return value(ratio, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_9",
    type="rate",
    mode="calculated",
    provides="worksheet_b_reduction_factor",
)
def it219_worksheet_b_line_6(context):
    line_5 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_8",
        type="rate",
    )
    ev = embedded("6 Multiply line 5 by .770")
    if line_5 is None:
        return no_value(evidence=[ev])
    return value(line_5 * Decimal("0.77"), evidence=[ev])

@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_10",
    type="rate",
    mode="calculated",
    provides="worksheet_b_credit_factor",
)
def it219_worksheet_b_line_7_credit_factor(context):
    line_6 = field(
        context,
        "ny.source_documents.it219_2025_fill_in.page_2.field_9",
        type="rate",
    )
    ev = embedded(
        "7 Subtract line 6 from line 1. Transfer this decimal amount to the front page, line 10"
    )
    if line_6 is None:
        return no_value(evidence=[ev])
    return value(Decimal("1.0") - line_6, evidence=[ev])


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry",
)
def it219_schedule_a_totals_ubt_tax(context):
    amt = fact(
        context,
        "schedule_a_totals_ubt_tax",
        type="money",
        label="Totals – Beneficiary’s eligible unincorporated business taxes",
    )
    return value(
        amt,
        evidence=[
            embedded("Totals"),
            embedded("Beneficiary’s eligible"),
            embedded("unincorporated business"),
            embedded("taxes"),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_12",
    type="text",
    mode="user_entry",
)
def it219_schedule_a_beneficiary_name_row_1(context):
    name = fact(
        context,
        "beneficiary_name.beneficiary_1",
        type="text",
        label="Name of beneficiary",
    )
    return value(
        name,
        evidence=[
            embedded("Name and address of"),
            embedded("beneficiary"),
            instruction(
                "ny.source_documents.it219i_2025.section_0014",
                "Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_13",
    type="text",
    mode="user_entry",
)
def it219_schedule_a_beneficiary_address_row_1(context):
    address = fact(
        context,
        "beneficiary_address.beneficiary_1",
        type="text",
        label="Address of beneficiary",
    )
    return value(
        address,
        evidence=[
            embedded("Name and address of"),
            embedded("beneficiary"),
            instruction(
                "ny.source_documents.it219i_2025.section_0014",
                "Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it219_2025_fill_in.page_2.field_14",
    type="text",
    mode="user_entry",
)
def it219_schedule_a_beneficiary_tin_row_1(context):
    tin = fact(
        context,
        "beneficiary_tin.beneficiary_1",
        type="text",
        label="Beneficiary’s identifying number",
    )
    return value(
        tin,
        evidence=[
            embedded("Beneficiary’s identifying"),
            embedded("number"),
            instruction(
                "ny.source_documents.it219i_2025.section_0014",
                "Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust.",
            ),
        ],
    )

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_15', type='rate', mode='user_entry')
def it219_schedule_a_allocation_percentage_row_1(context):
    pct = fact(context, 'beneficiary_allocation_percentage.beneficiary_1', type='rate', label='Allocation percentage')
    return value(pct, evidence=[embedded('Allocation percentage'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column C – Enter the allocation percentage of each beneficiary\nand the fiduciary as determined by the written instrument of the\nestate or trust.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_16', type='money', mode='calculated', provides='beneficiary_eligible_ubt_tax_row_1')
def it219_schedule_a_eligible_ubt_tax_row_1(context):
    total_tax = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_11', type='money')
    allocation_pct = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_15', type='rate')
    ev = [embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')]
    if total_tax is None or allocation_pct is None:
        return no_value(evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')])
    return value(round_dollars(total_tax * allocation_pct), evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_17', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_name_row_2(context):
    name = fact(context, 'beneficiary_name.beneficiary_2', type='text', label='Name of beneficiary')
    return value(name, evidence=[embedded('Name and address of'), embedded('beneficiary'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_18', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_address_row_2(context):
    address = fact(context, 'beneficiary_address.beneficiary_2', type='text', label='Address of beneficiary')
    return value(address, evidence=[embedded('Name and address of'), embedded('beneficiary'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_19', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_tin_row_2(context):
    tin = fact(context, 'beneficiary_tin.beneficiary_2', type='text', label='Beneficiary’s identifying number')
    return value(tin, evidence=[embedded('Beneficiary’s identifying'), embedded('number'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_20', type='rate', mode='user_entry')
def it219_schedule_a_allocation_percentage_row_2(context):
    pct = fact(context, 'beneficiary_allocation_percentage.beneficiary_2', type='rate', label='Allocation percentage')
    return value(pct, evidence=[embedded('Allocation percentage'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column C – Enter the allocation percentage of each beneficiary\nand the fiduciary as determined by the written instrument of the\nestate or trust.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_21', type='money', mode='calculated', provides='beneficiary_eligible_ubt_tax_row_2')
def it219_schedule_a_eligible_ubt_tax_row_2(context):
    total_tax = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_11', type='money')
    allocation_pct = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_20', type='rate')
    ev = [embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')]
    if total_tax is None or allocation_pct is None:
        return no_value(evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')])
    return value(round_dollars(total_tax * allocation_pct), evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column D – Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage entered in column C.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_22', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_name_row_3(context):
    name = fact(context, 'beneficiary_name.beneficiary_3', type='text', label='Name of beneficiary')
    return value(name, evidence=[embedded('Name and address of'), embedded('beneficiary'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_23', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_address_row_3(context):
    address = fact(context, 'beneficiary_address.beneficiary_3', type='text', label='Address of beneficiary')
    return value(address, evidence=[embedded('Name and address of'), embedded('beneficiary'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_24', type='text', mode='user_entry')
def it219_schedule_a_beneficiary_tin_row_3(context):
    tin = fact(context, 'beneficiary_tin.beneficiary_3', type='text', label='Beneficiary’s identifying number')
    return value(tin, evidence=[embedded('Beneficiary’s identifying'), embedded('number'), instruction('ny.source_documents.it219i_2025.section_0014', 'Columns A and B – Enter the name, address, and identifying\nnumber of each beneficiary of the estate or trust. If the mailing\naddress differs from the beneficiary’s home address, give both.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_25', type='rate', mode='user_entry')
def it219_schedule_a_allocation_percentage_row_3(context):
    pct = fact(context, 'beneficiary_allocation_percentage.beneficiary_3', type='rate', label='Allocation percentage')
    return value(pct, evidence=[embedded('Allocation percentage'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column C – Enter the allocation percentage of each beneficiary\nand the fiduciary as determined by the written instrument of the\nestate or trust.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_26', type='money', mode='calculated', provides='beneficiary_eligible_ubt_tax_row_3')
def it219_schedule_a_eligible_ubt_tax_row_3(context):
    total_tax = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_11', type='money')
    allocation_pct = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_25', type='rate')
    ev = [embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')]
    if total_tax is None or allocation_pct is None:
        return no_value(evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')])
    return value(round_dollars(total_tax * allocation_pct), evidence=[embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_27', type='text', mode='user_entry')
def it219_schedule_a_fiduciary_tin(context):
    tin = fact(context, 'fiduciary_tin', type='text', label='Fiduciary – Beneficiary’s identifying number')
    return value(tin, evidence=[embedded('Fiduciary'), embedded('Beneficiary’s identifying'), embedded('number')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_28', type='rate', mode='user_entry')
def it219_schedule_a_fiduciary_allocation_percentage(context):
    pct = fact(context, 'fiduciary_allocation_percentage', type='rate', label='Fiduciary – Allocation percentage')
    return value(pct, evidence=[embedded('Fiduciary'), embedded('Allocation percentage'), instruction('ny.source_documents.it219i_2025.section_0014', 'Column C – Enter the allocation percentage of each beneficiary\nand the fiduciary as determined by the written instrument of the\nestate or trust.')])

@field_rule(target='ny.source_documents.it219_2025_fill_in.page_2.field_29', type='money', mode='calculated', provides='fiduciary_eligible_ubt_tax')
def it219_schedule_a_fiduciary_eligible_ubt_tax(context):
    total_tax = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_11', type='money')
    allocation_pct = field(context, 'ny.source_documents.it219_2025_fill_in.page_2.field_28', type='rate')
    ev = [embedded('Fiduciary'), embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')]
    if total_tax is None or allocation_pct is None:
        return no_value(evidence=[embedded('Fiduciary'), embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')])
    return value(round_dollars(total_tax * allocation_pct), evidence=[embedded('Fiduciary'), embedded('Beneficiary’s eligible'), embedded('unincorporated business'), embedded('taxes'), instruction('ny.source_documents.it219i_2025.section_0014', 'Each beneficiary’s share and the fiduciary’s share\nof the total amount (Fiduciary line) is determined by multiplying\nthe total UBT imposed on the estate or trust by the appropriate\nallocation percentage')])
