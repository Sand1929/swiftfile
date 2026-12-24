@field_rule(target="federal.source_documents.f8995.page_1.field_1", type="text", mode="user_entry")
def f8995_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on return")
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(target="federal.source_documents.f8995.page_1.field_2", type="text", mode="user_entry")
def f8995_taxpayer_id(context):
    tin = fact(context, "taxpayer_id", type="text", label="Your taxpayer identification number")
    return value(tin, evidence=[embedded("Your taxpayer identification number")])

@field_rule(target="federal.source_documents.f8995.page_1.field_3", type="text", mode="user_entry")
def business_1_name(context):
    val = fact(context, "business_name.business_1", type="text", label="1(a) Trade, business, or aggregation name")
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(target="federal.source_documents.f8995.page_1.field_4", type="text", mode="user_entry")
def business_1_taxpayer_id(context):
    val = fact(context, "business_taxpayer_id.business_1", type="text", label="1(b) Taxpayer identification number")
    return value(val, evidence=[embedded("(b) Taxpayer identification number")])


@field_rule(target="federal.source_documents.f8995.page_1.field_5", type="money", mode="user_entry")
def business_1_qualified_business_income_loss(context):
    val = fact(context, "qualified_business_income_loss.business_1", type="money", label="1(c) Qualified business income or (loss)")
    return value(val, evidence=[embedded("(c) Qualified business income or (loss)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_6", type="text", mode="user_entry")
def business_2_name(context):
    val = fact(context, "business_name.business_2", type="text", label="1(a) Trade, business, or aggregation name")
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(target="federal.source_documents.f8995.page_1.field_7", type="text", mode="user_entry")
def business_2_taxpayer_id(context):
    val = fact(context, "business_taxpayer_id.business_2", type="text", label="1(b) Taxpayer identification number")
    return value(val, evidence=[embedded("(b) Taxpayer identification number")])


@field_rule(target="federal.source_documents.f8995.page_1.field_8", type="money", mode="user_entry")
def business_2_qualified_business_income_loss(context):
    val = fact(context, "qualified_business_income_loss.business_2", type="money", label="1(c) Qualified business income or (loss)")
    return value(val, evidence=[embedded("(c) Qualified business income or (loss)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_9", type="text", mode="user_entry")
def business_3_name(context):
    val = fact(context, "business_name.business_3", type="text", label="1(a) Trade, business, or aggregation name")
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(target="federal.source_documents.f8995.page_1.field_10", type="text", mode="user_entry")
def business_3_taxpayer_id(context):
    val = fact(context, "business_taxpayer_id.business_3", type="text", label="1(b) Taxpayer identification number")
    return value(val, evidence=[embedded("(b) Taxpayer identification number")])


@field_rule(target="federal.source_documents.f8995.page_1.field_11", type="money", mode="user_entry")
def business_3_qualified_business_income_loss(context):
    val = fact(context, "qualified_business_income_loss.business_3", type="money", label="1(c) Qualified business income or (loss)")
    return value(val, evidence=[embedded("(c) Qualified business income or (loss)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_12", type="text", mode="user_entry")
def business_4_name(context):
    val = fact(context, "business_name.business_4", type="text", label="1(a) Trade, business, or aggregation name")
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(target="federal.source_documents.f8995.page_1.field_13", type="text", mode="user_entry")
def business_4_taxpayer_id(context):
    val = fact(context, "business_taxpayer_id.business_4", type="text", label="1(b) Taxpayer identification number")
    return value(val, evidence=[embedded("(b) Taxpayer identification number")])


@field_rule(target="federal.source_documents.f8995.page_1.field_14", type="money", mode="user_entry")
def business_4_qualified_business_income_loss(context):
    val = fact(context, "qualified_business_income_loss.business_4", type="money", label="1(c) Qualified business income or (loss)")
    return value(val, evidence=[embedded("(c) Qualified business income or (loss)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_15", type="text", mode="user_entry")
def business_5_name(context):
    val = fact(context, "business_name.business_5", type="text", label="1(a) Trade, business, or aggregation name")
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(target="federal.source_documents.f8995.page_1.field_16", type="text", mode="user_entry")
def business_5_taxpayer_id(context):
    val = fact(context, "business_taxpayer_id.business_5", type="text", label="1(b) Taxpayer identification number")
    return value(val, evidence=[embedded("(b) Taxpayer identification number")])


@field_rule(target="federal.source_documents.f8995.page_1.field_17", type="money", mode="user_entry")
def business_5_qualified_business_income_loss(context):
    val = fact(context, "qualified_business_income_loss.business_5", type="money", label="1(c) Qualified business income or (loss)")
    return value(val, evidence=[embedded("(c) Qualified business income or (loss)")])

@field_rule(target='federal.source_documents.f8995.page_1.field_18', type='money', mode='calculated', provides='total_qualified_business_income_loss')
def f8995_line_2_total_qbi_or_loss(context):
    line_1i = field(context, 'federal.source_documents.f8995.page_1.field_5', type='money', blank='zero')
    line_1ii = field(context, 'federal.source_documents.f8995.page_1.field_8', type='money', blank='zero')
    line_1iii = field(context, 'federal.source_documents.f8995.page_1.field_11', type='money', blank='zero')
    line_1iv = field(context, 'federal.source_documents.f8995.page_1.field_14', type='money', blank='zero')
    line_1v = field(context, 'federal.source_documents.f8995.page_1.field_17', type='money', blank='zero')
    additional = fact(context, 'qualified_business_income_loss.additional_businesses', type='money', label='Combined QBI or (loss) from trades or businesses beyond the first five', description='If you have more than five trades or businesses, enter the combined net qualified business income or (loss) of the additional ones listed on your attached statement. Enter losses as negative numbers; enter 0 if none.')
    if additional is None:
        additional = dollars(0)
    total = line_1i + line_1ii + line_1iii + line_1iv + line_1v + additional
    return value(total, evidence=[embedded('Total qualified business income or (loss). Combine lines 1i through 1v,'), instruction('federal.source_documents.i8995.section_0010', 'include the income and loss\nfrom those trade(s) or business(es) in the total for line 2.')])

@field_rule(target='federal.source_documents.f8995.page_1.field_19', type='money', mode='user_entry')
def f8995_line_3_prior_year_qbi_loss_carryforward(context):
    amount = fact(context, 'prior_year_qualified_business_loss_carryforward', type='money', label='Qualified business net (loss) carryforward from the prior year', description='Enter as a positive amount; the form subtracts it. Include the qualified portion of trade or business loss carryforward allowed in calculating taxable income this year.')
    evidence = [embedded('Qualified business net (loss) carryforward from the prior year'), instruction('federal.source_documents.i8995.section_0011', 'Include here the qualified portion of trade or business (loss)\ncarryforward allowed in calculating taxable income in the current\nyear')]
    if amount is None:
        return no_value(evidence=[embedded('Qualified business net (loss) carryforward from the prior year'), instruction('federal.source_documents.i8995.section_0011', 'Include here the qualified portion of trade or business (loss)\ncarryforward allowed in calculating taxable income in the current\nyear')])
    return value(abs(amount), evidence=[embedded('Qualified business net (loss) carryforward from the prior year'), instruction('federal.source_documents.i8995.section_0011', 'Include here the qualified portion of trade or business (loss)\ncarryforward allowed in calculating taxable income in the current\nyear')])

@field_rule(target='federal.source_documents.f8995.page_1.field_20', type='money', mode='calculated', provides='total_qualified_business_income')
def f8995_line_4_total_qbi(context):
    line_2 = field(context, 'federal.source_documents.f8995.page_1.field_18', type='money', blank='zero')
    line_3 = field(context, 'federal.source_documents.f8995.page_1.field_19', type='money', blank='zero')
    combined = line_2 - line_3
    return value(max(combined, dollars(0)), evidence=[embedded('Total qualified business income. Combine lines 2 and 3. If zero or less, enter -0-')])

@field_rule(target='federal.source_documents.f8995.page_1.field_21', type='money', mode='calculated', provides='qualified_business_income_component')
def f8995_line_5_qbi_component(context):
    line_4 = field(context, 'federal.source_documents.f8995.page_1.field_20', type='money', blank='zero')
    return value(round_cents(line_4 * 0.2), evidence=[embedded('Qualified business income component. Multiply line 4 by 20% (0.20)')])

@field_rule(target='federal.source_documents.f8995.page_1.field_22', type='money', mode='user_entry')
def f8995_line_6_reit_ptp_income_loss(context):
    amount = fact(context, 'qualified_reit_dividends_and_ptp_income_loss', type='money', label='Qualified REIT dividends and PTP income or (loss)', description='Enter income as a positive number and losses as a negative number.')
    return value(amount, evidence=[embedded('Qualified REIT dividends and publicly traded partnership (PTP) income or (loss)'), instruction('federal.source_documents.i8995.section_0013', 'Enter income as a positive number and losses as a negative\nnumber.')])

@field_rule(target="federal.source_documents.f8995.page_1.field_23", type="money", mode="user_entry")
def f8995_line_7_prior_year_reit_ptp_loss_carryforward(context):
    amount = fact(context, "prior_year_qualified_reit_dividends_and_ptp_loss_carryforward", type="money", label="Qualified REIT dividends and qualified PTP (loss) carryforward from the prior year", description="Enter as a positive amount; the form subtracts it. Include the qualified portion of PTP loss carryforward allowed in calculating taxable income this year.")
    if amount is None:
        return no_value(evidence=[embedded("Qualified REIT dividends and qualified PTP (loss) carryforward from the prior"), instruction("federal.source_documents.i8995.section_0014", "Include here the qualified portion of PTP (loss) carryforward\nallowed in calculating taxable income in the current year")])
    return value(abs(amount), evidence=[embedded("Qualified REIT dividends and qualified PTP (loss) carryforward from the prior"), instruction("federal.source_documents.i8995.section_0014", "Include here the qualified portion of PTP (loss) carryforward\nallowed in calculating taxable income in the current year")])


@field_rule(target="federal.source_documents.f8995.page_1.field_24", type="money", mode="calculated", provides="total_qualified_reit_dividends_and_ptp_income")
def f8995_line_8_total_reit_ptp_income(context):
    line_6 = field(context, "federal.source_documents.f8995.page_1.field_22", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8995.page_1.field_23", type="money", blank="zero")
    combined = line_6 - line_7
    return value(max(combined, dollars(0)), evidence=[embedded("Total qualified REIT dividends and PTP income. Combine lines 6 and 7. If zero"), embedded("or less, enter -0-")])


@field_rule(target="federal.source_documents.f8995.page_1.field_25", type="money", mode="calculated", provides="reit_and_ptp_component")
def f8995_line_9_reit_ptp_component(context):
    line_8 = field(context, "federal.source_documents.f8995.page_1.field_24", type="money", blank="zero")
    return value(round_cents(line_8 * 0.2), evidence=[embedded("REIT and PTP component. Multiply line 8 by 20% (0.20)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_26", type="money", mode="calculated", provides="qualified_business_income_deduction_before_limitation")
def f8995_line_10_qbi_deduction_before_limitation(context):
    line_5 = field(context, "federal.source_documents.f8995.page_1.field_21", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8995.page_1.field_25", type="money", blank="zero")
    return value(line_5 + line_9, evidence=[embedded("Qualified business income deduction before the income limitation. Add lines 5 and 9")])


@field_rule(target="federal.source_documents.f8995.page_1.field_27", type="money", mode="calculated", provides="taxable_income_before_qbi_deduction")
def f8995_line_11_taxable_income_before_qbi(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    deductions = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money", blank="zero")
    sched_1a = semantic_value(context, "federal.schedule1a.line_38", type="money", blank="zero")
    return value(max(dollars(0), agi - deductions - sched_1a), evidence=[embedded("Taxable income before qualified business income deduction (see instructions)"), instruction("federal.source_documents.i8995.section_0016", "Form 1040 or 1040-SR filers: Form 1040 or 1040-SR,\nline 11a, minus lines 12e and 13b.")])

@field_rule(target="federal.source_documents.f8995.page_1.field_28", type="money", mode="calculated", provides="net_capital_gain_plus_qualified_dividends")
def net_capital_gain_plus_qualified_dividends(context):
    qualified_dividends = fact(context, "qualified_dividends", type="money", label="Qualified dividends", description="Qualified dividends reported on Form 1040, 1040-SR, or 1040-NR, line 3a.")
    if qualified_dividends is None:
        qualified_dividends = dollars(0)
    line_7 = semantic_value(context, "net_short_term_capital_gain_or_loss", type="money")
    line_15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money")
    line_16 = semantic_value(context, "net_capital_gain_or_loss", type="money")
    base = embedded("Enter your net capital gain, if any, increased by any qualified dividends (see instructions)")
    dividends_cite = instruction("federal.source_documents.i8995.section_0017", "Form 1040, 1040-SR, or 1040-NR, line 3a, plus your net")
    if line_15 is not None or line_16 is not None or line_7 is not None:
        sched_d_cite = instruction("federal.source_documents.i8995.section_0017", "line 15 or 16, unless line 15 or 16 is zero or less, in")
        if line_15 is None or line_15 <= dollars(0) or line_16 is None or line_16 <= dollars(0):
            net_gain = dollars(0)
        else:
            net_gain = min(line_15, line_16)
        return value(qualified_dividends + net_gain, evidence=[base, dividends_cite, sched_d_cite])
    line_7a = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
    no_sched_d_cite = instruction("federal.source_documents.i8995.section_0017", "1040), your net capital gain is the amount reported on Form")
    net_gain = max(dollars(0), line_7a)
    return value(qualified_dividends + net_gain, evidence=[base, dividends_cite, no_sched_d_cite])


@field_rule(target="federal.source_documents.f8995.page_1.field_29", type="money", mode="calculated", provides="taxable_income_less_net_capital_gain")
def taxable_income_less_net_capital_gain(context):
    line_11 = field(context, "federal.source_documents.f8995.page_1.field_27", type="money")
    line_12 = field(context, "federal.source_documents.f8995.page_1.field_28", type="money", blank="zero")
    cite = embedded("Subtract line 12 from line 11. If zero or less, enter -0-")
    if line_11 is None:
        return no_value(evidence=[cite])
    result = line_11 - line_12
    if result <= dollars(0):
        return value(dollars(0), evidence=[cite])
    return value(result, evidence=[cite])


@field_rule(target="federal.source_documents.f8995.page_1.field_30", type="money", mode="calculated", provides="income_limitation")
def income_limitation(context):
    line_13 = field(context, "federal.source_documents.f8995.page_1.field_29", type="money", blank="zero")
    return value(round_cents(line_13 * 0.20), evidence=[embedded("Income limitation. Multiply line 13 by 20% (0.20)")])


@field_rule(target="federal.source_documents.f8995.page_1.field_31", type="money", mode="calculated", provides="qualified_business_income_deduction")
def qualified_business_income_deduction(context):
    ev = [embedded("Qualified business income deduction. Enter the smaller of line 10 or line 14."), instruction("federal.source_documents.i8995.section_0018", "Enter this amount on your Form 1040, 1040-SR, or Form")]
    line_11 = field(context, "federal.source_documents.f8995.page_1.field_27", type="money")
    if line_11 is not None:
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
            },
        )
        thresh = dollars(394600) if fs == "married_filing_jointly" else dollars(197300)
        if line_11 > thresh:
            return no_value(evidence=ev)
    line_10_raw = field(context, "federal.source_documents.f8995.page_1.field_26", type="money")
    if line_10_raw is None or line_10_raw <= dollars(0):
        return no_value(evidence=ev)
    line_14 = field(context, "federal.source_documents.f8995.page_1.field_30", type="money", blank="zero")
    return value(min(line_10_raw, line_14), evidence=ev)


@field_rule(target="federal.source_documents.f8995.page_1.field_32", type="money", mode="calculated", provides="total_qualified_business_loss_carryforward")
def total_qualified_business_loss_carryforward(context):
    line_2 = field(context, "federal.source_documents.f8995.page_1.field_18", type="money", blank="zero")
    line_3 = field(context, "federal.source_documents.f8995.page_1.field_19", type="money", blank="zero")
    combined = line_2 - line_3
    cite = embedded("Total qualified business (loss) carryforward. Combine lines 2 and 3. If greater than zero, enter -0-")
    carry = instruction("federal.source_documents.i8995.section_0019", "This is the amount to be carried forward to the next year.")
    if combined >= dollars(0):
        return value(dollars(0), evidence=[cite, carry])
    return value(dollars(0) - combined, evidence=[cite, carry])

@field_rule(
    target="federal.source_documents.f8995.page_1.field_33",
    type="money",
    mode="calculated",
    provides="total_qualified_reit_dividends_and_ptp_loss_carryforward",
)
def total_qualified_reit_dividends_and_ptp_loss_carryforward(context):
    line_6 = field(
        context,
        "federal.source_documents.f8995.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "federal.source_documents.f8995.page_1.field_23",
        type="money",
        blank="zero",
    )
    source = embedded("zero, enter -0-")
    combined = line_6 - line_7
    if combined >= dollars(0):
        return value(dollars(0), evidence=[source])
    return value(line_7 - line_6, evidence=[source])
