@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First name",
        description="First name of the primary taxpayer listed first on Form 1 or Form 1-NR/PY.",
    )
    form_ev = embedded("FIRST NAME")
    form1_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1.",
    )
    nrpy_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1-NR/PY.",
    )
    if first_name is None:
        return no_value(evidence=[form_ev, form1_ev, nrpy_ev])
    return value(first_name, evidence=[form_ev, form1_ev, nrpy_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="Middle initial",
        description="Middle initial of the primary taxpayer listed first on Form 1 or Form 1-NR/PY.",
    )
    form_ev = embedded("M.I.")
    form1_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1.",
    )
    nrpy_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1-NR/PY.",
    )
    if middle_initial is None:
        return no_value(evidence=[form_ev, form1_ev, nrpy_ev])
    return value(middle_initial, evidence=[form_ev, form1_ev, nrpy_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
        description="Last name of the primary taxpayer listed first on Form 1 or Form 1-NR/PY.",
    )
    form_ev = embedded("LAST NAME")
    form1_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1.",
    )
    nrpy_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1-NR/PY.",
    )
    if last_name is None:
        return no_value(evidence=[form_ev, form1_ev, nrpy_ev])
    return value(last_name, evidence=[form_ev, form1_ev, nrpy_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Social Security number of the primary taxpayer listed first on Form 1 or Form 1-NR/PY.",
    )
    form_ev = embedded("SOCIAL SECURITY NUMBER")
    form1_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1.",
    )
    nrpy_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
        "Be sure to\nlist on each schedule the name and Social Security\nnumber that appears first on Form 1-NR/PY.",
    )
    if ssn is None:
        return no_value(evidence=[form_ev, form1_ev, nrpy_ev])
    return value(ssn, evidence=[form_ev, form1_ev, nrpy_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_5",
    type="money",
    mode="user_entry",
)
def taxable_alimony_received(context):
    form1_personal_exemption = semantic_value(
        context,
        "return.exemptions.personal",
        type="money",
    )
    nrpy_personal_exemption = semantic_value(
        context,
        "personal_exemption_amount",
        type="money",
    )
    part_year_ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    form_ev = embedded(
        "Taxable alimony received (from U.S. return; full-and part-year residents only.) See instructions."
    )
    form1_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Enter in Schedule X, line 1 the total amount of\ntaxable alimony and separate maintenance re\u00ad\nceived as reported on U.S. Form 1040, Schedule\n1, line 2a.",
    )
    nrpy_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
        "Line 1. Taxable Alimony Received (part-\nyear residents only)\nEnter in Schedule X, line 1 the amount of tax\u00ad\nable alimony and separate maintenance received\nduring the taxable year while you were a Massa\u00ad\nchusetts resident. The taxable amount is from U.S.\nForm 1040, Schedule 1, line 2a, reduced by the\namount received while you were a nonresident.",
    )
    if (
        form1_personal_exemption is None
        and nrpy_personal_exemption is not None
        and (part_year_ratio is None or part_year_ratio <= 0)
    ):
        return no_value(evidence=[form_ev, nrpy_ev])
    alimony = fact(
        context,
        "schedule_x.taxable_alimony_received",
        type="money",
        label="Taxable alimony received (U.S. Form 1040, Schedule 1, line 2a)",
        description="Total taxable alimony and separate maintenance received as reported on U.S. Form 1040, Schedule 1, line 2a (excluding child support). For part-year residents, enter only the amount received while a Massachusetts resident.",
    )
    if form1_personal_exemption is None and nrpy_personal_exemption is not None:
        ev = nrpy_ev
    else:
        ev = form1_ev
    if alimony is None:
        return no_value(evidence=[form_ev, ev])
    return value(alimony, evidence=[form_ev, ev])

