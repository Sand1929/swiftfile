@decision_rule(target="ca.schedulep540nr", kind="schedule")
def schedule_p_540nr_attachment(context):
    who_must_file = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "Attach it to your Form 540NR only if any of the following apply:")
    amt_cite = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "You have AMT.")
    two_credits_cite = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "You have more than two credits.")
    section_cite = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "You have credits that are reported in Part III, Section A1, Section A2, or Section C.")
    negative_cite = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "The total of Part I, line 7 through line 13 is negative and you would be liable for AMT without taking those lines into account.")
    amti_cite = instruction("ca.source_documents.2025_540nr_p_instructions.section_0017", "Schedule P (540NR), Part I, line 21 is more than Part II, line 22, and you have one or more adjustments on Part I, line 4 or line 7 through line 13l.")

    # Part III column (a) credit amounts from upstream facts and other-form semantics
    c4 = fact(context, "ca.schedulep540nr.prison_inmate_labor_credit_amount", type="money", label="Code: 162 Prison inmate labor credit (FTB 3507), (a) Credit amount")
    if c4 is None:
        c4 = dollars(0)
    c5 = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    c6 = fact(context, "ca.schedulep540nr.section_a2_credit_amount_line_6", type="money", label="Line 6 (a) Credit amount")
    if c6 is None:
        c6 = dollars(0)
    c7 = fact(context, "ca.schedulep540nr.section_a2_credit_amount_line_7", type="money", label="Line 7 (a) Credit amount")
    if c7 is None:
        c7 = dollars(0)
    c8 = fact(context, "ca.schedulep540nr.section_a2_credit_amount_line_8", type="money", label="Line 8 (a) Credit amount")
    if c8 is None:
        c8 = dollars(0)
    c9 = fact(context, "ca.schedulep540nr.section_a2_credit_amount_line_9", type="money", label="Line 9 (a) Credit amount")
    if c9 is None:
        c9 = dollars(0)
    c10 = fact(context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_amount", type="money", label="10 Code: 188 Credit for prior year alternative minimum tax, (a) Credit amount")
    if c10 is None:
        c10 = dollars(0)
    c12 = semantic_value(context, "ca.form540nr.joint_custody_head_of_household_credit", type="money", blank="zero")
    if c12 == dollars(0):
        qual_jchoh = fact(context, "ca.form540nr.qualifies_joint_custody_head_of_household_credit", type="boolean", label="Do you qualify for the Credit for Joint Custody Head of Household?")
        if qual_jchoh:
            c12 = dollars(1)
    c13 = semantic_value(context, "ca.form540nr.dependent_parent_credit", type="money", blank="zero")
    if c13 == dollars(0):
        qual_dep_par = fact(context, "ca.form540nr.qualifies_dependent_parent_credit", type="boolean", label="Do you qualify for the Credit for Dependent Parent?")
        if qual_dep_par:
            c13 = dollars(1)
    c14 = semantic_value(context, "ca.form540nr.senior_head_of_household_credit", type="money", blank="zero")
    if c14 == dollars(0):
        qual_senior_hoh = election(context, "ca.form540nr.claim_senior_head_of_household_credit", label="Claim Credit for Senior Head of Household?")
        if qual_senior_hoh:
            c14 = dollars(1)
    c15 = semantic_value(context, "ca.form540nr.nonrefundable_renters_credit", type="money", blank="zero")
    c16 = fact(context, "ca.schedulep540nr.section_b2_credit_amount_line_16", type="money", label="Line 16 (a) Credit amount")
    if c16 is None:
        c16 = dollars(0)
    if c16 == dollars(0):
        has_adopt_nr = fact(context, "has_qualifying_ca_child_adoption_2025", type="boolean", label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?")
        if has_adopt_nr:
            c1_nr_dec = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
            if c1_nr_dec is not None and c1_nr_dec > dollars(0):
                c16 = min(round_dollars(c1_nr_dec * 0.50), dollars(2500))
    c17 = fact(context, "ca.schedulep540nr.section_b2_credit_amount_line_17", type="money", label="Line 17 (a) Credit amount")
    if c17 is None:
        c17 = dollars(0)
    c18 = fact(context, "ca.schedulep540nr.section_b2_credit_amount_line_18", type="money", label="Line 18 (a) Credit amount")
    if c18 is None:
        c18 = dollars(0)
    c19 = fact(context, "ca.schedulep540nr.section_b2_credit_amount_line_19", type="money", label="Line 19 (a) Credit amount")
    if c19 is None:
        c19 = dollars(0)
    c20 = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money", blank="zero")
    c21 = semantic_value(context, "total_available_credit", type="money", blank="zero")

    count = 0
    for c_amt in (c4, c5, c6, c7, c8, c9, c10, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21):
        if c_amt != dollars(0):
            count = count + 1

    if count > 2:
        return outcome("required", reason="You have more than two credits in Part III.", evidence=[two_credits_cite])

    has_section_c = False
    if c16 != dollars(0):
        code16 = fact(context, "ca.schedulep540nr.section_b2_credit_code_line_16", type="text", label="Line 16 Code")
        if code16 == "180" or code16 == "181":
            has_section_c = True
    if not has_section_c and c17 != dollars(0):
        code17 = fact(context, "ca.schedulep540nr.section_b2_credit_code_line_17", type="text", label="Line 17 Code")
        if code17 == "180" or code17 == "181":
            has_section_c = True
    if not has_section_c and c18 != dollars(0):
        code18 = fact(context, "ca.schedulep540nr.section_b2_credit_code_line_18", type="text", label="Line 18 Code")
        if code18 == "180" or code18 == "181":
            has_section_c = True
    if not has_section_c and c19 != dollars(0):
        code19 = fact(context, "ca.schedulep540nr.section_b2_credit_code_line_19", type="text", label="Line 19 Code")
        if code19 == "180" or code19 == "181":
            has_section_c = True

    section_a_or_c = c4 != dollars(0) or c5 != dollars(0) or c6 != dollars(0) or c7 != dollars(0) or c8 != dollars(0) or c9 != dollars(0) or c10 != dollars(0) or has_section_c
    if section_a_or_c:
        return outcome("required", reason="You have credits reported in Part III, Section A1, Section A2, or Section C.", evidence=[section_cite])

    # Part I adjustments
    itemized = semantic_value(context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money", blank="zero")
    allowable = semantic_value(context, "allowable_deductions", type="money", blank="zero")
    ded_540nr = semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money", blank="zero")
    is_itemizing = itemized > dollars(0) and itemized == allowable

    if is_itemizing:
        l1 = dollars(0)
        med_fed = semantic_value(context, "deductible_medical_and_dental_expenses_federal_amount", type="money", blank="zero")
        med_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income (AGI) from Form 540NR, line 13")
        if med_agi is None:
            med_agi = semantic_value(context, "medical_expenses_federal_agi", type="money")
        if med_agi is None:
            med_agi = semantic_value(context, "adjusted_gross_income_federal_amount", type="money")
        if med_fed > dollars(0) and med_agi is not None:
            l2 = min(med_fed, max(dollars(0), round_dollars(med_agi * 0.025)))
        else:
            l2 = dollars(0)
        l3_raw = fact(context, "ca.schedulep540nr.personal_and_real_property_taxes", type="money", label="Personal property and real property taxes")
        if l3_raw is not None:
            l3 = l3_raw
        else:
            re_tax = fact(context, "state_and_local_real_estate_taxes_federal_amount", type="money", label="State and local real estate taxes (federal)")
            pp_tax = fact(context, "state_and_local_personal_property_taxes_federal_amount", type="money", label="State and local personal property taxes (federal)")
            oth_fed = fact(context, "other_taxes_federal_amount", type="money", label="Other taxes (federal)")
            oth_sub = fact(context, "other_taxes_subtractions", type="money", label="Other taxes (subtractions)")
            oth_add = fact(context, "other_taxes_additions", type="money", label="Other taxes (additions)")
            l3 = (
                (re_tax if re_tax is not None else dollars(0))
                + (pp_tax if pp_tax is not None else dollars(0))
                + max(dollars(0), (oth_fed if oth_fed is not None else dollars(0)) - (oth_sub if oth_sub is not None else dollars(0)))
                + (oth_add if oth_add is not None else dollars(0))
            )
        l4_raw = fact(context, "ca.schedulep540nr.home_mortgage_interest_not_used_to_buy_build_improve", type="money", label="Certain interest on a home mortgage not used to buy, build, or improve your home. See instructions")
        l4 = l4_raw if l4_raw is not None else dollars(0)
        l5 = semantic_value(context, "net_miscellaneous_deductions", type="money", blank="zero")
    else:
        l1 = ded_540nr if ded_540nr > dollars(0) else allowable
        l2 = dollars(0)
        l3 = dollars(0)
        l4 = dollars(0)
        l5 = dollars(0)

    l6_raw = fact(context, "ca.schedulep540nr.personal_and_real_property_tax_refund", type="money", label="Refund of personal and real property taxes")
    l6 = -(abs(l6_raw)) if l6_raw is not None else dollars(0)

    l7 = fact(context, "ca.schedulep540nr.investment_interest_adjustment", type="money", label="Investment interest expense adjustment. See instructions")
    if l7 is None:
        l7 = dollars(0)

    has_pre_1999 = fact(context, "has_post_1986_pre_1999_tangible_property", type="boolean", label="Post-1986 tangible property placed in service before 1999?")
    has_post_1998 = fact(context, "has_post_1998_or_grapevine_amt_depreciation", type="boolean", label="Post-1998 non-exempt tangible property or replanted grapevines?")
    if has_pre_1999 or has_post_1998:
        reg_dep = fact(context, "post_1986_regular_tax_depreciation", type="money", label="Post-1986 depreciation for regular tax (federal Schedules C, E, or F)")
        amt_dep = fact(context, "post_1986_amt_depreciation", type="money", label="Post-1986 depreciation refigured for AMT (federal Pub. 946 / IRC Section 168(g))")
        dep_diff = (reg_dep if reg_dep is not None else dollars(0)) - (amt_dep if amt_dep is not None else dollars(0))
    else:
        dep_diff = dollars(0)
    k1_dep = fact(context, "post_1986_depreciation_k1_adjustment", type="money", label="Post-1986 depreciation adjustment from Schedule K-1 (565, 100S, or 568)")
    l8 = dep_diff + (k1_dep if k1_dep is not None else dollars(0))

    l9 = fact(context, "ca.schedulep540nr.adjusted_gain_or_loss", type="money", label="Adjusted gain or loss. See instructions")
    if l9 is None:
        l9 = dollars(0)
    l10 = fact(context, "ca.schedulep540nr.incentive_and_california_qualified_stock_options", type="money", label="Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions")
    if l10 is None:
        l10 = dollars(0)
    l11 = fact(context, "ca.schedulep540nr.passive_activities_adjustment", type="money", label="Passive activities adjustment. See instructions")
    if l11 is None:
        l11 = dollars(0)
    l12 = fact(context, "ca.schedulep540nr.beneficiaries_of_estates_and_trusts", type="money", label="Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a")
    if l12 is None:
        l12 = dollars(0)
    a13 = fact(context, "ca.schedulep540nr.circulation_expenditures", type="money", label="Circulation expenditures")
    if a13 is None:
        a13 = dollars(0)
    b13 = fact(context, "ca.schedulep540nr.depletion", type="money", label="Depletion")
    if b13 is None:
        b13 = dollars(0)
    c13a = fact(context, "ca.schedulep540nr.installment_sales", type="money", label="Installment sales")
    if c13a is None:
        c13a = dollars(0)
    d13 = fact(context, "ca.schedulep540nr.intangible_drilling_costs", type="money", label="Intangible drilling costs")
    if d13 is None:
        d13 = dollars(0)
    e13 = fact(context, "ca.schedulep540nr.long_term_contracts", type="money", label="Long-term contracts")
    if e13 is None:
        e13 = dollars(0)
    f13 = fact(context, "ca.schedulep540nr.loss_limitations", type="money", label="Loss limitations")
    if f13 is None:
        f13 = dollars(0)
    g13 = fact(context, "ca.schedulep540nr.mining_costs", type="money", label="Mining costs")
    if g13 is None:
        g13 = dollars(0)
    h13 = fact(context, "ca.schedulep540nr.patrons_adjustment", type="money", label="Patron’s adjustment")
    if h13 is None:
        h13 = dollars(0)
    i13 = fact(context, "ca.schedulep540nr.pollution_control_facilities", type="money", label="Pollution control facilities")
    if i13 is None:
        i13 = dollars(0)
    j13 = fact(context, "ca.schedulep540nr.research_and_experimental_costs", type="money", label="Research and experimental costs")
    if j13 is None:
        j13 = dollars(0)
    k13 = fact(context, "ca.schedulep540nr.tax_shelter_farm_activities", type="money", label="Tax shelter farm activities")
    if k13 is None:
        k13 = dollars(0)
    m13 = fact(context, "ca.schedulep540nr.related_adjustments", type="money", label="Related adjustments")
    if m13 is None:
        m13 = dollars(0)

    line13 = a13 + b13 + c13a + d13 + e13 + f13 + g13 + h13 + i13 + j13 + k13 + m13
    total_7_13 = l7 + l8 + l9 + l10 + l11 + l12 + line13

    if total_7_13 < dollars(0):
        liable = fact(context, "liable_for_amt_without_lines_7_through_13", type="boolean", label="Would you be liable for AMT without taking Schedule P (540NR), Part I, line 7 through line 13 into account?")
        if liable:
            return outcome("required", reason="Part I, lines 7 through 13 total is negative and you would owe AMT without those lines.", evidence=[negative_cite])

    l14 = l1 + l2 + l3 + l4 + l5 + l6 + total_7_13
    taxable_nr = semantic_value(context, "ca.form540nr.total_taxable_income", type="money")
    agi_nr = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    if taxable_nr is not None and taxable_nr > dollars(0):
        l15 = taxable_nr
    elif agi_nr is not None:
        l15 = agi_nr - ded_540nr
    else:
        l15 = dollars(0)

    l16_dis = semantic_value(context, "ca540nr_disaster_loss_deduction_subtractions", type="money", blank="zero")
    l16_3805v = semantic_value(context, "ca_540nr_nol_deduction_ftb_3805v_subtractions", type="money", blank="zero")
    l16_other = fact(context, "nol_deduction_other_forms_subtractions", type="money", label="NOL deduction from other forms subtractions")
    l16 = abs(l16_dis) + abs(l16_3805v) + abs(l16_other if l16_other is not None else dollars(0))

    l17_raw = fact(context, "ca.schedulep540nr.amti_exclusion", type="money", label="AMTI exclusion")
    l17 = max(dollars(0), l17_raw) if l17_raw is not None else dollars(0)

    itemized_combined = semantic_value(context, "total_itemized_deductions_combined", type="money", blank="zero")
    l18 = max(dollars(0), itemized_combined - itemized) if is_itemizing else dollars(0)

    l19 = l14 + l15 + l16 - l17 - l18
    l20_raw = fact(context, "ca.schedulep540nr.amt_nol_carryover_step_2", type="money", label="Alternative minimum tax NOL carryover (Step 2)")
    agi_susp_nr = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    if agi_susp_nr is None:
        agi_susp_nr = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income (AGI) from Form 540NR, line 13")
    bc_susp_nr = fact(context, "business_income_or_loss_federal_amount", type="money", label="Business income or (loss) (federal)")
    be_susp_nr = fact(context, "federal_schedule_e_lines_26_32_40_ca_amounts", type="money", label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)")
    bf_susp_nr = fact(context, "farm_income_or_loss_federal_amount", type="money", label="Farm income or (loss) (federal)")
    net_b_susp_nr = (
        (bc_susp_nr if bc_susp_nr is not None else dollars(0))
        + (be_susp_nr if be_susp_nr is not None else dollars(0))
        + (bf_susp_nr if bf_susp_nr is not None else dollars(0))
    )
    dis_susp_nr = fact(context, "section_b_declared_disaster_loss_included_col_b", type="money", label="2025 declared disaster loss (Section B)")
    nol_suspended_nr = (
        agi_susp_nr is not None
        and agi_susp_nr >= dollars(1000000)
        and net_b_susp_nr >= dollars(1000000)
        and (dis_susp_nr is None or dis_susp_nr <= dollars(0))
    )
    l20_in = dollars(0) if nol_suspended_nr else (max(dollars(0), l20_raw) if l20_raw is not None else dollars(0))
    l20 = min(l20_in, round_dollars(max(dollars(0), l19) * 0.90))
    amti = l19 - l20

    fs = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household",
        "married_filing_jointly": "Married/RDP filing jointly",
        "married_filing_separately": "Married/RDP filing separately",
        "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        "single": "Single",
    })
    if fs == "married_filing_separately" and amti > dollars(479188):
        add_back = min(round_dollars((amti - dollars(479188)) * 0.25), dollars(61830))
        amti = amti + add_back

    if fs == "married_filing_jointly" or fs == "qualifying_surviving_spouse":
        zero_at = dollars(958413)
        base = dollars(123667)
        phase = dollars(463745)
    elif fs == "married_filing_separately":
        zero_at = dollars(479188)
        base = dollars(61830)
        phase = dollars(231868)
    else:
        zero_at = dollars(718804)
        base = dollars(92749)
        phase = dollars(347808)

    if amti >= zero_at:
        exemption = dollars(0)
    else:
        over = max(dollars(0), amti - phase)
        exemption = max(dollars(0), base - round_dollars(over * 0.25))
        if fs != "married_filing_jointly":
            dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            if dob is None or dob > date("2002-01-01"):
                child = fact(context, "child_under_24_exemption_applies", type="boolean", label="Does the child under age 24 AMT exemption limit apply?")
                if child is True:
                    earned = fact(context, "child_earned_income", type="money", label="Child's earned income")
                    if earned is None:
                        earned = dollars(0)
                    child_limit = dollars(9750) + earned
                    if exemption > child_limit:
                        exemption = child_limit

    l23 = amti - exemption
    if l23 > dollars(0) and amti > dollars(0):
        tentative_min_tax_all = round_dollars(l23 * 0.07)
        l25 = semantic_value(context, "adjusted_gross_income_ca_amount", type="money", blank="zero")
        l26_dis = semantic_value(context, "disaster_loss_deduction_ca_amount", type="money", blank="zero")
        l26_3805v = fact(context, "nol_deduction_ftb_3805v_ca_amount", type="money", label="NOL deduction from form FTB 3805V (Schedule CA (540NR), Part II, Section B, line 9b2, column E)")
        l26_other = fact(context, "nol_deduction_other_forms_ca_amount", type="money", label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 (Schedule CA (540NR), Part II, Section B, line 9b3, column E)")
        l26 = abs(l26_dis) + abs(l26_3805v if l26_3805v is not None else dollars(0)) + abs(l26_other if l26_other is not None else dollars(0))
        l27_raw = fact(context, "ca.schedulep540nr.california_amti_exclusion", type="money", label="California AMTI exclusion")
        l27 = max(dollars(0), l27_raw) if l27_raw is not None else dollars(0)
        l28 = l25 + l26 - l27

        ca_29a = fact(context, "ca.schedulep540nr.california_investment_interest_expense", type="money", label="California investment interest expense adjustment")
        ca_29b = fact(context, "ca.schedulep540nr.california_post_1986_depreciation", type="money", label="California post-1986 depreciation")
        ca_29c = fact(context, "ca.schedulep540nr.california_adjusted_gain_or_loss", type="money", label="California adjusted gain or loss")
        ca_29d = fact(context, "ca.schedulep540nr.california_incentive_and_california_qualified_stock_options", type="money", label="California incentive stock options and California qualified stock options")
        ca_29e = fact(context, "ca.schedulep540nr.california_passive_activities", type="money", label="California passive activities")
        ca_29f = fact(context, "ca.schedulep540nr.california_beneficiaries_of_estates_and_trusts", type="money", label="California beneficiaries of estates and trusts")
        ca_29g = fact(context, "ca.schedulep540nr.california_circulation_expenditures", type="money", label="California circulation expenditures")
        ca_29h = fact(context, "ca.schedulep540nr.california_depletion", type="money", label="California depletion")
        ca_29i = fact(context, "ca.schedulep540nr.california_installment_sales", type="money", label="California installment sales")
        ca_29j = fact(context, "ca.schedulep540nr.california_intangible_drilling_costs", type="money", label="California intangible drilling costs")
        ca_29k = fact(context, "ca.schedulep540nr.california_long_term_contracts", type="money", label="California long-term contracts")
        ca_29l = fact(context, "ca.schedulep540nr.california_loss_limitations", type="money", label="California loss limitations")
        ca_29m = fact(context, "ca.schedulep540nr.california_mining_costs", type="money", label="California mining costs")
        ca_29n = fact(context, "ca.schedulep540nr.california_patrons_adjustment", type="money", label="California patron’s adjustment")
        ca_29o = fact(context, "ca.schedulep540nr.california_pollution_control_facilities", type="money", label="California pollution control facilities")
        ca_29p = fact(context, "ca.schedulep540nr.california_research_and_experimental_costs", type="money", label="California research and experimental costs")
        ca_29q = fact(context, "ca.schedulep540nr.california_tax_shelter_farm_activities", type="money", label="California tax shelter farm activities")
        ca_29r = fact(context, "ca.schedulep540nr.california_related_adjustments", type="money", label="California related adjustments")
        l29 = (
            (ca_29a if ca_29a is not None else dollars(0))
            + (ca_29b if ca_29b is not None else dollars(0))
            + (ca_29c if ca_29c is not None else dollars(0))
            + (ca_29d if ca_29d is not None else dollars(0))
            + (ca_29e if ca_29e is not None else dollars(0))
            + (ca_29f if ca_29f is not None else dollars(0))
            + (ca_29g if ca_29g is not None else dollars(0))
            + (ca_29h if ca_29h is not None else dollars(0))
            + (ca_29i if ca_29i is not None else dollars(0))
            + (ca_29j if ca_29j is not None else dollars(0))
            + (ca_29k if ca_29k is not None else dollars(0))
            + (ca_29l if ca_29l is not None else dollars(0))
            + (ca_29m if ca_29m is not None else dollars(0))
            + (ca_29n if ca_29n is not None else dollars(0))
            + (ca_29o if ca_29o is not None else dollars(0))
            + (ca_29p if ca_29p is not None else dollars(0))
            + (ca_29q if ca_29q is not None else dollars(0))
            + (ca_29r if ca_29r is not None else dollars(0))
        )
        l30 = l28 + l29
        l31_raw = fact(context, "ca.schedulep540nr.california_amt_nol_carryover_step_2", type="money", label="California-source AMT NOL carryover to 2025 (Step 2)")
        l31_in = dollars(0) if nol_suspended_nr else (max(dollars(0), l31_raw) if l31_raw is not None else dollars(0))
        l31 = min(l31_in, round_dollars(max(dollars(0), l30) * 0.90))
        l32 = l30 - l31
        if is_itemizing:
            l34 = l2 + l3 + l4 + l5 + l7
            l35 = itemized_combined - l34
            l37 = l35 + amti
            if l37 > dollars(0) and l32 > dollars(0):
                l38 = round_rate(min(l32 / l37, 1.0), 4)
                l39 = round_dollars(l35 * l38)
            else:
                l39 = dollars(0)
            l40 = l32 - l39
        else:
            l40 = l32
        l42 = round_rate(tentative_min_tax_all / amti, 4)
        ca_tmt = max(round_dollars(l40 * l42), dollars(0))
    else:
        ca_tmt = dollars(0)

    regular_tax_ca = semantic_value(context, "ca.form540nr.ca_tax_before_exemption_credits", type="money", blank="zero")
    if ca_tmt > regular_tax_ca:
        return outcome("required", reason="You have alternative minimum tax on Part II, line 45.", evidence=[amt_cite])

    has_adjustments = l4 != dollars(0) or l7 != dollars(0) or l8 != dollars(0) or l9 != dollars(0) or l10 != dollars(0) or l11 != dollars(0) or l12 != dollars(0) or a13 != dollars(0) or b13 != dollars(0) or c13a != dollars(0) or d13 != dollars(0) or e13 != dollars(0) or f13 != dollars(0) or g13 != dollars(0) or h13 != dollars(0) or i13 != dollars(0) or j13 != dollars(0) or k13 != dollars(0) or m13 != dollars(0)

    if amti > exemption and has_adjustments:
        return outcome("required", reason="Part I, line 21 exceeds the Part II, line 22 exemption and you have Part I adjustments.", evidence=[amti_cite])

    return outcome("not_applicable", reason="None of the conditions requiring Schedule P (540NR) to be attached apply.", evidence=[who_must_file])
