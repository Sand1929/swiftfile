@field_rule(target='ca.source_documents.2025_540nr_p.page_1.field_1', type='text', mode='copied')
def taxpayer_name_on_form_540nr(context):
    evidence = [embedded('Name(s) as shown on Form 540NR')]
    primary_name = semantic_value(context, 'ca.form540nr.taxpayer.name', type='text')
    if primary_name is None or primary_name == text(''):
        return no_value(evidence=[embedded('Name(s) as shown on Form 540NR')])
    filing_status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married/RDP filing jointly', 'married_filing_separately': 'Married/RDP filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse/RDP'})
    if filing_status == 'married_filing_jointly':
        spouse_first = fact(context, 'spouse_first_name', type='text', label="Spouse's/RDP's first name")
        spouse_initial = fact(context, 'ca.form540nr.spouse.middle_initial', type='text', label="Spouse's/RDP's middle initial")
        spouse_last = fact(context, 'spouse_last_name', type='text', label="Spouse's/RDP's last name")
        spouse_suffix = fact(context, 'ca.form540nr.spouse.suffix', type='text', label="Spouse's/RDP's suffix")
        spouse_name = text('')
        if spouse_first is not None and spouse_first != text(''):
            spouse_name = spouse_first
        if spouse_initial is not None and spouse_initial != text(''):
            if spouse_name != text(''):
                spouse_name = spouse_name + text(' ') + spouse_initial
            else:
                spouse_name = spouse_initial
        if spouse_last is not None and spouse_last != text(''):
            if spouse_name != text(''):
                spouse_name = spouse_name + text(' ') + spouse_last
            else:
                spouse_name = spouse_last
        if spouse_suffix is not None and spouse_suffix != text(''):
            if spouse_name != text(''):
                spouse_name = spouse_name + text(' ') + spouse_suffix
            else:
                spouse_name = spouse_suffix
        if spouse_name != text(''):
            return value(primary_name + text(' and ') + spouse_name, evidence=[embedded('Name(s) as shown on Form 540NR')])
    return value(primary_name, evidence=[embedded('Name(s) as shown on Form 540NR')])

@field_rule(target='ca.source_documents.2025_540nr_p.page_1.field_2', type='text', mode='copied')
def taxpayer_ssn_or_itin(context):
    evidence = [embedded('Your SSN or ITIN')]
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your SSN or ITIN')
    if ssn is None or ssn == '':
        ssn = fact(context, 'taxpayer_ssn', type='text', label='Your SSN or ITIN')
    if ssn is None:
        return no_value(evidence=[embedded('Your SSN or ITIN')])
    return value(ssn, evidence=[embedded('Your SSN or ITIN')])

