@field_rule(
    target="federal.source_documents.f6251.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_f6251(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR",
    )
    return value(
        val,
        evidence=[
            embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")
        ],
    )


@field_rule(
    target="federal.source_documents.f6251.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_f6251(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(val, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_3",
    type="money",
    mode="calculated",
    provides="taxable_income_less_schedule_1a_deduction",
)
def amti_line_1a(context):
    line_14 = semantic_value(
        context, "total_deductions", type="money", blank="zero"
    )
    sched_1a_37 = semantic_value(
        context, "federal.schedule1a.line_37", type="money", blank="zero"
    )
    doc_evidence = instruction(
        "federal.source_documents.i6251.section_0016",
        "Enter on Form 6251, line 1a, the difference\nbetween line 14 of your Form 1040, 1040-SR, or 1040-NR,\nand line 37 of your Schedule 1-A (Form 1040).",
    )
    result = line_14 - sched_1a_37
    return value(result, evidence=[doc_evidence])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_4",
    type="money",
    mode="calculated",
    provides="amti_starting_amount",
)
def amti_line_1b(context):
    line_1a = field(
        context,
        "federal.source_documents.f6251.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_11b = semantic_value(
        context, "adjusted_gross_income", type="money", blank="zero"
    )
    doc_evidence = instruction(
        "federal.source_documents.i6251.section_0016",
        "Enter on Form 6251, line 1b, the difference\nbetween line 1a of Form 6251 and line 11b of your Form\n1040, 1040-SR, or 1040-NR. If less than zero, enter as a\nnegative amount.",
    )
    result = line_11b - line_1a
    return value(result, evidence=[doc_evidence])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_5",
    type="money",
    mode="calculated",
    provides="amt_taxes_or_standard_deduction_adjustment",
)
def amt_line_2a_taxes(context):
    ev1 = embedded("If filing Schedule A (Form 1040), enter the taxes from Schedule A, line 7; otherwise, enter the amount from")
    ev2 = embedded("Form 1040 or 1040-SR, line 12e")
    disaster_std = election(
        context,
        "claim_disaster_loss_standard_deduction",
        label="Are you increasing your standard deduction by a net qualified disaster loss?",
    )
    if disaster_std:
        return value(dollars(0), evidence=[ev1, ev2])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    itemized = semantic_value(context, "total_itemized_deductions", type="money")
    status_2a = choice(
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
    if status_2a == "married_filing_jointly" or status_2a == "qualifying_surviving_spouse":
        basic_std = dollars(31500)
        add_per_box = dollars(1600)
    elif status_2a == "head_of_household":
        basic_std = dollars(23625)
        add_per_box = dollars(2000)
    else:
        basic_std = dollars(15750)
        add_per_box = dollars(1600) if status_2a == "married_filing_separately" else dollars(2000)
    tp_65_2a = bool(fact(context, "taxpayer_born_before_january_2_1961_indicator", type="boolean", label="You: Were born before January 2, 1961")) or bool(fact(context, "taxpayer_born_before_cutoff", type="boolean", label="You: Were born before January 2, 1961"))
    tp_bl_2a = bool(fact(context, "taxpayer_is_blind", type="boolean", label="You: Are blind"))
    sp_65_2a = False
    sp_bl_2a = False
    if status_2a == "married_filing_jointly":
        sp_65_2a = bool(fact(context, "spouse_born_before_january_2_1961_indicator", type="boolean", label="Spouse: Was born before January 2, 1961")) or bool(fact(context, "spouse_born_before_cutoff", type="boolean", label="Spouse: Was born before January 2, 1961"))
        sp_bl_2a = bool(fact(context, "spouse_is_blind", type="boolean", label="Spouse: Is blind"))
    elif status_2a == "married_filing_separately":
        mfs_sp_ok = bool(fact(context, "mfs_spouse_no_income_not_filing_not_dependent", type="boolean", label="MFS: spouse had no gross income, isn't filing a return, and can't be claimed as a dependent"))
        if mfs_sp_ok:
            sp_65_2a = bool(fact(context, "spouse_born_before_january_2_1961_indicator", type="boolean", label="Spouse: Was born before January 2, 1961")) or bool(fact(context, "spouse_born_before_cutoff", type="boolean", label="Spouse: Was born before January 2, 1961"))
            sp_bl_2a = bool(fact(context, "spouse_is_blind", type="boolean", label="Spouse: Is blind"))
    boxes_2a = (1 if tp_65_2a else 0) + (1 if tp_bl_2a else 0) + (1 if sp_65_2a else 0) + (1 if sp_bl_2a else 0)
    is_dep_2a = bool(fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: You as a dependent")) or (
        status_2a == "married_filing_jointly" and bool(fact(context, "spouse_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: Your spouse as a dependent"))
    )
    if is_dep_2a:
        wages_2a = semantic_value(context, "total_earned_income", type="money")
        if wages_2a is None:
            wages_2a = fact(context, "wages_salaries_tips", type="money", label="Total amount from Form(s) W-2, box 1") or dollars(0)
        sch1_3_2a = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        sch1_6_2a = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        sch1_15_2a = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
        earned_2a = max(dollars(0), wages_2a + sch1_3_2a + sch1_6_2a - sch1_15_2a)
        actual_std = min(basic_std, max(dollars(1350), earned_2a + dollars(450))) + add_per_box * boxes_2a
    else:
        actual_std = basic_std + add_per_box * boxes_2a
    dis_2a = fact(context, "form_4684_net_qualified_disaster_loss_standard_deduction_addition", type="money", label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)")
    if dis_2a is not None and dis_2a > dollars(0):
        actual_std = actual_std + dis_2a
    elect_item = fact(
        context,
        "elect_to_itemize_less_than_standard_deduction",
        type="boolean",
        label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
    )
    dual_status_2a = bool(
        fact(
            context,
            "dual_status_alien_indicator",
            type="boolean",
            label="You are a dual-status alien",
        )
    )
    spouse_item_mfs = (
        status_2a == "married_filing_separately"
        and bool(
            fact(
                context,
                "spouse_itemizes_on_separate_return_indicator",
                type="boolean",
                label="Spouse itemizes on a separate return or you were a dual-status alien",
            )
        )
    )
    is_itemizing = (
        itemized is not None
        and line_12e is not None
        and itemized == line_12e
        and (itemized > actual_std or bool(elect_item) or spouse_item_mfs or dual_status_2a)
    )
    if is_itemizing:
        sched_a_7 = semantic_value(context, "total_taxes_paid", type="money", blank="zero")
        gst_tax = dollars(0)
        if sched_a_7 > dollars(0):
            gst_tax = (
                fact(
                    context,
                    "generation_skipping_transfer_taxes_on_income_distributions",
                    type="money",
                    label="Generation-skipping transfer taxes on income distributions included on Schedule A, line 7",
                )
                or dollars(0)
            )
        return value(max(dollars(0), sched_a_7 - gst_tax), evidence=[ev1])
    if dis_2a is not None and dis_2a > dollars(0):
        return value(dollars(0), evidence=[ev1, ev2])
    if line_12e is None:
        return no_value(evidence=[ev1, ev2])
    return value(line_12e, evidence=[ev1, ev2])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_6",
    type="money",
    mode="calculated",
    provides="amt_tax_refund_adjustment",
)
def amt_line_2b_tax_refund(context):
    ev = instruction(
        "federal.source_documents.i6251.section_0018",
        "Enter the total as a negative amount.",
    )
    ev_form = embedded("Tax refund from Schedule 1 (Form 1040), line 1 or line 8z")
    line_1 = semantic_value(
        context, "taxable_refunds_credits_offsets_state_local_income_taxes", type="money", blank="zero"
    )
    line_8z_refunds = fact(
        context,
        "amt_schedule1_line_8z_tax_refunds",
        type="money",
        label="Tax refunds included on Schedule 1, line 8z",
        description="Refunds received in 2025 and included on Schedule 1 (Form 1040), line 8z, attributable to state or local personal property taxes or general sales taxes; foreign income taxes; or state, local, or foreign real property taxes. Enter 0 if none.",
    )
    if line_8z_refunds is None:
        line_8z_refunds = dollars(0)
    if line_8z_refunds > dollars(0):
        supporting(
            context,
            "amt_schedule1_line_8z_tax_refunds_description",
            type="text",
            label="Description of line 8z tax refunds (for example, real property)",
            evidence=[ev],
        )
    total = line_1 + line_8z_refunds
    return value(dollars(0) - total, evidence=[ev, ev_form])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_7",
    type="money",
    mode="user_entry",
)
def amt_line_2c_investment_interest(context):
    val = fact(
        context,
        "investment_interest_expense_adjustment",
        type="money",
        label="Investment interest expense adjustment (regular tax minus AMT)",
        description="Difference between line 8 of your AMT Form 4952 and line 8 of your regular tax Form 4952; negative if the AMT expense is greater.",
    )
    return value(val, evidence=[embedded("Investment interest expense (difference between regular tax and AMT)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_8",
    type="money",
    mode="user_entry",
)
def amt_line_2d_depletion(context):
    val = fact(
        context,
        "depletion_adjustment",
        type="money",
        label="Depletion adjustment (regular tax minus AMT)",
        description="Difference between the regular tax and AMT depletion deduction; negative if the AMT deduction is larger.",
    )
    return value(val, evidence=[embedded("Depletion (difference between regular tax and AMT)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_9",
    type="money",
    mode="copied",
)
def amt_line_2e_nol(context):
    ev = embedded("Net operating loss deduction from Schedule 1 (Form 1040), line 8a. Enter as a positive amount")
    nol = semantic_value(context, "net_operating_loss_deduction", type="money")
    if nol is None:
        nol = fact(
            context,
            "net_operating_loss",
            type="money",
            label="Net operating loss (subtracted)",
            description="Net operating loss deduction from Schedule 1 (Form 1040), line 8a.",
        )
    if nol is None:
        return no_value(evidence=[ev])
    return value(abs(nol), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_10",
    type="money",
    mode="user_entry",
)
def amt_line_2f_atnold(context):
    val = fact(
        context,
        "alternative_tax_net_operating_loss_deduction",
        type="money",
        label="Alternative tax net operating loss deduction (ATNOLD)",
        description="The smaller of the ATNOLD or the ATNOLD limitation, entered as a positive amount.",
    )
    return value(val, evidence=[embedded("Alternative tax net operating loss deduction")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_11",
    type="money",
    mode="user_entry",
)
def amt_line_2g_private_activity_bonds(context):
    val = fact(
        context,
        "private_activity_bond_interest_adjustment",
        type="money",
        label="Interest from specified private activity bonds",
        description="Specified private activity bond interest (Form 1099-INT box 9, Form 1099-DIV box 13), reduced by allowable deductions.",
    )
    return value(val, evidence=[embedded("Interest from specified private activity bonds exempt from the regular tax")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_12",
    type="money",
    mode="user_entry",
)
def amt_line_2h_qsbs(context):
    val = fact(
        context,
        "qualified_small_business_stock_adjustment",
        type="money",
        label="Qualified small business stock adjustment",
        description="7% of section 1202 excluded gain on qualified small business stock acquired before September 28, 2010.",
    )
    return value(val, evidence=[embedded("Qualified small business stock, see instructions")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_13",
    type="money",
    mode="user_entry",
)
def amt_line_2i_iso(context):
    val = fact(
        context,
        "incentive_stock_options_adjustment",
        type="money",
        label="Incentive stock options adjustment",
        description="Excess of fair market value of ISO stock over the amount paid (see Form 3921).",
    )
    return value(val, evidence=[embedded("Exercise of incentive stock options (excess of AMT income over regular tax income)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_14",
    type="money",
    mode="user_entry",
)
def amt_line_2j_estates_trusts(context):
    val = fact(
        context,
        "estates_and_trusts_adjustment",
        type="money",
        label="Estates and trusts AMT adjustment",
        description="Amount from Schedule K-1 (Form 1041), box 12, code A.",
    )
    return value(val, evidence=[embedded("Estates and trusts (amount from Schedule K-1 (Form 1041), box 12, code A)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_15",
    type="money",
    mode="user_entry",
)
def amt_line_2k_disposition(context):
    val = fact(
        context,
        "disposition_of_property_adjustment",
        type="money",
        label="Disposition of property adjustment",
        description="Combined difference between AMT and regular tax gain or loss on property dispositions.",
    )
    return value(val, evidence=[embedded("Disposition of property (difference between AMT and regular tax gain or loss)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_16",
    type="money",
    mode="calculated",
    provides="depreciation_post1986_assets_adjustment",
)
def amt_line_2l_depreciation(context):
    ev = instruction(
        "federal.source_documents.i6251.section_0026",
        "Subtract the AMT deduction for depreciation from the regular",
    )
    ev_form = embedded("Depreciation on assets placed in service after 1986 (difference between regular tax and AMT)")
    has_dep = fact(
        context,
        "amt_has_post1986_depreciation_to_refigure",
        type="boolean",
        label="Do you have post-1986 depreciation that must be refigured for the AMT?",
        description="Property placed in service after 1986 whose depreciation must be refigured for the AMT (not passive, at-risk, basis-limited, or tax shelter farm activities).",
    )
    if not has_dep:
        return value(dollars(0), evidence=[ev, ev_form])
    regular_dep = fact(
        context,
        "amt_post1986_regular_tax_depreciation",
        type="money",
        label="Regular tax depreciation on post-1986 assets to be refigured",
        description="Regular tax depreciation deduction (including depreciation capitalized to inventory) for the assets that must be refigured for the AMT.",
    )
    amt_dep = fact(
        context,
        "amt_post1986_amt_depreciation",
        type="money",
        label="AMT depreciation on the same assets (figured using Pub. 946 tables)",
        description="AMT depreciation deduction for the same assets, refigured using ADS or the 150% declining balance method per the instructions and the tables in Pub. 946 (external publication).",
    )
    if regular_dep is None:
        regular_dep = dollars(0)
    if amt_dep is None:
        amt_dep = dollars(0)
    return value(regular_dep - amt_dep, evidence=[ev, ev_form])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_17",
    type="money",
    mode="user_entry",
)
def amt_line_2m_passive(context):
    val = fact(
        context,
        "passive_activities_adjustment",
        type="money",
        label="Passive activities adjustment",
        description="Difference between AMT and regular tax passive activity income or loss.",
    )
    return value(val, evidence=[embedded("Passive activities (difference between AMT and regular tax income or loss)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_18",
    type="money",
    mode="user_entry",
)
def amt_line_2n_loss_limitations(context):
    val = fact(
        context,
        "loss_limitations_adjustment",
        type="money",
        label="Loss limitations adjustment",
        description="Difference between AMT and regular tax income or loss under at-risk and basis limitations.",
    )
    return value(val, evidence=[embedded("Loss limitations (difference between AMT and regular tax income or loss)")])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_19",
    type="money",
    mode="user_entry",
)
def amt_line_2o_circulation(context):
    val = fact(
        context,
        "circulation_costs_adjustment",
        type="money",
        label="Circulation costs adjustment",
        description="Difference between the regular tax and AMT deduction for circulation costs; negative if the AMT deduction is larger.",
    )
    return value(val, evidence=[embedded("Circulation costs (difference between regular tax and AMT)")])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_20",
    type="money",
    mode="user_entry",
)
def amti_line_2p(context):
    val = fact(
        context,
        "long_term_contracts_adjustment",
        type="money",
        label="Long-term contracts (difference between AMT and regular tax income)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Long-term contracts (difference between AMT and regular tax income)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f6251.page_1.field_21",
    type="money",
    mode="user_entry",
)
def amti_line_2q(context):
    val = fact(
        context,
        "mining_costs_adjustment",
        type="money",
        label="Mining costs (difference between regular tax and AMT)",
    )
    return value(
        val,
        evidence=[
            embedded("Mining costs (difference between regular tax and AMT)")
        ],
    )


@field_rule(
    target="federal.source_documents.f6251.page_1.field_22",
    type="money",
    mode="user_entry",
)
def amti_line_2r(context):
    val = fact(
        context,
        "research_experimental_costs_adjustment",
        type="money",
        label="Research and experimental costs (difference between regular tax and AMT)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Research and experimental costs (difference between regular tax and AMT)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f6251.page_1.field_23",
    type="money",
    mode="user_entry",
)
def amti_line_2s(context):
    val = fact(
        context,
        "installment_sales_pre1987_adjustment",
        type="money",
        label="Income from certain installment sales before January 1, 1987 (subtracted)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Income from certain installment sales before January 1, 1987"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f6251.page_1.field_24",
    type="money",
    mode="user_entry",
)
def amti_line_2t(context):
    val = fact(
        context,
        "intangible_drilling_costs_preference",
        type="money",
        label="Intangible drilling costs preference",
    )
    return value(
        val,
        evidence=[
            embedded("Intangible drilling costs preference")
        ],
    )

@field_rule(
    target="federal.source_documents.f6251.page_1.field_25",
    type="money",
    mode="calculated",
)
def amti_line_3_other_adjustments(context):
    ev = [
        embedded("Other adjustments, including income-based related adjustments"),
        instruction(
            "federal.source_documents.i6251.section_0035",
            "Enter on line 3 the total of any other adjustments that apply to\nyou, including the following.",
        ),
    ]
    val = fact(
        context,
        "other_amt_adjustments",
        type="money",
        label="Other adjustments, including income-based related adjustments",
        description="Total of your other AMT adjustments. Examples are pre-1987 depreciation, pollution control facilities, tax shelter farm activities, the business interest limitation, mortgage interest, and the net qualified disaster loss standard deduction. Also include related adjustments. Enter a negative amount if the adjustment reduces AMT income.",
    )
    dis_3 = fact(
        context,
        "form_4684_net_qualified_disaster_loss_standard_deduction_addition",
        type="money",
        label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)",
    )
    disaster_std_addback = dollars(0)
    if dis_3 is not None and dis_3 > dollars(0):
        line_2a = field(context, "federal.source_documents.f6251.page_1.field_5", type="money")
        line_12e_3 = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
        itemized_3 = semantic_value(context, "total_itemized_deductions", type="money")
        # Non-itemizer with Form 4684 disaster loss: Line 2a entered $0, so add back the
        # pre-disaster standard deduction (Form 1040 line 12e minus disaster loss) on Line 3.
        if (
            line_2a == dollars(0)
            and line_12e_3 is not None
            and (itemized_3 is None or itemized_3 != line_12e_3)
        ):
            disaster_std_addback = max(dollars(0), line_12e_3 - dis_3)
    if disaster_std_addback > dollars(0):
        total_3 = (val if val is not None else dollars(0)) + disaster_std_addback
        return value(total_3, evidence=ev)
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f6251.page_1.field_26",
    type="money",
    mode="calculated",
    provides="alternative_minimum_taxable_income",
)
def amti_line_4_alternative_minimum_taxable_income(context):
    form_cite = embedded(
        "Alternative minimum taxable income. Combine lines 1b through 3. (If married filing separately and line 4 is"
    )
    mfs_cite = instruction(
        "federal.source_documents.i6251.section_0036",
        "If your filing status is married filing separately and line 4 is\nmore than $900,350, you must include an additional amount\non line 4.",
    )
    mfs_amount_cite = instruction(
        "federal.source_documents.i6251.section_0036",
        "If line 4 is $1,174,350 or more, include an additional\n$68,500. Otherwise, include 25% of the excess of the\namount on line 4 over $900,350.",
    )
    remic_cite = instruction(
        "federal.source_documents.i6251.section_0036",
        "the amount\nyou enter on line 4 may not be less than the amount on\nSchedule E, line 38, column (c).",
    )
    line_1b = field(context, "federal.source_documents.f6251.page_1.field_4", type="money")
    if line_1b is None:
        return no_value(evidence=[form_cite])
    l2a = field(context, "federal.source_documents.f6251.page_1.field_5", type="money", blank="zero")
    l2b = field(context, "federal.source_documents.f6251.page_1.field_6", type="money", blank="zero")
    l2c = field(context, "federal.source_documents.f6251.page_1.field_7", type="money", blank="zero")
    l2d = field(context, "federal.source_documents.f6251.page_1.field_8", type="money", blank="zero")
    l2e = field(context, "federal.source_documents.f6251.page_1.field_9", type="money", blank="zero")
    l2f = field(context, "federal.source_documents.f6251.page_1.field_10", type="money", blank="zero")
    l2g = field(context, "federal.source_documents.f6251.page_1.field_11", type="money", blank="zero")
    l2h = field(context, "federal.source_documents.f6251.page_1.field_12", type="money", blank="zero")
    l2i = field(context, "federal.source_documents.f6251.page_1.field_13", type="money", blank="zero")
    l2j = field(context, "federal.source_documents.f6251.page_1.field_14", type="money", blank="zero")
    l2k = field(context, "federal.source_documents.f6251.page_1.field_15", type="money", blank="zero")
    l2l = field(context, "federal.source_documents.f6251.page_1.field_16", type="money", blank="zero")
    l2m = field(context, "federal.source_documents.f6251.page_1.field_17", type="money", blank="zero")
    l2n = field(context, "federal.source_documents.f6251.page_1.field_18", type="money", blank="zero")
    l2o = field(context, "federal.source_documents.f6251.page_1.field_19", type="money", blank="zero")
    l2p = field(context, "federal.source_documents.f6251.page_1.field_20", type="money", blank="zero")
    l2q = field(context, "federal.source_documents.f6251.page_1.field_21", type="money", blank="zero")
    l2r = field(context, "federal.source_documents.f6251.page_1.field_22", type="money", blank="zero")
    l2s = field(context, "federal.source_documents.f6251.page_1.field_23", type="money", blank="zero")
    l2t = field(context, "federal.source_documents.f6251.page_1.field_24", type="money", blank="zero")
    l3 = field(context, "federal.source_documents.f6251.page_1.field_25", type="money", blank="zero")

    total = (
        line_1b + l2a - abs(l2b) + l2c + l2d + l2e - abs(l2f) + l2g + l2h
        + l2i + l2j + l2k + l2l + l2m + l2n + l2o + l2p + l2q + l2r
        - abs(l2s) + l2t + l3
    )

    status = choice(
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
    if status == "married_filing_separately" and total > dollars(900350):
        if total >= dollars(1174350):
            total = total + dollars(68500)
        else:
            total = total + round_cents((total - dollars(900350)) * 0.25)

    remic = fact(
        context,
        "remic_excess_inclusion",
        type="money",
        label="Excess inclusion from Schedules Q, line 2c (see instructions)",
        description="The amount from Schedule E (Form 1040), line 38, column (c). This applies only if you held a residual interest in a REMIC.",
    )
    if remic is not None and remic > total:
        total = remic

    return value(total, evidence=[form_cite, mfs_cite, mfs_amount_cite, remic_cite])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_27",
    type="money",
    mode="calculated",
    provides="amt_exemption_amount",
)
def amt_exemption_amount(context):
    status = choice(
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

    if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
        fs_key = "Married filing jointly or qualifying surviving spouse"
    elif status == "married_filing_separately":
        fs_key = "Married filing separately"
    else:
        fs_key = "Single or head of household"

    max_line_4 = lookup(
        context,
        "federal.form6251.exemption_table",
        keys=[fs_key],
        type="money",
        column="max_line_4_amount",
    )
    exemption_base = lookup(
        context,
        "federal.form6251.exemption_table",
        keys=[fs_key],
        type="money",
        column="exemption_amount",
    )
    if max_line_4 is None or exemption_base is None:
        return no_value(evidence=[embedded("5 Exemption.")])

    line_4 = field(
        context,
        "federal.source_documents.f6251.page_1.field_26",
        type="money",
        blank="zero",
    )

    chart_evidence = instruction(
        "federal.source_documents.i6251.section_0038",
        "If line 4 is more than the amount shown for your filing status in\nthe middle column of the chart on line 5, see the Exemption\nWorksheet to figure the amount to enter on line 5.",
    )

    if line_4 <= max_line_4:
        return value(exemption_base, evidence=[chart_evidence])

    ws_evidence = instruction(
        "federal.source_documents.i6251.section_0037",
        "Multiply line 4 by 25% (0.25)",
    )

    line_4_ws = max(dollars(0), line_4 - max_line_4)
    line_5_ws = round_cents(line_4_ws * 0.25)
    line_6_ws = max(dollars(0), exemption_base - line_5_ws)

    return value(line_6_ws, evidence=[ws_evidence])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_28",
    type="money",
    mode="calculated",
    provides="amti_less_exemption",
)
def amti_line_6(context):
    line_4 = field(
        context,
        "federal.source_documents.f6251.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "federal.source_documents.f6251.page_1.field_27",
        type="money",
        blank="zero",
    )
    doc_evidence = embedded(
        "Subtract line 5 from line 4. If more than zero, go to line 7. If zero"
        " or less, enter -0- here and on lines 7, 9, and 11, and go to line 10"
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[doc_evidence])
    return value(dollars(0), evidence=[doc_evidence])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_29",
    type="money",
    mode="calculated",
    provides="amt_tax_before_foreign_tax_credit",
)
def amt_line_7_tax_before_ftc(context):
    form_cite_a = embedded(
        "• All others: If line 6 is $239,100 or less ($119,550 or less if married filing separately), multiply"
    )
    form_cite_b = embedded(
        "line 6 by 26% (0.26). Otherwise, multiply line 6 by 28% (0.28) and subtract $4,782 ($2,391 if"
    )
    part3_cite = instruction(
        "federal.source_documents.i6251.section_0039",
        "amount from line 40 on line 7.",
    )
    ws_start = instruction(
        "federal.source_documents.i6251.section_0041",
        "If Form 6251, line 6, is zero, don’t complete this worksheet.",
    )
    ws_line4_part3 = instruction(
        "federal.source_documents.i6251.section_0041",
        "the amount from Form 6251, line 40, here.",
    )
    ws_line4_flat = instruction(
        "federal.source_documents.i6251.section_0041",
        "All others: If line 3 is $239,100 or less ($119,550 or less if married filing separately), multiply line 3",
    )
    ws_line2c = instruction(
        "federal.source_documents.i6251.section_0041",
        "Subtract line 2b from line 2a. If zero or less, enter -0-",
    )
    ws_line6 = instruction(
        "federal.source_documents.i6251.section_0041",
        "Subtract line 5 from line 4. Enter the result here and on Form 6251, line 7",
    )

    line_6 = field(
        context,
        "federal.source_documents.f6251.page_1.field_28",
        type="money",
        blank="zero",
    )
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[form_cite_a, ws_start])

    status = choice(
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
    if status == "married_filing_separately":
        bracket = dollars(119550)
        subtract_amt = dollars(2391)
    else:
        bracket = dollars(239100)
        subtract_amt = dollars(4782)

    line_13 = field(
        context,
        "federal.source_documents.f6251.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f6251.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "federal.source_documents.f6251.page_2.field_4",
        type="money",
        blank="zero",
    )
    part3_applies = line_13 > dollars(0) or line_14 > dollars(0) or line_15 > dollars(0)

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )

    if filed_2555:
        amt_2a = fact(
            context,
            "form_2555_foreign_earned_income_amount",
            type="money",
            label="Form 2555 lines 45 and 50 total amount",
            description="Total of lines 45 and 50 from your (and your spouse's, if filing jointly) Form 2555.",
        )
        amt_2b = fact(
            context,
            "foreign_earned_income_disallowed_deductions",
            type="money",
            label="Deductions related to excluded foreign income",
            description="Itemized deductions or exclusions you couldn't claim because they relate to excluded income.",
        )
        if amt_2a is None:
            amt_2a = dollars(0)
        if amt_2b is None:
            amt_2b = dollars(0)
        line_2c = max(dollars(0), amt_2a - amt_2b)
        line_3 = line_6 + line_2c
        if part3_applies:
            line_40 = field(
                context,
                "federal.source_documents.f6251.page_2.field_29",
                type="money",
            )
            if line_40 is None:
                return no_value(evidence=[ws_line4_part3])
            ws_4 = line_40
            line4_cite = ws_line4_part3
        else:
            if line_3 <= bracket:
                ws_4 = round_cents(line_3 * 0.26)
            else:
                ws_4 = round_cents(line_3 * 0.28) - subtract_amt
            line4_cite = ws_line4_flat
        if line_2c <= bracket:
            ws_5 = round_cents(line_2c * 0.26)
        else:
            ws_5 = round_cents(line_2c * 0.28) - subtract_amt
        return value(
            max(dollars(0), ws_4 - ws_5),
            evidence=[form_cite_a, form_cite_b, ws_line2c, line4_cite, ws_line6],
        )

    if part3_applies:
        line_40 = field(
            context,
            "federal.source_documents.f6251.page_2.field_29",
            type="money",
        )
        if line_40 is None:
            return no_value(evidence=[part3_cite])
        return value(line_40, evidence=[part3_cite])

    if line_6 <= bracket:
        result = round_cents(line_6 * 0.26)
    else:
        result = round_cents(line_6 * 0.28) - subtract_amt
    return value(result, evidence=[form_cite_a, form_cite_b])

@field_rule(
    target="federal.source_documents.f6251.page_1.field_30",
    type="money",
    mode="calculated",
    provides="alternative_minimum_tax_foreign_tax_credit",
)
def amt_line_8_amtftc(context):
    need_cite = instruction(
        "federal.source_documents.i6251.section_0040",
        "If the amount on line 10 is less than the amount on line 7,\nfigure your AMTFTC and enter it on line 8.",
    )
    blank_cite = instruction(
        "federal.source_documents.i6251.section_0040",
        "Leave line 8 blank and enter -0- on line 11.",
    )
    same_cite = instruction(
        "federal.source_documents.i6251.section_0040",
        "your AMTFTC is the same as the foreign tax credit on\nSchedule 3 (Form 1040), line 1.",
    )
    form1116_cite = instruction(
        "federal.source_documents.i6251.section_0042",
        "Enter on Form 6251, line 8, the amount from line 35 of the\nfirst AMT Form 1116.",
    )
    line_7 = field(context, "federal.source_documents.f6251.page_1.field_29", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f6251.page_1.field_32", type="money", blank="zero")
    if line_10 >= line_7:
        return no_value(evidence=[blank_cite])
    ftc = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    if ftc > dollars(0):
        no_1116 = fact(
            context,
            "foreign_tax_credit_claimed_without_form_1116",
            type="boolean",
            label="Did you elect to claim the foreign tax credit without filing Form 1116?",
        )
        if no_1116:
            return value(ftc, evidence=[need_cite, same_cite])
    amt_ftc = fact(
        context,
        "amt_form_1116_line_35_amount",
        type="money",
        label="AMT foreign tax credit from line 35 of the first AMT Form 1116",
        description="Line 35 of the first Form 1116 completed using AMT amounts, per the Form 6251 line 8 instructions (external Form 1116 computation).",
    )
    if amt_ftc is None:
        return no_value(evidence=[need_cite, form1116_cite])
    return value(amt_ftc, evidence=[need_cite, form1116_cite])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_31",
    type="money",
    mode="calculated",
    provides="tentative_minimum_tax",
)
def amt_line_9_tentative_minimum_tax(context):
    ev = embedded("Tentative minimum tax. Subtract line 8 from line 7")
    line_7 = field(context, "federal.source_documents.f6251.page_1.field_29", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f6251.page_1.field_30", type="money", blank="zero")
    return value(max(dollars(0), line_7 - line_8), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_32",
    type="money",
    mode="calculated",
    provides="regular_tax_before_amt",
)
def amt_line_10_regular_tax(context):
    form_cite = embedded(
        "Add Form 1040 or 1040-SR, line 16 (minus any tax from Form 4972), and Schedule 2 (Form 1040), line 1z."
    )
    f8978_cite = instruction(
        "federal.source_documents.i6251.section_0043",
        "you will need to decrease the amount you report on Form\n6251, line 10, by any negative amount reported on Form\n8978, line 14 (treated as a positive number).",
    )
    schj_cite = instruction(
        "federal.source_documents.i6251.section_0043",
        "must refigure that tax (including any tax from Form 8814)\nwithout using Schedule J before completing this line.",
    )
    sched_j_tax = semantic_value(context, "schedulej.tax", type="money")
    if sched_j_tax is not None:
        line_16 = fact(
            context,
            "form_1040_line_16_tax_refigured_without_schedule_j",
            type="money",
            label="Form 1040 line 16 tax refigured without Schedule J",
            description="Your Form 1040 line 16 tax (including any Form 8814 tax) refigured without using Schedule J, as required by the Form 6251 line 10 instructions.",
        )
        if line_16 is None:
            line_16 = dollars(0)
    else:
        line_16 = semantic_value(context, "tax_amount", type="money", blank="zero")
    tax_4972 = fact(context, "form_4972_tax", type="money", label="Tax from Form 4972")
    if tax_4972 is None:
        tax_4972 = dollars(0)
    sched2_1z = semantic_value(context, "total_additions_to_tax", type="money", blank="zero")
    sched3_1 = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    f8978 = fact(context, "form_8978_line_14_amount", type="money", label="Form 8978, line 14 amount")
    f8978_reduction = dollars(0)
    if f8978 is not None and f8978 < dollars(0):
        f8978_reduction = abs(f8978)
    result = (line_16 - tax_4972) + sched2_1z - sched3_1 - f8978_reduction
    return value(max(dollars(0), result), evidence=[form_cite, f8978_cite, schj_cite])


@field_rule(
    target="federal.source_documents.f6251.page_1.field_33",
    type="money",
    mode="calculated",
    provides="alternative_minimum_tax",
)
def amt_line_11_amt(context):
    ev = embedded("AMT. Subtract line 10 from line 9. If zero or less, enter -0-. Enter here and on Schedule 2 (Form 1040), line 2")
    line_9 = field(context, "federal.source_documents.f6251.page_1.field_31", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f6251.page_1.field_32", type="money", blank="zero")
    return value(max(dollars(0), line_9 - line_10), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_1",
    type="money",
    mode="calculated",
    provides="capital_gains_amti_starting_amount",
)
def amt_line_12_part3_start(context):
    ev = embedded("Enter the amount from Form 6251, line 6")
    ws_cite = instruction(
        "federal.source_documents.i6251.section_0041",
        "Add lines 1 and 2c",
    )
    ws_2c = instruction(
        "federal.source_documents.i6251.section_0041",
        "Subtract line 2b from line 2a. If zero or less, enter -0-",
    )
    line_6 = field(context, "federal.source_documents.f6251.page_1.field_28", type="money", blank="zero")
    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )
    if not filed_2555:
        return value(line_6, evidence=[ev])
    amt_2a = fact(
        context,
        "form_2555_foreign_earned_income_amount",
        type="money",
        label="Form 2555 lines 45 and 50 total amount",
        description="Total of lines 45 and 50 from your (and your spouse's, if filing jointly) Form 2555.",
    )
    amt_2b = fact(
        context,
        "foreign_earned_income_disallowed_deductions",
        type="money",
        label="Deductions related to excluded foreign income",
        description="Itemized deductions or exclusions you couldn't claim because they relate to excluded income.",
    )
    if amt_2a is None:
        amt_2a = dollars(0)
    if amt_2b is None:
        amt_2b = dollars(0)
    line_2c = max(dollars(0), amt_2a - amt_2b)
    return value(line_6 + line_2c, evidence=[ev, ws_2c, ws_cite])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_2",
    type="money",
    mode="calculated",
    provides="qualified_dividends_and_capital_gains_amt",
)
def amt_line_13_qualified_dividends_and_capital_gains(context):
    form_cite = embedded(
        "Enter the amount from line 4 of the Qualified Dividends and Capital Gain Tax Worksheet in the Instructions"
    )
    q_none = instruction(
        "federal.source_documents.i6251.section_0045",
        "Use\nthe regular tax amounts to complete lines 13, 14, and 15.",
    )
    q_stmt2 = instruction(
        "federal.source_documents.i6251.section_0045",
        "2. You didn’t complete either the Qualified Dividends and\nCapital Gain Tax Worksheet or the Schedule D Tax\nWorksheet because Form 1040, 1040-SR, or 1040-NR,\nline 15, is zero.",
    )
    q_step4 = instruction(
        "federal.source_documents.i6251.section_0045",
        "Step 4. Use amounts from the AMT Qualified Dividends\nand Capital Gain Tax Worksheet or AMT Schedule D Tax\nWorksheet, whichever applies, and the AMT Schedule D to\ncomplete lines 13, 14, and 15.",
    )
    q_k1 = instruction(
        "federal.source_documents.i6251.section_0045",
        "If you received a\nSchedule K-1 (Form 1041) that shows an adjustment in\nbox 12, follow the instructions in the following table.",
    )
    q_excess = instruction(
        "federal.source_documents.i6251.section_0045",
        "To see if you have an AMT\ncapital gain excess, subtract Form 6251, line 6, from line 4 of\nyour AMT Qualified Dividends and Capital Gain Tax\nWorksheet or line 10 of your AMT Schedule D Tax\nWorksheet, whichever applies.",
    )
    q_mod1 = instruction(
        "federal.source_documents.i6251.section_0045",
        "1. Reduce the amount you would otherwise enter on\nline 3 of your AMT Qualified Dividends and Capital Gain Tax\nWorksheet or line 9 of your AMT Schedule D Tax Worksheet\n(but not below zero) by your AMT capital gain excess.",
    )
    q_mod2 = instruction(
        "federal.source_documents.i6251.section_0045",
        "2. Reduce the amount you would otherwise enter on\nline 2 of your AMT Qualified Dividends and Capital Gain Tax\nWorksheet or line 6 of your AMT Schedule D Tax Worksheet\n(but not below zero) by any of your AMT capital gain excess\nnot used in (1).",
    )
    q_mod3 = instruction(
        "federal.source_documents.i6251.section_0045",
        "3. Reduce the amount on your AMT Schedule D (Form\n1040), line 18 (but not below zero), by your AMT capital gain\nexcess.",
    )
    q_mod4 = instruction(
        "federal.source_documents.i6251.section_0045",
        "4. Include your AMT capital gain excess as a loss on\nline 16 of your AMT Unrecaptured Section 1250 Gain\nWorksheet in the Instructions for Schedule D (Form 1040).",
    )

    stmt1 = fact(
        context,
        "amt_capital_gain_or_loss_differs_for_amt",
        type="boolean",
        label="Is the gain or loss on any Form 8949 or Schedule D transaction different for the AMT?",
        description="For example, a different AMT basis due to depreciation adjustments or an ISO adjustment, or a different AMT capital loss carryover from 2024.",
    )
    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    stmt2 = taxable_income <= dollars(0)
    code = choice(
        context,
        "schedule_k1_1041_box12_amt_code",
        label="Schedule K-1 (Form 1041) box 12 code for capital gain adjustments",
        description="If you received a Schedule K-1 (Form 1041) showing an amount in box 12 with code B, C, D, E, or F, select that code; otherwise select None.",
        options={"none": "None", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F"},
    )
    stmt3 = False
    if code is not None and code != "none":
        k1_rule = lookup(
            context,
            "federal.form6251.schedule_k1_box12",
            keys=[code],
            type="text",
            column="amt_instruction",
        )
        if k1_rule is not None:
            stmt3 = True

    if stmt1 or stmt2 or stmt3:
        amt_amount = fact(
            context,
            "amt_refigured_qdcgtw_line_4_or_sdtw_line_13",
            type="money",
            label="AMT Qualified Dividends and Capital Gain Tax Worksheet line 4 or AMT Schedule D Tax Worksheet line 13",
            description="Amount from line 4 of the AMT Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions) or line 13 of the AMT Schedule D Tax Worksheet (Schedule D instructions), refigured for the AMT. If you file Form 2555, reflect the Form 6251 instructions' AMT capital gain excess modifications.",
        )
        if amt_amount is None:
            return no_value(evidence=[form_cite, q_step4])
        if stmt3:
            return value(amt_amount, evidence=[form_cite, q_step4, q_k1])
        if stmt2:
            return value(amt_amount, evidence=[form_cite, q_step4, q_stmt2])
        return value(amt_amount, evidence=[form_cite, q_step4])

    qd = fact(context, "qualified_dividends", type="money", label="Qualified dividends")
    if qd is None:
        qd = dollars(0)
    sched_d_not_required = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Check if: Schedule D not required",
    )
    use_sdtw = False
    sd15 = dollars(0)
    sd16 = dollars(0)
    if sched_d_not_required:
        cg_raw = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
        net_cg_amt = max(dollars(0), cg_raw)
    else:
        sd15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money", blank="zero")
        sd16 = semantic_value(context, "net_capital_gain_or_loss", type="money", blank="zero")
        net_cg_amt = max(dollars(0), min(sd15, sd16))
        if sd15 > dollars(0) and sd16 > dollars(0):
            line20_no = semantic_value(context, "lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no", type="boolean")
            if line20_no is True:
                use_sdtw = True
    f4952_ind = fact(
        context,
        "form_4952_line_4g_amount_indicator",
        type="boolean",
        label="Do you file Form 4952 with an amount on line 4g?",
    )
    f4952_4g = dollars(0)
    if f4952_ind:
        f4952_4g = fact(context, "form_4952_line_4g_amount", type="money", label="Form 4952 line 4g amount") or dollars(0)
        if f4952_4g > dollars(0):
            use_sdtw = True

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )
    line_6 = field(context, "federal.source_documents.f6251.page_1.field_28", type="money", blank="zero")

    if not use_sdtw:
        l3 = net_cg_amt
        l2 = qd
        l4 = l2 + l3
        if filed_2555:
            excess = l4 - line_6
            if excess > dollars(0):
                l3b = max(dollars(0), l3 - excess)
                remaining = excess - (l3 - l3b)
                l2b = max(dollars(0), l2 - remaining)
                return value(l2b + l3b, evidence=[form_cite, q_none, q_excess, q_mod1, q_mod2])
        return value(l4, evidence=[form_cite, q_none])

    l2 = qd
    l3 = f4952_4g
    l4 = dollars(0)
    if l3 > dollars(0):
        l4 = fact(
            context,
            "form_4952_line_4e_amount",
            type="money",
            label="Form 4952 line 4e amount",
            description="Amount from line 4e of your Form 4952 (qualified dividends included in investment income).",
        )
        if l4 is None:
            l4 = dollars(0)
    l5 = max(dollars(0), l3 - l4)
    l6 = max(dollars(0), l2 - l5)
    l7 = net_cg_amt
    l8 = min(l3, l4)
    l9 = max(dollars(0), l7 - l8)
    l10 = l6 + l9
    rate_28 = fact(
        context,
        "rate_gain_28_percent_worksheet_amount",
        type="money",
        label="Schedule D line 18 (28% Rate Gain Worksheet line 7)",
    )
    if rate_28 is None:
        rate_28 = dollars(0)
    sec_1250 = fact(
        context,
        "unrecaptured_section_1250_gain_worksheet_amount",
        type="money",
        label="Schedule D line 19 (Unrecaptured Section 1250 Gain Worksheet line 18)",
    )
    if sec_1250 is None:
        sec_1250 = dollars(0)
    l11 = rate_28 + sec_1250
    l12 = min(l9, l11)
    l13 = l10 - l12

    if filed_2555:
        excess = l10 - line_6
        if excess > dollars(0):
            l9b = max(dollars(0), l9 - excess)
            remaining = excess - (l9 - l9b)
            l6b = max(dollars(0), l6 - remaining)
            l10b = l6b + l9b
            rate_28b = max(dollars(0), rate_28 - excess)
            sec_1250b = max(dollars(0), sec_1250 - max(dollars(0), excess - rate_28))
            l11b = rate_28b + sec_1250b
            l12b = min(l9b, l11b)
            return value(
                l10b - l12b,
                evidence=[form_cite, q_none, q_excess, q_mod1, q_mod2, q_mod3, q_mod4],
            )
    return value(l13, evidence=[form_cite, q_none])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_3",
    type="money",
    mode="calculated",
    provides="amt_unrecaptured_section_1250_gain",
)
def amt_line_14_unrecaptured_section_1250_gain(context):
    form_cite = embedded(
        "Enter the amount from Schedule D (Form 1040), line 19 (as refigured for the AMT, if necessary). See"
    )
    q_none = instruction(
        "federal.source_documents.i6251.section_0045",
        "Use\nthe regular tax amounts to complete lines 13, 14, and 15.",
    )
    q_step4 = instruction(
        "federal.source_documents.i6251.section_0045",
        "Step 4. Use amounts from the AMT Qualified Dividends\nand Capital Gain Tax Worksheet or AMT Schedule D Tax\nWorksheet, whichever applies, and the AMT Schedule D to\ncomplete lines 13, 14, and 15.",
    )
    q_k1 = instruction(
        "federal.source_documents.i6251.section_0045",
        "If you received a\nSchedule K-1 (Form 1041) that shows an adjustment in\nbox 12, follow the instructions in the following table.",
    )
    q_mod4 = instruction(
        "federal.source_documents.i6251.section_0045",
        "4. Include your AMT capital gain excess as a loss on\nline 16 of your AMT Unrecaptured Section 1250 Gain\nWorksheet in the Instructions for Schedule D (Form 1040).",
    )

    stmt1 = fact(
        context,
        "amt_capital_gain_or_loss_differs_for_amt",
        type="boolean",
        label="Is the gain or loss on any Form 8949 or Schedule D transaction different for the AMT?",
        description="For example, a different AMT basis due to depreciation adjustments or an ISO adjustment, or a different AMT capital loss carryover from 2024.",
    )
    code = choice(
        context,
        "schedule_k1_1041_box12_amt_code",
        label="Schedule K-1 (Form 1041) box 12 code for capital gain adjustments",
        description="If you received a Schedule K-1 (Form 1041) showing an amount in box 12 with code B, C, D, E, or F, select that code; otherwise select None.",
        options={"none": "None", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F"},
    )
    stmt3 = False
    if code is not None and code != "none":
        k1_rule = lookup(
            context,
            "federal.form6251.schedule_k1_box12",
            keys=[code],
            type="text",
            column="amt_instruction",
        )
        if k1_rule is not None:
            stmt3 = True

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )

    if stmt1 or stmt3 or filed_2555:
        amt_amount = fact(
            context,
            "amt_unrecaptured_section_1250_gain_worksheet_line_18",
            type="money",
            label="AMT Unrecaptured Section 1250 Gain Worksheet, line 18",
            description="Line 18 of the Unrecaptured Section 1250 Gain Worksheet in the Instructions for Schedule D (Form 1040), refigured for the AMT (AMT Schedule D line 19). Include any Schedule K-1 (Form 1041) box 12 adjustment and, if you file Form 2555, any AMT capital gain excess as a loss on line 16 of that worksheet.",
        )
        if amt_amount is None:
            amt_amount = dollars(0)
        result = max(dollars(0), amt_amount)
        if stmt3:
            return value(result, evidence=[form_cite, q_step4, q_k1])
        if filed_2555 and not stmt1:
            return value(result, evidence=[form_cite, q_mod4])
        return value(result, evidence=[form_cite, q_step4])

    sched_d_not_required = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Check if: Schedule D not required",
    )
    if sched_d_not_required:
        return value(dollars(0), evidence=[form_cite, q_none])
    regular = fact(
        context,
        "unrecaptured_section_1250_gain_worksheet_amount",
        type="money",
        label="Schedule D line 19 (Unrecaptured Section 1250 Gain Worksheet line 18)",
    )
    if regular is None:
        regular = dollars(0)
    return value(max(dollars(0), regular), evidence=[form_cite, q_none])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_4",
    type="money",
    mode="calculated",
    provides="capital_gains_limit_amount",
)
def amt_line_15_capital_gains_limit(context):
    form_a = embedded("If you did not complete a Schedule D Tax Worksheet for the regular tax or the AMT, enter the amount from")
    form_b = embedded("line 13. Otherwise, add lines 13 and 14, and enter the smaller of that result or the amount from line 10 of")
    form_c = embedded("the Schedule D Tax Worksheet (as refigured for the AMT, if necessary). If you are filing Form 2555, see")
    s1_cite = instruction("federal.source_documents.i6251.section_0045", "Form 8949 or Schedule D is different for the AMT (for")
    s2_cite = instruction("federal.source_documents.i6251.section_0045", "line 15, is zero.")
    s3_cite = instruction("federal.source_documents.i6251.section_0045", "an amount in box 12 with code B, C, D, E, or F.")
    step_cite = instruction("federal.source_documents.i6251.section_0045", "Use amounts from the AMT Qualified Dividends")
    none_cite = instruction("federal.source_documents.i6251.section_0045", "the regular tax amounts to complete lines 13, 14, and 15.")
    excess_cite = instruction("federal.source_documents.i6251.section_0045", "zero, that amount is your AMT capital gain excess.")
    mod1_cite = instruction("federal.source_documents.i6251.section_0045", "line 3 of your AMT Qualified Dividends and Capital Gain Tax")
    mod2_cite = instruction("federal.source_documents.i6251.section_0045", "2. Reduce the amount you would otherwise enter on")

    line_13 = field(context, "federal.source_documents.f6251.page_2.field_2", type="money")
    if line_13 is None:
        return no_value(evidence=[form_a])
    line_14 = field(context, "federal.source_documents.f6251.page_2.field_3", type="money", blank="zero")

    use_sdtw = False
    sched_d_not_required = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Check if: Schedule D not required",
    )
    if not sched_d_not_required:
        both_gains = semantic_value(context, "lines_15_and_16_both_gains_yes", type="boolean")
        if both_gains:
            line20_no = semantic_value(context, "lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no", type="boolean")
            if line20_no is True:
                use_sdtw = True

    has_4952 = fact(
        context,
        "form_4952_line_4g_amount_indicator",
        type="boolean",
        label="Do you file Form 4952 with an amount on line 4g?",
    )
    l3 = dollars(0)
    if has_4952:
        l3 = fact(context, "form_4952_line_4g_amount", type="money", label="Form 4952 line 4g amount") or dollars(0)
        if l3 > dollars(0):
            use_sdtw = True

    gain_differs = fact(
        context,
        "amt_capital_gain_or_loss_differs_for_amt",
        type="boolean",
        label="Is the gain or loss on any Form 8949 or Schedule D transaction different for the AMT?",
        description="For example, a different AMT basis due to depreciation adjustments or an ISO adjustment, or a different AMT capital loss carryover from 2024.",
    )
    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    statement_2 = taxable_income <= dollars(0)
    statement_3 = False
    box12_code = choice(
        context,
        "schedule_k1_1041_box12_amt_code",
        label="Schedule K-1 (Form 1041) box 12 code for capital gain adjustments",
        description="If you received a Schedule K-1 (Form 1041) showing an amount in box 12 with code B, C, D, E, or F, select that code; otherwise select None.",
        options={"none": "None", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F"},
    )
    if box12_code is not None and box12_code != "none":
        box12_rule = lookup(
            context,
            "federal.form6251.schedule_k1_box12",
            keys=[box12_code],
            type="text",
            column="amt_instruction",
        )
        if box12_rule is not None:
            statement_3 = True

    amt_sdtw_applies = use_sdtw or line_14 > dollars(0)
    if not amt_sdtw_applies and (gain_differs or statement_2 or statement_3):
        amt_sdtw_used = fact(
            context,
            "amt_completed_schedule_d_tax_worksheet",
            type="boolean",
            label="Did you complete an AMT Schedule D Tax Worksheet?",
        )
        if amt_sdtw_used:
            amt_sdtw_applies = True

    if not amt_sdtw_applies:
        return value(line_13, evidence=[form_a])

    sum_13_14 = line_13 + line_14

    if gain_differs or statement_2 or statement_3:
        amt_line_10 = fact(
            context,
            "amt_schedule_d_tax_worksheet_line_10_amount",
            type="money",
            label="Line 10 of your AMT Schedule D Tax Worksheet",
            description="Line 10 of the Schedule D Tax Worksheet from the Instructions for Schedule D (Form 1040) (external worksheet), as refigured for the AMT, including any Schedule K-1 box 12 adjustments and Form 2555 AMT capital gain excess modifications.",
        )
        if amt_line_10 is None:
            return no_value(evidence=[form_b, form_c, step_cite, s1_cite, s2_cite, s3_cite])
        return value(
            min(sum_13_14, amt_line_10),
            evidence=[form_b, form_c, step_cite, s1_cite, s2_cite, s3_cite],
        )

    qd = fact(context, "qualified_dividends", type="money", label="Qualified dividends")
    if qd is None:
        qd = dollars(0)
    if sched_d_not_required:
        cg = max(dollars(0), semantic_value(context, "capital_gain_or_loss", type="money", blank="zero"))
    else:
        l15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money", blank="zero")
        l16 = semantic_value(context, "net_capital_gain_or_loss", type="money", blank="zero")
        cg = max(dollars(0), min(l15, l16))
    l4 = dollars(0)
    if l3 > dollars(0):
        l4 = fact(
            context,
            "form_4952_line_4e_amount",
            type="money",
            label="Form 4952 line 4e amount",
            description="Amount from line 4e of your Form 4952 (external form), used on the Schedule D Tax Worksheet.",
        )
        if l4 is None:
            l4 = dollars(0)
    l5 = max(dollars(0), l3 - l4)
    l6 = max(dollars(0), qd - l5)
    l8 = min(l3, l4)
    l9 = max(dollars(0), cg - l8)
    l10 = l6 + l9

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )
    if filed_2555:
        line_6 = field(context, "federal.source_documents.f6251.page_1.field_28", type="money", blank="zero")
        excess = l10 - line_6
        if excess > dollars(0):
            l9b = max(dollars(0), l9 - excess)
            remaining = max(dollars(0), excess - l9)
            l6b = max(dollars(0), l6 - remaining)
            l10b = l6b + l9b
            return value(
                min(sum_13_14, l10b),
                evidence=[form_b, form_c, none_cite, excess_cite, mod1_cite, mod2_cite],
            )

    return value(min(sum_13_14, l10), evidence=[form_b, form_c, none_cite])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_5",
    type="money",
    mode="calculated",
    provides="smaller_of_amti_or_capital_gains_limit",
)
def amt_line_16_smaller_of_12_or_15(context):
    ev = embedded("Enter the smaller of line 12 or line 15")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money")
    line_15 = field(context, "federal.source_documents.f6251.page_2.field_4", type="money")
    if line_12 is None or line_15 is None:
        return no_value(evidence=[ev])
    return value(min(line_12, line_15), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_6",
    type="money",
    mode="calculated",
    provides="amti_subject_to_regular_amt_rates",
)
def amt_line_17_subtract_16_from_12(context):
    ev = embedded("Subtract line 16 from line 12")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money")
    if line_12 is None:
        return no_value(evidence=[ev])
    line_16 = field(context, "federal.source_documents.f6251.page_2.field_5", type="money", blank="zero")
    return value(line_12 - line_16, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_7",
    type="money",
    mode="calculated",
    provides="tax_on_amti_subject_to_regular_amt_rates",
)
def amt_line_18_tax_on_line_17(context):
    ev_a = embedded(
        "If line 17 is $239,100 or less ($119,550 or less if married filing separately), multiply line 17 by 26% (0.26)."
    )
    ev_b = embedded(
        "Otherwise, multiply line 17 by 28% (0.28) and subtract $4,782 ($2,391 if married filing separately) from the result"
    )
    line_17 = field(context, "federal.source_documents.f6251.page_2.field_6", type="money")
    if line_17 is None:
        return no_value(evidence=[ev_a, ev_b])
    status = choice(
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
    if status == "married_filing_separately":
        bracket = dollars(119550)
        sub = dollars(2391)
    else:
        bracket = dollars(239100)
        sub = dollars(4782)
    if line_17 <= bracket:
        return value(round_cents(line_17 * 0.26), evidence=[ev_a])
    return value(round_cents(line_17 * 0.28) - sub, evidence=[ev_a, ev_b])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_8",
    type="money",
    mode="calculated",
    provides="zero_percent_capital_gains_rate_threshold",
)
def amt_line_19_zero_rate_threshold(context):
    ev_mfj = embedded("• $96,700 if married filing jointly or qualifying surviving spouse,")
    ev_single = embedded("• $48,350 if single or married filing separately, or")
    ev_hoh = embedded("• $64,750 if head of household.")
    status = choice(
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
    if status is None:
        return no_value(evidence=[ev_mfj, ev_single, ev_hoh])
    if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
        return value(dollars(96700), evidence=[ev_mfj])
    if status == "head_of_household":
        return value(dollars(64750), evidence=[ev_hoh])
    return value(dollars(48350), evidence=[ev_single])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_9",
    type="money",
    mode="calculated",
    provides="regular_tax_taxable_income_taxed_at_zero_percent",
)
def amt_line_20_regular_zero_rate_income(context):
    ev_a = embedded("Enter the amount from line 5 of the Qualified Dividends and Capital Gain Tax Worksheet or the amount from")
    ev_b = embedded("line 14 of the Schedule D Tax Worksheet, whichever applies (as figured for the regular tax). If you did not")
    ev_c = embedded("complete either worksheet for the regular tax, enter the amount from Form 1040 or 1040-SR, line 15; if zero")
    ev_2555 = instruction(
        "federal.source_documents.i6251.section_0048",
        "enter the\namount from line 3 of the Foreign Earned Income Tax\nWorksheet in the Form 1040 instructions (as figured for the\nregular tax).",
    )

    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    if taxable_income <= dollars(0):
        return value(dollars(0), evidence=[ev_c])

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )
    excluded = dollars(0)
    if filed_2555:
        amt_2a = fact(
            context,
            "form_2555_foreign_earned_income_amount",
            type="money",
            label="Form 2555 lines 45 and 50 total amount",
            description="Total of lines 45 and 50 from your (and your spouse's, if filing jointly) Form 2555.",
        ) or dollars(0)
        amt_2b = fact(
            context,
            "foreign_earned_income_disallowed_deductions",
            type="money",
            label="Deductions related to excluded foreign income",
            description="Itemized deductions or exclusions you couldn't claim because they relate to excluded income.",
        ) or dollars(0)
        excluded = max(dollars(0), amt_2a - amt_2b)
    ws_line_1 = taxable_income + excluded if filed_2555 else taxable_income

    qd = fact(context, "qualified_dividends", type="money", label="Qualified dividends") or dollars(0)
    sched_d_not_required = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Check if: Schedule D not required",
    )
    use_sdtw = False
    if sched_d_not_required:
        cg = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
        net_cg = max(dollars(0), cg)
    else:
        sd15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money", blank="zero")
        sd16 = semantic_value(context, "net_capital_gain_or_loss", type="money", blank="zero")
        net_cg = max(dollars(0), min(sd15, sd16))
        if sd15 > dollars(0) and sd16 > dollars(0):
            line20_no = semantic_value(context, "lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no", type="boolean")
            if line20_no is True:
                use_sdtw = True
    f4952_ind = fact(
        context,
        "form_4952_line_4g_amount_indicator",
        type="boolean",
        label="Do you file Form 4952 with an amount on line 4g?",
    )
    l3 = dollars(0)
    if f4952_ind:
        l3 = fact(context, "form_4952_line_4g_amount", type="money", label="Form 4952 line 4g amount") or dollars(0)
        if l3 > dollars(0):
            use_sdtw = True

    if use_sdtw:
        l4 = dollars(0)
        if l3 > dollars(0):
            l4 = fact(
                context,
                "form_4952_line_4e_amount",
                type="money",
                label="Form 4952 line 4e amount",
                description="Amount from line 4e of your Form 4952 (qualified dividends included in investment income).",
            ) or dollars(0)
        l5 = max(dollars(0), l3 - l4)
        l6 = max(dollars(0), qd - l5)
        l8 = min(l3, l4)
        l9 = max(dollars(0), net_cg - l8)
        l10 = l6 + l9
        rate_28 = fact(
            context,
            "rate_gain_28_percent_worksheet_amount",
            type="money",
            label="Schedule D line 18 (28% Rate Gain Worksheet line 7)",
        ) or dollars(0)
        sec_1250 = fact(
            context,
            "unrecaptured_section_1250_gain_worksheet_amount",
            type="money",
            label="Schedule D line 19 (Unrecaptured Section 1250 Gain Worksheet line 18)",
        ) or dollars(0)
        if filed_2555 and l10 > taxable_income:
            excess = l10 - taxable_income
            l9b = max(dollars(0), l9 - excess)
            rem = excess - (l9 - l9b)
            l6b = max(dollars(0), l6 - rem)
            l10 = l6b + l9b
            orig_rate_28 = rate_28
            rate_28 = max(dollars(0), rate_28 - excess)
            sec_1250 = max(dollars(0), sec_1250 - max(dollars(0), excess - orig_rate_28))
            l9 = l9b
        l12 = min(l9, rate_28 + sec_1250)
        l13 = l10 - l12
        return value(max(dollars(0), ws_line_1 - l13), evidence=[ev_a, ev_b, ev_2555])

    if qd > dollars(0) or net_cg > dollars(0):
        qdcg_4 = qd + net_cg
        if filed_2555 and qdcg_4 > taxable_income:
            excess = qdcg_4 - taxable_income
            cg_b = max(dollars(0), net_cg - excess)
            rem = excess - (net_cg - cg_b)
            qd_b = max(dollars(0), qd - rem)
            qdcg_4 = qd_b + cg_b
        return value(max(dollars(0), ws_line_1 - qdcg_4), evidence=[ev_a, ev_b, ev_2555])

    if filed_2555:
        return value(ws_line_1, evidence=[ev_2555])
    return value(max(dollars(0), taxable_income), evidence=[ev_c])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_10",
    type="money",
    mode="calculated",
    provides="remaining_zero_percent_rate_threshold",
)
def amti_line_21(context):
    line_19 = field(
        context,
        "federal.source_documents.f6251.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "federal.source_documents.f6251.page_2.field_9",
        type="money",
        blank="zero",
    )
    ev = embedded("Subtract line 20 from line 19. If zero or less, enter -0-")
    return value(max(dollars(0), line_19 - line_20), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_11",
    type="money",
    mode="calculated",
    provides="smaller_of_capital_gains_amti_or_qualified_dividends",
)
def amti_line_22(context):
    line_12 = field(
        context,
        "federal.source_documents.f6251.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "federal.source_documents.f6251.page_2.field_2",
        type="money",
        blank="zero",
    )
    ev = embedded("Enter the smaller of line 12 or line 13")
    return value(min(line_12, line_13), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_12",
    type="money",
    mode="calculated",
    provides="capital_gains_amount_taxed_at_zero_percent",
)
def amti_line_23(context):
    line_21 = field(
        context,
        "federal.source_documents.f6251.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "federal.source_documents.f6251.page_2.field_11",
        type="money",
        blank="zero",
    )
    ev = embedded("Enter the smaller of line 21 or line 22. This amount is taxed at 0%")
    return value(min(line_21, line_22), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_13",
    type="money",
    mode="calculated",
    provides="capital_gains_remaining_after_zero_percent_rate",
)
def amti_line_24(context):
    line_22 = field(
        context,
        "federal.source_documents.f6251.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "federal.source_documents.f6251.page_2.field_12",
        type="money",
        blank="zero",
    )
    ev = embedded("Subtract line 23 from line 22")
    return value(line_22 - line_23, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_14",
    type="money",
    mode="calculated",
    provides="fifteen_percent_capital_gains_rate_threshold",
)
def amti_line_25(context):
    status = choice(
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
    ev_single = embedded("• $533,400 if single,")
    ev_mfs = embedded("• $300,000 if married filing separately,")
    ev_mfj = embedded("• $600,050 if married filing jointly or qualifying surviving spouse, or")
    ev_hoh = embedded("• $566,700 if head of household.")

    if status == "single":
        return value(dollars(533400), evidence=[ev_single])
    if status == "married_filing_separately":
        return value(dollars(300000), evidence=[ev_mfs])
    if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
        return value(dollars(600050), evidence=[ev_mfj])
    return value(dollars(566700), evidence=[ev_hoh])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_15",
    type="money",
    mode="calculated",
    provides="remaining_zero_percent_rate_threshold_copy",
)
def amt_line_26_copy_line_21(context):
    ev = embedded("Enter the amount from line 21")
    line_21 = field(
        context,
        "federal.source_documents.f6251.page_2.field_10",
        type="money",
        blank="zero",
    )
    return value(line_21, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_16",
    type="money",
    mode="calculated",
    provides="regular_tax_taxable_income_taxed_at_zero_or_fifteen_percent",
)
def amt_line_27_regular_tax_zero_or_fifteen_income(context):
    ev_a = embedded("Enter the amount from line 5 of the Qualified Dividends and Capital Gain Tax Worksheet or the amount from")
    ev_b = embedded("line 21 of the Schedule D Tax Worksheet, whichever applies (as figured for the regular tax). If you did not")
    ev_c = embedded("complete either worksheet for the regular tax, enter the amount from Form 1040 or 1040-SR, line 15; if zero")
    ev_2555 = instruction(
        "federal.source_documents.i6251.section_0050",
        "If you are filing Form 2555 and you didn’t complete either\nthe Qualified Dividends and Capital Gain Tax Worksheet or\nthe Schedule D Tax Worksheet for the regular tax, enter the\namount from Form 6251, line 20.",
    )

    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    if taxable_income <= dollars(0):
        return value(dollars(0), evidence=[ev_c])

    qd = fact(context, "qualified_dividends", type="money", label="Qualified dividends") or dollars(0)
    sched_d_not_required = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Check if: Schedule D not required",
    )
    use_sdtw = False
    if sched_d_not_required:
        line_7a = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
        cg = max(dollars(0), line_7a)
    else:
        l15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money", blank="zero")
        l16 = semantic_value(context, "net_capital_gain_or_loss", type="money", blank="zero")
        cg = max(dollars(0), min(l15, l16))
        both_gains = semantic_value(context, "lines_15_and_16_both_gains_yes", type="boolean")
        if both_gains:
            line20_no = semantic_value(context, "lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no", type="boolean")
            if line20_no is True:
                use_sdtw = True
    f4952_ind = fact(
        context,
        "form_4952_line_4g_amount_indicator",
        type="boolean",
        label="Do you file Form 4952 with an amount on line 4g?",
    )
    l3 = dollars(0)
    if f4952_ind:
        l3 = fact(context, "form_4952_line_4g_amount", type="money", label="Form 4952 line 4g amount") or dollars(0)
        if l3 > dollars(0):
            use_sdtw = True

    line_20 = field(context, "federal.source_documents.f6251.page_2.field_9", type="money", blank="zero")
    if not use_sdtw:
        return value(line_20, evidence=[ev_a, ev_b, ev_c, ev_2555])

    filed_2555 = fact(
        context,
        "form_2555_filed",
        type="boolean",
        label="Claimed foreign earned income exclusion or deduction on Form 2555",
    )
    excluded = dollars(0)
    if filed_2555:
        amt_2a = fact(context, "form_2555_foreign_earned_income_amount", type="money", label="Form 2555 lines 45 and 50 total amount") or dollars(0)
        amt_2b = fact(context, "foreign_earned_income_disallowed_deductions", type="money", label="Deductions related to excluded foreign income") or dollars(0)
        excluded = max(dollars(0), amt_2a - amt_2b)
    ws_line_1 = taxable_income + excluded if filed_2555 else taxable_income
    l4 = dollars(0)
    if l3 > dollars(0):
        l4 = fact(context, "form_4952_line_4e_amount", type="money", label="Form 4952 line 4e amount") or dollars(0)
    l5 = max(dollars(0), l3 - l4)
    l6 = max(dollars(0), qd - l5)
    l8 = min(l3, l4)
    l9 = max(dollars(0), cg - l8)
    sdtw_10 = l6 + l9
    if filed_2555 and sdtw_10 > taxable_income:
        excess = sdtw_10 - taxable_income
        l9b = max(dollars(0), l9 - excess)
        rem = excess - (l9 - l9b)
        l6b = max(dollars(0), l6 - rem)
        sdtw_10 = l6b + l9b
    status = choice(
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
    sdtw_18 = max(dollars(0), ws_line_1 - sdtw_10)
    sdtw_19_cap = dollars(394600) if status in ("married_filing_jointly", "qualifying_surviving_spouse") else dollars(197300)
    sdtw_19 = min(ws_line_1, sdtw_19_cap)
    sdtw_20 = min(line_20, sdtw_19)
    sdtw_21 = max(sdtw_18, sdtw_20)
    return value(sdtw_21, evidence=[ev_a, ev_b])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_17",
    type="money",
    mode="calculated",
    provides="sum_of_remaining_zero_percent_threshold_and_regular_tax_taxable_income",
)
def amt_line_28_add_26_and_27(context):
    ev = embedded("Add line 26 and line 27")
    line_26 = field(context, "federal.source_documents.f6251.page_2.field_15", type="money", blank="zero")
    line_27 = field(context, "federal.source_documents.f6251.page_2.field_16", type="money", blank="zero")
    return value(line_26 + line_27, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_18",
    type="money",
    mode="calculated",
    provides="remaining_fifteen_percent_rate_threshold",
)
def amt_line_29_subtract_28_from_25(context):
    ev = embedded("Subtract line 28 from line 25. If zero or less, enter -0-")
    line_25 = field(context, "federal.source_documents.f6251.page_2.field_14", type="money", blank="zero")
    line_28 = field(context, "federal.source_documents.f6251.page_2.field_17", type="money", blank="zero")
    return value(max(dollars(0), line_25 - line_28), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_19",
    type="money",
    mode="calculated",
    provides="capital_gains_amount_taxed_at_fifteen_percent",
)
def amt_line_30_smaller_of_24_or_29(context):
    ev = embedded("Enter the smaller of line 24 or line 29")
    line_24 = field(context, "federal.source_documents.f6251.page_2.field_13", type="money", blank="zero")
    line_29 = field(context, "federal.source_documents.f6251.page_2.field_18", type="money", blank="zero")
    return value(min(line_24, line_29), evidence=[ev])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_20",
    type="money",
    mode="calculated",
    provides="tax_on_capital_gains_taxed_at_fifteen_percent",
)
def amti_line_31(context):
    line_30 = field(
        context,
        "federal.source_documents.f6251.page_2.field_19",
        type="money",
        blank="zero",
    )
    ev = embedded("Multiply line 30 by 15% (0.15)")
    return value(round_cents(line_30 * 0.15), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_21",
    type="money",
    mode="calculated",
    provides="sum_of_capital_gains_taxed_at_zero_and_fifteen_percent",
)
def amti_line_32(context):
    line_23 = field(
        context,
        "federal.source_documents.f6251.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "federal.source_documents.f6251.page_2.field_19",
        type="money",
        blank="zero",
    )
    ev = embedded("Add lines 23 and 30")
    return value(line_23 + line_30, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_22",
    type="money",
    mode="calculated",
    provides="capital_gains_subject_to_twenty_percent_rate",
)
def amti_line_33(context):
    ev = embedded("Subtract line 32 from line 22")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money", blank="zero")
    line_32 = field(context, "federal.source_documents.f6251.page_2.field_21", type="money", blank="zero")
    if line_32 == line_12:
        return no_value(evidence=[ev])
    line_22 = field(context, "federal.source_documents.f6251.page_2.field_11", type="money", blank="zero")
    return value(line_22 - line_32, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_23",
    type="money",
    mode="calculated",
    provides="tax_on_capital_gains_taxed_at_twenty_percent",
)
def amti_line_34(context):
    ev = embedded("Multiply line 33 by 20% (0.20)")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money", blank="zero")
    line_32 = field(context, "federal.source_documents.f6251.page_2.field_21", type="money", blank="zero")
    if line_32 == line_12:
        return no_value(evidence=[ev])
    line_33 = field(context, "federal.source_documents.f6251.page_2.field_22", type="money", blank="zero")
    return value(round_cents(line_33 * 0.20), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_24",
    type="money",
    mode="calculated",
    provides="sum_of_amti_and_capital_gains_taxed_below_twenty_five_percent",
)
def amti_line_35(context):
    ev = embedded("Add lines 17, 32, and 33")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f6251.page_2.field_3", type="money")
    line_32 = field(context, "federal.source_documents.f6251.page_2.field_21", type="money", blank="zero")
    if line_32 == line_12 or line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[ev])
    line_17 = field(context, "federal.source_documents.f6251.page_2.field_6", type="money", blank="zero")
    line_33 = field(context, "federal.source_documents.f6251.page_2.field_22", type="money", blank="zero")
    return value(line_17 + line_32 + line_33, evidence=[ev])

