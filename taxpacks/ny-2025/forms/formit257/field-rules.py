@field_rule(target="ny.source_documents.it257_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name_copied(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it257_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_identifying_number_copied(context):
    identifying_number = fact(
        context,
        "taxpayer_identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it257_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def claim_of_right_original_tax_year_entry(context):
    tax_year = fact(
        context,
        "claim_of_right_original_tax_year",
        type="text",
        label="Tax year for which you originally reported the income under a claim of right",
    )
    return value(
        tax_year,
        evidence=[
            embedded("1 Enter the tax year for which you originally reported the income under a claim of right....."),
        ],
    )

@field_rule(target="ny.source_documents.it257_2025_fill_in.page_1.field_4", type="money", mode="user_entry")
def claim_of_right_repaid_income_amount_entry(context):
    repaid_amount = fact(
        context,
        "claim_of_right_repaid_income_amount",
        type="money",
        label="Amount of income repaid",
    )
    return value(
        repaid_amount,
        evidence=[
            embedded("2 Enter the amount of income repaid..............................................................................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def claim_of_right_income_type_and_reason_line_1(context):
    info = fact(
        context,
        "claim_of_right_income_type_and_reason.line_1",
        type="text",
        label="Type of income involved and reason for repayment (line 1)",
    )
    return value(
        info,
        evidence=[
            embedded("3 Identify the type of income involved and the reason for the repayment:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def claim_of_right_income_type_and_reason_line_2(context):
    info = fact(
        context,
        "claim_of_right_income_type_and_reason.line_2",
        type="text",
        label="Type of income involved and reason for repayment (line 2)",
    )
    return value(
        info,
        evidence=[
            embedded("3 Identify the type of income involved and the reason for the repayment:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def nys_previously_calculated_tax_entry(context):
    tax = fact(
        context,
        "nys_previously_calculated_tax",
        type="money",
        label="Previously calculated New York State tax",
    )
    return value(
        tax,
        evidence=[
            embedded("4 Previously calculated New York State tax....................................................................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def nys_recalculated_tax_entry(context):
    tax = fact(
        context,
        "nys_recalculated_tax",
        type="money",
        label="Recalculated New York State tax",
    )
    return value(
        tax,
        evidence=[
            embedded("5 Recalculated New York State tax.................................................................................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_9",
    type="money",
    mode="calculated",
    provides="nys_claim_of_right_credit",
)
def nys_claim_of_right_credit_calculated(context):
    line_4 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_7",
        type="money",
    )
    line_5 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_8",
        type="money",
        blank="zero",
    )
    source = embedded("6 New York State claim of right credit (subtract line 5 from line 4) .................................................")
    if line_4 is None:
        return no_value(evidence=[source])
    return value(line_4 - line_5, evidence=[source])

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_10",
    type="money",
    mode="user_entry",
)
def nyc_resident_previously_calculated_tax_entry(context):
    tax = fact(
        context,
        "nyc_resident_previously_calculated_tax",
        type="money",
        label="Previously calculated New York City resident tax",
    )
    return value(
        tax,
        evidence=[
            embedded("7 Previously calculated New York City resident tax ........................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def nyc_resident_recalculated_tax_entry(context):
    tax = fact(
        context,
        "nyc_resident_recalculated_tax",
        type="money",
        label="Recalculated New York City resident tax",
    )
    return value(
        tax,
        evidence=[
            embedded("8 Recalculated New York City resident tax......................................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_12",
    type="money",
    mode="calculated",
    provides="nyc_resident_claim_of_right_credit",
)
def nyc_resident_claim_of_right_credit_calculated(context):
    line_7 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_10",
        type="money",
    )
    line_8 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    source = embedded("9 New\u202fYork City resident claim of right credit (subtract line 8 from line 7) ....................................")
    if line_7 is None:
        return no_value(evidence=[source])
    return value(line_7 - line_8, evidence=[source])

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def nyc_nonresident_previously_calculated_earnings_tax_entry(context):
    tax = fact(
        context,
        "nyc_nonresident_previously_calculated_earnings_tax",
        type="money",
        label="Previously calculated New York City nonresident earnings tax",
    )
    return value(
        tax,
        evidence=[
            embedded("10 Previously calculated New York City nonresident earnings tax ................................................... 10"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def nyc_nonresident_recalculated_earnings_tax_entry(context):
    tax = fact(
        context,
        "nyc_nonresident_recalculated_earnings_tax",
        type="money",
        label="Recalculated New York City nonresident earnings tax",
    )
    return value(
        tax,
        evidence=[
            embedded("11 Recalculated New York City nonresident earnings tax ................................................................ 11"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="nyc_nonresident_earnings_tax_claim_of_right_credit",
)
def nyc_nonresident_earnings_tax_claim_of_right_credit_calculated(context):
    line_10 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_13",
        type="money",
    )
    line_11 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    source = embedded("12 New\u202fYork City nonresident earnings tax claim of right credit (subtract line 11 from line 10)..... 12")
    if line_10 is None:
        return no_value(evidence=[source])
    return value(line_10 - line_11, evidence=[source])

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def yonkers_resident_previously_calculated_tax_surcharge_entry(context):
    tax = fact(
        context,
        "yonkers_resident_previously_calculated_tax_surcharge",
        type="money",
        label="Previously calculated Yonkers resident income tax surcharge",
    )
    return value(
        tax,
        evidence=[
            embedded("13 Previously calculated Yonkers resident income tax surcharge .................................................... 13"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def yonkers_resident_recalculated_tax_surcharge_entry(context):
    tax = fact(
        context,
        "yonkers_resident_recalculated_tax_surcharge",
        type="money",
        label="Recalculated Yonkers resident income tax surcharge",
    )
    return value(
        tax,
        evidence=[
            embedded("14 Recalculated Yonkers resident income tax surcharge.................................................................. 14"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_18",
    type="money",
    mode="calculated",
    provides="yonkers_resident_claim_of_right_credit",
)
def yonkers_resident_claim_of_right_credit_calculated(context):
    line_13 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_16",
        type="money",
    )
    line_14 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    source = embedded("15 Yonkers resident claim of right credit (subtract line 14 from line 13) ........................................... 15")
    if line_13 is None:
        return no_value(evidence=[source])
    return value(line_13 - line_14, evidence=[source])

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def yonkers_nonresident_previously_calculated_earnings_tax_entry(context):
    tax = fact(
        context,
        "yonkers_nonresident_previously_calculated_earnings_tax",
        type="money",
        label="Previously calculated Yonkers nonresident earnings tax",
    )
    return value(
        tax,
        evidence=[
            embedded("16 Previously calculated Yonkers nonresident earnings tax.............................................................. 16"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def yonkers_nonresident_recalculated_earnings_tax_entry(context):
    tax = fact(
        context,
        "yonkers_nonresident_recalculated_earnings_tax",
        type="money",
        label="Recalculated Yonkers nonresident earnings tax",
    )
    return value(
        tax,
        evidence=[
            embedded("17 Recalculated Yonkers nonresident earnings tax........................................................................... 17"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_21",
    type="money",
    mode="calculated",
    provides="yonkers_nonresident_earnings_tax_claim_of_right_credit",
)
def yonkers_nonresident_earnings_tax_claim_of_right_credit_calculated(context):
    line_16 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_19",
        type="money",
    )
    line_17 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    source = embedded("18 Yonkers nonresident earnings tax claim of right credit (subtract line 17 from line 16) .............. 18")
    if line_16 is None:
        return no_value(evidence=[source])
    return value(line_16 - line_17, evidence=[source])

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
)
def mctmt_previously_calculated_tax_entry(context):
    tax = fact(
        context,
        "mctmt_previously_calculated_tax",
        type="money",
        label="Previously calculated MCTMT",
    )
    return value(
        tax,
        evidence=[
            embedded("19 Previously calculated MCTMT...................................................................................................... 19"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def mctmt_recalculated_tax_entry(context):
    tax = fact(
        context,
        "mctmt_recalculated_tax",
        type="money",
        label="Recalculated MCTMT",
    )
    return value(
        tax,
        evidence=[
            embedded("20 Recalculated MCTMT................................................................................................................... 20"),
        ],
    )

@field_rule(
    target="ny.source_documents.it257_2025_fill_in.page_1.field_24",
    type="money",
    mode="calculated",
    provides="mctmt_claim_of_right_credit",
)
def mctmt_claim_of_right_credit_calculated(context):
    line_19 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_20 = field(
        context,
        "ny.source_documents.it257_2025_fill_in.page_1.field_23",
        type="money",
        blank="zero",
    )
    source = embedded("21 MCTMT claim of right credit (subtract line 20 from line 19) ........................................................... 21")
    if line_19 is None:
        return no_value(evidence=[source])
    return value(line_19 - line_20, evidence=[source])