@field_rule(target='ca.source_documents.2025_540nr_p.page_1.field_3', type='money', mode='copied')
def standard_deduction_adjustment(context):
    evidence = [embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')]
    itemized_deductions = semantic_value(context, 'schedule_ca_540nr_itemized_deductions_after_agi_limitation', type='money')
    allowable_deductions = semantic_value(context, 'allowable_deductions', type='money')
    if itemized_deductions is not None and itemized_deductions > dollars(0) and (allowable_deductions is not None) and (itemized_deductions == allowable_deductions):
        return no_value(evidence=[embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')])
    deduction = semantic_value(context, 'ca.form540nr.itemized_or_standard_deduction', type='money')
    if deduction is None:
        return no_value(evidence=[embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')])
    return value(deduction, evidence=[embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')])

@field_rule(target='ca.source_documents.2025_540nr_p.page_1.field_4', type='money', mode='calculated', provides='ca.schedulep540nr.medical_and_dental_expenses')
def medical_and_dental_expenses_adjustment(context):
    skip_evidence = [embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')]
    line_evidence = [embedded('2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)'), embedded('of federal Form 1040 or 1040-SR, line 11b. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0025', 'Do not include any adjustment for diﬀerences between federal and California laws.')]
    itemized_deductions = semantic_value(context, 'schedule_ca_540nr_itemized_deductions_after_agi_limitation', type='money')
    allowable_deductions = semantic_value(context, 'allowable_deductions', type='money')
    if not (itemized_deductions is not None and itemized_deductions > dollars(0) and (allowable_deductions is not None) and (itemized_deductions == allowable_deductions)):
        return no_value(evidence=[embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')])
    schedule_a_line_4 = semantic_value(context, 'deductible_medical_and_dental_expenses_federal_amount', type='money')
    if schedule_a_line_4 is None:
        return no_value(evidence=[embedded('2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)'), embedded('of federal Form 1040 or 1040-SR, line 11b. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0025', 'Do not include any adjustment for diﬀerences between federal and California laws.')])
    if schedule_a_line_4 <= dollars(0):
        return value(dollars(0), evidence=[embedded('2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)'), embedded('of federal Form 1040 or 1040-SR, line 11b. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0025', 'Do not include any adjustment for diﬀerences between federal and California laws.')])
    federal_agi = fact(context, 'federal_adjusted_gross_income', type='money', label='Federal adjusted gross income (AGI) from Form 540NR, line 13')
    if federal_agi is None:
        federal_agi = semantic_value(context, 'medical_expenses_federal_agi', type='money')
    if federal_agi is None:
        federal_agi = semantic_value(context, 'adjusted_gross_income_federal_amount', type='money')
    if federal_agi is None:
        return no_value(evidence=[embedded('2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)'), embedded('of federal Form 1040 or 1040-SR, line 11b. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0025', 'Do not include any adjustment for diﬀerences between federal and California laws.')])
    agi_limit = max(round_dollars(federal_agi * 0.025), dollars(0))
    result = max(min(schedule_a_line_4, agi_limit), dollars(0))
    return value(result, evidence=[embedded('2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)'), embedded('of federal Form 1040 or 1040-SR, line 11b. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0025', 'Do not include any adjustment for diﬀerences between federal and California laws.')])

@field_rule(target='ca.source_documents.2025_540nr_p.page_1.field_5', type='money', mode='user_entry')
def personal_and_real_property_taxes_adjustment(context):
    skip_evidence = [embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')]
    line_evidence = [embedded('3 Personal property taxes and real property taxes. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0026', 'Enter on this line any of the following from Schedule CA (540NR), Part III, lines 5b and 5c, column A and line 6\n(column A minus column B).')]
    itemized_deductions = semantic_value(context, 'schedule_ca_540nr_itemized_deductions_after_agi_limitation', type='money')
    allowable_deductions = semantic_value(context, 'allowable_deductions', type='money')
    if not (itemized_deductions is not None and itemized_deductions > dollars(0) and (allowable_deductions is not None) and (itemized_deductions == allowable_deductions)):
        return no_value(evidence=[embedded('1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard'), embedded('deduction from Form 540NR, line 18, and go to line 6')])
    taxes = fact(context, 'ca.schedulep540nr.personal_and_real_property_taxes', type='money', label='Personal property taxes and real property taxes', description='State and local personal property taxes and state, local, or foreign real property taxes from Schedule CA (540NR), Part III, lines 5b and 5c, column A, and line 6 (column A minus column B).')
    if taxes is None:
        re_tax = fact(context, 'state_and_local_real_estate_taxes_federal_amount', type='money', label='State and local real estate taxes (federal)')
        pp_tax = fact(context, 'state_and_local_personal_property_taxes_federal_amount', type='money', label='State and local personal property taxes (federal)')
        oth_fed = fact(context, 'other_taxes_federal_amount', type='money', label='Other taxes (federal)')
        oth_sub = fact(context, 'other_taxes_subtractions', type='money', label='Other taxes (subtractions)')
        oth_add = fact(context, 'other_taxes_additions', type='money', label='Other taxes (additions)')
        derived = (
            (re_tax if re_tax is not None else dollars(0))
            + (pp_tax if pp_tax is not None else dollars(0))
            + max(dollars(0), (oth_fed if oth_fed is not None else dollars(0)) - (oth_sub if oth_sub is not None else dollars(0)))
            + (oth_add if oth_add is not None else dollars(0))
        )
        if derived > dollars(0):
            taxes = derived
    if taxes is None:
        return no_value(evidence=[embedded('3 Personal property taxes and real property taxes. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0026', 'Enter on this line any of the following from Schedule CA (540NR), Part III, lines 5b and 5c, column A and line 6\n(column A minus column B).')])
    return value(taxes, evidence=[embedded('3 Personal property taxes and real property taxes. See instructions'), instruction('ca.source_documents.2025_540nr_p_instructions.section_0026', 'Enter on this line any of the following from Schedule CA (540NR), Part III, lines 5b and 5c, column A and line 6\n(column A minus column B).')])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_6", type="money", mode="user_entry")
def home_mortgage_interest_adjustment(context):
    skip_1 = embedded("1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard")
    skip_2 = embedded("deduction from Form 540NR, line 18, and go to line 6")
    form_ref = embedded("4 Certain interest on a home mortgage not used to buy, build, or improve your home. See instructions")
    instr_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0027",
        "Enter home mortgage interest in which the proceeds were used for purposes other than buying, building, or improving\nyour principal residence or a qualiﬁed dwelling that is your second home (see IRC Section 163(h)(3)).",
    )
    itemized_deductions = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable_deductions = semantic_value(context, "allowable_deductions", type="money")
    if not (
        itemized_deductions is not None
        and itemized_deductions > dollars(0)
        and allowable_deductions is not None
        and itemized_deductions == allowable_deductions
    ):
        return no_value(evidence=[skip_1, skip_2])
    interest = fact(
        context,
        "ca.schedulep540nr.home_mortgage_interest_not_used_to_buy_build_improve",
        type="money",
        label="Home mortgage interest not used to buy, build, or improve your home",
        description="Home mortgage interest from Schedule CA (540NR), Part III, line 8a, 8b, or 8c (column A plus column C) whose proceeds were used for purposes other than buying, building, or improving your principal residence or a qualified second home (excluding certain pre-July 1, 1982 mortgages).",
    )
    if interest is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(interest, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_7", type="money", mode="copied")
def miscellaneous_itemized_deductions_adjustment(context):
    skip_1 = embedded("1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard")
    skip_2 = embedded("deduction from Form 540NR, line 18, and go to line 6")
    form_ref = embedded("5 Miscellaneous itemized deductions. See instructions")
    instr_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0028",
        "Enter on this line the amount from Schedule CA (540NR), Part III, line 25.",
    )
    itemized_deductions = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable_deductions = semantic_value(context, "allowable_deductions", type="money")
    if not (
        itemized_deductions is not None
        and itemized_deductions > dollars(0)
        and allowable_deductions is not None
        and itemized_deductions == allowable_deductions
    ):
        return no_value(evidence=[skip_1, skip_2])
    misc_deductions = semantic_value(context, "net_miscellaneous_deductions", type="money")
    if misc_deductions is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(misc_deductions, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_8", type="money", mode="user_entry")
def property_tax_refund_adjustment(context):
    form_ref_1 = embedded("6 Refund of personal property taxes and real property taxes. See instructions")
    form_ref_2 = embedded("Do not include your state income tax refund on this line.")
    instr_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0029",
        "Enter on this line any refund of taxes you received if all of the following apply:\n\n• The taxes are those described in line 3.\n• The taxes are attributable to a taxable year after 1986.\n• You deducted the taxes in a taxable year after 1986.",
    )
    refund = fact(
        context,
        "ca.schedulep540nr.personal_and_real_property_tax_refund",
        type="money",
        label="Refund of personal property taxes and real property taxes",
        description="Enter as a positive amount any refund of state/local personal property taxes or state, local, or foreign real property taxes attributable to and deducted in a taxable year after 1986. Do not include your state income tax refund.",
    )
    if refund is None:
        return no_value(evidence=[form_ref_1, form_ref_2, instr_ref])
    return value(refund, evidence=[form_ref_1, form_ref_2, instr_ref])


@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_9", type="money", mode="user_entry")
def investment_interest_expense_adjustment(context):
    form_ref = embedded("7 Investment interest expense adjustment. See instructions")
    instr_ref_1 = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0030",
        "Enter on this line any investment interest expense adjustment.",
    )
    instr_ref_2 = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0030",
        "Your adjustment is the diﬀerence between your AMT form FTB 3526, line 8, and your regular tax form FTB 3526, line\n8. If the amount ﬁgured for AMT is more than the amount ﬁgured for regular tax, enter the adjustment as a negative\namount.",
    )
    adjustment = fact(
        context,
        "ca.schedulep540nr.investment_interest_adjustment",
        type="money",
        label="Investment interest expense adjustment",
        description="Difference between your AMT form FTB 3526, line 8, and regular tax form FTB 3526, line 8 (enter as a negative amount if AMT is more than regular tax). Leave blank if you did not itemize deductions and did not report investment interest expense on federal Schedule E.",
    )
    if adjustment is None:
        return no_value(evidence=[form_ref, instr_ref_1, instr_ref_2])
    return value(adjustment, evidence=[form_ref, instr_ref_1, instr_ref_2])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_10",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.post_1986_depreciation_adjustment",
)
def post_1986_depreciation_adjustment(context):
    form_ref = embedded("8 Post-1986 depreciation. See instructions")
    instr_diff = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0031",
        "Enter on line 8 the difference between depreciation for regular tax and depreciation for AMT.",
    )
    instr_sign = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0031",
        "If the AMT depreciation is more than the regular tax depreciation, enter the difference on line 8 as a negative amount.",
    )
    instr_k1 = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0031",
        "Partners, S corporation shareholders, and LLC members: Enter the amount shown on the Schedule K-1 (565,\n100S, or 568) issued by your partnership, S corporation, or LLC.",
    )
    has_pre_1999 = fact(
        context,
        "has_post_1986_pre_1999_tangible_property",
        type="boolean",
        label="Post-1986 tangible property placed in service before 1999?",
        description="Whether you filed federal Schedules C, E, or F and have tangible property you began depreciating after 1986 and placed in service before 1999.",
    )
    has_post_1998 = fact(
        context,
        "has_post_1998_or_grapevine_amt_depreciation",
        type="boolean",
        label="Post-1998 non-exempt tangible property or replanted grapevines?",
        description="Whether you filed federal Schedules C, E, or F and have tangible property placed in service after 1998 requiring an AMT ADS adjustment or replanted grapevines depreciated over 5 years for regular tax.",
    )
    total_adjustment = dollars(0)
    has_any_amount = False
    if has_pre_1999 or has_post_1998:
        regular_depreciation = fact(
            context,
            "post_1986_regular_tax_depreciation",
            type="money",
            label="Post-1986 depreciation for regular tax (federal Schedules C, E, or F)",
            description="Post-1986 tangible property depreciation deducted for regular tax on federal Schedules C, E, or F, excluding employee expenses on Schedule A, not-at-risk activities, basis-limited partnership/S corporation amounts, passive activities, and tax shelter farm activities.",
        )
        amt_depreciation = fact(
            context,
            "post_1986_amt_depreciation",
            type="money",
            label="Post-1986 depreciation refigured for AMT (federal Pub. 946 / IRC Section 168(g))",
            description="Post-1986 tangible property depreciation refigured for AMT under the Alternative Depreciation System (ADS) per federal Pub. 946 / IRC Section 168(g), including 10-year AMT depreciation for replanted grapevines.",
        )
        if regular_depreciation is not None or amt_depreciation is not None:
            reg_amount = regular_depreciation if regular_depreciation is not None else dollars(0)
            amt_amount = amt_depreciation if amt_depreciation is not None else dollars(0)
            total_adjustment = total_adjustment + (reg_amount - amt_amount)
            has_any_amount = True
    k1_adjustment = fact(
        context,
        "post_1986_depreciation_k1_adjustment",
        type="money",
        label="Post-1986 depreciation adjustment from Schedule K-1 (565, 100S, or 568)",
        description="Post-1986 depreciation AMT adjustment shown on California Schedule K-1 (565, 100S, or 568) issued by a partnership, S corporation, or LLC.",
    )
    if k1_adjustment is not None:
        total_adjustment = total_adjustment + k1_adjustment
        has_any_amount = True
    if not has_any_amount:
        return no_value(evidence=[form_ref, instr_diff, instr_sign, instr_k1])
    return value(total_adjustment, evidence=[form_ref, instr_diff, instr_sign, instr_k1])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_11", type="money", mode="user_entry")
def adjusted_gain_or_loss(context):
    val = fact(
        context,
        "ca.schedulep540nr.adjusted_gain_or_loss",
        type="money",
        label="Adjusted gain or loss. See instructions",
    )
    return value(val, evidence=[embedded("9 Adjusted gain or loss. See instructions")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_12", type="money", mode="user_entry")
def incentive_and_cqso_stock_options(context):
    val = fact(
        context,
        "ca.schedulep540nr.incentive_and_california_qualified_stock_options",
        type="money",
        label="Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions",
    )
    return value(
        val,
        evidence=[
            embedded("10 Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions")
        ],
    )

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_13", type="money", mode="user_entry")
def passive_activities_adjustment(context):
    val = fact(
        context,
        "ca.schedulep540nr.passive_activities_adjustment",
        type="money",
        label="Passive activities adjustment. See instructions",
    )
    return value(val, evidence=[embedded("11 Passive activities adjustment. See instructions")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_14", type="money", mode="user_entry")
def beneficiaries_of_estates_and_trusts(context):
    val = fact(
        context,
        "ca.schedulep540nr.beneficiaries_of_estates_and_trusts",
        type="money",
        label="Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a",
    )
    return value(
        val,
        evidence=[
            embedded("12 Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a")
        ],
    )

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_15", type="money", mode="user_entry")
def circulation_expenditures(context):
    val = fact(
        context,
        "ca.schedulep540nr.circulation_expenditures",
        type="money",
        label="Circulation expenditures",
    )
    return value(val, evidence=[embedded("a Circulation expenditures")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_16", type="money", mode="user_entry")
def depletion(context):
    val = fact(
        context,
        "ca.schedulep540nr.depletion",
        type="money",
        label="Depletion",
    )
    return value(val, evidence=[embedded("b Depletion")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_17", type="money", mode="user_entry")
def installment_sales(context):
    val = fact(
        context,
        "ca.schedulep540nr.installment_sales",
        type="money",
        label="Installment sales",
    )
    return value(val, evidence=[embedded("c Installment sales")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_18", type="money", mode="user_entry")
def intangible_drilling_costs(context):
    val = fact(
        context,
        "ca.schedulep540nr.intangible_drilling_costs",
        type="money",
        label="Intangible drilling costs",
    )
    return value(val, evidence=[embedded("d Intangible drilling costs")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_19", type="money", mode="user_entry")
def long_term_contracts(context):
    val = fact(
        context,
        "ca.schedulep540nr.long_term_contracts",
        type="money",
        label="Long-term contracts",
    )
    return value(val, evidence=[embedded("e Long-term contracts")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_20", type="money", mode="user_entry")
def loss_limitations(context):
    val = fact(
        context,
        "ca.schedulep540nr.loss_limitations",
        type="money",
        label="Loss limitations",
    )
    return value(val, evidence=[embedded("f Loss limitations")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_21", type="money", mode="user_entry")
def mining_costs(context):
    val = fact(
        context,
        "ca.schedulep540nr.mining_costs",
        type="money",
        label="Mining costs",
    )
    return value(val, evidence=[embedded("g Mining costs")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_22", type="money", mode="user_entry")
def patrons_adjustment(context):
    val = fact(
        context,
        "ca.schedulep540nr.patrons_adjustment",
        type="money",
        label="Patron’s adjustment",
    )
    return value(val, evidence=[embedded("h Patron’s adjustment")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_23", type="money", mode="user_entry")
def pollution_control_facilities(context):
    val = fact(
        context,
        "ca.schedulep540nr.pollution_control_facilities",
        type="money",
        label="Pollution control facilities",
    )
    return value(val, evidence=[embedded("i Pollution control facilities")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_24", type="money", mode="user_entry")
def research_and_experimental_costs(context):
    val = fact(
        context,
        "ca.schedulep540nr.research_and_experimental_costs",
        type="money",
        label="Research and experimental costs",
    )
    return value(val, evidence=[embedded("j Research and experimental costs")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_25", type="money", mode="user_entry")
def tax_shelter_farm_activities(context):
    val = fact(
        context,
        "ca.schedulep540nr.tax_shelter_farm_activities",
        type="money",
        label="Tax shelter farm activities",
    )
    return value(val, evidence=[embedded("k Tax shelter farm activities")])

@field_rule(target="ca.source_documents.2025_540nr_p.page_1.field_26", type="money", mode="user_entry")
def related_adjustments(context):
    val = fact(
        context,
        "ca.schedulep540nr.related_adjustments",
        type="money",
        label="Related adjustments",
    )
    return value(val, evidence=[embedded("l Related adjustments")])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_27",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.other_adjustments_and_preferences",
)
def other_adjustments_and_preferences(context):
    source = embedded("Add amounts on line a through line l, and enter total here")
    line_13a = field(context, "ca.source_documents.2025_540nr_p.page_1.field_15", type="money")
    line_13b = field(context, "ca.source_documents.2025_540nr_p.page_1.field_16", type="money")
    line_13c = field(context, "ca.source_documents.2025_540nr_p.page_1.field_17", type="money")
    line_13d = field(context, "ca.source_documents.2025_540nr_p.page_1.field_18", type="money")
    line_13e = field(context, "ca.source_documents.2025_540nr_p.page_1.field_19", type="money")
    line_13f = field(context, "ca.source_documents.2025_540nr_p.page_1.field_20", type="money")
    line_13g = field(context, "ca.source_documents.2025_540nr_p.page_1.field_21", type="money")
    line_13h = field(context, "ca.source_documents.2025_540nr_p.page_1.field_22", type="money")
    line_13i = field(context, "ca.source_documents.2025_540nr_p.page_1.field_23", type="money")
    line_13j = field(context, "ca.source_documents.2025_540nr_p.page_1.field_24", type="money")
    line_13k = field(context, "ca.source_documents.2025_540nr_p.page_1.field_25", type="money")
    line_13l = field(context, "ca.source_documents.2025_540nr_p.page_1.field_26", type="money")

    if (
        line_13a is None
        and line_13b is None
        and line_13c is None
        and line_13d is None
        and line_13e is None
        and line_13f is None
        and line_13g is None
        and line_13h is None
        and line_13i is None
        and line_13j is None
        and line_13k is None
        and line_13l is None
    ):
        return no_value(evidence=[source])

    total = (
        (line_13a if line_13a is not None else dollars(0))
        + (line_13b if line_13b is not None else dollars(0))
        + (line_13c if line_13c is not None else dollars(0))
        + (line_13d if line_13d is not None else dollars(0))
        + (line_13e if line_13e is not None else dollars(0))
        + (line_13f if line_13f is not None else dollars(0))
        + (line_13g if line_13g is not None else dollars(0))
        + (line_13h if line_13h is not None else dollars(0))
        + (line_13i if line_13i is not None else dollars(0))
        + (line_13j if line_13j is not None else dollars(0))
        + (line_13k if line_13k is not None else dollars(0))
        + (line_13l if line_13l is not None else dollars(0))
    )
    return value(total, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_28",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.total_adjustments_and_preferences",
)
def total_adjustments_and_preferences(context):
    source = embedded(
        "14 Total Adjustments and Preferences. Combine line 1 through line 13"
    )
    line_1 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_27",
        type="money",
        blank="zero",
    )
    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        - abs(line_6)
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
    )
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_29",
    type="money",
    mode="copied",
)
def taxable_income_from_form_540nr(context):
    form_source = embedded(
        "15 Enter taxable income from Form 540NR, line 19. See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0049",
        "Enter on this line the amount from Form 540NR, line 19. If Form 540NR, line 19 is zero, subtract Form 540NR, line 18\nfrom Form 540NR, line 17 and enter the result as a negative amount.",
    )
    taxable_income = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if taxable_income is None:
        return no_value(evidence=[form_source, instr_source])
    if taxable_income == dollars(0):
        agi_all_sources = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        deductions = semantic_value(
            context,
            "ca.form540nr.itemized_or_standard_deduction",
            type="money",
        )
        if agi_all_sources is not None and deductions is not None:
            return value(
                agi_all_sources - deductions,
                evidence=[form_source, instr_source],
            )
    return value(taxable_income, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_30",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.net_operating_loss_deduction",
)
def net_operating_loss_deduction(context):
    source = embedded(
        "Line 16. Net operating loss (N O L) deduction from Schedule CA (540NR), Part II, Section B, line 9b1, line 9b2, and line 9b3, column B. Enter as a positive amount."
    )
    line_9b1 = semantic_value(
        context,
        "ca540nr_disaster_loss_deduction_subtractions",
        type="money",
        blank="zero",
    )
    line_9b2 = semantic_value(
        context,
        "ca_540nr_nol_deduction_ftb_3805v_subtractions",
        type="money",
        blank="zero",
    )
    line_9b3 = fact(
        context,
        "nol_deduction_other_forms_subtractions",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 (Schedule CA (540NR), Part II, Section B, line 9b3, column B)",
        description="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 reported on Schedule CA (540NR), Part II, Section B, line 9b3, column B.",
    )
    line_9b3_amount = line_9b3 if line_9b3 is not None else dollars(0)
    total = abs(line_9b1 + line_9b2 + line_9b3_amount)
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_31",
    type="money",
    mode="user_entry",
)
def amti_exclusion(context):
    form_source = embedded("17 AMTI exclusion. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0050",
        "If you are a quali\ufb01ed\ntaxpayer, see General Information G, Alternative Minimum Taxable Income (AMTI) Exclusion, and enter your taxable\ntrade or business income on line 17. If zero or less, enter -0-.",
    )
    exclusion = fact(
        context,
        "ca.schedulep540nr.amti_exclusion",
        type="money",
        label="AMTI exclusion",
        description="If you are a qualified taxpayer (own or have an ownership interest in a trade or business with aggregate gross receipts less returns and allowances of less than $1,000,000), enter all taxable income attributable to any trade or business. If zero or less, enter 0.",
    )
    if exclusion is None:
        return no_value(evidence=[form_source, instr_source])
    if exclusion < dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    return value(exclusion, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_32",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.itemized_deductions_limitation",
)
def itemized_deductions_limitation(context):
    form_source = embedded(
        "Line 18. If your federal adjusted gross income (A G I) is less than the amount for your filing status (listed below), skip this line and go to line 19. If you itemized deductions and your federal A G I is more than the amount for your filing status, see instructions."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0051",
        "If you itemized deductions for California purposes and your federal AGI is more than the amount shown on line 18,\nyour California itemized deductions were limited for regular tax. For AMT, this limitation does not apply. Enter the\namount from line 9 of the Itemized Deductions Worksheet in the instructions for Schedule CA (540NR), Part III, line\n29.",
    )
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[form_source, instr_source])
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI) from Form 540NR, line 13",
    )
    if federal_agi is None:
        federal_agi = semantic_value(
            context,
            "medical_expenses_federal_agi",
            type="money",
        )
    if federal_agi is None:
        federal_agi = semantic_value(
            context,
            "adjusted_gross_income_federal_amount",
            type="money",
        )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[form_source, instr_source])
    threshold = lookup(
        context,
        "ca.schedulep540nr.line_18_thresholds",
        keys=[filing_status],
        type="money",
        column="federal_agi_threshold",
    )
    if federal_agi is None or threshold is None or federal_agi <= threshold:
        return no_value(evidence=[form_source, instr_source])
    itemized_before_limit = semantic_value(
        context,
        "total_itemized_deductions_combined",
        type="money",
    )
    if itemized_before_limit is None:
        return no_value(evidence=[form_source, instr_source])
    limitation = max(itemized_before_limit - itemized, dollars(0))
    return value(limitation, evidence=[form_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_33",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.combine_line_14_through_line_18",
)
def combine_line_14_through_line_18(context):
    source = embedded("19 Combine line 14 through line 18")
    line_14 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_32",
        type="money",
        blank="zero",
    )
    total = line_14 + line_15 + line_16 - line_17 - line_18
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_34",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.alternative_minimum_tax_nol_deduction",
)
def alternative_minimum_tax_nol_deduction(context):
    form_source = embedded("20 Alternative minimum tax NOL deduction. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0052",
        "Enter on line 20 the lesser of the NOL carryover from Step 2 or 90% of the amount on line 19.",
    )
    carryover = fact(
        context,
        "ca.schedulep540nr.amt_nol_carryover_step_2",
        type="money",
        label="AMT NOL carryover to 2025 (Step 2, from refigured form FTB 3805V, FTB 3805Z, FTB 3807, or FTB 3809)",
        description="Alternative minimum tax net operating loss carryover to 2025 figured in Step 2 from a refigured form FTB 3805V, FTB 3805Z, FTB 3807, or FTB 3809 using AMT income and expense amounts (leave blank or 0 if no AMT NOL carryover or if subject to the 2024-2026 NOL suspension).",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    # FTB 3805V suspension test: federal AGI before NOL and California-law
    # Section B lines 3, 4 and 6, plus Schedule E and section 1231 income.
    fed_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
    fed_nol = fact(context, "federal_net_operating_loss_federal_amount", type="money", label="Federal net operating loss federal amount")
    agi_nr_20 = (fed_agi if fed_agi is not None else dollars(0)) + (abs(fed_nol) if fed_nol is not None else dollars(0))
    business = semantic_value(context, "business_income_or_loss_ca_law_amount", type="money")
    if business is None:
        business_fed = fact(context, "business_income_or_loss_federal_amount", type="money", label="Business income or loss federal amount")
        business_subtraction = fact(context, "business_income_or_loss_subtractions", type="money", label="Business income or loss subtractions")
        business_addition = fact(context, "business_income_or_loss_additions", type="money", label="Business income or loss additions")
        business = (
            (business_fed if business_fed is not None else dollars(0))
            - (business_subtraction if business_subtraction is not None else dollars(0))
            + (business_addition if business_addition is not None else dollars(0))
        )
    other = semantic_value(context, "other_gains_or_losses_ca_law_amount", type="money")
    if other is None:
        other_fed = fact(context, "other_gains_or_losses_federal_amount", type="money", label="Other gains or losses federal amount")
        other_subtraction = semantic_value(context, "ordinary_gain_or_loss_adjustment_subtraction", type="money", blank="zero")
        other_addition = semantic_value(context, "ordinary_gain_or_loss_adjustment_addition", type="money", blank="zero")
        other = (
            (other_fed if other_fed is not None else dollars(0))
            - (other_subtraction if other_subtraction is not None else dollars(0))
            + (other_addition if other_addition is not None else dollars(0))
        )
    farm = semantic_value(context, "farm_income_or_loss_ca_law_amount", type="money")
    if farm is None:
        farm_fed = fact(context, "farm_income_or_loss_federal_amount", type="money", label="Farm income or loss federal amount")
        farm_subtraction = fact(context, "farm_income_or_loss_subtractions", type="money", label="Farm income or loss subtractions")
        farm_addition = fact(context, "farm_income_or_loss_additions", type="money", label="Farm income or loss additions")
        farm = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_subtraction if farm_subtraction is not None else dollars(0))
            + (farm_addition if farm_addition is not None else dollars(0))
        )
    sched_e = fact(context, "federal_schedule_e_lines_26_32_40_ca_amounts", type="money", label="Federal schedule e lines 26 32 40 ca amounts")
    gain_4797 = semantic_value(context, "net_irc_section_1231_gain", type="money")
    if gain_4797 is None:
        gain_4797 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    if gain_4797 is None:
        gain_4797 = fact(context, "federal_form_4797_line_9_ca_amount", type="money", label="Federal form 4797 line 9 ca amount")
    net_b_nr_20 = (
        business + other + farm
        + (sched_e if sched_e is not None else dollars(0))
        + (gain_4797 if gain_4797 is not None else dollars(0))
    )
    dis_nr_20 = fact(context, "section_b_declared_disaster_loss_included_col_b", type="money", label="2025 declared disaster loss (Section B)")
    dis_codes_nr = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    has_pdis_nr = (
        fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 1)") in dis_codes_nr
        or fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 2)") in dis_codes_nr
        or fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 3)") in dis_codes_nr
        or fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 4)") in dis_codes_nr
    )
    if (
        agi_nr_20 is not None
        and agi_nr_20 >= dollars(1000000)
        and net_b_nr_20 >= dollars(1000000)
        and (dis_nr_20 is None or dis_nr_20 <= dollars(0))
        and not has_pdis_nr
    ):
        return value(dollars(0), evidence=[form_source, instr_source])
    line_19 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_33",
        type="money",
        blank="zero",
    )
    cap = max(round_dollars(line_19 * 0.90), dollars(0))
    deduction = min(max(carryover, dollars(0)), cap)
    return value(deduction, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_1.field_35",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.alternative_minimum_taxable_income",
)
def alternative_minimum_taxable_income(context):
    form_source_1 = embedded(
        "21 Alternative Minimum Taxable Income. Subtract line 20 from line 19 (if married/RDP filing separately and line 21"
    )
    form_source_2 = embedded("is more than $479,188, see instructions)")
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0053",
        "Married/RDP taxpayers \ufb01ling separate tax returns complete the following worksheet if line 21 is more than $479,188.\n\n1. Enter the amount from Schedule P (540NR), Part I, line 21.\n2. Maximum exemption amount $479,188.\n3. Subtract line 2 from line 1.\n4. Multiply line 3 by 25% (.25).\n5. Enter the smaller of line 4 or $61,830.\n6. Add line 1 and line 5. Enter the result here and replace the amount on Schedule P (540NR), Part I, line 21, with\nthis amount.",
    )
    line_19 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_34",
        type="money",
        blank="zero",
    )
    amti = line_19 - line_20
    if amti > dollars(479188):
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        if filing_status == "married_filing_separately":
            excess = amti - dollars(479188)
            add_back = min(round_dollars(excess * 0.25), dollars(61830))
            return value(
                amti + add_back,
                evidence=[form_source_1, form_source_2, instr_source],
            )
    return value(amti, evidence=[form_source_1, form_source_2, instr_source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_1",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.exemption_amount",
)
def amt_exemption_amount(context):
    form_source = embedded(
        "22 Exemption Amount. (If this schedule is for certain children under age 24, see instructions.)"
    )
    form_note = embedded(
        "If Part I, line 21 is more than the amount shown above for your filing status, see instructions."
    )
    joint_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0055",
        "Do not complete this worksheet if the child ﬁled a joint tax return for 2025 or if both parents were deceased at the end\nof 2025.",
    )
    age_24_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0055",
        "If you were born on January 1, 2002, you are considered to be age 24 at the end of 2025. Your exemption amount is\nnot limited.",
    )
    worksheet_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0056",
        "4. Subtract line 3 from line 2. If zero or less, enter -0-.\n5. Multiply line 4 by 25% (.25).\n6. Subtract line 5 from line 1. If zero or less, enter -0-. If any of the three conditions under “Certain Children Under\nAge 24” apply to you, go to line 7. Otherwise, enter this amount on Schedule P (540NR), Part II, line 22 and\ncomplete Schedule P (540NR).\n7. Minimum exemption amount for certain children under age 24 $9,750.\n8. Enter your earned income*, if any.\n9. Add line 7 and line 8.\n10. Enter the smaller of line 6 or line 9 here and on Schedule P (540NR), Part II, line 22.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[form_source, form_note, worksheet_source])
    line_1 = lookup(
        context,
        "ca.schedulep540nr.line_22_exemption_chart",
        keys=[filing_status],
        type="money",
        column="exemption_amount",
    )
    line_3 = lookup(
        context,
        "ca.schedulep540nr.line_22_exemption_chart",
        keys=[filing_status],
        type="money",
        column="line_21_not_over",
    )
    if line_1 is None or line_3 is None:
        return no_value(evidence=[form_source, form_note, worksheet_source])
    line_21 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_4 = max(line_21 - line_3, dollars(0))
    line_5 = round_dollars(line_4 * 0.25)
    line_6 = max(line_1 - line_5, dollars(0))
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[form_source, form_note, worksheet_source])
    if filing_status == "married_filing_jointly":
        return value(
            line_6,
            evidence=[form_source, form_note, joint_source, worksheet_source],
        )
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth",
    )
    if dob is not None and dob <= date("2002-01-01"):
        return value(
            line_6,
            evidence=[form_source, form_note, age_24_source, worksheet_source],
        )
    is_limited_child = fact(
        context,
        "child_under_24_exemption_applies",
        type="boolean",
        label="Does the AMT exemption limit for certain children under age 24 apply?",
        description="Answer Yes if at least one parent was alive at the end of 2025 and you were (1) under age 18 at the end of 2025, (2) age 18 at the end of 2025 and did not have earned income more than half of your support, or (3) a full-time student over age 18 and under age 24 at the end of 2025 who did not have earned income more than half of your support.",
    )
    if is_limited_child:
        earned_income = fact(
            context,
            "child_earned_income",
            type="money",
            label="Child's earned income",
            description="Your 2025 earned income, including wages, tips, and other payments received for personal services performed.",
        )
        line_7 = dollars(9750)
        line_8 = max(earned_income, dollars(0)) if earned_income is not None else dollars(0)
        line_9 = line_7 + line_8
        line_10 = min(line_6, line_9)
        return value(
            line_10,
            evidence=[form_source, form_note, age_24_source, worksheet_source],
        )
    return value(
        line_6,
        evidence=[form_source, form_note, age_24_source, worksheet_source],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_2",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.amti_less_exemption",
)
def amti_less_exemption(context):
    form_source = embedded(
        "Line 23. Subtract line 22 from Part I, line 21. If zero or less, enter 0. See instructions."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_35",
        type="money",
    )
    if line_21 is None:
        return no_value(evidence=[form_source, instr_source])
    line_22 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_1",
        type="money",
        blank="zero",
    )
    diff = line_21 - line_22
    if diff <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    return value(diff, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_3",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.total_tentative_minimum_tax",
)
def total_tentative_minimum_tax(context):
    form_source = embedded(
        "24 Total Tentative Minimum Tax (TMT). Multiply line 23 by 7% (.07)"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None:
        return no_value(evidence=[form_source, instr_source])
    if line_23 <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    tmt = round_dollars(line_23 * 0.07)
    return value(tmt, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_4",
    type="money",
    mode="copied",
)
def california_adjusted_gross_income(context):
    form_source = embedded(
        "California adjusted gross income (AGI) from Schedule CA (540NR), Part IV, line 1"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    ca_agi = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    if ca_agi is None:
        return no_value(evidence=[form_source, line_23_instr])
    return value(ca_agi, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_5",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_nol_adjustment",
)
def california_nol_adjustment(context):
    form_source = embedded(
        "Line 26. N O L adjustment, if any, included on Schedule C A (540NR), Part II, Section B, line 9b1, line 9b2, and line 9b3, column E. Enter as a positive number."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_9b1 = semantic_value(
        context,
        "disaster_loss_deduction_ca_amount",
        type="money",
        blank="zero",
    )
    line_9b2 = fact(
        context,
        "nol_deduction_ftb_3805v_ca_amount",
        type="money",
        label="NOL deduction from form FTB 3805V (Schedule CA (540NR), Part II, Section B, line 9b2, column E)",
        description="California amount of NOL deduction from form FTB 3805V reported on Schedule CA (540NR), Part II, Section B, line 9b2, column E.",
    )
    line_9b3 = fact(
        context,
        "nol_deduction_other_forms_ca_amount",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 (Schedule CA (540NR), Part II, Section B, line 9b3, column E)",
        description="California amount of NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 reported on Schedule CA (540NR), Part II, Section B, line 9b3, column E.",
    )
    line_9b1_amount = line_9b1 if line_9b1 is not None else dollars(0)
    line_9b2_amount = line_9b2 if line_9b2 is not None else dollars(0)
    line_9b3_amount = line_9b3 if line_9b3 is not None else dollars(0)
    total = abs(line_9b1_amount) + abs(line_9b2_amount) + abs(line_9b3_amount)
    return value(total, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_6",
    type="money",
    mode="user_entry",
)
def california_amti_exclusion(context):
    form_source = embedded(
        "27 Alternative Minimum Tax Income (AMTI) exclusion. See instructions"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0058",
        "If you are a quali\ufb01ed taxpayer (see General Information G), enter your trade or business income attributable to both of\nthe following: (1) California sources for any part of the year you were a nonresident, and (2) your income from all\nsources for any part of the year you were a resident. These are the amounts you would have included on Schedule\nCA (540NR), column E. If zero or less, enter -0-.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    exclusion = fact(
        context,
        "ca.schedulep540nr.california_amti_exclusion",
        type="money",
        label="California AMTI exclusion",
        description="If you are a qualified taxpayer (see General Information G), enter as a positive amount your trade or business income attributable to California sources for any part of the year you were a nonresident and income from all sources for any part of the year you were a resident (Schedule CA (540NR), column E). If zero or less, enter 0.",
    )
    if exclusion is None:
        return no_value(evidence=[form_source, instr_source, line_23_instr])
    if exclusion < dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source, line_23_instr])
    return value(exclusion, evidence=[form_source, instr_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_7",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.combine_line_25_through_line_27",
)
def combine_line_25_through_line_27(context):
    form_source = embedded("28 Combine line 25 through line 27")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_25 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_4",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_6",
        type="money",
        blank="zero",
    )
    total = line_25 + line_26 - line_27
    return value(total, evidence=[form_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_8",
    type="money",
    mode="user_entry",
)
def california_investment_interest_expense(context):
    form_source = embedded("a Investment interest expense")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_investment_interest_expense",
        type="money",
        label="California investment interest expense adjustment",
        description="Investment interest expense AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_9",
    type="money",
    mode="user_entry",
)
def california_post_1986_depreciation(context):
    form_source = embedded("b Post-1986 depreciation")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_post_1986_depreciation",
        type="money",
        label="California post-1986 depreciation adjustment",
        description="Post-1986 depreciation AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_10",
    type="money",
    mode="user_entry",
)
def california_adjusted_gain_or_loss(context):
    form_source = embedded("c Adjusted gain or loss")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_adjusted_gain_or_loss",
        type="money",
        label="California adjusted gain or loss",
        description="Adjusted gain or loss AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_11",
    type="money",
    mode="user_entry",
)
def california_incentive_and_cqso_stock_options(context):
    form_source = embedded("d Incentive stock options and CQSOs")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_incentive_and_california_qualified_stock_options",
        type="money",
        label="California incentive stock options and CQSOs",
        description="Incentive stock options (ISOs) and California qualified stock options (CQSOs) AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_12",
    type="money",
    mode="user_entry",
)
def california_passive_activities(context):
    form_source = embedded("e Passive activities")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_passive_activities",
        type="money",
        label="California passive activities adjustment",
        description="Passive activities AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_13",
    type="money",
    mode="user_entry",
)
def california_beneficiaries_of_estates_and_trusts(context):
    form_source = embedded("f Beneficiaries of estates & trusts")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_beneficiaries_of_estates_and_trusts",
        type="money",
        label="California beneficiaries of estates and trusts",
        description="Beneficiaries of estates and trusts AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_14",
    type="money",
    mode="user_entry",
)
def california_circulation_expenditures(context):
    form_source = embedded("g Circulation expenditures")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_circulation_expenditures",
        type="money",
        label="California circulation expenditures",
        description="Circulation expenditures AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_15",
    type="money",
    mode="user_entry",
)
def california_depletion(context):
    form_source = embedded("h Depletion")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_depletion",
        type="money",
        label="California depletion",
        description="Depletion AMT preference adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_16",
    type="money",
    mode="user_entry",
)
def california_installment_sales(context):
    form_source = embedded("i Installment sales")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_installment_sales",
        type="money",
        label="California installment sales",
        description="Installment sales AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_17",
    type="money",
    mode="user_entry",
)
def california_intangible_drilling_costs(context):
    form_source = embedded("j Intangible drilling costs")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_intangible_drilling_costs",
        type="money",
        label="California intangible drilling costs",
        description="Intangible drilling costs (IDCs) AMT preference relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_18",
    type="money",
    mode="user_entry",
)
def california_long_term_contracts(context):
    form_source = embedded("k Long-term contracts")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_long_term_contracts",
        type="money",
        label="California long-term contracts",
        description="Long-term contracts AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_19",
    type="money",
    mode="user_entry",
)
def california_loss_limitations(context):
    form_source = embedded("l Loss limitations")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_loss_limitations",
        type="money",
        label="California loss limitations",
        description="Loss limitations AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_20",
    type="money",
    mode="user_entry",
)
def california_mining_costs(context):
    form_source = embedded("m Mining costs")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_mining_costs",
        type="money",
        label="California mining costs",
        description="Mining costs AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_21",
    type="money",
    mode="user_entry",
)
def california_patrons_adjustment(context):
    form_source = embedded("n Patron’s adjustment")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_patrons_adjustment",
        type="money",
        label="California patron’s adjustment",
        description="Patron’s AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_22",
    type="money",
    mode="user_entry",
)
def california_pollution_control_facilities(context):
    form_source = embedded("o Pollution control facilities")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_pollution_control_facilities",
        type="money",
        label="California pollution control facilities",
        description="Pollution control facilities AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_23",
    type="money",
    mode="user_entry",
)
def california_research_and_experimental_costs(context):
    form_source = embedded("p Research and experimental costs")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_research_and_experimental_costs",
        type="money",
        label="California research and experimental costs",
        description="Research and experimental costs AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_24",
    type="money",
    mode="user_entry",
)
def california_tax_shelter_farm_activities(context):
    form_source = embedded("q Tax shelter farm activities")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_tax_shelter_farm_activities",
        type="money",
        label="California tax shelter farm activities",
        description="Nonpassive tax shelter farm activities AMT adjustment relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_25",
    type="money",
    mode="user_entry",
)
def california_related_adjustments(context):
    form_source = embedded("r Related adjustments")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0059",
        "Enter on line 29a through line 29r the amounts that relate to\nincome and deductions shown on Schedule CA (540NR), Part II, column E.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    val = fact(
        context,
        "ca.schedulep540nr.california_related_adjustments",
        type="money",
        label="California related adjustments",
        description="Related AMT adjustments relating to income and deductions shown on Schedule CA (540NR), Part II, column E (excluding trade or business adjustments if you are a qualified taxpayer under General Information G).",
    )
    if val is None:
        return no_value(evidence=[form_source, line_29_instr, line_23_instr])
    return value(val, evidence=[form_source, line_29_instr, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_26",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_adjustments_and_preferences",
)
def california_adjustments_and_preferences(context):
    form_source = embedded(
        "Add amounts on line a through line r, and enter total here"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_29a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_29b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_29c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_29d = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_29e = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_29f = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_29g = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_29h = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_29i = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_29j = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_29k = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_29l = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_29m = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_29n = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_29o = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_29p = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_29q = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_29r = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_25",
        type="money",
        blank="zero",
    )
    total = sum(
        [
            line_29a,
            line_29b,
            line_29c,
            line_29d,
            line_29e,
            line_29f,
            line_29g,
            line_29h,
            line_29i,
            line_29j,
            line_29k,
            line_29l,
            line_29m,
            line_29n,
            line_29o,
            line_29p,
            line_29q,
            line_29r,
        ]
    )
    return value(total, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_27",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.combine_line_28_and_line_29",
)
def combine_line_28_and_line_29(context):
    form_source = embedded("30 Combine line 28 and line 29")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_28 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_26",
        type="money",
        blank="zero",
    )
    total = line_28 + line_29
    return value(total, evidence=[form_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_28",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_alternative_minimum_tax_nol_deduction",
)
def california_alternative_minimum_tax_nol_deduction(context):
    form_source = embedded(
        "31 California Alternative Minimum Tax (AMT) net operating loss (NOL) deduction. See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0061",
        "Follow the instructions for Part I, line 20. Enter the AMT NOL from California sources on Part II, line 31, but not more\nthan 90% of the amount on Part II, line 30.",
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, instr_source, line_23_instr])
    ca_carryover = fact(
        context,
        "ca.schedulep540nr.california_amt_nol_carryover_step_2",
        type="money",
        label="California-source AMT NOL carryover to 2025 (Step 2)",
        description="California-source AMT net operating loss (NOL) carryover to 2025 figured under Schedule P (540NR) Line 20 and Line 31 instructions using AMT amounts on form FTB 3805V, FTB 3805Z, FTB 3807, or FTB 3809 (taking into account California NOL suspension rules unless exempt).",
    )
    if ca_carryover is None:
        return no_value(evidence=[form_source, instr_source, line_23_instr])
    # FTB 3805V suspension test: federal AGI before NOL and California-law
    # Section B lines 3, 4 and 6, plus Schedule E and section 1231 income.
    fed_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
    fed_nol = fact(context, "federal_net_operating_loss_federal_amount", type="money", label="Federal net operating loss federal amount")
    agi_nr_31 = (fed_agi if fed_agi is not None else dollars(0)) + (abs(fed_nol) if fed_nol is not None else dollars(0))
    business = semantic_value(context, "business_income_or_loss_ca_law_amount", type="money")
    if business is None:
        business_fed = fact(context, "business_income_or_loss_federal_amount", type="money", label="Business income or loss federal amount")
        business_subtraction = fact(context, "business_income_or_loss_subtractions", type="money", label="Business income or loss subtractions")
        business_addition = fact(context, "business_income_or_loss_additions", type="money", label="Business income or loss additions")
        business = (
            (business_fed if business_fed is not None else dollars(0))
            - (business_subtraction if business_subtraction is not None else dollars(0))
            + (business_addition if business_addition is not None else dollars(0))
        )
    other = semantic_value(context, "other_gains_or_losses_ca_law_amount", type="money")
    if other is None:
        other_fed = fact(context, "other_gains_or_losses_federal_amount", type="money", label="Other gains or losses federal amount")
        other_subtraction = semantic_value(context, "ordinary_gain_or_loss_adjustment_subtraction", type="money", blank="zero")
        other_addition = semantic_value(context, "ordinary_gain_or_loss_adjustment_addition", type="money", blank="zero")
        other = (
            (other_fed if other_fed is not None else dollars(0))
            - (other_subtraction if other_subtraction is not None else dollars(0))
            + (other_addition if other_addition is not None else dollars(0))
        )
    farm = semantic_value(context, "farm_income_or_loss_ca_law_amount", type="money")
    if farm is None:
        farm_fed = fact(context, "farm_income_or_loss_federal_amount", type="money", label="Farm income or loss federal amount")
        farm_subtraction = fact(context, "farm_income_or_loss_subtractions", type="money", label="Farm income or loss subtractions")
        farm_addition = fact(context, "farm_income_or_loss_additions", type="money", label="Farm income or loss additions")
        farm = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_subtraction if farm_subtraction is not None else dollars(0))
            + (farm_addition if farm_addition is not None else dollars(0))
        )
    sched_e = fact(context, "federal_schedule_e_lines_26_32_40_ca_amounts", type="money", label="Federal schedule e lines 26 32 40 ca amounts")
    gain_4797 = semantic_value(context, "net_irc_section_1231_gain", type="money")
    if gain_4797 is None:
        gain_4797 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    if gain_4797 is None:
        gain_4797 = fact(context, "federal_form_4797_line_9_ca_amount", type="money", label="Federal form 4797 line 9 ca amount")
    net_b_nr_31 = (
        business + other + farm
        + (sched_e if sched_e is not None else dollars(0))
        + (gain_4797 if gain_4797 is not None else dollars(0))
    )
    dis_nr_31 = fact(context, "section_b_declared_disaster_loss_included_col_b", type="money", label="2025 declared disaster loss (Section B)")
    dis_codes_nr31 = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    has_pdis_nr31 = (
        fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 1)") in dis_codes_nr31
        or fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 2)") in dis_codes_nr31
        or fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 3)") in dis_codes_nr31
        or fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 4)") in dis_codes_nr31
    )
    if (
        agi_nr_31 is not None
        and agi_nr_31 >= dollars(1000000)
        and net_b_nr_31 >= dollars(1000000)
        and (dis_nr_31 is None or dis_nr_31 <= dollars(0))
        and not has_pdis_nr31
    ):
        return value(dollars(0), evidence=[form_source, instr_source, line_23_instr])
    line_30 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_27",
        type="money",
    )
    if line_30 is None:
        return no_value(evidence=[form_source, instr_source, line_23_instr])
    cap = max(round_dollars(line_30 * 0.90), dollars(0))
    deduction = min(max(ca_carryover, dollars(0)), cap)
    return value(deduction, evidence=[form_source, instr_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_29",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_amt_agi",
)
def california_amt_agi(context):
    form_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_30 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_27",
        type="money",
    )
    if line_30 is None:
        return no_value(evidence=[form_source, line_23_instr])
    line_31 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_28",
        type="money",
        blank="zero",
    )
    result = line_30 - line_31
    return value(result, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_30",
    type="money",
    mode="copied",
)
def itemized_deductions_before_limitation_and_proration(context):
    form_source = embedded(
        "Line 33. Itemized deductions (before federal A G I limitation and proration). Enter the amount from Schedule C A (540NR), Part III, line 28."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    total_itemized = semantic_value(
        context,
        "total_itemized_deductions_combined",
        type="money",
    )
    if total_itemized is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(total_itemized, evidence=[form_source, line_32_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_31",
    type="money",
    mode="copied",
)
def part_ii_itemized_medical_and_dental_expenses(context):
    form_source = embedded(
        "Line 34a. Medical and dental expense, enter amount from Part I, line 2."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_2 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_4",
        type="money",
    )
    if line_2 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_2, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_32",
    type="money",
    mode="copied",
)
def part_ii_itemized_personal_and_real_property_taxes(context):
    form_source = embedded(
        "Line 34b. Personal property taxes and real property taxes, enter amount from Part I, line 3."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_5",
        type="money",
    )
    if line_3 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_3, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_33",
    type="money",
    mode="copied",
)
def part_ii_itemized_home_mortgage_interest(context):
    form_source = embedded(
        "Line 34c. Interest on home mortgage, enter amount from Part I, line 4."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_4 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_6",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_4, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_34",
    type="money",
    mode="copied",
)
def part_ii_itemized_miscellaneous_deductions(context):
    form_source = embedded(
        "Line 34d. Miscellaneous itemized deductions, enter amount from Part I, line 5."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_5 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_7",
        type="money",
    )
    if line_5 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_5, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_35",
    type="money",
    mode="copied",
)
def part_ii_itemized_investment_interest_adjustment(context):
    form_source = embedded(
        "Line 34e. Investment interest expense adjustment, enter amount from Part I, line 7."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_7 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_9",
        type="money",
    )
    if line_7 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_7, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_36",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.total_itemized_deductions_included_in_part_i",
)
def total_itemized_deductions_included_in_part_i(context):
    form_source = embedded(
        "Line 34. Combine amounts on line a through line e, and enter total here."
    )
    line_32_source = embedded(
        "Line 32. California A M T A G I. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40 and skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33."
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_34a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_34b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_32",
        type="money",
        blank="zero",
    )
    line_34c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_34d = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_34e = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_35",
        type="money",
        blank="zero",
    )
    total = sum([line_34a, line_34b, line_34c, line_34d, line_34e])
    return value(total, evidence=[form_source, line_32_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_37",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.total_amt_itemized_deductions",
)
def total_amt_itemized_deductions(context):
    form_source = embedded(
        "35 Total AMT Itemized Deductions. Combine line 33 and line 34"
    )
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_33 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_30",
        type="money",
    )
    if line_33 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    line_34 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_36",
        type="money",
        blank="zero",
    )
    result = line_33 - line_34
    return value(result, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_38",
    type="money",
    mode="copied",
)
def part_ii_total_amti(context):
    form_source = embedded(
        "36 Total AMTI. Enter the amount from Part I, line 21"
    )
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_21 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_35",
        type="money",
    )
    if line_21 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    return value(line_21, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_39",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.total_amt_agi",
)
def total_amt_agi(context):
    form_source = embedded("37 Total AMT AGI. Add line 35 and line 36")
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_35 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_38",
        type="money",
        blank="zero",
    )
    result = line_35 + line_36
    return value(result, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_40",
    type="rate",
    mode="calculated",
    provides="ca.schedulep540nr.amt_itemized_deduction_percentage",
)
def amt_itemized_deduction_percentage(context):
    form_source = embedded(
        "38 AMT Itemized Deduction Percentage. Divide line 32 by line 37. Do not enter more than 1.0000"
    )
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_32 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_29",
        type="money",
    )
    line_37 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_39",
        type="money",
    )
    if line_32 is None or line_37 is None or line_37 <= dollars(0):
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    if line_32 <= dollars(0):
        return value(
            round_rate(0, 4),
            evidence=[form_source, line_32_source, line_23_instr],
        )
    ratio = line_32 / line_37
    capped = min(ratio, 1.0)
    result = round_rate(capped, 4)
    return value(result, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_41",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.prorated_amt_itemized_deductions",
)
def prorated_amt_itemized_deductions(context):
    form_source = embedded(
        "39 Prorated AMT Itemized Deductions. Multiply line 35 by line 38"
    )
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    itemized = semantic_value(
        context,
        "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
        type="money",
    )
    allowable = semantic_value(
        context,
        "allowable_deductions",
        type="money",
    )
    if (
        itemized is None
        or itemized <= dollars(0)
        or allowable is None
        or itemized != allowable
    ):
        return no_value(evidence=[line_32_source, form_source, line_23_instr])
    line_35 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_37",
        type="money",
    )
    line_38 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_40",
        type="rate",
    )
    if line_35 is None or line_38 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    result = round_dollars(line_35 * line_38)
    return value(result, evidence=[form_source, line_32_source, line_23_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_42",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_amti",
)
def california_amti(context):
    form_source = embedded("40 California AMTI. Subtract line 39 from line 32")
    line_32_source = embedded(
        "32 California AMT AGI. Subtract line 31 from line 30. If you did not itemize deductions, enter the result here and on line 40\nand skip line 33 through line 39. If you itemized deductions, enter the result here and continue to line 33"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_32 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_29",
        type="money",
    )
    if line_32 is None:
        return no_value(evidence=[form_source, line_32_source, line_23_instr])
    line_39 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_41",
        type="money",
        blank="zero",
    )
    result = line_32 - line_39
    return value(result, evidence=[form_source, line_32_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_43",
    type="money",
    mode="copied",
)
def part_ii_total_tmt(context):
    form_source = embedded("41 Total TMT. Enter the amount from line 24")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_24 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_3",
        type="money",
    )
    if line_24 is None:
        return no_value(evidence=[form_source, line_23_instr])
    return value(line_24, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_44",
    type="rate",
    mode="calculated",
    provides="ca.schedulep540nr.california_amt_rate",
)
def california_amt_rate(context):
    form_source = embedded(
        "42 California AMT Rate. Divide line 41 by amount from Part I, line 21"
    )
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    line_41 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_43",
        type="money",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_1.field_35",
        type="money",
    )
    if line_41 is None or line_21 is None or line_21 <= dollars(0):
        return no_value(evidence=[form_source, line_23_instr])
    rate = round_rate(line_41 / line_21, 4)
    return value(rate, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_45",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.california_tmt",
)
def california_tmt(context):
    form_source = embedded("43 California TMT. Multiply line 40 by line 42")
    line_23_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0057",
        "If line 23 is zero or less, enter -0- on line 23, line 24, and line 43. Go to line 44.",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_2",
        type="money",
    )
    if line_23 is None:
        return no_value(evidence=[form_source, line_23_instr])
    if line_23 <= dollars(0):
        line_22 = field(
            context,
            "ca.source_documents.2025_540nr_p.page_2.field_1",
            type="money",
        )
        line_15 = field(
            context,
            "ca.source_documents.2025_540nr_p.page_1.field_29",
            type="money",
        )
        if line_22 is None and line_15 is None:
            return no_value(evidence=[form_source, line_23_instr])
        return value(dollars(0), evidence=[form_source, line_23_instr])
    line_40 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_42",
        type="money",
    )
    line_42 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_44",
        type="rate",
    )
    if line_40 is None or line_42 is None:
        return no_value(evidence=[form_source, line_23_instr])
    result = max(round_dollars(line_40 * line_42), dollars(0))
    return value(result, evidence=[form_source, line_23_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_46",
    type="money",
    mode="copied",
)
def part_ii_regular_tax(context):
    form_source = embedded(
        "44 Regular Tax. Enter the amount from Form 540NR, line 37"
    )
    regular_tax = semantic_value(
        context,
        "ca.form540nr.ca_tax_before_exemption_credits",
        type="money",
    )
    if regular_tax is None:
        return no_value(evidence=[form_source])
    return value(regular_tax, evidence=[form_source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_2.field_47",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.alternative_minimum_tax",
)
def alternative_minimum_tax(context):
    form_source = embedded(
        "45 Alternative Minimum Tax. Subtract line 44 from line 43. If zero or less, enter 0 here and on Form 540NR, line 71."
    )
    line_43 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_45",
        type="money",
    )
    if line_43 is None:
        return no_value(evidence=[form_source])
    line_44 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_46",
        type="money",
        blank="zero",
    )
    amt = line_43 - line_44
    if amt <= dollars(0):
        return value(dollars(0), evidence=[form_source])
    return value(amt, evidence=[form_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_1",
    type="money",
    mode="copied",
)
def part_iii_total_tax_before_credits(context):
    form_source = embedded("1 Enter the amount from Form 540NR, line 42")
    total_tax = semantic_value(
        context,
        "ca.form540nr.total_tax_before_credits",
        type="money",
    )
    if total_tax is None:
        return no_value(evidence=[form_source])
    return value(total_tax, evidence=[form_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_2",
    type="money",
    mode="copied",
)
def part_iii_tentative_minimum_tax(context):
    form_source = embedded(
        "2 Enter the tentative minimum tax from Side 2, Part II, line 43"
    )
    tmt = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_45",
        type="money",
    )
    if tmt is None:
        return no_value(evidence=[form_source])
    return value(tmt, evidence=[form_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_3",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.excess_tax_offset_by_credits",
)
def excess_tax_offset_by_credits(context):
    form_source = embedded(
        "3 Subtract line 2 from line 1. If zero or less enter 0 and see instructions.\nThis is your excess tax which may be offset by credits"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0063",
        "Line 3 – Subtract line 2 from line 1. If the amount is zero or less than zero, go to question 1. If the amount is more\nthan zero, go to Section A1 instructions.",
    )
    line_1 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_1",
        type="money",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_2",
        type="money",
    )
    if line_1 is None and line_2 is None:
        return no_value(evidence=[form_source, instr_source])
    tax_before_credits = line_1 if line_1 is not None else dollars(0)
    tmt = line_2 if line_2 is not None else dollars(0)
    excess = tax_before_credits - tmt
    if excess <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    return value(excess, evidence=[form_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_4",
    type="money",
    mode="user_entry",
)
def prison_inmate_labor_credit_amount(context):
    form_source = embedded(
        "Section A1, Line 4. Code: 162 Prison Inmate Labor Credit (FTB 3507), (a) Credit amount."
    )
    sec_a1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0064",
        "Line 4 and Line 5 – If you have any of the credits listed in this section, complete column (a) through column (c) for\neach credit in the order listed.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.prison_inmate_labor_credit_amount",
        type="money",
        label="Prison inmate labor credit (FTB 3507)",
        description="Prison inmate labor credit amount available to offset tax from form FTB 3507 (Code 162).",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_a1_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_a1_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_5",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.prison_inmate_labor_credit_used",
)
def prison_inmate_labor_credit_used(context):
    form_source = embedded(
        "Line 4. Code: 162 Prison Inmate Labor Credit (F T B 3507), (b) Credit used this year."
    )
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    sec_a1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0064",
        "For taxable years beginning on or after January 1, 2024, and before January 1, 2027, if you did not claim all or a\nportion of the Prison Inmate Labor credit due to the $5,000,000 business credit limitation, only the disallowed portion\nof the credit may be carried over by the number of taxable years the credit is not allowed.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_4",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, sec_a1_instr]
        )
    remaining_cap = dollars(5000000)
    credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, sec_a1_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_6",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_prison_inmate_labor_credit",
)
def tax_balance_after_prison_inmate_labor_credit(context):
    form_source = embedded(
        "Line 4. Code: 162 Prison Inmate Labor Credit (F T B 3507), (c) Tax balance that may be offset by credits."
    )
    sec_a1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0064",
        "Line 4 and Line 5 – If you have any of the credits listed in this section, complete column (a) through column (c) for\neach credit in the order listed.",
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_5",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, sec_a1_instr, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, sec_a1_instr, col_c_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_7",
    type="money",
    mode="copied",
)
def child_and_dependent_care_credit_amount(context):
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    credit = semantic_value(context, "child_and_dependent_care_credit", type="money")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_8",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.child_and_dependent_care_expenses_credit_used",
)
def child_and_dependent_care_expenses_credit_used(context):
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the",
    )
    line_5a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_7", type="money")
    line_4c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_6", type="money")
    line_3 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_3", type="money")
    if line_5a is None:
        return no_value(evidence=[source, instr])
    prev_balance = line_4c if line_4c is not None else line_3
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(min(line_5a, prev_balance), evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_9",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_child_and_dependent_care_expenses_credit",
)
def tax_balance_after_child_and_dependent_care_expenses_credit(context):
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "by subtracting the amount in column (b) from the",
    )
    line_5a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_7", type="money")
    line_5b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_8", type="money")
    line_4c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_6", type="money")
    line_3 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_3", type="money")
    if line_5a is None or line_5b is None:
        return no_value(evidence=[source, instr])
    prev_balance = line_4c if line_4c is not None else line_3
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(prev_balance - line_5b, evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_10",
    type="text",
    mode="user_entry",
)
def section_a2_credit_code_line_6(context):
    form_source = embedded("Section A2, Line 6. Code (3 digits).")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_code_line_6",
        type="text",
        label="Line 6 credit code",
        description="Three-digit credit code from the Credit Table for the Section A2 credit claimed on line 6.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_11",
    type="text",
    mode="user_entry",
)
def section_a2_credit_name_line_6(context):
    form_source = embedded("Line 6. Credit Name.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_name_line_6",
        type="text",
        label="Line 6 credit name",
        description="Name of the Section A2 credit claimed on line 6 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_12",
    type="money",
    mode="user_entry",
)
def section_a2_credit_amount_line_6(context):
    form_source = embedded("Line 6. (a) Credit amount.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_amount_line_6",
        type="money",
        label="Line 6 credit amount available",
        description="Amount of the Section A2 credit on line 6 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_a2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_a2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_13",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_used_line_6",
)
def section_a2_credit_used_line_6(context):
    form_source = embedded("Line 6. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_12",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_10",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        remaining_cap = max(dollars(5000000) - line_4b, dollars(0))
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_14",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_tax_balance_line_6",
)
def section_a2_tax_balance_line_6(context):
    form_source = embedded(
        "Line 6. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_13",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_15",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_carryover_line_6",
)
def section_a2_credit_carryover_line_6(context):
    form_source = embedded("Line 6. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_12",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_13",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_10",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "excess_tax_carryover_credit_line_6_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 6 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 6 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "excess_tax_carryover_credit_line_6_refundable_amount_ftb_3870",
                type="money",
                label="Line 6 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 6 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_16",
    type="text",
    mode="user_entry",
)
def section_a2_credit_code_line_7(context):
    form_source = embedded("Line 7. Code (3 digits).")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_code_line_7",
        type="text",
        label="Line 7 credit code",
        description="Three-digit credit code from the Credit Table for the Section A2 credit claimed on line 7.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_17",
    type="text",
    mode="user_entry",
)
def section_a2_credit_name_line_7(context):
    form_source = embedded("Line 7. Credit Name.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_name_line_7",
        type="text",
        label="Line 7 credit name",
        description="Name of the Section A2 credit claimed on line 7 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_18",
    type="money",
    mode="user_entry",
)
def section_a2_credit_amount_line_7(context):
    form_source = embedded("Line 7. (a) Credit amount.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_amount_line_7",
        type="money",
        label="Line 7 credit amount available",
        description="Amount of the Section A2 credit on line 7 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_a2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_a2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_19",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_used_line_7",
)
def section_a2_credit_used_line_7(context):
    form_source = embedded("Line 7. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_18",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_16",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_20",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_tax_balance_line_7",
)
def section_a2_tax_balance_line_7(context):
    form_source = embedded(
        "Line 7. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_19",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_21",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_carryover_line_7",
)
def section_a2_credit_carryover_line_7(context):
    form_source = embedded("Line 7. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_18",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_19",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_16",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "excess_tax_carryover_credit_line_7_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 7 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 7 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "excess_tax_carryover_credit_line_7_refundable_amount_ftb_3870",
                type="money",
                label="Line 7 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 7 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_22",
    type="text",
    mode="user_entry",
)
def section_a2_credit_code_line_8(context):
    form_source = embedded("Line 8. Code (3 digits).")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_code_line_8",
        type="text",
        label="Line 8 credit code",
        description="Three-digit credit code from the Credit Table for the Section A2 credit claimed on line 8.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_23",
    type="text",
    mode="user_entry",
)
def section_a2_credit_name_line_8(context):
    form_source = embedded("Line 8. Credit Name.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_name_line_8",
        type="text",
        label="Line 8 credit name",
        description="Name of the Section A2 credit claimed on line 8 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_24",
    type="money",
    mode="user_entry",
)
def section_a2_credit_amount_line_8(context):
    form_source = embedded("Line 8. (a) Credit amount.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_amount_line_8",
        type="money",
        label="Line 8 credit amount available",
        description="Amount of the Section A2 credit on line 8 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_a2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_a2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_25",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_used_line_8",
)
def section_a2_credit_used_line_8(context):
    form_source = embedded("Line 8. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_24",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_22",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_26",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_tax_balance_line_8",
)
def section_a2_tax_balance_line_8(context):
    form_source = embedded(
        "Line 8. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_25",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_27",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_carryover_line_8",
)
def section_a2_credit_carryover_line_8(context):
    form_source = embedded("Line 8. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_24",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_25",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_22",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "excess_tax_carryover_credit_line_8_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 8 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 8 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "excess_tax_carryover_credit_line_8_refundable_amount_ftb_3870",
                type="money",
                label="Line 8 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 8 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_28",
    type="text",
    mode="user_entry",
)
def section_a2_credit_code_line_9(context):
    form_source = embedded("Line 9. Code (3 digits).")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_code_line_9",
        type="text",
        label="Line 9 credit code",
        description="Three-digit credit code from the Credit Table for the Section A2 credit claimed on line 9.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_29",
    type="text",
    mode="user_entry",
)
def section_a2_credit_name_line_9(context):
    form_source = embedded("Line 9. Credit Name.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_name_line_9",
        type="text",
        label="Line 9 credit name",
        description="Name of the Section A2 credit claimed on line 9 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_a2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_a2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_30",
    type="money",
    mode="user_entry",
)
def section_a2_credit_amount_line_9(context):
    form_source = embedded("Line 9. (a) Credit amount.")
    sec_a2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0065",
        "Line 6 through Line 10 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_a2_credit_amount_line_9",
        type="money",
        label="Line 9 credit amount available",
        description="Amount of the Section A2 credit on line 9 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_a2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_a2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_31",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_used_line_9",
)
def section_a2_credit_used_line_9(context):
    form_source = embedded("Line 9. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_30",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_26",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_28",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        line_8_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_22",
            type="text",
        )
        line_8b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_25",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        if line_8_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_8b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_32",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_tax_balance_line_9",
)
def section_a2_tax_balance_line_9(context):
    form_source = embedded(
        "Line 9. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_31",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_26",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_33",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_a2_credit_carryover_line_9",
)
def section_a2_credit_carryover_line_9(context):
    form_source = embedded("Line 9. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_30",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_31",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_8c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_26",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_20",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_14",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_9",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_3",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_28",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "excess_tax_carryover_credit_line_9_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 9 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 9 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "excess_tax_carryover_credit_line_9_refundable_amount_ftb_3870",
                type="money",
                label="Line 9 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 9 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_34",
    type="text",
    mode="informational",
)
def credit_for_prior_year_alternative_minimum_tax_header(context):
    return None

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_35",
    type="money",
    mode="user_entry",
)
def credit_for_prior_year_alternative_minimum_tax_amount(context):
    amount = fact(
        context,
        "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_amount",
        type="money",
        label="10 Code: 188 Credit for prior year alternative minimum tax, (a) Credit amount",
    )
    return value(
        amount,
        evidence=[
            embedded("10 Code: 188 Credit for prior year alternative minimum tax")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_36",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used",
)
def credit_for_prior_year_alternative_minimum_tax_used(context):
    source = embedded("10 Code: 188 Credit for prior year alternative minimum tax")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the",
    )
    line_10a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_35", type="money")
    line_9c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_32", type="money")
    line_8c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_26", type="money")
    line_7c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_20", type="money")
    line_6c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_14", type="money")
    line_5c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_9", type="money")
    line_4c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_6", type="money")
    line_3 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_3", type="money")
    if line_10a is None:
        return no_value(evidence=[source, instr])
    prev_balance = (
        line_9c
        if line_9c is not None
        else (
            line_8c
            if line_8c is not None
            else (
                line_7c
                if line_7c is not None
                else (
                    line_6c
                    if line_6c is not None
                    else (line_5c if line_5c is not None else (line_4c if line_4c is not None else line_3))
                )
            )
        )
    )
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(min(line_10a, prev_balance), evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_37",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_credit_for_prior_year_alternative_minimum_tax",
)
def tax_balance_after_credit_for_prior_year_alternative_minimum_tax(context):
    source = embedded("10 Code: 188 Credit for prior year alternative minimum tax")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "by subtracting the amount in column (b) from the",
    )
    line_10a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_35", type="money")
    line_10b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_36", type="money")
    line_9c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_32", type="money")
    line_8c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_26", type="money")
    line_7c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_20", type="money")
    line_6c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_14", type="money")
    line_5c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_9", type="money")
    line_4c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_6", type="money")
    line_3 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_3", type="money")
    if line_10a is None or line_10b is None:
        return no_value(evidence=[source, instr])
    prev_balance = (
        line_9c
        if line_9c is not None
        else (
            line_8c
            if line_8c is not None
            else (
                line_7c
                if line_7c is not None
                else (
                    line_6c
                    if line_6c is not None
                    else (line_5c if line_5c is not None else (line_4c if line_4c is not None else line_3))
                )
            )
        )
    )
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(prev_balance - line_10b, evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_38",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_carryover",
)
def credit_for_prior_year_alternative_minimum_tax_carryover(context):
    source = embedded("10 Code: 188 Credit for prior year alternative minimum tax")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and",
    )
    line_10a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_35", type="money")
    line_10b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_36", type="money")
    if line_10a is None or line_10b is None:
        return no_value(evidence=[source, instr])
    return value(line_10a - line_10b, evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_39",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_before_section_b_credits",
)
def tax_balance_before_section_b_credits(context):
    source = embedded(
        "If Part III, line 3 is zero, enter the amount from line 1. If line 3 is more than zero, enter the total of line 2 and the last entry in column (c)"
    )
    line_1 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_1", type="money")
    line_2 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_2", type="money")
    line_3 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_3", type="money")

    if line_3 is None:
        return no_value(evidence=[source])

    if line_3 == dollars(0):
        if line_1 is None:
            return no_value(evidence=[source])
        return value(line_1, evidence=[source])

    if line_2 is None:
        return no_value(evidence=[source])

    line_10c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_37", type="money")
    line_9c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_32", type="money")
    line_8c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_26", type="money")
    line_7c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_20", type="money")
    line_6c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_14", type="money")
    line_5c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_9", type="money")
    line_4c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_6", type="money")

    if line_10c is not None:
        last_c = line_10c
    elif line_9c is not None:
        last_c = line_9c
    elif line_8c is not None:
        last_c = line_8c
    elif line_7c is not None:
        last_c = line_7c
    elif line_6c is not None:
        last_c = line_6c
    elif line_5c is not None:
        last_c = line_5c
    elif line_4c is not None:
        last_c = line_4c
    else:
        last_c = line_3

    return value(line_2 + last_c, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_40",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.joint_custody_head_of_household_credit_from_540nr",
)
def joint_custody_head_of_household_credit_from_540nr(context):
    form_source = embedded(
        "Section B1, Line 12. Code: 170 Credit for joint custody head of household Credit from Form 540NR"
    )
    line_51_ref = embedded("See line 51 instructions on Form 540NR.")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    claim_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0072",
        "Credits on Line 12, Line 13, and Line 14 \u2013 Add the amounts from column (b) of line 12, line 13, and line 14. Enter\nthe total on Form 540NR, line 55. Write \u201cSchedule P (540NR)\u201d to the left of Form 540NR, line 55. Do not complete\nForm 540NR, line 51 through line 54.",
    )
    credit_540nr = semantic_value(
        context,
        "ca.form540nr.joint_custody_head_of_household_credit",
        type="money",
    )
    if credit_540nr is not None:
        if credit_540nr <= dollars(0):
            return no_value(
                evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr]
            )
        return value(
            credit_540nr,
            evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr],
        )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status not in ("single", "married_filing_separately"):
        return no_value(
            evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr]
        )
    if filing_status == "married_filing_separately":
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if not lived_apart:
            return no_value(
                evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr]
            )
    qualifies = fact(
        context,
        "ca.form540nr.qualifies_joint_custody_head_of_household_credit",
        type="boolean",
        label="Qualify for Credit for Joint Custody Head of Household?",
    )
    if not qualifies:
        return no_value(
            evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr]
        )
    tax_line_31 = semantic_value(context, "ca.form540nr.tax", type="money")
    if tax_line_31 is None:
        return no_value(
            evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr]
        )
    other_taxes = semantic_value(
        context,
        "ca.form540nr.other_taxes",
        type="money",
        blank="zero",
    )
    total_exemption_amount = semantic_value(
        context,
        "ca.form540nr.total_exemption_amount",
        type="money",
        blank="zero",
    )
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI)",
        description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b.",
    )
    if federal_agi is not None and federal_agi > dollars(252203):
        excess = federal_agi - dollars(252203)
        divisor = (
            dollars(1250)
            if filing_status == "married_filing_separately"
            else dollars(2500)
        )
        increments = round_up_dollars(dollars(1) * (excess / divisor))
        reduction_each = increments * 6
        personal_count = semantic_value(
            context,
            "ca.form540nr.personal_exemption_count",
            type="whole_number",
            blank="zero",
        )
        blind_count = semantic_value(
            context,
            "ca.form540nr.blind_exemption_count",
            type="whole_number",
            blank="zero",
        )
        senior_count = semantic_value(
            context,
            "ca.form540nr.senior_exemption_count",
            type="whole_number",
            blank="zero",
        )
        dependent_count = semantic_value(
            context,
            "ca.form540nr.dependent_exemption_count",
            type="whole_number",
            blank="zero",
        )
        personal_amount = semantic_value(
            context,
            "ca.form540nr.personal_exemption_amount",
            type="money",
            blank="zero",
        )
        blind_amount = semantic_value(
            context,
            "ca.form540nr.blind_exemption_amount",
            type="money",
            blank="zero",
        )
        senior_amount = semantic_value(
            context,
            "ca.form540nr.senior_exemption_amount",
            type="money",
            blank="zero",
        )
        dependent_amount = semantic_value(
            context,
            "ca.form540nr.dependent_exemption_amount",
            type="money",
            blank="zero",
        )
        pbs_count = personal_count + blind_count + senior_count
        pbs_amount = personal_amount + blind_amount + senior_amount
        pbs_limited = max(pbs_amount - reduction_each * pbs_count, dollars(0))
        dep_limited = max(
            dependent_amount - reduction_each * dependent_count, dollars(0)
        )
        exemption_amount = pbs_limited + dep_limited
    else:
        exemption_amount = total_exemption_amount
    net_tax_base = (tax_line_31 - exemption_amount) + other_taxes
    credit = min(max(round_dollars(net_tax_base * 0.3), dollars(0)), dollars(610))
    return value(
        credit,
        evidence=[form_source, line_51_ref, sec_b1_instr, claim_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_41",
    type="rate",
    mode="calculated",
    provides="ca.schedulep540nr.joint_custody_head_of_household_credit_percentage",
)
def joint_custody_head_of_household_credit_percentage(context):
    form_source = embedded(
        "Line 12. Credit percentage. Enter 6 digits including decimal."
    )
    line_51_ref = embedded("See line 51 instructions on Form 540NR.")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_40",
        type="money",
    )
    if credit_from_540nr is None or credit_from_540nr <= dollars(0):
        return no_value(evidence=[form_source, line_51_ref, sec_b1_instr])
    ca_taxable_income = semantic_value(
        context,
        "california_taxable_income",
        type="money",
    )
    total_taxable_income = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if (
        ca_taxable_income is None
        or total_taxable_income is None
        or total_taxable_income <= dollars(0)
    ):
        return no_value(evidence=[form_source, line_51_ref, sec_b1_instr])
    if ca_taxable_income <= dollars(0):
        return value(
            round_rate(0, 4),
            evidence=[form_source, line_51_ref, sec_b1_instr],
        )
    ratio = ca_taxable_income / total_taxable_income
    capped = min(ratio, 1.0)
    result = round_rate(capped, 4)
    return value(result, evidence=[form_source, line_51_ref, sec_b1_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_42",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.joint_custody_head_of_household_credit_amount",
)
def joint_custody_head_of_household_credit_amount(context):
    form_source = embedded("Line 12. (a) Credit amount.")
    line_label = embedded(
        "12 Code: 170 Credit for joint custody head of household"
    )
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Enter the lesser of the prorated credit or the maximum allowed for the credit from the worksheet for line 55 in the\ninstructions of the Form 540NR.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_40",
        type="money",
    )
    percentage = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_41",
        type="rate",
    )
    if (
        credit_from_540nr is None
        or credit_from_540nr <= dollars(0)
        or percentage is None
    ):
        return no_value(
            evidence=[form_source, line_label, sec_b1_instr, col_a_instr]
        )
    prorated_credit = round_dollars(credit_from_540nr * percentage)
    credit_amount = min(max(prorated_credit, dollars(0)), dollars(610))
    return value(
        credit_amount,
        evidence=[form_source, line_label, sec_b1_instr, col_a_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_43",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.joint_custody_head_of_household_credit_used",
)
def joint_custody_head_of_household_credit_used(context):
    form_source = embedded("Line 12. (b) Credit used this year.")
    line_label = embedded(
        "12 Code: 170 Credit for joint custody head of household"
    )
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_42",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[
                form_source,
                line_label,
                sec_b1_instr,
                col_b_instr,
                exempt_instr,
            ]
        )
    credit_used = max(min(col_a, prev_balance), dollars(0))
    return value(
        credit_used,
        evidence=[
            form_source,
            line_label,
            sec_b1_instr,
            col_b_instr,
            exempt_instr,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_44",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_joint_custody_head_of_household_credit",
)
def tax_balance_after_joint_custody_head_of_household_credit(context):
    form_source = embedded(
        "Line 12. (c) Tax balance that may be offset by credits."
    )
    line_label = embedded(
        "12 Code: 170 Credit for joint custody head of household"
    )
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_43",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if col_b is None or prev_balance is None:
        return no_value(
            evidence=[form_source, line_label, sec_b1_instr, col_c_instr]
        )
    balance = max(prev_balance - col_b, dollars(0))
    return value(
        balance,
        evidence=[form_source, line_label, sec_b1_instr, col_c_instr],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_45",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.dependent_parent_credit_from_540nr",
)
def dependent_parent_credit_from_540nr(context):
    form_source = embedded("13 Code: 173 Credit for dependent parent")
    form_source_2 = embedded("See line 52 instructions on Form 540NR.")
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    claim_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0072",
        "Credits on Line 12, Line 13, and Line 14 \u2013 Add the amounts from column (b) of line 12, line 13, and line 14. Enter\nthe total on Form 540NR, line 55. Write \u201cSchedule P (540NR)\u201d to the left of Form 540NR, line 55. Do not complete\nForm 540NR, line 51 through line 54.",
    )
    published = semantic_value(
        context,
        "ca.form540nr.dependent_parent_credit",
        type="money",
    )
    if published is not None:
        return value(
            published,
            evidence=[form_source, form_source_2, instr_source, claim_instr],
        )
    line_12_credit = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_40",
        type="money",
    )
    if line_12_credit is not None and line_12_credit > dollars(0):
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status != "married_filing_separately":
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    qualifies = fact(
        context,
        "ca.form540nr.qualifies_dependent_parent_credit",
        type="boolean",
        label="Qualify for Credit for Dependent Parent?",
        description="Married/RDP filing separately, your spouse/RDP was not a member of your household during the last six months of 2025, you furnished over one-half of the household expenses for your dependent mother's or father's home, and you otherwise qualify under Form 540NR, line 52 instructions.",
    )
    if not qualifies:
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    tax_line_31 = semantic_value(
        context,
        "ca.form540nr.tax",
        type="money",
    )
    if tax_line_31 is None:
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    other_taxes = semantic_value(
        context,
        "ca.form540nr.other_taxes",
        type="money",
        blank="zero",
    )
    total_exemption = semantic_value(
        context,
        "ca.form540nr.total_exemption_amount",
        type="money",
        blank="zero",
    )
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI)",
        description="Federal adjusted gross income (AGI) from Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
    )
    if federal_agi is None:
        federal_agi = semantic_value(
            context,
            "adjusted_gross_income_federal_amount",
            type="money",
        )
    if federal_agi is not None and federal_agi > dollars(252203):
        personal_count = semantic_value(
            context,
            "ca.form540nr.personal_exemption_count",
            type="whole_number",
            blank="zero",
        )
        blind_count = semantic_value(
            context,
            "ca.form540nr.blind_exemption_count",
            type="whole_number",
            blank="zero",
        )
        senior_count = semantic_value(
            context,
            "ca.form540nr.senior_exemption_count",
            type="whole_number",
            blank="zero",
        )
        dep_count = semantic_value(
            context,
            "ca.form540nr.dependent_exemption_count",
            type="whole_number",
            blank="zero",
        )
        personal_amt = semantic_value(
            context,
            "ca.form540nr.personal_exemption_amount",
            type="money",
            blank="zero",
        )
        blind_amt = semantic_value(
            context,
            "ca.form540nr.blind_exemption_amount",
            type="money",
            blank="zero",
        )
        senior_amt = semantic_value(
            context,
            "ca.form540nr.senior_exemption_amount",
            type="money",
            blank="zero",
        )
        dep_amt = semantic_value(
            context,
            "ca.form540nr.dependent_exemption_amount",
            type="money",
            blank="zero",
        )
        pbs_count = personal_count + blind_count + senior_count
        pbs_amt = personal_amt + blind_amt + senior_amt
        if (
            pbs_count == whole_number(0)
            and dep_count == whole_number(0)
            and pbs_amt == dollars(0)
            and dep_amt == dollars(0)
            and total_exemption > dollars(0)
        ):
            exemption_amount = total_exemption
        else:
            excess = federal_agi - dollars(252203)
            increments = round_up_dollars(excess / 1250)
            reduction_each = increments * 6
            pbs_allowed = max(pbs_amt - reduction_each * pbs_count, dollars(0))
            dep_allowed = max(dep_amt - reduction_each * dep_count, dollars(0))
            exemption_amount = pbs_allowed + dep_allowed
    else:
        exemption_amount = total_exemption
    net_tax_base = (tax_line_31 - exemption_amount) + other_taxes
    credit = min(max(round_dollars(net_tax_base * 0.3), dollars(0)), dollars(610))
    return value(
        credit,
        evidence=[form_source, form_source_2, instr_source, claim_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_46",
    type="rate",
    mode="calculated",
    provides="ca.schedulep540nr.dependent_parent_credit_percentage",
)
def dependent_parent_credit_percentage(context):
    form_source = embedded(
        "Line 13. Credit percentage. Enter 6 digits including decimal."
    )
    line_source = embedded(
        "Form 540NR, ____________________ X Percentage ___ ___ ___ ___ ___ = 13\nSee line 52 instructions on Form 540NR."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_45",
        type="money",
    )
    if credit_from_540nr is None or credit_from_540nr <= dollars(0):
        return no_value(evidence=[form_source, line_source, instr_source])
    ca_taxable_income = semantic_value(
        context,
        "california_taxable_income",
        type="money",
    )
    total_taxable_income = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if (
        ca_taxable_income is not None
        and total_taxable_income is not None
        and total_taxable_income > dollars(0)
    ):
        if ca_taxable_income <= dollars(0):
            return value(
                round_rate(0, 4),
                evidence=[form_source, line_source, instr_source],
            )
        ratio = ca_taxable_income / total_taxable_income
        capped = min(ratio, 1.0)
        return value(
            round_rate(capped, 4),
            evidence=[form_source, line_source, instr_source],
        )
    int_part = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.integer",
        type="text",
    )
    dec_part = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.decimal",
        type="text",
    )
    if int_part == text("1"):
        return value(
            round_rate(1.0, 4),
            evidence=[form_source, line_source, instr_source],
        )
    if int_part == text("0") and dec_part == text("0000"):
        return value(
            round_rate(0, 4),
            evidence=[form_source, line_source, instr_source],
        )
    return no_value(evidence=[form_source, line_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_47",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.dependent_parent_credit_amount",
)
def dependent_parent_credit_amount(context):
    form_source = embedded("Line 13. (a) Credit amount.")
    line_source = embedded("13 Code: 173 Credit for dependent parent")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Enter the lesser of the prorated credit or the maximum allowed for the credit from the worksheet for line 55 in the\ninstructions of the Form 540NR.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_45",
        type="money",
    )
    credit_percentage = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_46",
        type="rate",
    )
    if credit_from_540nr is None or credit_percentage is None:
        return no_value(
            evidence=[form_source, line_source, sec_b1_instr, col_a_instr]
        )
    prorated = round_dollars(credit_from_540nr * credit_percentage)
    amount = max(min(prorated, dollars(610)), dollars(0))
    return value(
        amount,
        evidence=[form_source, line_source, sec_b1_instr, col_a_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_48",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.dependent_parent_credit_used",
)
def dependent_parent_credit_used(context):
    form_source = embedded("Line 13. (b) Credit used this year.")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_47",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    prev_balance = line_12c if line_12c is not None else line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, sec_b1_instr, col_b_instr, exempt_instr]
        )
    credit_used = max(min(col_a, prev_balance), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, sec_b1_instr, col_b_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_49",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_dependent_parent_credit",
)
def tax_balance_after_dependent_parent_credit(context):
    form_source = embedded(
        "Line 13. (c) Tax balance that may be offset by credits."
    )
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_48",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    prev_balance = line_12c if line_12c is not None else line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, sec_b1_instr, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, sec_b1_instr, col_c_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_50",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.senior_head_of_household_credit_from_540nr",
)
def senior_head_of_household_credit_from_540nr(context):
    form_source = embedded("14 Code: 163 Credit for senior head of household")
    form_source_2 = embedded("See line 53 instructions on Form 540NR.")
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    claim_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0072",
        "Credits on Line 12, Line 13, and Line 14 \u2013 Add the amounts from column (b) of line 12, line 13, and line 14. Enter\nthe total on Form 540NR, line 55. Write \u201cSchedule P (540NR)\u201d to the left of Form 540NR, line 55. Do not complete\nForm 540NR, line 51 through line 54.",
    )
    published = semantic_value(
        context,
        "ca.form540nr.senior_head_of_household_credit",
        type="money",
    )
    if published is not None:
        return value(
            published,
            evidence=[form_source, form_source_2, instr_source, claim_instr],
        )
    agi_all_sources = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    if agi_all_sources is not None and agi_all_sources > dollars(98652):
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your DOB (mm/dd/yyyy)",
    )
    fs_shoh = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    sp_dob = (
        fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)")
        if fs_shoh == "married_filing_jointly"
        else None
    )
    tp_too_young = dob is not None and dob > date("1961-01-01")
    sp_senior = sp_dob is not None and sp_dob <= date("1961-01-01")
    if tp_too_young and not sp_senior:
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    claim_credit = election(
        context,
        "ca.form540nr.claim_senior_head_of_household_credit",
        label="Claim Credit for Senior Head of Household?",
        description="Elect to claim the Credit for Senior Head of Household (Code 163) if you were age 65 or older on December 31, 2025, qualified as a head of household in 2023 or 2024 by providing a household for a qualifying individual who died during 2023 or 2024, and did not have AGI from all sources over $98,652.",
    )
    if not claim_credit:
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    total_taxable_income = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if total_taxable_income is None:
        return no_value(
            evidence=[form_source, form_source_2, instr_source, claim_instr]
        )
    credit = min(
        round_dollars(max(total_taxable_income, dollars(0)) * 0.02),
        dollars(1860),
    )
    return value(
        credit,
        evidence=[form_source, form_source_2, instr_source, claim_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_51",
    type="rate",
    mode="calculated",
    provides="ca.schedulep540nr.senior_head_of_household_credit_percentage",
)
def senior_head_of_household_credit_percentage(context):
    form_source = embedded(
        "Line 14. Credit percentage. Enter 6 digits including decimal."
    )
    line_source = embedded(
        "Form 540NR, ____________________ X Percentage ___ ___ ___ ___ ___ = 14\nSee line 53 instructions on Form 540NR."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_50",
        type="money",
    )
    if credit_from_540nr is None or credit_from_540nr <= dollars(0):
        return no_value(evidence=[form_source, line_source, instr_source])
    ca_taxable_income = semantic_value(
        context,
        "california_taxable_income",
        type="money",
    )
    total_taxable_income = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if (
        ca_taxable_income is not None
        and total_taxable_income is not None
        and total_taxable_income > dollars(0)
    ):
        if ca_taxable_income <= dollars(0):
            return value(
                round_rate(0, 4),
                evidence=[form_source, line_source, instr_source],
            )
        ratio = ca_taxable_income / total_taxable_income
        capped = min(ratio, 1.0)
        return value(
            round_rate(capped, 4),
            evidence=[form_source, line_source, instr_source],
        )
    int_part = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.integer",
        type="text",
    )
    dec_part = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.decimal",
        type="text",
    )
    if int_part == text("1"):
        return value(
            round_rate(1.0, 4),
            evidence=[form_source, line_source, instr_source],
        )
    if int_part == text("0") and dec_part == text("0000"):
        return value(
            round_rate(0, 4),
            evidence=[form_source, line_source, instr_source],
        )
    return no_value(evidence=[form_source, line_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_52",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.senior_head_of_household_credit_amount",
)
def senior_head_of_household_credit_amount(context):
    form_source = embedded("Line 14. (a) Credit amount.")
    line_source = embedded("14 Code: 163 Credit for senior head of household")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Enter the lesser of the prorated credit or the maximum allowed for the credit from the worksheet for line 55 in the\ninstructions of the Form 540NR.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_from_540nr = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_50",
        type="money",
    )
    credit_percentage = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_51",
        type="rate",
    )
    if credit_from_540nr is None or credit_percentage is None:
        return no_value(
            evidence=[form_source, line_source, sec_b1_instr, col_a_instr]
        )
    prorated = round_dollars(credit_from_540nr * credit_percentage)
    amount = max(min(prorated, dollars(1860)), dollars(0))
    return value(
        amount,
        evidence=[form_source, line_source, sec_b1_instr, col_a_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_53",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.senior_head_of_household_credit_used",
)
def senior_head_of_household_credit_used(context):
    form_source = embedded("Line 14. (b) Credit used this year.")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_52",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, sec_b1_instr, col_b_instr, exempt_instr]
        )
    credit_used = max(min(col_a, prev_balance), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, sec_b1_instr, col_b_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_54",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_senior_head_of_household_credit",
)
def tax_balance_after_senior_head_of_household_credit(context):
    form_source = embedded(
        "Line 14. (c) Tax balance that may be offset by credits."
    )
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_53",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, sec_b1_instr, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, sec_b1_instr, col_c_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_55",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.nonrefundable_renters_credit_amount",
)
def nonrefundable_renters_credit_amount(context):
    form_source = embedded(
        "Line 15. Nonrefundable renter's credit, (a) Credit amount."
    )
    line_source = embedded("15 Nonrefundable renter\u2019s credit")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    table_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0075",
        "Nonrefundable Renter's*",
    )
    form_540nr_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0075",
        "*See the instructions for Form 540NR.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status in ("single", "married_filing_separately"):
        agi_limit = dollars(53994)
    elif filing_status in (
        "married_filing_jointly",
        "head_of_household",
        "qualifying_surviving_spouse",
    ):
        agi_limit = dollars(107988)
    else:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_a_instr,
                table_ref,
                form_540nr_ref,
            ]
        )
    agi_all_sources = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    if agi_all_sources is None or agi_all_sources > agi_limit:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_a_instr,
                table_ref,
                form_540nr_ref,
            ]
        )
    paid_rent = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you paid rent for at least half of 2025 on property in California that was your principal residence.",
    )
    if not paid_rent:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_a_instr,
                table_ref,
                form_540nr_ref,
            ]
        )
    full_months = fact(
        context,
        "ca.form540nr.renters_credit_full_months_resident_and_rented",
        type="whole_number",
        label="Full months in 2025 you were a California resident and rented property in California",
        description="Number of full months in 2025 you were a California resident and rented property in California (per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record chart: 6 to 12 months for Single or Married/RDP filing separately at $5/month; 6 to 11 months for MFJ, HOH, or QSS at $10/month; 12 months for MFJ/HOH/QSS requires filing Form 540).",
    )
    if full_months is None or full_months < whole_number(6):
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_a_instr,
                table_ref,
                form_540nr_ref,
            ]
        )
    nonresident_military_mfj = False
    if filing_status == "married_filing_jointly":
        nonresident_military_mfj_fact = fact(
            context,
            "ca.form540nr.renters_credit.nonresident_military_with_ca_resident_spouse",
            type="boolean",
            label="One spouse/RDP is nonresident military personnel and the other was a California resident in 2025",
            description="Is one spouse/RDP military personnel who is not a legal resident of California while the other spouse/RDP was a California resident during 2025?",
        )
        if nonresident_military_mfj_fact:
            nonresident_military_mfj = True
    if filing_status in ("single", "married_filing_separately") or nonresident_military_mfj:
        if full_months > whole_number(12):
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
    else:
        if full_months >= whole_number(12):
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
    can_be_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here",
        description="Whether you (or your spouse/RDP) can be claimed as a dependent on someone else's 2025 tax return (Form 540NR, line 6).",
    )
    if can_be_dependent:
        lived_with_claimer = fact(
            context,
            "renters_credit.lived_in_home_of_claiming_person_over_half_year",
            type="boolean",
            label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you lived for more than half of 2025 in the home of the person who can claim you as a dependent.",
        )
        if lived_with_claimer:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether the rented property was exempt from California property tax in 2025.",
    )
    if property_exempt:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_a_instr,
                table_ref,
                form_540nr_ref,
            ]
        )
    taxpayer_homeowner = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you claimed the homeowner's property tax exemption anytime during 2025.",
    )
    half_credit = False
    if taxpayer_homeowner:
        if filing_status != "married_filing_jointly":
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
        )
        if not lived_apart:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
        spouse_homeowner = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
        )
        if spouse_homeowner:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_a_instr,
                    table_ref,
                    form_540nr_ref,
                ]
            )
        half_credit = True
    else:
        if filing_status == "married_filing_jointly":
            spouse_homeowner = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
            )
            if spouse_homeowner:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                    description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                )
                if not lived_apart:
                    return no_value(
                        evidence=[
                            form_source,
                            line_source,
                            sec_b1_instr,
                            col_a_instr,
                            table_ref,
                            form_540nr_ref,
                        ]
                    )
                half_credit = True
        elif filing_status == "married_filing_separately":
            spouse_homeowner = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
            )
            if spouse_homeowner:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                    description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                )
                if not lived_apart:
                    return no_value(
                        evidence=[
                            form_source,
                            line_source,
                            sec_b1_instr,
                            col_a_instr,
                            table_ref,
                            form_540nr_ref,
                        ]
                    )
        elif filing_status == "head_of_household":
            married_or_rdp = fact(
                context,
                "renters_credit.married_or_rdp_in_2025",
                type="boolean",
                label="Were you married or in a registered domestic partnership (RDP) in 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you were married or in an RDP in 2025.",
            )
            if married_or_rdp:
                spouse_homeowner = fact(
                    context,
                    "renters_credit.spouse_claimed_homeowner_exemption",
                    type="boolean",
                    label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                    description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
                )
                if spouse_homeowner:
                    lived_apart = fact(
                        context,
                        "lived_apart_from_spouse_all_year",
                        type="boolean",
                        label="Lived apart from spouse/RDP at all times during the year",
                        description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                    )
                    if not lived_apart:
                        return no_value(
                            evidence=[
                                form_source,
                                line_source,
                                sec_b1_instr,
                                col_a_instr,
                                table_ref,
                                form_540nr_ref,
                            ]
                        )
    mfs_full_120 = False
    if filing_status == "married_filing_separately" and not half_credit:
        mfs_lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
        )
        if not mfs_lived_apart:
            mfs_alloc = choice(
                context,
                "renters_credit.mfs_credit_allocation",
                label="Married/RDP filing separately renter's credit allocation (same rental property)",
                options={
                    "half_60": "Half ($60 each)",
                    "full_120": "Full ($120 claimed by one spouse/RDP)",
                    "none_0": "None ($0 — claimed in full by spouse/RDP)",
                },
            )
            if mfs_alloc == "none_0":
                return no_value(
                    evidence=[
                        form_source,
                        line_source,
                        sec_b1_instr,
                        col_a_instr,
                        table_ref,
                        form_540nr_ref,
                    ]
                )
            if mfs_alloc == "full_120":
                mfs_full_120 = True
    if (
        filing_status in ("single", "married_filing_separately") and not mfs_full_120
    ) or nonresident_military_mfj:
        base_credit = min(round_dollars(dollars(5) * full_months), dollars(60))
    else:
        base_credit = min(round_dollars(dollars(10) * full_months), dollars(120))
        if full_months < 12:
            base_credit = min(base_credit, dollars(110))
    if half_credit:
        qualified_credit = round_dollars(base_credit * 0.5)
    else:
        qualified_credit = base_credit
    return value(
        qualified_credit,
        evidence=[
            form_source,
            line_source,
            sec_b1_instr,
            col_a_instr,
            table_ref,
            form_540nr_ref,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_56",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.nonrefundable_renters_credit_used",
)
def nonrefundable_renters_credit_used(context):
    form_source = embedded(
        "Line 15. Nonrefundable renter's credit, (b) Credit used this year."
    )
    line_source = embedded("15 Nonrefundable renter\u2019s credit")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    claim_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0072",
        "Line 15 Nonrefundable Renter\u2019s Credit \u2013 Enter the total amount of nonrefundable renter\u2019s credit from column (b),\nSection B1 on Form 540NR, line 61",
    )
    form_540nr_ref = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0075",
        "*See the instructions for Form 540NR.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status in ("single", "married_filing_separately"):
        agi_limit = dollars(53994)
    elif filing_status in (
        "married_filing_jointly",
        "head_of_household",
        "qualifying_surviving_spouse",
    ):
        agi_limit = dollars(107988)
    else:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    agi_all_sources = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    if agi_all_sources is None or agi_all_sources > agi_limit:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    paid_rent = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you paid rent for at least half of 2025 on property in California that was your principal residence.",
    )
    if not paid_rent:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    full_months = fact(
        context,
        "ca.form540nr.renters_credit_full_months_resident_and_rented",
        type="whole_number",
        label="Full months in 2025 you were a California resident and rented property in California",
        description="Number of full months in 2025 you were a California resident and rented property in California (per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record chart: 6 to 12 months for Single or Married/RDP filing separately at $5/month; 6 to 11 months for MFJ, HOH, or QSS at $10/month; 12 months for MFJ/HOH/QSS requires filing Form 540).",
    )
    if full_months is None or full_months < whole_number(6):
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    nonresident_military_mfj = False
    if filing_status == "married_filing_jointly":
        nonresident_military_mfj_fact = fact(
            context,
            "ca.form540nr.renters_credit.nonresident_military_with_ca_resident_spouse",
            type="boolean",
            label="One spouse/RDP is nonresident military personnel and the other was a California resident in 2025",
            description="Is one spouse/RDP military personnel who is not a legal resident of California while the other spouse/RDP was a California resident during 2025?",
        )
        if nonresident_military_mfj_fact:
            nonresident_military_mfj = True
    if filing_status in ("single", "married_filing_separately") or nonresident_military_mfj:
        if full_months > whole_number(12):
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
    else:
        if full_months >= whole_number(12):
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
    can_be_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here",
        description="Whether you (or your spouse/RDP) can be claimed as a dependent on someone else's 2025 tax return (Form 540NR, line 6).",
    )
    if can_be_dependent:
        lived_with_claimer = fact(
            context,
            "renters_credit.lived_in_home_of_claiming_person_over_half_year",
            type="boolean",
            label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you lived for more than half of 2025 in the home of the person who can claim you as a dependent.",
        )
        if lived_with_claimer:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether the rented property was exempt from California property tax in 2025.",
    )
    if property_exempt:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    taxpayer_homeowner = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
        description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you claimed the homeowner's property tax exemption anytime during 2025.",
    )
    half_credit = False
    if taxpayer_homeowner:
        if filing_status != "married_filing_jointly":
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
        )
        if not lived_apart:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
        spouse_homeowner = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
        )
        if spouse_homeowner:
            return no_value(
                evidence=[
                    form_source,
                    line_source,
                    sec_b1_instr,
                    col_b_instr,
                    claim_instr,
                    form_540nr_ref,
                ]
            )
        half_credit = True
    else:
        if filing_status == "married_filing_jointly":
            spouse_homeowner = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
            )
            if spouse_homeowner:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                    description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                )
                if not lived_apart:
                    return no_value(
                        evidence=[
                            form_source,
                            line_source,
                            sec_b1_instr,
                            col_b_instr,
                            claim_instr,
                            form_540nr_ref,
                        ]
                    )
                half_credit = True
        elif filing_status == "married_filing_separately":
            spouse_homeowner = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
            )
            if spouse_homeowner:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                    description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                )
                if not lived_apart:
                    return no_value(
                        evidence=[
                            form_source,
                            line_source,
                            sec_b1_instr,
                            col_b_instr,
                            claim_instr,
                            form_540nr_ref,
                        ]
                    )
        elif filing_status == "head_of_household":
            married_or_rdp = fact(
                context,
                "renters_credit.married_or_rdp_in_2025",
                type="boolean",
                label="Were you married or in a registered domestic partnership (RDP) in 2025?",
                description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether you were married or in an RDP in 2025.",
            )
            if married_or_rdp:
                spouse_homeowner = fact(
                    context,
                    "renters_credit.spouse_claimed_homeowner_exemption",
                    type="boolean",
                    label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                    description="Per the 2025 Form 540NR Booklet Nonrefundable Renter's Credit Qualification Record, whether your spouse/RDP claimed the homeowner's property tax exemption anytime during 2025.",
                )
                if spouse_homeowner:
                    lived_apart = fact(
                        context,
                        "lived_apart_from_spouse_all_year",
                        type="boolean",
                        label="Lived apart from spouse/RDP at all times during the year",
                        description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
                    )
                    if not lived_apart:
                        return no_value(
                            evidence=[
                                form_source,
                                line_source,
                                sec_b1_instr,
                                col_b_instr,
                                claim_instr,
                                form_540nr_ref,
                            ]
                        )
    mfs_full_120_u = False
    if filing_status == "married_filing_separately" and not half_credit:
        mfs_lived_apart_u = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
        )
        if not mfs_lived_apart_u:
            mfs_alloc_u = choice(
                context,
                "renters_credit.mfs_credit_allocation",
                label="Married/RDP filing separately renter's credit allocation (same rental property)",
                options={
                    "half_60": "Half ($60 each)",
                    "full_120": "Full ($120 claimed by one spouse/RDP)",
                    "none_0": "None ($0 — claimed in full by spouse/RDP)",
                },
            )
            if mfs_alloc_u == "none_0":
                return no_value(
                    evidence=[
                        form_source,
                        line_source,
                        sec_b1_instr,
                        col_b_instr,
                        claim_instr,
                        form_540nr_ref,
                    ]
                )
            if mfs_alloc_u == "full_120":
                mfs_full_120_u = True
    if (
        filing_status in ("single", "married_filing_separately") and not mfs_full_120_u
    ) or nonresident_military_mfj:
        base_credit = min(round_dollars(dollars(5) * full_months), dollars(60))
    else:
        base_credit = min(round_dollars(dollars(10) * full_months), dollars(120))
        if full_months < 12:
            base_credit = min(base_credit, dollars(110))
    if half_credit:
        qualified_credit = round_dollars(base_credit * 0.5)
    else:
        qualified_credit = base_credit
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if prev_balance is None:
        return no_value(
            evidence=[
                form_source,
                line_source,
                sec_b1_instr,
                col_b_instr,
                claim_instr,
                form_540nr_ref,
            ]
        )
    credit_used = max(min(qualified_credit, prev_balance), dollars(0))
    return value(
        credit_used,
        evidence=[
            form_source,
            line_source,
            sec_b1_instr,
            col_b_instr,
            claim_instr,
            form_540nr_ref,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_57",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_nonrefundable_renters_credit",
)
def tax_balance_after_nonrefundable_renters_credit(context):
    form_source = embedded(
        "Line 15. Nonrefundable renter's credit, (c) Tax balance that may be offset by credits."
    )
    line_source = embedded("15 Nonrefundable renter\u2019s credit")
    sec_b1_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0066",
        "Line 12 through Line 15 \u2013 If you have any of the credits listed in this section, complete column (a) through column (c)\nfor each credit in the order listed.",
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_56",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(
            evidence=[form_source, line_source, sec_b1_instr, col_c_instr]
        )
    balance = max(prev_balance - col_b, dollars(0))
    return value(
        balance,
        evidence=[form_source, line_source, sec_b1_instr, col_c_instr],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_58",
    type="text",
    mode="user_entry",
)
def section_b2_credit_code_line_16(context):
    form_source = embedded("Section B2, Line 16. Code (3 digits).")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_code_line_16",
        type="text",
        label="Line 16 credit code",
        description="Three-digit credit code from the Credit Table for the Section B2 credit claimed on line 16.",
    )
    if code is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            return value(text("197"), evidence=[form_source, sec_b2_instr, part_iii_instr])
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_59",
    type="text",
    mode="user_entry",
)
def section_b2_credit_name_line_16(context):
    form_source = embedded("Line 16. Credit Name.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_name_line_16",
        type="text",
        label="Line 16 credit name",
        description="Name of the Section B2 credit claimed on line 16 from the Credit Table.",
    )
    if name is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            return value(text("Child Adoption Costs"), evidence=[form_source, sec_b2_instr, part_iii_instr])
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_60",
    type="money",
    mode="user_entry",
)
def section_b2_credit_amount_line_16(context):
    form_source = embedded("Line 16. (a) Credit amount.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_amount_line_16",
        type="money",
        label="Line 16 credit amount available",
        description="Amount of the Section B2 credit on line 16 available to offset tax.",
    )
    if credit_amount is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            adopt = dollars(0)
            c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
            if c1 is not None and c1 > dollars(0):
                adopt = adopt + min(round_dollars(c1 * 0.50), dollars(2500))
            has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
            if has_c2:
                c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                if c2 is not None and c2 > dollars(0):
                    adopt = adopt + min(round_dollars(c2 * 0.50), dollars(2500))
            has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
            if has_more:
                c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                if c_more is not None and c_more > dollars(0):
                    adopt = adopt + c_more
            if adopt > dollars(0):
                return value(adopt, evidence=[form_source, sec_b2_instr, col_a_instr])
        return no_value(evidence=[form_source, sec_b2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_b2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_61",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_used_line_16",
)
def section_b2_credit_used_line_16(context):
    form_source = embedded("Line 16. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_60",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_58",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        line_8_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_22",
            type="text",
        )
        line_8b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_25",
            type="money",
            blank="zero",
        )
        line_9_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_28",
            type="text",
        )
        line_9b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_31",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        if line_8_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_8b
        if line_9_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_9b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_62",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_tax_balance_line_16",
)
def section_b2_tax_balance_line_16(context):
    form_source = embedded(
        "Line 16. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_61",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_63",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_carryover_line_16",
)
def section_b2_credit_carryover_line_16(context):
    form_source = embedded("Line 16. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_60",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_61",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_58",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "net_tax_carryover_credit_line_16_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 16 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 16 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "net_tax_carryover_credit_line_16_refundable_amount_ftb_3870",
                type="money",
                label="Line 16 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 16 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_64",
    type="text",
    mode="user_entry",
)
def section_b2_credit_code_line_17(context):
    form_source = embedded("Line 17. Code (3 digits).")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_code_line_17",
        type="text",
        label="Line 17 credit code",
        description="Three-digit credit code from the Credit Table for the Section B2 credit claimed on line 17.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_65",
    type="text",
    mode="user_entry",
)
def section_b2_credit_name_line_17(context):
    form_source = embedded("Line 17. Credit Name.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_name_line_17",
        type="text",
        label="Line 17 credit name",
        description="Name of the Section B2 credit claimed on line 17 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_66",
    type="money",
    mode="user_entry",
)
def section_b2_credit_amount_line_17(context):
    form_source = embedded("Line 17. (a) Credit amount.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_amount_line_17",
        type="money",
        label="Line 17 credit amount available",
        description="Amount of the Section B2 credit on line 17 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_b2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_b2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_67",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_used_line_17",
)
def section_b2_credit_used_line_17(context):
    form_source = embedded("Line 17. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_66",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_64",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        line_8_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_22",
            type="text",
        )
        line_8b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_25",
            type="money",
            blank="zero",
        )
        line_9_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_28",
            type="text",
        )
        line_9b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_31",
            type="money",
            blank="zero",
        )
        line_16_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_58",
            type="text",
        )
        line_16b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_61",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        if line_8_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_8b
        if line_9_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_9b
        if line_16_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_16b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_68",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_tax_balance_line_17",
)
def section_b2_tax_balance_line_17(context):
    form_source = embedded(
        "Line 17. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_67",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_69",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_carryover_line_17",
)
def section_b2_credit_carryover_line_17(context):
    form_source = embedded("Line 17. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_66",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_67",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_64",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "net_tax_carryover_credit_line_17_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 17 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 17 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "net_tax_carryover_credit_line_17_refundable_amount_ftb_3870",
                type="money",
                label="Line 17 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 17 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_70",
    type="text",
    mode="user_entry",
)
def section_b2_credit_code_line_18(context):
    form_source = embedded("Line 18. Code (3 digits).")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_code_line_18",
        type="text",
        label="Line 18 credit code",
        description="Three-digit credit code from the Credit Table for the Section B2 credit claimed on line 18.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_71",
    type="text",
    mode="user_entry",
)
def section_b2_credit_name_line_18(context):
    form_source = embedded("Line 18. Credit Name.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_name_line_18",
        type="text",
        label="Line 18 credit name",
        description="Name of the Section B2 credit claimed on line 18 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_72",
    type="money",
    mode="user_entry",
)
def section_b2_credit_amount_line_18(context):
    form_source = embedded("Line 18. (a) Credit amount.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_amount_line_18",
        type="money",
        label="Line 18 credit amount available",
        description="Amount of the Section B2 credit on line 18 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_b2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_b2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_73",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_used_line_18",
)
def section_b2_credit_used_line_18(context):
    form_source = embedded("Line 18. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_72",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_70",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        line_8_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_22",
            type="text",
        )
        line_8b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_25",
            type="money",
            blank="zero",
        )
        line_9_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_28",
            type="text",
        )
        line_9b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_31",
            type="money",
            blank="zero",
        )
        line_16_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_58",
            type="text",
        )
        line_16b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_61",
            type="money",
            blank="zero",
        )
        line_17_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_64",
            type="text",
        )
        line_17b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_67",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        if line_8_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_8b
        if line_9_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_9b
        if line_16_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_16b
        if line_17_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_17b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_74",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_tax_balance_line_18",
)
def section_b2_tax_balance_line_18(context):
    form_source = embedded(
        "Line 18. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_73",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_75",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_carryover_line_18",
)
def section_b2_credit_carryover_line_18(context):
    form_source = embedded("Line 18. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_72",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_73",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_70",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "net_tax_carryover_credit_line_18_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 18 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 18 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "net_tax_carryover_credit_line_18_refundable_amount_ftb_3870",
                type="money",
                label="Line 18 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 18 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_76",
    type="text",
    mode="user_entry",
)
def section_b2_credit_code_line_19(context):
    form_source = embedded("Line 19. Code (3 digits).")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    code = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_code_line_19",
        type="text",
        label="Line 19 credit code",
        description="Three-digit credit code from the Credit Table for the Section B2 credit claimed on line 19.",
    )
    if code is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(code, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_77",
    type="text",
    mode="user_entry",
)
def section_b2_credit_name_line_19(context):
    form_source = embedded("Line 19. Credit Name.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Enter the credit code and credit name in the space provided. See the Credit Table for the credit code. Do not\nenter the same credit code or name on more than one line within a section.",
    )
    name = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_name_line_19",
        type="text",
        label="Line 19 credit name",
        description="Name of the Section B2 credit claimed on line 19 from the Credit Table.",
    )
    if name is None:
        return no_value(evidence=[form_source, sec_b2_instr, part_iii_instr])
    return value(name, evidence=[form_source, sec_b2_instr, part_iii_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_78",
    type="money",
    mode="user_entry",
)
def section_b2_credit_amount_line_19(context):
    form_source = embedded("Line 19. (a) Credit amount.")
    sec_b2_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0067",
        "Line 16 through Line 19 \u2013 Follow the Credit Table Instructions to \ufb01nd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    col_a_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(a) Enter the amount of credit available to o\ufb00set tax.",
    )
    credit_amount = fact(
        context,
        "ca.schedulep540nr.section_b2_credit_amount_line_19",
        type="money",
        label="Line 19 credit amount available",
        description="Amount of the Section B2 credit on line 19 available to offset tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_source, sec_b2_instr, col_a_instr])
    return value(credit_amount, evidence=[form_source, sec_b2_instr, col_a_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_79",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_used_line_19",
)
def section_b2_credit_used_line_19(context):
    form_source = embedded("Line 19. (b) Credit used this year.")
    col_b_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the\namount in column\u2009(c) from the previous line.",
    )
    cap_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "Business Credit Limitation \u2013 For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the \u201cnet tax\u201d by more than $5,000,000.",
    )
    exempt_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "The limitation only applies to business credits and does not apply to the following credits:\n\n\u2022 Earned income tax credit\n\u2022 Young child tax credit\n\u2022 Foster youth tax credit\n\u2022 Credit for household and dependent care\n\u2022 Credit for elective tax under the Small Business Relief Act\n\u2022 Credit for adoption costs\n\u2022 Renter\u2019s tax credit\n\u2022 Personal exemption credit\n\u2022 Credit for quali\ufb01ed joint custody head of household and a quali\ufb01ed taxpayer with a dependent parent\n\u2022 Credit for quali\ufb01ed senior head of household\n\u2022 Credit for low-income housing\n\u2022 Excess contributions of unemployment compensation",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_78",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_74",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_a is None or prev_balance is None:
        return no_value(
            evidence=[form_source, col_b_instr, cap_instr, exempt_instr]
        )
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_76",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    if is_exempt:
        credit_used = max(min(col_a, prev_balance), dollars(0))
    else:
        line_4b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_5",
            type="money",
            blank="zero",
        )
        line_6_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_10",
            type="text",
        )
        line_6b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_13",
            type="money",
            blank="zero",
        )
        line_7_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_16",
            type="text",
        )
        line_7b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_19",
            type="money",
            blank="zero",
        )
        line_8_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_22",
            type="text",
        )
        line_8b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_25",
            type="money",
            blank="zero",
        )
        line_9_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_28",
            type="text",
        )
        line_9b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_31",
            type="money",
            blank="zero",
        )
        line_16_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_58",
            type="text",
        )
        line_16b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_61",
            type="money",
            blank="zero",
        )
        line_17_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_64",
            type="text",
        )
        line_17b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_67",
            type="money",
            blank="zero",
        )
        line_18_code = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_70",
            type="text",
        )
        line_18b = field(
            context,
            "ca.source_documents.2025_540nr_p.page_3.field_73",
            type="money",
            blank="zero",
        )
        prior_business_credits_used = line_4b
        if line_6_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_6b
        if line_7_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_7b
        if line_8_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_8b
        if line_9_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_9b
        if line_16_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_16b
        if line_17_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_17b
        if line_18_code not in ("172", "197"):
            prior_business_credits_used = prior_business_credits_used + line_18b
        remaining_cap = max(
            dollars(5000000) - prior_business_credits_used, dollars(0)
        )
        credit_used = max(min(col_a, prev_balance, remaining_cap), dollars(0))
    return value(
        credit_used,
        evidence=[form_source, col_b_instr, cap_instr, exempt_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_80",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_tax_balance_line_19",
)
def section_b2_tax_balance_line_19(context):
    form_source = embedded(
        "Line 19. (c) Tax balance that may be offset by credits."
    )
    col_c_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(c) Figure the amount of tax remaining to be o\ufb00set by other credits by subtracting the amount in column (b) from the\nbalance in column\u2009(c) of the previous line.",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_79",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_74",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    if col_b is None or prev_balance is None:
        return no_value(evidence=[form_source, col_c_instr])
    balance = max(prev_balance - col_b, dollars(0))
    return value(balance, evidence=[form_source, col_c_instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_81",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.section_b2_credit_carryover_line_19",
)
def section_b2_credit_carryover_line_19(context):
    form_source = embedded("Line 19. (d) Credit carryover.")
    col_d_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b) and\nany business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from the\namount in column (a).",
    )
    ftb_3870_instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0062",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870 and attaching it to an original, timely \ufb01led tax return.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_78",
        type="money",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_79",
        type="money",
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[form_source, col_d_instr, ftb_3870_instr])
    line_18c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_74",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11
    credit_code = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_76",
        type="text",
    )
    is_exempt = credit_code in ("172", "197")
    refundable_amount = dollars(0)
    if not is_exempt and prev_balance is not None and col_b < min(col_a, prev_balance):
        elect_refundable = election(
            context,
            "net_tax_carryover_credit_line_19_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 19 business credit refundable on form FTB 3870?",
            description="Irrevocable election on form FTB 3870 to receive an annual refundable credit amount in future years for line 19 business credit disallowed due to the $5,000,000 business credit limitation.",
        )
        if elect_refundable:
            elected_amount = fact(
                context,
                "net_tax_carryover_credit_line_19_refundable_amount_ftb_3870",
                type="money",
                label="Line 19 business credit amount elected refundable on form FTB 3870",
                description="Amount of disallowed line 19 business credit elected to be refundable in future years on form FTB 3870.",
            )
            if elected_amount is not None:
                refundable_amount = max(elected_amount, dollars(0))
    carryover = max(col_a - col_b - refundable_amount, dollars(0))
    return value(carryover, evidence=[form_source, col_d_instr, ftb_3870_instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_82",
    type="money",
    mode="copied",
)
def other_state_tax_credit_amount(context):
    source = embedded("20 Code: 187 Other state tax credit")
    credit = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_83",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.other_state_tax_credit_used",
)
def other_state_tax_credit_used(context):
    source = embedded("20 Code: 187 Other state tax credit")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a) or the",
    )
    line_20a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_82", type="money")
    line_19c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_80", type="money")
    line_18c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_74", type="money")
    line_17c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_68", type="money")
    line_16c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_62", type="money")
    line_15c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_57", type="money")
    line_14c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_54", type="money")
    line_13c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_49", type="money")
    line_12c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_44", type="money")
    line_11 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_39", type="money")

    if line_20a is None:
        return no_value(evidence=[source, instr])

    prev_balance = (
        line_19c
        if line_19c is not None
        else (
            line_18c
            if line_18c is not None
            else (
                line_17c
                if line_17c is not None
                else (
                    line_16c
                    if line_16c is not None
                    else (
                        line_15c
                        if line_15c is not None
                        else (
                            line_14c
                            if line_14c is not None
                            else (
                                line_13c
                                if line_13c is not None
                                else (line_12c if line_12c is not None else line_11)
                            )
                        )
                    )
                )
            )
        )
    )
    if prev_balance is None:
        return no_value(evidence=[source, instr])

    return value(min(line_20a, prev_balance), evidence=[source, instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_84",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_other_state_tax_credit",
)
def tax_balance_after_other_state_tax_credit(context):
    source = embedded("20 Code: 187 Other state tax credit")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0071",
        "by subtracting the amount in column (b) from the",
    )
    line_20a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_82", type="money")
    line_20b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_83", type="money")
    line_19c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_80", type="money")
    line_18c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_74", type="money")
    line_17c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_68", type="money")
    line_16c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_62", type="money")
    line_15c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_57", type="money")
    line_14c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_54", type="money")
    line_13c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_49", type="money")
    line_12c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_44", type="money")
    line_11 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_39", type="money")

    if line_20a is None or line_20b is None:
        return no_value(evidence=[source, instr])

    prev_balance = (
        line_19c
        if line_19c is not None
        else (
            line_18c
            if line_18c is not None
            else (
                line_17c
                if line_17c is not None
                else (
                    line_16c
                    if line_16c is not None
                    else (
                        line_15c
                        if line_15c is not None
                        else (
                            line_14c
                            if line_14c is not None
                            else (
                                line_13c
                                if line_13c is not None
                                else (line_12c if line_12c is not None else line_11)
                            )
                        )
                    )
                )
            )
        )
    )
    if prev_balance is None:
        return no_value(evidence=[source, instr])

    return value(prev_balance - line_20b, evidence=[source, instr])

