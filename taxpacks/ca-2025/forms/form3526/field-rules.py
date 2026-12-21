@field_rule(target='ca.source_documents.2025_3526.page_1.field_1', type='text', mode='user_entry')
def taxpayer_name(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name(s) as shown on tax return')
    evidence = [embedded('Name(s) as shown on tax return')]
    if name is None:
        return no_value(evidence=[embedded('Name(s) as shown on tax return')])
    return value(name, evidence=[embedded('Name(s) as shown on tax return')])

@field_rule(target='ca.source_documents.2025_3526.page_1.field_2', type='text', mode='user_entry')
def taxpayer_tin(context):
    tin = fact(context, 'taxpayer_tin', type='text', label='SSN, ITIN, or FEIN')
    evidence = [embedded('SSN, ITIN, or FEIN')]
    if tin is None:
        return no_value(evidence=[embedded('SSN, ITIN, or FEIN')])
    return value(tin, evidence=[embedded('SSN, ITIN, or FEIN')])

@field_rule(target='ca.source_documents.2025_3526.page_1.field_3', type='money', mode='user_entry')
def investment_interest_expense_paid_or_accrued(context):
    expense = fact(context, 'investment_interest_expense_paid_or_accrued', type='money', label='Investment interest expense paid or accrued in 2025', description='Investment interest expense paid or accrued in 2025 for California purposes, excluding passive activity interest, capitalized interest, and interest related to tax-exempt interest income.')
    evidence = [embedded('Investment interest expense paid or accrued in 2025. See instructions')]
    if expense is None:
        return no_value(evidence=[embedded('Investment interest expense paid or accrued in 2025. See instructions')])
    return value(expense, evidence=[embedded('Investment interest expense paid or accrued in 2025. See instructions')])

@field_rule(target='ca.source_documents.2025_3526.page_1.field_4', type='money', mode='user_entry')
def disallowed_investment_interest_expense_prior_year(context):
    prior_disallowed = fact(context, 'disallowed_investment_interest_expense_prior_year', type='money', label='Disallowed investment interest expense from 2024 form FTB 3526, line 7', description='Disallowed investment interest expense carried forward from 2024 form FTB 3526, line 7. If zero or less, enter 0.')
    evidence = [embedded('Disallowed investment interest expense from 2024 form FTB 3526, line 7. If zero or less, enter 0')]
    if prior_disallowed is None:
        return no_value(evidence=[embedded('Disallowed investment interest expense from 2024 form FTB 3526, line 7. If zero or less, enter 0')])
    return value(max(prior_disallowed, dollars(0)), evidence=[embedded('Disallowed investment interest expense from 2024 form FTB 3526, line 7. If zero or less, enter 0')])

@field_rule(target='ca.source_documents.2025_3526.page_1.field_5', type='money', mode='calculated', provides='total_investment_interest_expense')
def total_investment_interest_expense(context):
    line_1 = field(context, 'ca.source_documents.2025_3526.page_1.field_3', type='money', blank='zero')
    line_2 = field(context, 'ca.source_documents.2025_3526.page_1.field_4', type='money', blank='zero')
    return value(line_1 + line_2, evidence=[embedded('Total investment interest expense. Add line 1 and line 2.')])

@field_rule(target="ca.source_documents.2025_3526.page_1.field_6", type="money", mode="user_entry")
def gross_investment_income(context):
    income = fact(
        context,
        "gross_investment_income",
        type="money",
        label="Gross income from property held for investment",
        description="Gross income from property held for investment (excluding any net gain from the disposition of property held for investment), including interest, dividends, annuities, royalties, and qualifying investment income from Schedules K-1, estates, trusts, or specified passive activities.",
    )
    form_text = embedded("Line 4a. Gross income from property held for investment (excluding any net gain from the disposition of property held for investment). See instructions.")
    instr = instruction("ca.source_documents.2025_3526.section_0002", "Enter your gross income from property held\nfor investment.")
    if income is None:
        return no_value(evidence=[form_text, instr])
    return value(income, evidence=[form_text, instr])


@field_rule(target="ca.source_documents.2025_3526.page_1.field_7", type="money", mode="user_entry")
def net_gain_from_disposition_of_investment_property(context):
    net_gain = fact(
        context,
        "net_gain_from_disposition_of_investment_property",
        type="money",
        label="Net gain from the disposition of property held for investment",
        description="Excess of total gains over total losses from the disposition of property held for investment, including capital gain distributions from mutual funds.",
    )
    form_text = embedded("Line 4b. Net gain from the disposition of property held for investment. See instructions.")
    instr = instruction("ca.source_documents.2025_3526.section_0003", "Enter your net gain from the disposition of\nproperty held for investment.")
    if net_gain is None:
        return no_value(evidence=[form_text, instr])
    return value(net_gain, evidence=[form_text, instr])


@field_rule(target="ca.source_documents.2025_3526.page_1.field_8", type="money", mode="user_entry")
def net_capital_gain_from_disposition_of_investment_property(context):
    net_capital_gain = fact(
        context,
        "net_capital_gain_from_disposition_of_investment_property",
        type="money",
        label="Net capital gain from the disposition of property held for investment",
        description="Excess of net long-term capital gain over net short-term capital loss from the disposition of property held for investment, including capital gain distributions from mutual funds.",
    )
    form_text = embedded("Line 4c. Net capital gain from the disposition of property held for investment. See instructions.")
    instr = instruction("ca.source_documents.2025_3526.section_0004", "Enter your net capital gain from the disposition\nof property held for investment.")
    if net_capital_gain is None:
        return no_value(evidence=[form_text, instr])
    return value(net_capital_gain, evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_9",
    type="money",
    mode="calculated",
    provides="net_gain_minus_net_capital_gain_investment_property",
)
def net_gain_minus_net_capital_gain_investment_property(context):
    line_4b = field(context, "ca.source_documents.2025_3526.page_1.field_7", type="money", blank="zero")
    line_4c = field(context, "ca.source_documents.2025_3526.page_1.field_8", type="money", blank="zero")
    form_text = embedded("Line 4d. Subtract line 4c from line 4b. If zero or less, enter 0.")
    return value(max(line_4b - line_4c, dollars(0)), evidence=[form_text])


@field_rule(target="ca.source_documents.2025_3526.page_1.field_10", type="money", mode="user_entry")
def elected_net_capital_gain_in_investment_income(context):
    line_4b = field(context, "ca.source_documents.2025_3526.page_1.field_7", type="money", blank="zero")
    line_4c = field(context, "ca.source_documents.2025_3526.page_1.field_8", type="money", blank="zero")
    form_text = embedded("Line 4e. Enter all or part of the amount on line 4c that you elect to include in investment income. Do not include more than the amount on line 4b. See instructions.")
    instr = instruction(
        "ca.source_documents.2025_3526.section_0005",
        "To make the election, enter all or part of the\namount on line 4c, but not more than the\namount on line 4b, that you elect to include in\ninvestment income.",
    )
    if min(line_4b, line_4c) <= dollars(0):
        return value(dollars(0), evidence=[form_text, instr])
    elected = fact(
        context,
        "elected_net_capital_gain_in_investment_income",
        type="money",
        label="Elected net capital gain to include in investment income",
        description="All or part of line 4c that you elect to include in investment income, not to exceed the amount on line 4b.",
    )
    if elected is None:
        return no_value(evidence=[form_text, instr])
    return value(max(min(elected, line_4c, line_4b), dollars(0)), evidence=[form_text, instr])


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_11",
    type="money",
    mode="calculated",
    provides="investment_interest_investment_income",
)
def investment_interest_investment_income(context):
    line_4a = field(context, "ca.source_documents.2025_3526.page_1.field_6", type="money", blank="zero")
    line_4d = field(context, "ca.source_documents.2025_3526.page_1.field_9", type="money", blank="zero")
    line_4e = field(context, "ca.source_documents.2025_3526.page_1.field_10", type="money", blank="zero")
    form_text = embedded("Line 4f. Investment income. Add line 4a, line 4d, and line 4e.")
    return value(line_4a + line_4d + line_4e, evidence=[form_text])