@field_rule(
    target="federal.source_documents.f6251.page_2.field_25",
    type="money",
    mode="calculated",
    provides="capital_gains_subject_to_twenty_five_percent_rate",
)
def amti_line_36(context):
    ev = embedded("Subtract line 35 from line 12")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f6251.page_2.field_3", type="money")
    line_32 = field(context, "federal.source_documents.f6251.page_2.field_21", type="money", blank="zero")
    if line_32 == line_12 or line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[ev])
    line_35 = field(context, "federal.source_documents.f6251.page_2.field_24", type="money", blank="zero")
    return value(line_12 - line_35, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_26",
    type="money",
    mode="calculated",
    provides="tax_on_capital_gains_taxed_at_twenty_five_percent",
)
def amti_line_37(context):
    ev = embedded("Multiply line 36 by 25% (0.25)")
    line_12 = field(context, "federal.source_documents.f6251.page_2.field_1", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f6251.page_2.field_3", type="money")
    line_32 = field(context, "federal.source_documents.f6251.page_2.field_21", type="money", blank="zero")
    if line_32 == line_12 or line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[ev])
    line_36 = field(context, "federal.source_documents.f6251.page_2.field_25", type="money", blank="zero")
    return value(round_cents(line_36 * 0.25), evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_27",
    type="money",
    mode="calculated",
    provides="tax_computation_using_maximum_capital_gains_rates",
)
def amti_line_38(context):
    line_18 = field(
        context,
        "federal.source_documents.f6251.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "federal.source_documents.f6251.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "federal.source_documents.f6251.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_37 = field(
        context,
        "federal.source_documents.f6251.page_2.field_26",
        type="money",
        blank="zero",
    )
    ev = embedded("Add lines 18, 31, 34, and 37")
    return value(line_18 + line_31 + line_34 + line_37, evidence=[ev])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_28",
    type="money",
    mode="calculated",
    provides="tax_on_amti_without_capital_gains_rates",
)
def amti_line_39(context):
    line_12 = field(
        context,
        "federal.source_documents.f6251.page_2.field_1",
        type="money",
        blank="zero",
    )
    status = choice(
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
    ev1 = embedded(
        "If line 12 is $239,100 or less ($119,550 or less if married filing"
        " separately), multiply line 12 by 26% (0.26)."
    )
    ev2 = embedded(
        "Otherwise, multiply line 12 by 28% (0.28) and subtract $4,782 ($2,391"
        " if married filing separately) from the result"
    )

    if status == "married_filing_separately":
        if line_12 <= dollars(119550):
            res = round_cents(line_12 * 0.26)
        else:
            res = round_cents(line_12 * 0.28) - dollars(2391)
    else:
        if line_12 <= dollars(239100):
            res = round_cents(line_12 * 0.26)
        else:
            res = round_cents(line_12 * 0.28) - dollars(4782)

    return value(res, evidence=[ev1, ev2])


@field_rule(
    target="federal.source_documents.f6251.page_2.field_29",
    type="money",
    mode="calculated",
    provides="amt_tax_from_capital_gains_tax_computation",
)
def amti_line_40(context):
    line_38 = field(
        context,
        "federal.source_documents.f6251.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_39 = field(
        context,
        "federal.source_documents.f6251.page_2.field_28",
        type="money",
        blank="zero",
    )
    ev1 = embedded(
        "Enter the smaller of line 38 or line 39 here and on line 7. If you"
        " are filing Form 2555, do not enter this"
    )
    ev2 = embedded(
        "amount on line 7. Instead, enter it on line 4 of the worksheet in the"
        " instructions for line 7"
    )
    return value(min(line_38, line_39), evidence=[ev1, ev2])