@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_85",
    type="money",
    mode="copied",
)
def pass_through_entity_elective_tax_credit_amount(context):
    source = embedded("21 Code: 242 Pass-through entity elective tax credit")
    credit = semantic_value(context, "total_available_credit", type="money")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_86",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.pass_through_entity_elective_tax_credit_used",
)
def pass_through_entity_elective_tax_credit_used(context):
    source = embedded("21 Code: 242 Pass-through entity elective tax credit")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0069",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d).",
    )
    line_21a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_85",
        type="money",
    )
    line_20c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_84",
        type="money",
    )
    line_19c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_80",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_74",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )

    if line_21a is None:
        return no_value(evidence=[source, instr])

    if line_20c is not None:
        prev_balance = line_20c
    elif line_19c is not None:
        prev_balance = line_19c
    elif line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11

    if prev_balance is None:
        return no_value(evidence=[source, instr])

    capped_21a = line_21a
    has_smllc = fact(
        context,
        "pte_credit_includes_disregarded_smllc",
        type="boolean",
        label="Does your PTE elective tax credit include credit from a disregarded SMLLC?",
    )
    if has_smllc:
        smllc_cr = fact(context, "pte_credit_from_disregarded_smllc", type="money", label="PTE elective tax credit from disregarded SMLLC")
        reg_with = fact(context, "regular_tax_with_disregarded_smllc_income", type="money", label="Regular tax with disregarded SMLLC income")
        reg_without = fact(context, "regular_tax_without_disregarded_smllc_income", type="money", label="Regular tax without disregarded SMLLC income")
        if smllc_cr is not None and reg_with is not None and reg_without is not None:
            smllc_limit = max(dollars(0), reg_with - reg_without)
            non_smllc = max(dollars(0), line_21a - smllc_cr)
            capped_21a = non_smllc + min(smllc_cr, smllc_limit)

    return value(min(capped_21a, prev_balance), evidence=[source, instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_87",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.tax_balance_after_pass_through_entity_elective_tax_credit",
)
def tax_balance_after_pass_through_entity_elective_tax_credit(context):
    source = embedded("21 Code: 242 Pass-through entity elective tax credit")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0069",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d).",
    )
    line_21a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_85",
        type="money",
    )
    line_21b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_86",
        type="money",
    )
    line_20c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_84",
        type="money",
    )
    line_19c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_80",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_74",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_68",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_62",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_57",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_54",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_49",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_44",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_39",
        type="money",
    )

    if line_21a is None or line_21b is None:
        return no_value(evidence=[source, instr])

    if line_20c is not None:
        prev_balance = line_20c
    elif line_19c is not None:
        prev_balance = line_19c
    elif line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11

    if prev_balance is None:
        return no_value(evidence=[source, instr])

    return value(prev_balance - line_21b, evidence=[source, instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_88",
    type="money",
    mode="calculated",
    provides="ca.schedulep540nr.pass_through_entity_elective_tax_credit_carryover",
)
def pass_through_entity_elective_tax_credit_carryover(context):
    source = embedded("21 Code: 242 Pass-through entity elective tax credit")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0069",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d).",
    )
    line_21a = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_85",
        type="money",
    )
    line_21b = field(
        context,
        "ca.source_documents.2025_540nr_p.page_3.field_86",
        type="money",
    )

    if line_21a is None or line_21b is None:
        return no_value(evidence=[source, instr])

    return value(line_21a - line_21b, evidence=[source, instr])