@field_rule(
    target="ma.source_documents.2025_schedule_x.page_1.field_6",
    type="money",
    mode="calculated",
    provides="schedule_x.taxable_ira_keogh_distributions",
)
def schedule_x_taxable_ira_keogh_distributions(context):
    form_quote = embedded(
        "Taxable IRA/Keogh and Roth IRA conversion distributions (from worksheet)"
    )
    form_1_line2_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Complete the Schedule X, Line 2 Worksheet to\ncalculate the taxable portion of any amount you\nreceived from an Individual Retirement Account\n(IRA), Keogh, qualified charitable IRA distribution\nor Roth IRA conversion distribution.",
    )
    form_1_ws_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "1. Total IRA/Keogh plan distributions, qualified\ncharitable IRA distributions, Roth IRA\nconversion distributions\nreceived during 2025 . . . .\n\n2. Total contributions previously\ntaxed by Massachusetts . . .\n\n3. Total distributions re-\nceived in previous years . . .\n\n4. Subtract line 3 from line 2 If\nline 3 is larger than line 2,\nenter 0 . . . . . . . . . .\n\n5. Subtract line 4 from line 1 and\nenter the result here Not\nless than 0 . . . . . . . .\n\n6. Total qualified charitable\nIRA distributions in 2025\nincluded in line 1 . . . . . .\n\n7. Taxable IRA/Keogh distributions or\nRoth IRA conversion distributions Subtract line 6\nfrom line 5 Enter the result here and in\nSchedule X, line 2\nNot less than 0 . . . . . . .",
    )
    form_1_ws_note = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Note: You must complete separate worksheets if\nmarried filing a joint return and both you and your\nspouse received IRA/Keogh Plan, qualified charita\u00ad\nble IRA distributions, and/or Roth IRA conversion\ndistributions",
    )
    nrpy_line2_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
        "Line 2. Taxable IRA/Keogh, Quali fied\nCharitable IRA Distributions and Roth\nIRA Conversion Distri butions (part-year\nresidents only)\nComplete the Schedule X, Line 2 Worksheet to\ncalculate the taxable portion of any amount you\nreceived from an Individual Retirement Account\n(IRA), Keogh, qualified charitable IRA distribu\u00ad\ntion or Roth IRA conversion distribution while a\nMassachusetts resident, whether derived from\nsources inside or outside of Massachusetts.",
    )
    nrpy_ws_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "1. Total IRA/Keogh plan distributions, quali\u00ad\nfied charitable IRA distributions, Roth IRA\nconversion distributions\nreceived during 2025 . . .\n\n2. Total contributions\npreviously taxed by\nMassachusetts . . . . .\n\n3. Total distributions re-\nceived in previous years . .\n\n4. Subtract line 3 from line 2\nIf line 3 is larger than line 2,\nenter 0 . . . . . . . . .\n\n5. Subtract line 4 from line 1 and\nenter the result here Not\nless than 0 . . . . . . .\n\n6. Total qualified charitable IRA\ndistributions in 2025\nincluded in line 1 . . . . .\n\n7. Taxable IRA/Keogh distributions or Roth\nIRA conversion distributions Subtract line 6\nfrom line 5 Enter the result here and on\nSchedule X, line 2 Not\nless than 0 . . . . . . .",
    )
    nrpy_ws_note = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "Note: You must complete separate worksheets if\nmarried filing a joint return and both you and your\nspouse received IRA/Keogh Plan, qualified charita\u00ad\nble IRA distributions, and/or Roth IRA conversion\ndistributions.",
    )

    form_1_personal = semantic_value(context, "return.exemptions.personal", type="money")
    nrpy_personal = semantic_value(context, "personal_exemption_amount", type="money")
    part_year_ratio = semantic_value(context, "part_year_residency_ratio", type="rate")

    is_nrpy = form_1_personal is None and nrpy_personal is not None
    if is_nrpy and (part_year_ratio is None or part_year_ratio <= 0):
        return no_value(evidence=[form_quote, nrpy_line2_instr])

    if is_nrpy:
        line2_instr = nrpy_line2_instr
        ws_instr = nrpy_ws_instr
        ws_note = nrpy_ws_note
    else:
        line2_instr = form_1_line2_instr
        ws_instr = form_1_ws_instr
        ws_note = form_1_ws_note

    if form_1_personal is not None:
        active_personal_exemption = form_1_personal
    else:
        active_personal_exemption = nrpy_personal

    is_mfj = (
        active_personal_exemption is not None
        and active_personal_exemption == dollars(8800)
    )

    tp_line_1 = fact(
        context,
        "taxpayer.ira_keogh.total_distributions",
        type="money",
        label="Taxpayer's total 2025 IRA/Keogh, qualified charitable IRA, and Roth IRA conversion distributions",
        description="Total IRA/Keogh plan distributions, qualified charitable IRA distributions, and Roth IRA conversion distributions received during 2025 (for part-year residents, received while a Massachusetts resident).",
    )
    if tp_line_1 is not None and tp_line_1 > dollars(0):
        tp_line_2 = fact(
            context,
            "taxpayer.ira_keogh.previously_taxed_contributions",
            type="money",
            label="Taxpayer's IRA/Keogh contributions previously taxed by Massachusetts",
            description="Total contributions (including qualifying rollover or Roth conversion amounts) previously taxed by Massachusetts. Do not include pre-1975 Keogh contributions or pre-tax deferred plan rollovers.",
        )
        tp_line_3 = fact(
            context,
            "taxpayer.ira_keogh.prior_year_distributions",
            type="money",
            label="Taxpayer's total IRA/Keogh distributions received in previous years",
            description="Total IRA/Keogh plan distributions received in years prior to 2025.",
        )
        tp_line_6 = fact(
            context,
            "taxpayer.ira_keogh.qualified_charitable_distributions",
            type="money",
            label="Taxpayer's 2025 qualified charitable IRA distributions included in total distributions",
            description="Total qualified charitable IRA distributions in 2025 included in your total distributions on Line 1 of the worksheet.",
        )
        if tp_line_2 is None:
            tp_line_2 = dollars(0)
        if tp_line_3 is None:
            tp_line_3 = dollars(0)
        if tp_line_6 is None:
            tp_line_6 = dollars(0)
        tp_line_4 = max(dollars(0), tp_line_2 - tp_line_3)
        tp_line_5 = max(dollars(0), tp_line_1 - tp_line_4)
        tp_line_7 = max(dollars(0), tp_line_5 - tp_line_6)
    else:
        tp_line_7 = dollars(0)

    sp_line_1 = None
    sp_line_7 = dollars(0)
    if is_mfj:
        sp_line_1 = fact(
            context,
            "spouse.ira_keogh.total_distributions",
            type="money",
            label="Spouse's total 2025 IRA/Keogh, qualified charitable IRA, and Roth IRA conversion distributions",
            description="Spouse's total IRA/Keogh plan distributions, qualified charitable IRA distributions, and Roth IRA conversion distributions received during 2025 (for part-year residents, received while a Massachusetts resident).",
        )
        if sp_line_1 is not None and sp_line_1 > dollars(0):
            sp_line_2 = fact(
                context,
                "spouse.ira_keogh.previously_taxed_contributions",
                type="money",
                label="Spouse's IRA/Keogh contributions previously taxed by Massachusetts",
                description="Spouse's total contributions (including qualifying rollover or Roth conversion amounts) previously taxed by Massachusetts. Do not include pre-1975 Keogh contributions or pre-tax deferred plan rollovers.",
            )
            sp_line_3 = fact(
                context,
                "spouse.ira_keogh.prior_year_distributions",
                type="money",
                label="Spouse's total IRA/Keogh distributions received in previous years",
                description="Spouse's total IRA/Keogh plan distributions received in years prior to 2025.",
            )
            sp_line_6 = fact(
                context,
                "spouse.ira_keogh.qualified_charitable_distributions",
                type="money",
                label="Spouse's 2025 qualified charitable IRA distributions included in total distributions",
                description="Spouse's total qualified charitable IRA distributions in 2025 included in spouse's total distributions on Line 1 of the worksheet.",
            )
            if sp_line_2 is None:
                sp_line_2 = dollars(0)
            if sp_line_3 is None:
                sp_line_3 = dollars(0)
            if sp_line_6 is None:
                sp_line_6 = dollars(0)
            sp_line_4 = max(dollars(0), sp_line_2 - sp_line_3)
            sp_line_5 = max(dollars(0), sp_line_1 - sp_line_4)
            sp_line_7 = max(dollars(0), sp_line_5 - sp_line_6)

    if tp_line_1 is None and sp_line_1 is None:
        return no_value(evidence=[form_quote, line2_instr, ws_instr, ws_note])

    total_taxable = max(dollars(0), tp_line_7 + sp_line_7)
    return value(total_taxable, evidence=[form_quote, line2_instr, ws_instr, ws_note])

