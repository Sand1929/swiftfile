@decision_rule(target="federal.form6251", kind="schedule")
def form_6251_alternative_minimum_tax(context):
    who_cond1 = instruction("federal.source_documents.i6251.section_0006", "1. Form 6251, line 7, is greater than line 10.")
    who_cond2 = instruction("federal.source_documents.i6251.section_0006", "You claim any general business credit, and either line 6 (in Part I) of Form 3800 or line 25 of Form 3800 is more than zero.")
    who_cond3 = instruction("federal.source_documents.i6251.section_0006", "You claim the qualified electric vehicle credit (Form 8834), the personal-use part of the alternative fuel vehicle refueling property credit (Form 8911), or the credit for prior year minimum tax (Form 8801).")
    who_cond4 = instruction("federal.source_documents.i6251.section_0006", "The total of Form 6251, lines 2c through 3, is negative and line 7 would be greater than line 10 if you didn’t take into account lines 2c through 3.")
    exemption_cite = instruction("federal.source_documents.i6251.section_0037", "Multiply line 4 by 25% (0.25)")
    rates_cite = instruction("federal.source_documents.i6251.section_0041", "If line 2c is $239,100 or less ($119,550 or less if married filing separately), multiply line 2c by 26% (0.26). Otherwise, multiply line 2c by 28% (0.28) and subtract $4,782 ($2,391 if married filing separately) from the result")
    cg_rates_cite = instruction("federal.source_documents.i6251.section_0042", "multiply your foreign source qualified dividends in each separate category by 0.5357 if the foreign source qualified dividends are taxed at a rate of 15%, and by 0.7143 if they are taxed at a rate of 20%.")
    hundred_cite = instruction("federal.source_documents.i6251.section_0021", "100% of AMTI for the tax year (figured without regard to the ATNOLD)")
    fei_cite = instruction("federal.source_documents.i6251.section_0039", "If you claimed the foreign earned income exclusion, housing exclusion, or housing deduction on Form 2555, you must use the Foreign Earned Income Tax Worksheet in these instructions to figure the amount to enter on line 7.")
    exemption_table_cite = instruction("federal.source_documents.i6251.section_0038", "If line 4 is more than the amount shown for your filing status in the middle column of the chart on line 5, see the Exemption Worksheet to figure the amount to enter on line 5.")

    status = choice(context, "filing_status", label="Filing status", options={
        "single": "Single",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately",
        "head_of_household": "Head of household",
        "qualifying_surviving_spouse": "Qualifying surviving spouse",
    })

    # Compute Form 6251 line 10 (regular tax before AMT) from upstream return/fact inputs
    sched_j_tax = semantic_value(context, "schedulej.tax", type="money")
    if sched_j_tax is not None:
        line_16 = (fact(context, "form_1040_line_16_tax_refigured_without_schedule_j", type="money", label="Form 1040 line 16 tax refigured without Schedule J") or dollars(0))
    else:
        line_16 = semantic_value(context, "tax_amount", type="money", blank="zero")
    tax_4972 = (fact(context, "form_4972_tax", type="money", label="Tax from Form 4972") or dollars(0))
    sched2_1z = semantic_value(context, "total_additions_to_tax", type="money", blank="zero")
    sched3_1 = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    f8978 = fact(context, "form_8978_line_14_amount", type="money", label="Form 8978, line 14 amount")
    f8978_reduction = abs(f8978) if (f8978 is not None and f8978 < dollars(0)) else dollars(0)
    line10 = max(dollars(0), (line_16 - tax_4972) + sched2_1z - sched3_1 - f8978_reduction)

    # Compute lines 1a, 1b, 2a, 2b
    total_ded = semantic_value(context, "total_deductions", type="money", blank="zero")
    sched_1a_37 = semantic_value(context, "federal.schedule1a.line_37", type="money", blank="zero")
    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    line_1b = agi - (total_ded - sched_1a_37)

    disaster_std = election(context, "claim_disaster_loss_standard_deduction", label="Are you increasing your standard deduction by a net qualified disaster loss?")
    if disaster_std:
        l2a = dollars(0)
    else:
        line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
        itemized = semantic_value(context, "total_itemized_deductions", type="money")
        elect_it_app = bool(fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box"))
        dual_st_app = bool(fact(context, "dual_status_alien_indicator", type="boolean", label="You are a dual-status alien"))
        if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
            base_std_app = dollars(31500)
        elif status == "head_of_household":
            base_std_app = dollars(23625)
        else:
            base_std_app = dollars(15750)
        dep_app = bool(fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: You as a dependent"))
        itemizing_app = (
            itemized is not None
            and line_12e is not None
            and itemized == line_12e
            and (itemized > base_std_app or dep_app or elect_it_app or dual_st_app)
        )
        if itemizing_app:
            t_paid = semantic_value(context, "total_taxes_paid", type="money", blank="zero")
            gst_t = dollars(0)
            if t_paid > dollars(0):
                gst_t = fact(context, "generation_skipping_transfer_taxes_on_income_distributions", type="money", label="Generation-skipping transfer taxes on income distributions included on Schedule A, line 7") or dollars(0)
            l2a = max(dollars(0), t_paid - gst_t)
        elif line_12e is not None:
            l2a = line_12e
        else:
            l2a = dollars(0)

    s1_line1 = semantic_value(context, "taxable_refunds_credits_offsets_state_local_income_taxes", type="money", blank="zero")
    s1_8z_ref = (fact(context, "amt_schedule1_line_8z_tax_refunds", type="money", label="Tax refunds included on Schedule 1, line 8z") or dollars(0))
    l2b_mag = abs(s1_line1 + s1_8z_ref)
    base_amti = line_1b + l2a - l2b_mag

    # Compute lines 2c through 3
    l2c = (fact(context, "investment_interest_expense_adjustment", type="money", label="Investment interest expense (difference between regular tax and AMT)") or dollars(0))
    l2d = (fact(context, "depletion_adjustment", type="money", label="Depletion (difference between regular tax and AMT)") or dollars(0))
    l2e = abs(fact(context, "net_operating_loss", type="money", label="Net operating loss (subtracted)") or dollars(0))
    l2f = abs(fact(context, "alternative_tax_net_operating_loss_deduction", type="money", label="Alternative tax net operating loss deduction (subtracted)") or dollars(0))
    l2g = (fact(context, "private_activity_bond_interest_adjustment", type="money", label="Interest from specified private activity bonds exempt from the regular tax") or dollars(0))
    l2h = (fact(context, "qualified_small_business_stock_adjustment", type="money", label="Qualified small business stock, see instructions") or dollars(0))
    l2i = (fact(context, "incentive_stock_options_adjustment", type="money", label="Exercise of incentive stock options (excess of AMT income over regular tax income)") or dollars(0))
    l2j = (fact(context, "estates_and_trusts_adjustment", type="money", label="Estates and trusts (amount from Schedule K-1 (Form 1041), box 12, code A)") or dollars(0))
    l2k = (fact(context, "disposition_of_property_adjustment", type="money", label="Disposition of property (difference between AMT and regular tax gain or loss)") or dollars(0))
    has_dep = fact(context, "amt_has_post1986_depreciation_to_refigure", type="boolean", label="Do you have post-1986 depreciation that must be refigured for the AMT?")
    l2l = dollars(0)
    if has_dep:
        reg_dep = (fact(context, "amt_post1986_regular_tax_depreciation", type="money", label="Regular tax depreciation on post-1986 assets to be refigured") or dollars(0))
        amt_dep = (fact(context, "amt_post1986_amt_depreciation", type="money", label="AMT depreciation on the same assets (figured using Pub. 946 tables)") or dollars(0))
        l2l = reg_dep - amt_dep
    l2m = (fact(context, "passive_activities_adjustment", type="money", label="Passive activities (difference between AMT and regular tax income or loss)") or dollars(0))
    l2n = (fact(context, "loss_limitations_adjustment", type="money", label="Loss limitations (difference between AMT and regular tax income or loss)") or dollars(0))
    l2o = (fact(context, "circulation_costs_adjustment", type="money", label="Circulation costs (difference between regular tax and AMT)") or dollars(0))
    l2p = (fact(context, "long_term_contracts_adjustment", type="money", label="Long-term contracts (difference between AMT and regular tax income)") or dollars(0))
    l2q = (fact(context, "mining_costs_adjustment", type="money", label="Mining costs (difference between regular tax and AMT)") or dollars(0))
    l2r = (fact(context, "research_experimental_costs_adjustment", type="money", label="Research and experimental costs (difference between regular tax and AMT)") or dollars(0))
    l2s = abs(fact(context, "installment_sales_pre1987_adjustment", type="money", label="Income from certain installment sales before January 1, 1987 (subtracted)") or dollars(0))
    l2t = (fact(context, "intangible_drilling_costs_preference", type="money", label="Intangible drilling costs preference") or dollars(0))
    l3 = (fact(context, "other_amt_adjustments", type="money", label="Other adjustments, including income-based related adjustments") or dollars(0))

    adj_p1 = l2c + l2d + l2e - l2f + l2g + l2h
    adj_p2 = l2i + l2j + l2k + l2l + l2m + l2n
    adj_p3 = l2o + l2p + l2q + l2r - l2s + l2t + l3
    adj_total = adj_p1 + adj_p2 + adj_p3

    amti = base_amti + adj_total
    if status == "married_filing_separately" and amti > dollars(900350):
        if amti >= dollars(1174350):
            amti = amti + dollars(68500)
        else:
            amti = amti + (amti - dollars(900350)) * 0.25
    remic = fact(context, "remic_excess_inclusion", type="money", label="Excess inclusion from Schedules Q, line 2c (see instructions)")
    if remic is not None and remic > amti:
        amti = remic

    # Exemption table lookup and AMT bracket thresholds
    if status == "married_filing_separately":
        base_exemption = lookup(context, "federal.form6251.exemption_table", keys=["Married filing separately"], type="money", column="exemption_amount")
        phaseout_start = lookup(context, "federal.form6251.exemption_table", keys=["Married filing separately"], type="money", column="max_line_4_amount")
        bracket = dollars(119550)
        bracket_sub = dollars(2391)
        l19 = dollars(48350)
        l25 = dollars(300000)
    elif status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
        base_exemption = lookup(context, "federal.form6251.exemption_table", keys=["Married filing jointly or qualifying surviving spouse"], type="money", column="exemption_amount")
        phaseout_start = lookup(context, "federal.form6251.exemption_table", keys=["Married filing jointly or qualifying surviving spouse"], type="money", column="max_line_4_amount")
        bracket = dollars(239100)
        bracket_sub = dollars(4782)
        l19 = dollars(96700)
        l25 = dollars(600050)
    else:
        base_exemption = lookup(context, "federal.form6251.exemption_table", keys=["Single or head of household"], type="money", column="exemption_amount")
        phaseout_start = lookup(context, "federal.form6251.exemption_table", keys=["Single or head of household"], type="money", column="max_line_4_amount")
        bracket = dollars(239100)
        bracket_sub = dollars(4782)
        if status == "head_of_household":
            l19 = dollars(64750)
            l25 = dollars(566700)
        else:
            l19 = dollars(48350)
            l25 = dollars(533400)

    if base_exemption is None:
        if status == "married_filing_separately":
            base_exemption = dollars(68500)
        elif status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
            base_exemption = dollars(137000)
        else:
            base_exemption = dollars(88100)
    if phaseout_start is None:
        if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
            phaseout_start = dollars(1252700)
        else:
            phaseout_start = dollars(626350)

    exemption_cur = max(dollars(0), base_exemption - max(dollars(0), amti - phaseout_start) * 0.25)
    line6 = max(dollars(0), amti - exemption_cur)

    files_2555 = fact(context, "form_2555_filed", type="boolean", label="Claimed foreign earned income exclusion or deduction on Form 2555")
    excluded = dollars(0)
    if files_2555:
        fei_amount = (fact(context, "form_2555_foreign_earned_income_amount", type="money", label="Form 2555 lines 45 and 50 total amount") or dollars(0))
        fei_disallowed = (fact(context, "foreign_earned_income_disallowed_deductions", type="money", label="Deductions related to excluded foreign income") or dollars(0))
        excluded = max(dollars(0), fei_amount - fei_disallowed)

    # Compute Part III capital gains inputs (lines 13, 14, 15, 20, 27) from upstream inputs
    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    qd = (fact(context, "qualified_dividends", type="money", label="Qualified dividends") or dollars(0))
    sched_d_not_required = fact(context, "schedule_d_not_required_indicator", type="boolean", label="Check if: Schedule D not required")
    use_sdtw = False
    sd15 = dollars(0)
    sd16 = dollars(0)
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
    f4952_ind = fact(context, "form_4952_line_4g_amount_indicator", type="boolean", label="Do you file Form 4952 with an amount on line 4g?")
    f4952_4g = dollars(0)
    if f4952_ind:
        f4952_4g = fact(context, "form_4952_line_4g_amount", type="money", label="Form 4952 line 4g amount") or dollars(0)
        if f4952_4g > dollars(0):
            use_sdtw = True

    stmt1 = fact(context, "amt_capital_gain_or_loss_differs_for_amt", type="boolean", label="Is the gain or loss on any Form 8949 or Schedule D transaction different for the AMT?")
    stmt2 = taxable_income <= dollars(0)
    k1_code = choice(
        context,
        "schedule_k1_1041_box12_amt_code",
        label="Schedule K-1 (Form 1041) box 12 code for capital gain adjustments",
        options={"none": "None", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F"},
    )
    stmt3 = k1_code is not None and k1_code != "none"

    sdtw_l6 = dollars(0)
    sdtw_l9 = dollars(0)
    sdtw_l10 = dollars(0)
    sdtw_l13 = dollars(0)
    rate_28 = dollars(0)
    sec_1250 = dollars(0)
    if use_sdtw:
        f4952_4e = dollars(0)
        if f4952_4g > dollars(0):
            f4952_4e = (fact(context, "form_4952_line_4e_amount", type="money", label="Form 4952 line 4e amount") or dollars(0))
        sdtw_l6 = max(dollars(0), qd - max(dollars(0), f4952_4g - f4952_4e))
        sdtw_l9 = max(dollars(0), net_cg - min(f4952_4g, f4952_4e))
        sdtw_l10 = sdtw_l6 + sdtw_l9
        rate_28 = (fact(context, "rate_gain_28_percent_worksheet_amount", type="money", label="Schedule D line 18 (28% Rate Gain Worksheet line 7)") or dollars(0))
        sec_1250 = (fact(context, "unrecaptured_section_1250_gain_worksheet_amount", type="money", label="Schedule D line 19 (Unrecaptured Section 1250 Gain Worksheet line 18)") or dollars(0))
        sdtw_l13 = sdtw_l10 - min(sdtw_l9, rate_28 + sec_1250)

    if stmt1 or stmt2 or stmt3:
        l13 = (fact(context, "amt_refigured_qdcgtw_line_4_or_sdtw_line_13", type="money", label="AMT Qualified Dividends and Capital Gain Tax Worksheet line 4 or AMT Schedule D Tax Worksheet line 13") or dollars(0))
    elif not use_sdtw:
        l4_qdcg = qd + net_cg
        if files_2555 and l4_qdcg > line6:
            excess_cg = l4_qdcg - line6
            l3b = max(dollars(0), net_cg - excess_cg)
            rem_cg = excess_cg - (net_cg - l3b)
            l2b_cg = max(dollars(0), qd - rem_cg)
            l13 = l2b_cg + l3b
        else:
            l13 = l4_qdcg
    else:
        if files_2555 and sdtw_l10 > line6:
            excess_cg = sdtw_l10 - line6
            sdtw_l9b = max(dollars(0), sdtw_l9 - excess_cg)
            rem_cg = excess_cg - (sdtw_l9 - sdtw_l9b)
            sdtw_l6b = max(dollars(0), sdtw_l6 - rem_cg)
            sdtw_l10b = sdtw_l6b + sdtw_l9b
            rate_28b = max(dollars(0), rate_28 - excess_cg)
            sec_1250b = max(dollars(0), sec_1250 - max(dollars(0), excess_cg - rate_28))
            l13 = sdtw_l10b - min(sdtw_l9b, rate_28b + sec_1250b)
        else:
            l13 = sdtw_l13

    if stmt1 or stmt2 or stmt3 or files_2555:
        l14 = max(dollars(0), fact(context, "amt_unrecaptured_section_1250_gain_worksheet_line_18", type="money", label="AMT Unrecaptured Section 1250 Gain Worksheet, line 18") or dollars(0))
    else:
        l14 = max(dollars(0), sec_1250)

    amt_sdtw_applies = use_sdtw or l14 > dollars(0)
    if not amt_sdtw_applies and (stmt1 or stmt2 or stmt3):
        if fact(context, "amt_completed_schedule_d_tax_worksheet", type="boolean", label="Did you complete an AMT Schedule D Tax Worksheet?"):
            amt_sdtw_applies = True

    if not amt_sdtw_applies:
        l15 = l13
    else:
        sum_13_14 = l13 + l14
        if stmt1 or stmt2 or stmt3:
            amt_sdtw_10 = fact(context, "amt_schedule_d_tax_worksheet_line_10_amount", type="money", label="Line 10 of your AMT Schedule D Tax Worksheet")
            l15 = min(sum_13_14, amt_sdtw_10) if amt_sdtw_10 is not None else sum_13_14
        else:
            l10_lim = sdtw_l10
            if files_2555 and sdtw_l10 > line6:
                excess_cg = sdtw_l10 - line6
                l9b_lim = max(dollars(0), sdtw_l9 - excess_cg)
                rem_lim = max(dollars(0), excess_cg - sdtw_l9)
                l6b_lim = max(dollars(0), sdtw_l6 - rem_lim)
                l10_lim = l6b_lim + l9b_lim
            l15 = min(sum_13_14, l10_lim)

    if taxable_income <= dollars(0):
        l20 = dollars(0)
        l27 = dollars(0)
    else:
        ws_l1 = taxable_income + excluded if files_2555 else taxable_income
        if use_sdtw:
            reg_l9 = sdtw_l9
            reg_l10 = sdtw_l10
            reg_r28 = rate_28
            reg_s1250 = sec_1250
            if files_2555 and reg_l10 > taxable_income:
                ex_r = reg_l10 - taxable_income
                reg_l9b = max(dollars(0), reg_l9 - ex_r)
                rem_r = ex_r - (reg_l9 - reg_l9b)
                reg_l6b = max(dollars(0), sdtw_l6 - rem_r)
                reg_l10 = reg_l6b + reg_l9b
                reg_r28 = max(dollars(0), reg_r28 - ex_r)
                reg_s1250 = max(dollars(0), reg_s1250 - max(dollars(0), ex_r - reg_r28))
                reg_l9 = reg_l9b
            reg_l13 = reg_l10 - min(reg_l9, reg_r28 + reg_s1250)
            l20 = max(dollars(0), ws_l1 - reg_l13)
            sdtw_18 = max(dollars(0), ws_l1 - reg_l10)
            sdtw_19_cap = dollars(394600) if status in ("married_filing_jointly", "qualifying_surviving_spouse") else dollars(197300)
            sdtw_19 = min(ws_l1, sdtw_19_cap)
            sdtw_20 = min(l20, sdtw_19)
            l27 = max(sdtw_18, sdtw_20)
        elif qd > dollars(0) or net_cg > dollars(0):
            qdcg_4_reg = qd + net_cg
            if files_2555 and qdcg_4_reg > taxable_income:
                ex_r = qdcg_4_reg - taxable_income
                cg_b = max(dollars(0), net_cg - ex_r)
                rem_r = ex_r - (net_cg - cg_b)
                qd_b = max(dollars(0), qd - rem_r)
                qdcg_4_reg = qd_b + cg_b
            l20 = max(dollars(0), ws_l1 - qdcg_4_reg)
            l27 = l20
        else:
            l20 = ws_l1
            l27 = l20

    # Compute Form 6251 line 7 for current AMTI (Condition 1)
    if line6 > dollars(0):
        x_cur = line6 + excluded
        if x_cur > bracket:
            reg_tax_cur = x_cur * 0.28 - bracket_sub
        else:
            reg_tax_cur = x_cur * 0.26
        if l13 > dollars(0) or l14 > dollars(0) or l15 > dollars(0):
            c16 = min(x_cur, l15)
            c17 = x_cur - c16
            c18 = (c17 * 0.28 - bracket_sub) if c17 > bracket else (c17 * 0.26)
            c21 = max(dollars(0), l19 - l20)
            c22 = min(x_cur, l13)
            c23 = min(c21, c22)
            c24 = c22 - c23
            c29 = max(dollars(0), l25 - (c21 + l27))
            c30 = min(c24, c29)
            c31 = c30 * 0.15
            c32 = c23 + c30
            c33 = c22 - c32
            c34 = c33 * 0.20
            c36 = max(dollars(0), x_cur - (c17 + c32 + c33)) if l14 > dollars(0) else dollars(0)
            c37 = c36 * 0.25
            c38 = c18 + c31 + c34 + c37
            tax_x_cur = min(c38, reg_tax_cur)
        else:
            tax_x_cur = reg_tax_cur
        if files_2555:
            tax_excl = (excluded * 0.28 - bracket_sub) if excluded > bracket else (excluded * 0.26)
            line7 = tax_x_cur - tax_excl
        else:
            line7 = tax_x_cur
    else:
        line7 = dollars(0)

    if line7 > line10:
        return outcome("required", reason="Form 6251 line 7 is greater than line 10.", evidence=[who_cond1])

    # Condition 2: General business credit with Form 3800 line 6 or 25 > 0
    gbc = (fact(context, "general_business_credit", type="money", label="General business credit. Attach Form 3800") or dollars(0))
    if gbc > dollars(0):
        f3800_positive = fact(context, "form_3800_line_6_or_25_more_than_zero", type="boolean", label="Is line 6 (in Part I) or line 25 of Form 3800 more than zero?")
        if f3800_positive:
            return outcome("required", reason="General business credit claimed and Form 3800 line 6 or line 25 is more than zero.", evidence=[who_cond2])

    # Condition 3: Qualified electric vehicle, alternative fuel refueling property, or prior year minimum tax credit
    qev = (fact(context, "qualified_electric_vehicle_credit", type="money", label="Qualified electric vehicle credit. Attach Form 8834") or dollars(0))
    afv = (fact(context, "alternative_fuel_vehicle_refueling_property_credit", type="money", label="Alternative fuel vehicle refueling property credit. Attach Form 8911") or dollars(0))
    pymt = (fact(context, "prior_year_minimum_tax_credit", type="money", label="Credit for prior year minimum tax. Attach Form 8801") or dollars(0))
    if qev > dollars(0) or afv > dollars(0) or pymt > dollars(0):
        return outcome("required", reason="Claims the qualified electric vehicle credit, the alternative fuel vehicle refueling property credit, or the prior year minimum tax credit.", evidence=[who_cond3])

    # Condition 4: Lines 2c through 3 total is negative and refigured line 7 > line 10
    if adj_total < dollars(0):
        refig_line4 = base_amti
        if status == "married_filing_separately" and refig_line4 > dollars(900350):
            if refig_line4 >= dollars(1174350):
                refig_line4 = refig_line4 + dollars(68500)
            else:
                refig_line4 = refig_line4 + (refig_line4 - dollars(900350)) * 0.25
        if remic is not None and remic > refig_line4:
            refig_line4 = remic
        excess = max(dollars(0), refig_line4 - phaseout_start)
        exemption = max(dollars(0), base_exemption - excess * 0.25)
        refig_line6 = max(dollars(0), refig_line4 - exemption)

        r_l13 = l13
        r_l15 = l15
        if files_2555 and not (stmt1 or stmt2 or stmt3):
            if not use_sdtw:
                l4_q = qd + net_cg
                if l4_q > refig_line6:
                    ex_q = l4_q - refig_line6
                    l3_q = max(dollars(0), net_cg - ex_q)
                    rem_q = ex_q - (net_cg - l3_q)
                    l2_q = max(dollars(0), qd - rem_q)
                    r_l13 = l2_q + l3_q
                else:
                    r_l13 = l4_q
                r_l15 = r_l13 if not amt_sdtw_applies else min(r_l13 + l14, r_l13)
            else:
                if sdtw_l10 > refig_line6:
                    ex_q = sdtw_l10 - refig_line6
                    l9_q = max(dollars(0), sdtw_l9 - ex_q)
                    rem_q = ex_q - (sdtw_l9 - l9_q)
                    l6_q = max(dollars(0), sdtw_l6 - rem_q)
                    l10_q = l6_q + l9_q
                    r28_q = max(dollars(0), rate_28 - ex_q)
                    s1250_q = max(dollars(0), sec_1250 - max(dollars(0), ex_q - rate_28))
                    r_l13 = l10_q - min(l9_q, r28_q + s1250_q)
                    r_l15 = min(r_l13 + l14, l10_q)
                else:
                    r_l13 = sdtw_l13
                    r_l15 = min(r_l13 + l14, sdtw_l10)

        if refig_line6 > dollars(0):
            x = refig_line6 + excluded
            if x > bracket:
                regular_tax_x = x * 0.28 - bracket_sub
            else:
                regular_tax_x = x * 0.26

            if r_l13 > dollars(0) or l14 > dollars(0) or r_l15 > dollars(0):
                r16 = min(x, r_l15)
                r17 = x - r16
                r18 = (r17 * 0.28 - bracket_sub) if r17 > bracket else (r17 * 0.26)
                r21 = max(dollars(0), l19 - l20)
                r22 = min(x, r_l13)
                r23 = min(r21, r22)
                r24 = r22 - r23
                r29 = max(dollars(0), l25 - (r21 + l27))
                r30 = min(r24, r29)
                r31 = r30 * 0.15
                r32 = r23 + r30
                r33 = r22 - r32
                r34 = r33 * 0.20
                r36 = max(dollars(0), x - (r17 + r32 + r33)) if l14 > dollars(0) else dollars(0)
                r37 = r36 * 0.25
                r38 = r18 + r31 + r34 + r37
                tax_x = min(r38, regular_tax_x)
            else:
                tax_x = regular_tax_x

            if files_2555:
                tax_excluded = (excluded * 0.28 - bracket_sub) if excluded > bracket else (excluded * 0.26)
                refig_line7 = tax_x - tax_excluded
            else:
                refig_line7 = tax_x
        else:
            refig_line7 = dollars(0)

        if refig_line7 > line10:
            return outcome("required", reason="Lines 2c through 3 total is negative and line 7, refigured without those adjustments, would be greater than line 10.", evidence=[who_cond4, exemption_table_cite, exemption_cite, rates_cite, cg_rates_cite, hundred_cite, fei_cite])

    return outcome("not_applicable", reason="None of the Who Must File conditions for Form 6251 apply.", evidence=[who_cond1, who_cond2, who_cond3, who_cond4, exemption_table_cite, exemption_cite, rates_cite, cg_rates_cite, hundred_cite, fei_cite])