@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_12",
    type="money",
    mode="user_entry",
)
def investment_expenses_line_5(context):
    form_quote = embedded("Investment expenses. See instructions")
    inst_quote = instruction(
        "ca.source_documents.2025_3526.section_0006",
        "Include on form FTB 3526, line 5, the smaller\nof either the investment expenses included\non Schedule CA (540), Part II, line 21;\nSchedule CA (540NR), Part III, line 21; or the\ntotal on Schedule CA (540), Part II, line 25;\nSchedule CA (540NR), Part III, line 25.",
    )
    expenses = fact(
        context,
        "investment_expenses",
        type="money",
        label="Investment expenses",
        description="Allowed deductions other than interest expense directly connected with the production of investment income, including investment expenses from Schedules K-1 (100S, 541, 565, or 568) and the allowable portion of Schedule CA (540) Part II or Schedule CA (540NR) Part III investment expenses after the 2% AGI limitation.",
    )
    if expenses is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(expenses, evidence=[form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_13",
    type="money",
    mode="calculated",
    provides="net_investment_income",
)
def net_investment_income_line_6(context):
    line_4f = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_12",
        type="money",
        blank="zero",
    )
    net_income = max(line_4f - line_5, dollars(0))
    return value(
        net_income,
        evidence=[embedded("Net investment income. Subtract line 5 from line 4f.")],
    )


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_14",
    type="money",
    mode="calculated",
    provides="disallowed_investment_interest_expense_carryforward",
)
def disallowed_investment_interest_expense_carryforward_line_7(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_13",
        type="money",
        blank="zero",
    )
    disallowed = max(line_3 - line_6, dollars(0))
    return value(
        disallowed,
        evidence=[
            embedded(
                "Line 7. Disallowed investment interest expense to be carried forward to 2026. Subtract line 6 from line 3. If zero or less, enter 0."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_15",
    type="money",
    mode="calculated",
    provides="investment_interest_expense_deduction",
)
def investment_interest_expense_deduction_line_8(context):
    line_3_raw = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_5",
        type="money",
    )
    line_6_raw = field(
        context,
        "ca.source_documents.2025_3526.page_1.field_13",
        type="money",
    )
    form_quote = embedded(
        "Line 8. Investment interest expense deduction. Enter the smaller of line 3 or line 6. Form 541 filers, stop here and see instructions. All other filers, go to line 9."
    )
    if (line_3_raw is None or line_3_raw <= dollars(0)) and (line_6_raw is None or line_6_raw <= dollars(0)):
        return no_value(evidence=[form_quote])
    line_3 = line_3_raw if line_3_raw is not None else dollars(0)
    line_6 = line_6_raw if line_6_raw is not None else dollars(0)
    smaller = max(min(line_3, line_6), dollars(0))
    if smaller <= dollars(0):
        return value(dollars(0), evidence=[form_quote])
    at_risk_quote = instruction(
        "ca.source_documents.2025_3526.section_0007",
        "After you figure the allowable investment\ninterest expense on form FTB 3526, enter\nthe portion attributable to the at-risk activity\non federal Form 6198, line 4. Reduce form\nFTB 3526, line 8 by the same amount.",
    )
    at_risk_portion = fact(
        context,
        "investment_interest_at_risk_activity_portion",
        type="money",
        label="Investment interest expense attributable to an at-risk activity (federal Form 6198, line 4)",
        description="Portion of allowable investment interest expense attributable to an activity for which you are not at risk, entered on federal Form 6198, At-Risk Limitations (completed using California amounts), line 4. Enter 0 if none.",
    )
    at_risk = dollars(0) if at_risk_portion is None else max(at_risk_portion, dollars(0))
    return value(max(smaller - at_risk, dollars(0)), evidence=[form_quote, at_risk_quote])


@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_16",
    type="money",
    mode="user_entry",
)
def federal_investment_interest_expense_deduction_line_9(context):
    form_quote = embedded("Enter the amount from federal Form 4952, line 8.")
    federal_deduction = fact(
        context,
        "federal_investment_interest_expense_deduction",
        type="money",
        label="Federal investment interest expense deduction (federal Form 4952, line 8)",
        description="Investment interest expense deduction from federal Form 4952, line 8. Leave blank if filing Form 541.",
    )
    if federal_deduction is None:
        federal_deduction = fact(
            context,
            "investment_interest_federal",
            type="money",
            label="Investment interest (federal Schedule A, line 9)",
        )
    if federal_deduction is None:
        federal_deduction = fact(
            context,
            "investment_interest_federal_amount",
            type="money",
            label="Investment interest (federal Schedule A, line 9)",
        )
    if federal_deduction is None:
        return no_value(evidence=[form_quote])
    return value(federal_deduction, evidence=[form_quote])

@field_rule(
    target="ca.source_documents.2025_3526.page_1.field_17",
    type="money",
    mode="calculated",
    provides="california_investment_interest_expense_deduction_adjustment"
)
def california_investment_interest_adjustment_line_10(context):
    line_8 = field(context, "ca.source_documents.2025_3526.page_1.field_15", type="money")
    line_9 = field(context, "ca.source_documents.2025_3526.page_1.field_16", type="money", blank="zero")
    form_quote = embedded("California investment interest expense deduction adjustment. Enter the difference between line 8 and line 9.")
    if line_8 is None:
        return no_value(evidence=[form_quote])
    if line_8 > line_9:
        source = instruction(
            "ca.source_documents.2025_3526.section_0008",
            "If line 8 is more than line 9, subtract\nline 9 from line 8. Enter the result on\nline 10"
        )
        return value(line_8 - line_9, evidence=[form_quote, source])
    source = instruction(
        "ca.source_documents.2025_3526.section_0008",
        "If line 9 is more than line 8, subtract line 8\nfrom line 9. Enter the result on line 10"
    )
    return value(line_9 - line_8, evidence=[form_quote, source])
