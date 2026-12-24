@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_identifying_number(context):
    id_num = fact(
        context,
        "taxpayer_identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(id_num, evidence=[embedded("Identifying number as shown on return")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_3",
    type="money",
    mode="user_entry",
)
def qualified_long_term_care_premiums_paid(context):
    premiums = fact(
        context,
        "qualified_long_term_care_premiums_paid",
        type="money",
        label="Qualified long-term care insurance premiums paid for the current tax year (see instructions)",
    )
    return value(
        premiums,
        evidence=[
            embedded("1 Qualified long-term care insurance premiums paid for the current tax year (see instructions).......")
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_4",
    type="money",
    mode="calculated",
    provides="credit_for_qualified_long_term_care_insurance",
)
def credit_for_qualified_long_term_care_insurance(context):
    line_1 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_1.field_3",
        type="money",
    )
    source = embedded("3 Credit for qualified long-term care insurance (multiply line 1 by line 2)")
    rate_quote = embedded("2 Credit rate (20%)..........................................................................................................................\t2\t.20")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_1 * 0.20), evidence=[source, rate_quote])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def pass_through_entity_name_entity_1(context):
    name = fact(
        context,
        "pass_through_entity_name.entity_1",
        type="text",
        label="Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def pass_through_entity_type_entity_1(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.entity_1",
        type="text",
        label="Type",
    )
    return value(entity_type, evidence=[embedded("Type")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def pass_through_entity_ein_entity_1(context):
    ein = fact(
        context,
        "pass_through_entity_ein.entity_1",
        type="text",
        label="Employer ID number",
    )
    return value(ein, evidence=[embedded("Employer ID number")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def pass_through_entity_name_entity_2(context):
    name = fact(
        context,
        "pass_through_entity_name.entity_2",
        type="text",
        label="Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def pass_through_entity_type_entity_2(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.entity_2",
        type="text",
        label="Type",
    )
    return value(entity_type, evidence=[embedded("Type")])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def pass_through_entity_ein_entity_2(context):
    ein = fact(
        context,
        "pass_through_entity_ein.entity_2",
        type="text",
        label="Employer ID number",
    )
    return value(ein, evidence=[embedded("Employer ID number")])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_11', type='money', mode='user_entry')
def partner_share_of_credit(context):
    credit = fact(context, 'partner_share_of_credit', type='money', label='Partner: Enter your share of the credit from your partnership')
    return value(credit, evidence=[embedded('4 Enter your share of the credit from your partnership')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_12', type='money', mode='user_entry')
def s_corporation_shareholder_share_of_credit(context):
    credit = fact(context, 's_corporation_shareholder_share_of_credit', type='money', label='S corporation shareholder: Enter your share of the credit from your S corporation')
    return value(credit, evidence=[embedded('5 Enter your share of the credit from your S corporation')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_13', type='money', mode='user_entry')
def beneficiary_share_of_credit(context):
    credit = fact(context, 'beneficiary_share_of_credit', type='money', label='Beneficiary: Enter your share of the credit from the fiduciary’s Form IT-249, Schedule D, column C')
    return value(credit, evidence=[embedded('6 Enter your share of the credit from the fiduciary’s Form IT-249, Schedule D,')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_14', type='money', mode='calculated', provides='total_partner_shareholder_beneficiary_credit')
def total_partner_shareholder_beneficiary_credit(context):
    line_4_raw = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_11', type='money')
    line_5_raw = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_12', type='money')
    line_6_raw = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_13', type='money')
    source = embedded('7 Total (add lines 4, 5, and 6)')
    if line_4_raw is None and line_5_raw is None and (line_6_raw is None):
        return no_value(evidence=[source])
    line_4 = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_11', type='money', blank='zero')
    line_5 = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_12', type='money', blank='zero')
    line_6 = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_13', type='money', blank='zero')
    return value(line_4 + line_5 + line_6, evidence=[source])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_15', type='money', mode='calculated', provides='schedule_d_total_credit')
def schedule_d_total_credit(context):
    line_3_raw = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_4', type='money')
    line_7_raw = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_14', type='money')
    evidence_list = [embedded('Total (enter the amount from Schedule A, line 3, plus the'), embedded('amount from Schedule C, line 7)')]
    if line_3_raw is None and line_7_raw is None:
        return no_value(evidence=[embedded('Total (enter the amount from Schedule A, line 3, plus the'), embedded('amount from Schedule C, line 7)')])
    line_3 = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_4', type='money', blank='zero')
    line_7 = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_14', type='money', blank='zero')
    return value(line_3 + line_7, evidence=[embedded('Total (enter the amount from Schedule A, line 3, plus the'), embedded('amount from Schedule C, line 7)')])

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def beneficiary_name_beneficiary_1(context):
    name = fact(
        context,
        "beneficiary_name.beneficiary_1",
        type="text",
        label="Beneficiary’s name (same as on Form IT-205, Schedule C)",
    )
    return value(
        name,
        evidence=[
            embedded("Beneficiary’s name (same as on"),
            embedded("Form IT-205, Schedule C)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def beneficiary_identifying_number_beneficiary_1(context):
    identifying_number = fact(
        context,
        "beneficiary_identifying_number.beneficiary_1",
        type="text",
        label="Identifying number",
    )
    return value(
        identifying_number,
        evidence=[embedded("Identifying number")],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def beneficiary_credit_share_beneficiary_1(context):
    credit_share = fact(
        context,
        "beneficiary_credit_share.beneficiary_1",
        type="money",
        label="Share of qualified long-term care insurance credit",
    )
    return value(
        credit_share,
        evidence=[
            embedded("Share of qualified long-term"),
            embedded("care insurance credit"),
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def beneficiary_name_beneficiary_2(context):
    name = fact(
        context,
        "beneficiary_name.beneficiary_2",
        type="text",
        label="Beneficiary’s name (same as on Form IT-205, Schedule C)",
    )
    return value(
        name,
        evidence=[
            embedded("Beneficiary’s name (same as on"),
            embedded("Form IT-205, Schedule C)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def beneficiary_identifying_number_beneficiary_2(context):
    identifying_number = fact(
        context,
        "beneficiary_identifying_number.beneficiary_2",
        type="text",
        label="Identifying number",
    )
    return value(
        identifying_number,
        evidence=[embedded("Identifying number")],
    )

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_21', type='money', mode='user_entry')
def beneficiary_credit_share_beneficiary_2(context):
    credit_share = fact(context, 'beneficiary_credit_share.beneficiary_2', type='money', label='Share of qualified long-term care insurance credit')
    return value(credit_share, evidence=[embedded('Share of qualified long-term'), embedded('care insurance credit')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_22', type='text', mode='user_entry')
def fiduciary_identifying_number(context):
    id_num = fact(context, 'fiduciary_identifying_number', type='text', label='Identifying number')
    return value(id_num, evidence=[embedded('Fiduciary'), embedded('Identifying number')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_1.field_23', type='money', mode='user_entry')
def fiduciary_credit_share(context):
    share = fact(context, 'fiduciary_credit_share', type='money', label='Share of qualified long-term care insurance credit')
    return value(share, evidence=[embedded('Fiduciary'), embedded('Share of qualified long-term'), embedded('care insurance credit')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_2.field_1', type='money', mode='copied')
def individual_partnership_credit_line_8(context):
    credit = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_4', type='money')
    evidence_list = [embedded('Individual and partnership'), embedded('8 Enter the amount from Schedule\u202fA, line\u202f3')]
    if credit is None:
        return no_value(evidence=[embedded('Individual and partnership'), embedded('8 Enter the amount from Schedule\u202fA, line\u202f3')])
    return value(credit, evidence=[embedded('Individual and partnership'), embedded('8 Enter the amount from Schedule\u202fA, line\u202f3')])

@field_rule(target='ny.source_documents.it249_2025_fill_in.page_2.field_2', type='money', mode='copied')
def partner_shareholder_beneficiary_credit_line_9(context):
    credit = field(context, 'ny.source_documents.it249_2025_fill_in.page_1.field_14', type='money')
    evidence_list = [embedded('Partner, S corporation'), embedded('shareholder, beneficiary'), embedded('9 Enter the amount from Schedule C, line 7')]
    if credit is None:
        return no_value(evidence=[embedded('Partner, S corporation'), embedded('shareholder, beneficiary'), embedded('9 Enter the amount from Schedule C, line 7')])
    return value(credit, evidence=[embedded('Partner, S corporation'), embedded('shareholder, beneficiary'), embedded('9 Enter the amount from Schedule C, line 7')])

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_3",
    type="money",
    mode="copied",
)
def fiduciary_credit_amount(context):
    credit = fact(
        context,
        "fiduciary_credit_amount",
        type="money",
        label="Fiduciary: Enter the amount from Schedule D, Fiduciary line, column C",
    )
    source = embedded("10 Enter the amount from Schedule D, Fiduciary line, column C 10")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_4",
    type="money",
    mode="calculated",
    provides="total_credit_available_current_year",
)
def total_credit_available_current_year(context):
    line_8_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_1",
        type="money",
    )
    line_9_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_10_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_3",
        type="money",
    )
    source = embedded("11 Total credit available for the current year (add lines 8, 9, and 10)")
    if line_8_raw is None and line_9_raw is None and line_10_raw is None:
        return no_value(evidence=[source])
    line_8 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    return value(line_8 + line_9 + line_10, evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_5",
    type="money",
    mode="calculated",
    provides="resident_credit_before_limit",
)
def resident_credit_before_limit(context):
    line_11 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_4",
        type="money",
    )
    nyagi = semantic_value(
        context,
        "new_york_adjusted_gross_income",
        type="money",
    )
    source = embedded(
        "12a If your NYAGI is less than $250,000, enter the amount from line 11, otherwise enter 0............. 12a"
    )
    if line_11 is None or nyagi is None:
        return no_value(evidence=[source])
    if nyagi < dollars(250000):
        return value(line_11, evidence=[source])
    return value(dollars(0), evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_6",
    type="money",
    mode="calculated",
    provides="resident_current_year_credit_limited",
)
def resident_current_year_credit_limited(context):
    line_12a = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_5",
        type="money",
    )
    source = embedded(
        "12b Enter the amount from line 12a or $1,500, whichever is less...................................................... 12b"
    )
    if line_12a is None:
        return no_value(evidence=[source])
    return value(min(line_12a, dollars(1500)), evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def resident_carryover_credit_prior_year(context):
    credit = fact(
        context,
        "resident_carryover_credit_prior_year",
        type="money",
        label="Enter the carryover credit from last year’s Form IT-249",
    )
    return value(
        credit,
        evidence=[
            embedded("13 Enter the carryover credit from last year’s Form IT-249")
        ],
    )

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="resident_total_credit",
)
def resident_total_credit_line_14(context):
    line_12b_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_6",
        type="money",
    )
    line_13_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_7",
        type="money",
    )
    source = embedded("14 Total credit (add lines 12b and 13; complete Schedule H)")
    if line_12b_raw is None and line_13_raw is None:
        return no_value(evidence=[source])
    line_12b = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_7",
        type="money",
        blank="zero",
    )
    return value(line_12b + line_13, evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_9",
    type="money",
    mode="calculated",
    provides="nonresident_credit_before_limit",
)
def nonresident_credit_before_limit_line_15(context):
    line_11 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_4",
        type="money",
    )
    nyagi = semantic_value(
        context,
        "new_york_adjusted_gross_income_federal",
        type="money",
    )
    if nyagi is None:
        nyagi = semantic_value(
            context,
            "new_york_adjusted_gross_income",
            type="money",
        )
    source = embedded(
        "15 If your NYAGI is less than $250,000, enter the amount from line 11, otherwise enter 0"
    )
    if line_11 is None or nyagi is None:
        return no_value(evidence=[source])
    if nyagi < dollars(250000):
        return value(line_11, evidence=[source])
    return value(dollars(0), evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_10",
    type="rate",
    mode="copied",
)
def income_percentage_line_16(context):
    pct = semantic_value(context, "income_percentage", type="rate")
    source_1 = embedded(
        "16 Income percentage from this year’s Form IT-203, line 45, or Form IT-205-A, line 12 (if the income"
    )
    source_2 = embedded(
        "percentage is more than 100% (1.0000), enter 1.0000)"
    )
    if pct is None:
        return no_value(evidence=[source_1, source_2])
    if pct > 1.0:
        return value(1.0, evidence=[source_1, source_2])
    return value(pct, evidence=[source_1, source_2])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="nonresident_part_year_resident_credit",
)
def nonresident_part_year_resident_credit_line_17a(context):
    line_15 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_9",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_10",
        type="rate",
    )
    source = embedded(
        "17a Nonresident and part-year resident credit (multiply line 15 by line 16)"
    )
    if line_15 is None or line_16 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_15 * line_16), evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="nonresident_current_year_credit_limited",
)
def nonresident_current_year_credit_limited_line_17b(context):
    line_17a = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_11",
        type="money",
    )
    source = embedded(
        "17b Enter the amount from line 17a or $1,500, whichever is less"
    )
    if line_17a is None:
        return no_value(evidence=[source])
    return value(min(line_17a, dollars(1500)), evidence=[source])

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def nonresident_carryover_credit_prior_year_line_18(context):
    credit = fact(
        context,
        "nonresident_carryover_credit_prior_year",
        type="money",
        label="Enter the carryover credit from last year’s Form IT-249",
    )
    return value(
        credit,
        evidence=[
            embedded("18 Enter the carryover credit from last year’s Form IT-249 ............................................................. 18")
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="nonresident_total_credit",
)
def nonresident_total_credit_line_19(context):
    line_17b_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_12",
        type="money",
    )
    line_18_raw = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_13",
        type="money",
    )
    source = embedded(
        "19 Total credit (add lines 17b and 18; complete Schedule H).................................................................. 19"
    )
    if line_17b_raw is None and line_18_raw is None:
        return no_value(evidence=[source])
    line_17b = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_13",
        type="money",
        blank="zero",
    )
    return value(line_17b + line_18, evidence=[source])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def tax_due_before_credits_line_20(context):
    tax = fact(
        context,
        "tax_due_before_credits",
        type="money",
        label="Tax due before credits (see instructions)",
    )
    return value(
        tax,
        evidence=[
            embedded("20 Tax due before credits (see instructions)........................................................................................ 20")
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def credits_applied_against_tax_before_this_credit_line_21(context):
    credits = fact(
        context,
        "credits_applied_against_tax_before_this_credit",
        type="money",
        label="Credits applied against the tax before this credit (see instructions)",
    )
    return value(
        credits,
        evidence=[
            embedded("21 Credits applied against the tax before this credit (see instructions) .............................................. 21")
        ],
    )


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="net_tax",
)
def net_tax_line_22(context):
    line_20 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_15",
        type="money",
    )
    line_21 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    source = embedded("22 Net tax (subtract line 21 from line 20) .............................................................................................. 22")
    if line_20 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_20 - line_21), evidence=[source])

@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="credit_used_current_year",
)
def credit_used_current_year_line_23(context):
    line_14 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_8",
        type="money",
    )
    line_19 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_14",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_10",
        type="rate",
    )
    line_22 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_17",
        type="money",
    )
    source_embedded = embedded(
        "23 Credit used for the current tax year (see instructions).................................................................... 23"
    )
    source_resident = instruction(
        "ny.source_documents.it249i_2025.section_0011",
        "Full year residents: Enter the lesser amount from line 14 or 22.",
    )
    source_nonresident = instruction(
        "ny.source_documents.it249i_2025.section_0011",
        "Nonresidents and part-year residents: Enter the lesser\namount from line 19 or 22.",
    )

    if line_22 is None:
        return no_value(evidence=[source_embedded])

    if line_14 is not None and (line_19 is None or line_16 is None):
        return value(
            min(line_14, line_22),
            evidence=[source_embedded, source_resident],
        )
    if line_19 is not None:
        return value(
            min(line_19, line_22),
            evidence=[source_embedded, source_nonresident],
        )
    return no_value(evidence=[source_embedded])


@field_rule(
    target="ny.source_documents.it249_2025_fill_in.page_2.field_19",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_next_year",
)
def credit_carryover_to_next_year_line_24(context):
    line_14 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_8",
        type="money",
    )
    line_19 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_14",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_10",
        type="rate",
    )
    line_23 = field(
        context,
        "ny.source_documents.it249_2025_fill_in.page_2.field_18",
        type="money",
    )
    source_1 = embedded(
        "24 Amount of credit available for carryover to next year. Full-year residents: Subtract line 23"
    )
    source_2 = embedded(
        "from line 14. Nonresidents and part-year residents: Subtract line 23 from line 19.............. 24"
    )

    if line_23 is None:
        return no_value(evidence=[source_1, source_2])

    if line_14 is not None and (line_19 is None or line_16 is None):
        return value(
            max(dollars(0), line_14 - line_23),
            evidence=[source_1, source_2],
        )
    if line_19 is not None:
        return value(
            max(dollars(0), line_19 - line_23),
            evidence=[source_1, source_2],
        )
    return no_value(evidence=[source_1, source_2])