@field_rule(target='ma.source_documents.2025_schedule_x.page_1.field_7', type='money', mode='user_entry')
def schedule_x_line_3_other_gambling_winnings(context):
    winnings = fact(context, 'schedule_x.other_gambling_winnings', type='money', label='Other gambling winnings (sources other than Massachusetts state lottery)')
    ev = embedded('3 Other gambling winnings (sources other than Massachusetts state lottery). Not less than 0')
    if winnings is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), winnings), evidence=[ev])

@field_rule(target='ma.source_documents.2025_schedule_x.page_1.field_8', type='money', mode='user_entry')
def schedule_x_line_4_fees_and_other_income(context):
    income = fact(context, 'schedule_x.fees_and_other_income', type='money', label='Fees and other 5.0% income')
    ev = embedded('Fees and other 5.0% income. See instructions. Not less than 0.')
    if income is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), income), evidence=[ev])

@field_rule(target='ma.source_documents.2025_schedule_x.page_1.field_9', type='money', mode='user_entry')
def schedule_x_line_5_pfml_taxable_distributions(context):
    distributions = fact(context, 'schedule_x.pfml_taxable_distributions', type='money', label='PFML taxable distributions')
    return value(distributions, evidence=[embedded('PFML taxable distributions. See instructions')])

@field_rule(target='ma.source_documents.2025_schedule_x.page_1.field_10', type='money', mode='user_entry')
def schedule_x_line_6_excess_business_loss_adjustment(context):
    ebl = fact(context, 'schedule_x.excess_business_loss_adjustment', type='money', label='Excess business loss adjustment')
    return value(ebl, evidence=[embedded('Excess business loss adjustment. See instructions')])

@field_rule(target='ma.source_documents.2025_schedule_x.page_1.field_11', type='money', mode='calculated', provides='schedule_x.total_other_income')
def schedule_x_line_7_total_other_income(context):
    line_1 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_5', type='money', blank='zero')
    line_2 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_6', type='money', blank='zero')
    line_3 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_7', type='money', blank='zero')
    line_4 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_8', type='money', blank='zero')
    line_5 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_9', type='money', blank='zero')
    line_6 = field(context, 'ma.source_documents.2025_schedule_x.page_1.field_10', type='money', blank='zero')
    total = line_1 + line_2 + line_3 + line_4 + line_5 + line_6
    evidence = [embedded('Total other 5.0% income. Add lines 1 through 6. Not less than 0. Enter here and on Form 1,'), embedded('line 9 or Form 1-NR/PY, line 11')]
    return value(max(dollars(0), total), evidence=[embedded('Total other 5.0% income. Add lines 1 through 6. Not less than 0. Enter here and on Form 1,'), embedded('line 9 or Form 1-NR/PY, line 11')])
