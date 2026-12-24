@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_b_name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    if name is None:
        return no_value(evidence=[embedded("Name(s) shown on return")])
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_b_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Your social security number")])
    return value(ssn, evidence=[embedded("Your social security number")])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_1(context):
    payer = fact(
        context,
        "interest_payer_name.payer_1",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_1(context):
    amt = fact(
        context,
        "interest_amount.payer_1",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_5",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_2(context):
    payer = fact(
        context,
        "interest_payer_name.payer_2",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_6",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_2(context):
    amt = fact(
        context,
        "interest_amount.payer_2",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_3(context):
    payer = fact(
        context,
        "interest_payer_name.payer_3",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_3(context):
    amt = fact(
        context,
        "interest_amount.payer_3",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_9",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_4(context):
    payer = fact(
        context,
        "interest_payer_name.payer_4",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_4(context):
    amt = fact(
        context,
        "interest_amount.payer_4",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_5(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_5",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_12",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_5(context):
    amt = fact(
        context,
        "interest_amount.occurrence_5",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_6(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_6",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_6(context):
    amt = fact(
        context,
        "interest_amount.occurrence_6",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_15",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_7(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_7",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_7(context):
    amt = fact(
        context,
        "interest_amount.occurrence_7",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_17",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_8(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_8",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_8(context):
    amt = fact(
        context,
        "interest_amount.occurrence_8",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_19",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_9(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_9",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_20",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_9(context):
    amt = fact(
        context,
        "interest_amount.occurrence_9",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_21",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_10(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_10",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_22",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_10(context):
    amt = fact(
        context,
        "interest_amount.occurrence_10",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_23",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_11(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_11",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_24",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_11(context):
    amt = fact(
        context,
        "interest_amount.occurrence_11",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_25",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_12(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_12",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_26",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_12(context):
    amt = fact(
        context,
        "interest_amount.occurrence_12",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_27",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_13(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_13",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_13(context):
    amt = fact(
        context,
        "interest_amount.occurrence_13",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_29",
    type="text",
    mode="user_entry",
)
def schedule_b_line_1_payer_14(context):
    payer = fact(
        context,
        "interest_payer_name.occurrence_14",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Line 1. Report on line 1 all of your taxable interest.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_30",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_amount_14(context):
    amt = fact(
        context,
        "interest_amount.occurrence_14",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "List each payer’s name and the amount.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_31",
    type="money",
    mode="calculated",
    provides="total_interest_amount",
)
def schedule_b_line_2_total_interest(context):
    add_doc = embedded("Add the amounts on line 1 .")
    nominee_doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "Below this subtotal, enter “Nominee Distribution”",
    )
    accrued_doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "amount to be subtracted as “Accrued Interest.”",
    )
    oid_doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "amount to be subtracted as “OID Adjustment.”",
    )
    abp_doc = instruction(
        "federal.source_documents.i1040sb.section_0005",
        "identify the amount to be subtracted as “ABP Adjustment.”",
    )
    a1 = field(context, "federal.source_documents.f1040sb.page_1.field_4", type="money")
    a2 = field(context, "federal.source_documents.f1040sb.page_1.field_6", type="money")
    a3 = field(context, "federal.source_documents.f1040sb.page_1.field_8", type="money")
    a4 = field(context, "federal.source_documents.f1040sb.page_1.field_10", type="money")
    a5 = field(context, "federal.source_documents.f1040sb.page_1.field_12", type="money")
    a6 = field(context, "federal.source_documents.f1040sb.page_1.field_14", type="money")
    a7 = field(context, "federal.source_documents.f1040sb.page_1.field_16", type="money")
    a8 = field(context, "federal.source_documents.f1040sb.page_1.field_18", type="money")
    a9 = field(context, "federal.source_documents.f1040sb.page_1.field_20", type="money")
    a10 = field(context, "federal.source_documents.f1040sb.page_1.field_22", type="money")
    a11 = field(context, "federal.source_documents.f1040sb.page_1.field_24", type="money")
    a12 = field(context, "federal.source_documents.f1040sb.page_1.field_26", type="money")
    a13 = field(context, "federal.source_documents.f1040sb.page_1.field_28", type="money")
    a14 = field(context, "federal.source_documents.f1040sb.page_1.field_30", type="money")
    nominee = fact(
        context,
        "interest_nominee_distribution_amount",
        type="money",
        label="Interest received as a nominee (Nominee Distribution)",
        description="Total interest included on line 1 that you received as a nominee and that belongs to someone else. Enter 0 if none.",
    )
    accrued = fact(
        context,
        "accrued_interest_adjustment_amount",
        type="money",
        label="Accrued interest adjustment",
        description="Accrued interest paid to the seller when you bought bonds between interest dates, included on line 1. Enter 0 if none.",
    )
    oid = fact(
        context,
        "oid_adjustment_amount",
        type="money",
        label="OID adjustment",
        description="Amount by which the OID you report is less than the amount shown on Form 1099-OID. Enter 0 if none.",
    )
    abp = fact(
        context,
        "abp_adjustment_amount",
        type="money",
        label="Amortizable bond premium (ABP) adjustment",
        description="Taxable amortizable bond premium you elect to subtract from interest on line 1. Enter 0 if none.",
    )
    if (
        a1 is None and a2 is None and a3 is None and a4 is None and a5 is None
        and a6 is None and a7 is None and a8 is None and a9 is None and a10 is None
        and a11 is None and a12 is None and a13 is None and a14 is None
        and nominee is None and accrued is None and oid is None and abp is None
    ):
        return no_value(evidence=[add_doc, nominee_doc, accrued_doc, oid_doc, abp_doc])
    subtotal = dollars(0)
    for item in (a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14):
        if item is not None:
            subtotal = subtotal + item
    adjustments = dollars(0)
    if nominee is not None:
        adjustments = adjustments + nominee
    if accrued is not None:
        adjustments = adjustments + accrued
    if oid is not None:
        adjustments = adjustments + oid
    if abp is not None:
        adjustments = adjustments + abp
    return value(
        max(dollars(0), subtotal - adjustments),
        evidence=[add_doc, nominee_doc, accrued_doc, oid_doc, abp_doc],
    )


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_32",
    type="money",
    mode="user_entry",
)
def schedule_b_line_3_excludable_savings_bond_interest(context):
    amt = fact(
        context,
        "excludable_savings_bond_interest",
        type="money",
        label="Excludable savings bond interest from Form 8815",
        description="Excludable interest on series EE and I U.S. savings bonds issued after 1989, as figured on Form 8815.",
    )
    doc = embedded("Excludable interest on series EE and I U.S. savings bonds issued after 1989.")
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_33",
    type="money",
    mode="calculated",
    provides="taxable_interest_amount",
)
def schedule_b_line_4_taxable_interest(context):
    doc = embedded(
        "Subtract line 3 from line 2. Enter the result here and on Form 1040 or 1040-SR, line 2b"
    )
    line_2 = field(context, "federal.source_documents.f1040sb.page_1.field_31", type="money")
    line_3 = field(
        context, "federal.source_documents.f1040sb.page_1.field_32", type="money", blank="zero"
    )
    if line_2 is None:
        return no_value(evidence=[doc])
    return value(max(dollars(0), line_2 - line_3), evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_1(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_1",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_35",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_1(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_1",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_36",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_2(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_2",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_2(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_2",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_38",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_3(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_3",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_3(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_3",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_40",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_4(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_4",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_41",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_4(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_4",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_42",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_5(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_5",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_43",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_5(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_5",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_44",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_6(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_6",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_6(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_6",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_46",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_7(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_7",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_47",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_7(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_7",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_48",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_8(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_8",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_49",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_8(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_8",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_50",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_9(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_9",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_51",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_9(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_9",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_52",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_10(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_10",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_53",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_10(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_10",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_54",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_11(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_11",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_55",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_11(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_11",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_56",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_12(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_12",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_57",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_12(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_12",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_58",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_13(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_13",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_59",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_13(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_13",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_60",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_14(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_14",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_61",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_14(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_14",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_62",
    type="text",
    mode="user_entry",
)
def schedule_b_line_5_payer_15(context):
    payer = fact(
        context,
        "dividend_payer_name.occurrence_15",
        type="text",
        label="List name of payer",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Line 5. Report on line 5 all of your ordinary dividends.",
    )
    if payer is None:
        return no_value(evidence=[doc])
    return value(payer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_63",
    type="money",
    mode="user_entry",
)
def schedule_b_line_5_amount_15(context):
    amt = fact(
        context,
        "dividend_amount.occurrence_15",
        type="money",
        label="Amount",
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "This amount should be shown in box 1a of your Forms\n1099-DIV or substitute statements.",
    )
    if amt is None:
        return no_value(evidence=[doc])
    return value(amt, evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_64",
    type="money",
    mode="calculated",
    provides="total_ordinary_dividends_amount",
)
def schedule_b_line_6_total_ordinary_dividends(context):
    add_doc = embedded("Add the amounts on line 5. Enter the total here and on Form 1040 or 1040-SR, line 3b")
    nominee_doc = instruction(
        "federal.source_documents.i1040sb.section_0006",
        "Subtract this\namount from the subtotal and enter the result on line 6.",
    )
    d1 = field(context, "federal.source_documents.f1040sb.page_1.field_35", type="money")
    d2 = field(context, "federal.source_documents.f1040sb.page_1.field_37", type="money")
    d3 = field(context, "federal.source_documents.f1040sb.page_1.field_39", type="money")
    d4 = field(context, "federal.source_documents.f1040sb.page_1.field_41", type="money")
    d5 = field(context, "federal.source_documents.f1040sb.page_1.field_43", type="money")
    d6 = field(context, "federal.source_documents.f1040sb.page_1.field_45", type="money")
    d7 = field(context, "federal.source_documents.f1040sb.page_1.field_47", type="money")
    d8 = field(context, "federal.source_documents.f1040sb.page_1.field_49", type="money")
    d9 = field(context, "federal.source_documents.f1040sb.page_1.field_51", type="money")
    d10 = field(context, "federal.source_documents.f1040sb.page_1.field_53", type="money")
    d11 = field(context, "federal.source_documents.f1040sb.page_1.field_55", type="money")
    d12 = field(context, "federal.source_documents.f1040sb.page_1.field_57", type="money")
    d13 = field(context, "federal.source_documents.f1040sb.page_1.field_59", type="money")
    d14 = field(context, "federal.source_documents.f1040sb.page_1.field_61", type="money")
    d15 = field(context, "federal.source_documents.f1040sb.page_1.field_63", type="money")
    nominee = fact(
        context,
        "dividend_nominee_distribution_amount",
        type="money",
        label="Ordinary dividends received as a nominee (Nominee Distribution)",
        description="Total ordinary dividends included on line 5 that you received as a nominee and that belong to someone else. Enter 0 if none.",
    )
    if (
        d1 is None and d2 is None and d3 is None and d4 is None and d5 is None
        and d6 is None and d7 is None and d8 is None and d9 is None and d10 is None
        and d11 is None and d12 is None and d13 is None and d14 is None and d15 is None
        and nominee is None
    ):
        return no_value(evidence=[add_doc, nominee_doc])
    subtotal = dollars(0)
    for item in (d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15):
        if item is not None:
            subtotal = subtotal + item
    nominee_amt = nominee if nominee is not None else dollars(0)
    return value(max(dollars(0), subtotal - nominee_amt), evidence=[add_doc, nominee_doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_65",
    type="choice",
    mode="choice",
)
def schedule_b_line_7a_foreign_account_yes(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7a—Question 1. Check the “Yes” box if at any time",
    )
    answer = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value("yes", evidence=[doc, embedded("country? See instructions")])
    return no_value(evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_66",
    type="choice",
    mode="choice",
)
def schedule_b_line_7a_foreign_account_no(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7a—Question 1. Check the “Yes” box if at any time",
    )
    answer = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value("no", evidence=[doc, embedded("country? See instructions")])
    return no_value(evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_67",
    type="choice",
    mode="choice",
)
def schedule_b_line_7a_fincen_required_yes(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7a—Question 2. See FinCEN Form 114 and its",
    )
    has_account = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if has_account != "yes":
        return no_value(evidence=[doc])
    answer = choice(
        context,
        "fincen_form_114_required",
        label="Required to file FinCEN Form 114 (FBAR)?",
        description="Are you required to file FinCEN Form 114 to report that financial interest or signature authority?",
        options={"yes": "Yes", "no": "No"},
    )
    if answer is None:
        return no_value(evidence=[doc])
    return value(answer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_68",
    type="choice",
    mode="choice",
)
def schedule_b_line_7a_fincen_required_no(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7a—Question 2. See FinCEN Form 114 and its",
    )
    has_account = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if has_account != "yes":
        return no_value(evidence=[doc])
    answer = choice(
        context,
        "fincen_form_114_required",
        label="Required to file FinCEN Form 114 (FBAR)?",
        description="Are you required to file FinCEN Form 114 to report that financial interest or signature authority?",
        options={"yes": "Yes", "no": "No"},
    )
    if answer is None:
        return no_value(evidence=[doc])
    return value(answer, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_69",
    type="text",
    mode="user_entry",
)
def schedule_b_line_7b_countries_1(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7b. If you are required to file FinCEN Form 114, list",
    )
    has_account = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if has_account != "yes":
        return no_value(evidence=[doc])
    required = choice(
        context,
        "fincen_form_114_required",
        label="Required to file FinCEN Form 114 (FBAR)?",
        description="Are you required to file FinCEN Form 114 to report that financial interest or signature authority?",
        options={"yes": "Yes", "no": "No"},
    )
    if required != "yes":
        return no_value(evidence=[doc])
    countries = fact(
        context,
        "foreign_financial_account_countries.occurrence_1",
        type="text",
        label="Foreign country(-ies) where accounts are located (line 1)",
    )
    if countries is None:
        return no_value(evidence=[doc])
    return value(countries, evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_70",
    type="text",
    mode="user_entry",
)
def schedule_b_line_7b_countries_2(context):
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 7b. If you are required to file FinCEN Form 114, list",
    )
    has_account = choice(
        context,
        "foreign_financial_account",
        label="Foreign financial account during 2025",
        description="At any time during 2025, did you have a financial interest in or signature authority over a financial account located in a foreign country?",
        options={"yes": "Yes", "no": "No"},
    )
    if has_account != "yes":
        return no_value(evidence=[doc])
    required = choice(
        context,
        "fincen_form_114_required",
        label="Required to file FinCEN Form 114 (FBAR)?",
        description="Are you required to file FinCEN Form 114 to report that financial interest or signature authority?",
        options={"yes": "Yes", "no": "No"},
    )
    if required != "yes":
        return no_value(evidence=[doc])
    countries = fact(
        context,
        "foreign_financial_account_countries.occurrence_2",
        type="text",
        label="Foreign country(-ies) where accounts are located (continued line)",
    )
    if countries is None:
        return no_value(evidence=[doc])
    return value(countries, evidence=[doc])

@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_71",
    type="choice",
    mode="choice",
)
def schedule_b_line_8_foreign_trust_yes(context):
    selected = choice(
        context,
        "foreign_trust_distribution_grantor_or_transferor",
        label="During 2025, did you receive a distribution from, or were you the grantor of, or transferor to, a foreign trust? If “Yes,” you may have to file Form 3520. See instructions",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 8. If you received a distribution from a foreign trust,\nyou must provide additional information.",
    )
    if selected == "yes":
        return value("yes", evidence=[doc])
    return no_value(evidence=[doc])


@field_rule(
    target="federal.source_documents.f1040sb.page_1.field_72",
    type="choice",
    mode="choice",
)
def schedule_b_line_8_foreign_trust_no(context):
    selected = choice(
        context,
        "foreign_trust_distribution_grantor_or_transferor",
        label="During 2025, did you receive a distribution from, or were you the grantor of, or transferor to, a foreign trust? If “Yes,” you may have to file Form 3520. See instructions",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    doc = instruction(
        "federal.source_documents.i1040sb.section_0007",
        "Line 8. If you received a distribution from a foreign trust,\nyou must provide additional information.",
    )
    if selected == "no":
        return value("no", evidence=[doc])
    return no_value(evidence=[doc])