@field_rule(
    target="ca.source_documents.2025_540nr_p.page_3.field_89",
    type="money",
    mode="copied",
)
def alternative_minimum_tax_section_c(context):
    source = embedded("22 Enter your alternative minimum tax from Side 2, Part II, line 45")
    amt = field(
        context,
        "ca.source_documents.2025_540nr_p.page_2.field_47",
        type="money",
    )
    if amt is None:
        return no_value(evidence=[source])
    return value(amt, evidence=[source])

@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_90", type="money", mode="copied")
def solar_energy_credit_carryover_amount(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    code_16 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_58", type="text")
    code_17 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_64", type="text")
    code_18 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_70", type="text")
    code_19 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_76", type="text")
    carry_16 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_63", type="money")
    carry_17 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_69", type="money")
    carry_18 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_75", type="money")
    carry_19 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_81", type="money")
    found = False
    total = dollars(0)
    if code_16 == "180" and carry_16 is not None:
        found = True
        total = total + carry_16
    if code_17 == "180" and carry_17 is not None:
        found = True
        total = total + carry_17
    if code_18 == "180" and carry_18 is not None:
        found = True
        total = total + carry_18
    if code_19 == "180" and carry_19 is not None:
        found = True
        total = total + carry_19
    if not found:
        return no_value(evidence=[source, instr])
    return value(total, evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_91", type="money", mode="calculated",
            provides="ca.schedulep540nr.solar_energy_credit_carryover_used")
def solar_energy_credit_carryover_used(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_23a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_90", type="money")
    line_22 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_89", type="money")
    if line_23a is None or line_22 is None:
        return no_value(evidence=[source, instr])
    return value(max(min(line_23a, line_22), dollars(0)), evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_92", type="money", mode="calculated",
            provides="ca.schedulep540nr.tax_balance_after_solar_energy_credit_carryover")
def tax_balance_after_solar_energy_credit_carryover(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_23b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_91", type="money")
    line_22 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_89", type="money")
    if line_23b is None or line_22 is None:
        return no_value(evidence=[source, instr])
    return value(line_22 - line_23b, evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_93", type="money", mode="calculated",
            provides="ca.schedulep540nr.solar_energy_credit_carryover_carryover")
def solar_energy_credit_carryover_carryover(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_23a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_90", type="money")
    line_23b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_91", type="money")
    if line_23a is None or line_23b is None:
        return no_value(evidence=[source, instr])
    return value(line_23a - line_23b, evidence=[source, instr])

@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_94", type="money", mode="copied")
def commercial_solar_energy_credit_carryover_amount(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2,")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    code_16 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_58", type="text")
    code_17 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_64", type="text")
    code_18 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_70", type="text")
    code_19 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_76", type="text")
    carry_16 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_63", type="money")
    carry_17 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_69", type="money")
    carry_18 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_75", type="money")
    carry_19 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_81", type="money")
    found = False
    total = dollars(0)
    if code_16 == "181" and carry_16 is not None:
        found = True
        total = total + carry_16
    if code_17 == "181" and carry_17 is not None:
        found = True
        total = total + carry_17
    if code_18 == "181" and carry_18 is not None:
        found = True
        total = total + carry_18
    if code_19 == "181" and carry_19 is not None:
        found = True
        total = total + carry_19
    if not found:
        return no_value(evidence=[source, instr])
    return value(total, evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_95", type="money", mode="calculated",
            provides="ca.schedulep540nr.commercial_solar_energy_credit_carryover_used")
def commercial_solar_energy_credit_carryover_used(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2,")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_24a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_94", type="money")
    line_23c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_92", type="money")
    line_22 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_89", type="money")
    if line_24a is None:
        return no_value(evidence=[source, instr])
    prev_balance = line_23c if line_23c is not None else line_22
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(max(min(line_24a, prev_balance), dollars(0)), evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_96", type="money", mode="calculated",
            provides="ca.schedulep540nr.tax_balance_after_commercial_solar_energy_credit_carryover")
def tax_balance_after_commercial_solar_energy_credit_carryover(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2,")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_24b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_95", type="money")
    line_23c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_92", type="money")
    line_22 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_89", type="money")
    if line_24b is None:
        return no_value(evidence=[source, instr])
    prev_balance = line_23c if line_23c is not None else line_22
    if prev_balance is None:
        return no_value(evidence=[source, instr])
    return value(prev_balance - line_24b, evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_97", type="money", mode="calculated",
            provides="ca.schedulep540nr.commercial_solar_energy_credit_carryover_carryover")
def commercial_solar_energy_credit_carryover_carryover(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2,")
    instr = instruction(
        "ca.source_documents.2025_540nr_p_instructions.section_0070",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for",
    )
    line_24a = field(context, "ca.source_documents.2025_540nr_p.page_3.field_94", type="money")
    line_24b = field(context, "ca.source_documents.2025_540nr_p.page_3.field_95", type="money")
    if line_24a is None or line_24b is None:
        return no_value(evidence=[source, instr])
    return value(line_24a - line_24b, evidence=[source, instr])


@field_rule(target="ca.source_documents.2025_540nr_p.page_3.field_98", type="money", mode="copied")
def adjusted_amt_line_25(context):
    source = embedded("25 Adjusted AMT. Enter the balance from line 24, column (c) here and on")
    line_24c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_96", type="money")
    if line_24c is not None:
        return value(line_24c, evidence=[source])
    line_23c = field(context, "ca.source_documents.2025_540nr_p.page_3.field_92", type="money")
    if line_23c is not None:
        return value(line_23c, evidence=[source])
    line_22 = field(context, "ca.source_documents.2025_540nr_p.page_3.field_89", type="money")
    if line_22 is None:
        return no_value(evidence=[source])
    return value(line_22, evidence=[source])
