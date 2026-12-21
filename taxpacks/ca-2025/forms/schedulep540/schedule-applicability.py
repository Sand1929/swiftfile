@decision_rule(target="ca.schedulep540", kind="schedule")
def schedule_p_540_requirement(context):
    who = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "Attach it to Form 540 only if any one of the following apply:")
    owe_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "You owe AMT.")
    more_two_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "You have more than two credits.")
    sec_ac_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "You have credits that are reported in Part III, Section A1, Section A2, or Section C.")
    neg_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "The total of Part I, line 7 through line 13 is negative and you would be liable for AMT without taking those lines")
    l21_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0013", "Schedule P (540), Part I, line 21, is more than Part II, line 22, and you have one or more adjustments on Part I,")
    sec_c_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0032", "If you have any of the credits listed in this section, complete column (a) through column (d) for")
    lines_43_44_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0034", "If you have more than two other credits, do not use line 43 or 44 on Form 540.")
    renter_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0034", "Line 15 Nonrefundable Renter's Credit – Enter the total amount of nonrefundable renter's credit from column (b), Section B1 on Form 540, line 46.")
    nol_cap_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0020", "Enter on line 20 the lesser of the NOL carryover from Step 2 or 90% of the amount on line 19.")
    mfs_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0020", "Married/RDP taxpayers ﬁling separate returns complete the following worksheet if line 21 is more than $479,188.")
    mfs_rate_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0020", "4. Multiply line 3 by 25% (.25).")
    mfs_cap_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0020", "5. Enter the smaller of line 4 or $61,830.")
    zero_cite_a = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "If line 21 (AMTI) is equal to or more than $718,804 if single or head of household; $958,413 if married/RDP ﬁling")
    zero_cite_b = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "jointly or qualifying surviving spouse/RDP; $479,188 if married/RDP ﬁling separately, your exemption amount is zero.")
    base_cite_a = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "1. Enter $92,749 if single or head of household; $123,667 if married/RDP ﬁling jointly or qualifying surviving spouse/")
    base_cite_b = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "RDP; $61,830 if married/RDP ﬁling separately")
    phase_cite_a = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "3. Enter $347,808 if single or head of household; $463,745 if married/RDP ﬁling jointly or qualifying surviving")
    phase_cite_b = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "spouse/RDP; $231,868 if married/RDP ﬁling separately")
    phase_rate_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "5. Multiply line 4 by 25% (.25)")
    child_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0022", "7. Minimum exemption amount for certain children under age 24 $9,750.")
    child_joint_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0021", "Do not complete this worksheet if the child ﬁled a joint tax return for 2025")
    child_age_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0021", "If you were born on January 1, 2002, you are considered to be age 24 at the end of 2025.")
    l23_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0023", "If line 23 is zero or less, enter -0- on line 23 and line 24. Go to line 25.")
    ten_cite = instruction("ca.source_documents.2025_540_p_instructions.section_0020", "amortize these expenditures over 10 years")

    # Test 2: Section A1, A2, or C credits (upstream facts and other-schedule semantics)
    l5a = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    if l5a > dollars(0):
        return outcome("required", reason="You have credits reported in Part III, Section A1, Section A2, or Section C.", evidence=[who, sec_ac_cite, sec_c_cite])

    l4a = fact(context, "prison_inmate_labor_credit", type="money", label="Prison inmate labor credit (FTB 3507) (a) Credit amount")
    if l4a is None:
        l4a = dollars(0)
    l6a = fact(context, "excess_tax_carryover_credit_line_6_amount", type="money", label="(a) Credit amount")
    if l6a is None:
        l6a = dollars(0)
    l7a = fact(context, "excess_tax_carryover_credit_line_7_amount", type="money", label="(a) Credit amount")
    if l7a is None:
        l7a = dollars(0)
    l8a = fact(context, "excess_tax_carryover_credit_line_8_amount", type="money", label="(a) Credit amount")
    if l8a is None:
        l8a = dollars(0)
    l9a = fact(context, "excess_tax_carryover_credit_line_9_amount", type="money", label="(a) Credit amount")
    if l9a is None:
        l9a = dollars(0)
    l10a = fact(context, "prior_year_alternative_minimum_tax_credit", type="money", label="Credit for prior year alternative minimum tax (a) Credit amount")
    if l10a is None:
        l10a = dollars(0)

    section_a = l4a > dollars(0) or l6a > dollars(0) or l7a > dollars(0) or l8a > dollars(0) or l9a > dollars(0) or l10a > dollars(0)
    if section_a:
        return outcome("required", reason="You have credits reported in Part III, Section A1, Section A2, or Section C.", evidence=[who, sec_ac_cite, sec_c_cite])

    l16a = fact(context, "net_tax_carryover_credit_line_16_amount", type="money", label="(a) Credit amount")
    if l16a is None:
        l16a = dollars(0)
    l17a = fact(context, "net_tax_carryover_credit_line_17_amount", type="money", label="(a) Credit amount")
    if l17a is None:
        l17a = dollars(0)
    l18a = fact(context, "net_tax_carryover_credit_line_18_amount", type="money", label="(a) Credit amount")
    if l18a is None:
        l18a = dollars(0)
    l19a = fact(context, "net_tax_carryover_credit_line_19_amount", type="money", label="(a) Credit amount")
    if l19a is None:
        l19a = dollars(0)

    # Section C check: code 180 or 181 on Section B2 lines 16-19
    section_c = False
    if l16a > dollars(0):
        code16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="16 Code:")
        if code16 == "180" or code16 == "181":
            section_c = True
    if not section_c and l17a > dollars(0):
        code17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="17 Code:")
        if code17 == "180" or code17 == "181":
            section_c = True
    if not section_c and l18a > dollars(0):
        code18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="18 Code:")
        if code18 == "180" or code18 == "181":
            section_c = True
    if not section_c and l19a > dollars(0):
        code19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="19 Code:")
        if code19 == "180" or code19 == "181":
            section_c = True
    if section_c:
        return outcome("required", reason="You have credits reported in Part III, Section A1, Section A2, or Section C.", evidence=[who, sec_ac_cite, sec_c_cite])

    fs = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household",
        "married_filing_jointly": "Married/RDP filing jointly",
        "married_filing_separately": "Married/RDP filing separately",
        "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        "single": "Single",
    })
    tax_line_35 = semantic_value(context, "tax_plus_additional_tax", type="money", blank="zero")
    ca_taxable = semantic_value(context, "ca_taxable_income", type="money")
    ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")

    # Test 3: more than two credits that would otherwise go on Form 540 lines 43/44 (renter's credit excluded)
    l12a = dollars(0)
    l13a = dollars(0)
    l14a = dollars(0)
    if tax_line_35 > dollars(0):
        jchoh_status_ok = False
        if fs == "single":
            jchoh_status_ok = True
        elif fs == "married_filing_separately":
            lived_apart = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
            if lived_apart:
                jchoh_status_ok = True
        if jchoh_status_ok:
            furnished_jchoh = fact(context, "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement", type="boolean", label="Furnished more than one-half of household expenses for a child under a decree of dissolution or separate maintenance")
            if furnished_jchoh:
                days_jchoh = fact(context, "joint_custody_hoh_days_in_home", type="whole_number", label="Number of days the child lived in your home during 2025")
                if days_jchoh is not None and days_jchoh >= whole_number(146) and days_jchoh <= whole_number(219):
                    l12a = min(round_dollars(tax_line_35 * 0.30), dollars(610))
        if l12a == dollars(0) and fs == "married_filing_separately":
            lived_apart_p = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
            sep_ok = bool(lived_apart_p)
            if not sep_ok:
                not_member = fact(context, "spouse_not_member_of_household_last_six_months", type="boolean", label="Spouse/RDP was not a member of your household during the last six months of 2025")
                sep_ok = bool(not_member)
            if sep_ok:
                furnished_p = fact(context, "furnished_over_half_dependent_parent_home", type="boolean", label="Furnished over half the household expenses for a dependent parent")
                if furnished_p:
                    l13a = min(round_dollars(tax_line_35 * 0.30), dollars(610))
    if ca_agi is not None and ca_agi <= dollars(98652) and ca_taxable is not None and ca_taxable > dollars(0):
        dob_shoh = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
        sp_dob_shoh = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if fs == "married_filing_jointly" else None
        senior_ok_shoh = (dob_shoh is not None and dob_shoh <= date("1961-01-01")) or (
            sp_dob_shoh is not None and sp_dob_shoh <= date("1961-01-01")
        )
        if senior_ok_shoh:
            qual_shoh = fact(context, "qualified_hoh_2023_or_2024_deceased_qualifying_person", type="boolean", label="Qualified as head of household in 2023 or 2024 and the qualifying individual died in 2023 or 2024")
            if qual_shoh:
                l14a = min(round_dollars(ca_taxable * 0.02), dollars(1860))
    if l16a <= dollars(0):
        has_adopt_dec = fact(context, "has_qualifying_ca_child_adoption_2025", type="boolean", label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?")
        if has_adopt_dec:
            c1_dec = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
            if c1_dec is not None and c1_dec > dollars(0):
                l16a = min(round_dollars(c1_dec * 0.50), dollars(2500))
    l20a = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money", blank="zero")
    l21a = semantic_value(context, "total_available_credit", type="money", blank="zero")

    count = 0
    for c_amt in (l4a, l5a, l6a, l7a, l8a, l9a, l10a, l12a, l13a, l14a, l16a, l17a, l18a, l19a, l20a, l21a):
        if c_amt > dollars(0):
            count = count + 1
    if count > 2:
        return outcome("required", reason="You have more than two credits to claim.", evidence=[who, more_two_cite, lines_43_44_cite, renter_cite])

    # Part I lines 1 through 6 adjustments from upstream Form 540 / Schedule CA (540) and facts
    deductions = semantic_value(context, "deductions", type="money", blank="zero")
    itemized = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money", blank="zero")
    is_itemizing = itemized > dollars(0) and deductions == itemized

    if is_itemizing:
        l1 = dollars(0)
        med_fed = semantic_value(context, "medical_and_dental_expenses_federal", type="money", blank="zero")
        fed_agi_med = semantic_value(context, "federal_agi_for_medical_expenses", type="money")
        if fed_agi_med is None:
            fed_agi_med = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
        if med_fed > dollars(0) and fed_agi_med is not None:
            l2 = min(med_fed, max(dollars(0), round_dollars(fed_agi_med * 0.025)))
        else:
            l2 = dollars(0)
        re_tax = fact(context, "state_and_local_real_estate_taxes_federal", type="money", label="State and local real estate taxes")
        pp_tax = fact(context, "state_and_local_personal_property_taxes_federal", type="money", label="State and local personal property taxes")
        other_taxes_fed = fact(context, "other_taxes_federal", type="money", label="Other taxes - federal amount (Schedule CA (540), Part II, line 6, col. A)")
        other_taxes_sub = fact(context, "other_taxes_subtractions", type="money", label="Other taxes - subtractions (Schedule CA (540), Part II, line 6, col. B)")
        other_taxes_add = fact(context, "other_taxes_additions", type="money", label="Other taxes - additions (Schedule CA (540), Part II, line 6, col. C)")
        net_other_taxes = max(dollars(0), (other_taxes_fed if other_taxes_fed is not None else dollars(0)) - (other_taxes_sub if other_taxes_sub is not None else dollars(0)))
        if net_other_taxes > dollars(0):
            ca_prop_tax_raw = fact(context, "schedule_ca_line_6_property_taxes", type="money", label="Schedule CA line 6 property taxes")
            ca_prop_tax = min(max(ca_prop_tax_raw, dollars(0)), net_other_taxes) if ca_prop_tax_raw is not None else dollars(0)
        else:
            ca_prop_tax = dollars(0)
        l3 = (
            (re_tax if re_tax is not None else dollars(0))
            + (pp_tax if pp_tax is not None else dollars(0))
            + ca_prop_tax
            + (other_taxes_add if other_taxes_add is not None and other_taxes_add > dollars(0) else dollars(0))
        )
        l4_raw = fact(context, "home_mortgage_interest_not_used_for_home", type="money", label="Certain interest on a home mortgage not used to buy, build, or improve your home. See instructions")
        l4 = l4_raw if l4_raw is not None else dollars(0)
        l5 = semantic_value(context, "allowable_miscellaneous_deductions", type="money", blank="zero")
    else:
        l1 = deductions
        l2 = dollars(0)
        l3 = dollars(0)
        l4 = dollars(0)
        l5 = dollars(0)

    l6_raw = fact(context, "refund_of_personal_and_real_property_taxes", type="money", label="Refund of personal and real property taxes")
    l6 = -(abs(l6_raw)) if l6_raw is not None else dollars(0)

    # Part I lines 7 through 13 adjustments
    l7 = fact(context, "investment_interest_expense_adjustment", type="money", label="Investment interest expense adjustment. See instructions")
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

    l9 = fact(context, "adjusted_gain_or_loss_adjustment", type="money", label="Adjusted gain or loss. See instructions")
    if l9 is None:
        l9 = dollars(0)
    l10 = fact(context, "incentive_stock_options_adjustment", type="money", label="Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions")
    if l10 is None:
        l10 = dollars(0)
    l11 = fact(context, "passive_activities_adjustment", type="money", label="Passive activities adjustment. See instructions")
    if l11 is None:
        l11 = dollars(0)
    l12 = fact(context, "beneficiaries_of_estates_and_trusts_adjustment", type="money", label="Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a")
    if l12 is None:
        l12 = dollars(0)
    l13a_adj = fact(context, "circulation_expenditures_adjustment", type="money", label="Circulation expenditures")
    if l13a_adj is None:
        l13a_adj = dollars(0)
    l13b = fact(context, "depletion_adjustment", type="money", label="Depletion")
    if l13b is None:
        l13b = dollars(0)
    l13c = fact(context, "installment_sales_adjustment", type="money", label="Installment sales")
    if l13c is None:
        l13c = dollars(0)
    l13d = fact(context, "intangible_drilling_costs_adjustment", type="money", label="Intangible drilling costs")
    if l13d is None:
        l13d = dollars(0)
    l13e = fact(context, "long_term_contracts_adjustment", type="money", label="Long-term contracts")
    if l13e is None:
        l13e = dollars(0)
    l13f = fact(context, "loss_limitations_adjustment", type="money", label="Loss limitations")
    if l13f is None:
        l13f = dollars(0)
    l13g = fact(context, "mining_costs_adjustment", type="money", label="Mining costs")
    if l13g is None:
        l13g = dollars(0)
    l13h = fact(context, "patrons_adjustment", type="money", label="Patron’s adjustment.")
    if l13h is None:
        l13h = dollars(0)
    l13i = fact(context, "pollution_control_facilities_adjustment", type="money", label="Pollution control facilities")
    if l13i is None:
        l13i = dollars(0)
    l13j = fact(context, "research_and_experimental_adjustment", type="money", label="Research and experimental")
    if l13j is None:
        l13j = dollars(0)
    l13k = fact(context, "tax_shelter_farm_activities_adjustment", type="money", label="Tax shelter farm activities")
    if l13k is None:
        l13k = dollars(0)
    l13l = fact(context, "related_adjustments_adjustment", type="money", label="Related adjustments")
    if l13l is None:
        l13l = dollars(0)
    l13 = l13a_adj + l13b + l13c + l13d + l13e + l13f + l13g + l13h + l13i + l13j + l13k + l13l

    total_7_13 = l7 + l8 + l9 + l10 + l11 + l12 + l13
    l14 = l1 + l2 + l3 + l4 + l5 + l6 + total_7_13

    if ca_taxable is not None and ca_taxable > dollars(0):
        l15 = ca_taxable
    elif ca_agi is not None:
        l15 = ca_agi - deductions
    else:
        l15 = dollars(0)

    l16_dis = semantic_value(context, "disaster_loss_deduction_subtractions", type="money", blank="zero")
    l16_3805v = semantic_value(context, "nol_deduction_ftb_3805v_subtractions", type="money", blank="zero")
    l16_other_raw = fact(context, "nol_deduction_ftb_3805z_3807_3809_subtractions", type="money", label="NOL deduction from forms FTB 3805Z, 3807, or 3809 subtractions")
    l16 = abs(l16_dis) + abs(l16_3805v) + abs(l16_other_raw if l16_other_raw is not None else dollars(0))

    l17_raw = fact(context, "amti_exclusion", type="money", label="AMTI exclusion")
    l17 = max(dollars(0), l17_raw) if l17_raw is not None else dollars(0)

    itemized_combined = semantic_value(context, "itemized_deductions_combined", type="money", blank="zero")
    l18 = max(dollars(0), itemized_combined - itemized) if is_itemizing else dollars(0)

    l19 = l14 + l15 + l16 - l17 - l18
    l20_raw = fact(context, "alternative_minimum_tax_nol_deduction", type="money", label="Alternative minimum tax NOL deduction. See instructions")
    l20_input = max(dollars(0), l20_raw) if l20_raw is not None else dollars(0)
    if l20_input > dollars(0):
        agi_s20 = ca_agi if ca_agi is not None else fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
        bc_s20 = fact(context, "business_income_or_loss_federal", type="money", label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)")
        be_s20 = fact(context, "federal_schedule_e_lines_26_32_40_ca_amounts", type="money", label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)")
        bf_s20 = fact(context, "farm_income_or_loss_federal", type="money", label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)")
        net_b_s20 = (
            (bc_s20 if bc_s20 is not None else dollars(0))
            + (be_s20 if be_s20 is not None else dollars(0))
            + (bf_s20 if bf_s20 is not None else dollars(0))
        )
        dis_s20 = fact(context, "declared_disaster_loss_included", type="money", label="2025 declared disaster loss included in line 3a")
        dis_codes_s20 = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
        has_pdis_s20 = (
            fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 1)") in dis_codes_s20
            or fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 2)") in dis_codes_s20
            or fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 3)") in dis_codes_s20
            or fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 4)") in dis_codes_s20
        )
        if (
            agi_s20 is not None
            and agi_s20 >= dollars(1000000)
            and net_b_s20 >= dollars(1000000)
            and (dis_s20 is None or dis_s20 <= dollars(0))
            and not has_pdis_s20
        ):
            l20_input = dollars(0)
    pos_l19 = max(dollars(0), l19)
    l20 = min(l20_input, round_dollars(pos_l19 * 0.90))
    amti = l19 - l20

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
        exemption_22 = dollars(0)
    else:
        over = max(dollars(0), amti - phase)
        exemption_22 = max(dollars(0), base - round_dollars(over * 0.25))
        if fs != "married_filing_jointly":
            dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            if dob is None or dob > date("2002-01-01"):
                child = fact(context, "child_under_24_exemption_applies", type="boolean", label="Does the child under age 24 AMT exemption limit apply?")
                if child is True:
                    earned = fact(context, "taxpayer_earned_income", type="money", label="Taxpayer's earned income")
                    if earned is None:
                        earned = dollars(0)
                    child_limit = dollars(9750) + earned
                    if exemption_22 > child_limit:
                        exemption_22 = child_limit

    regular_tax = semantic_value(context, "tax", type="money", blank="zero")
    line23 = max(dollars(0), amti - exemption_22)
    tmt = round_dollars(line23 * 0.07)

    # Test 1: AMT on line 26
    if tmt > regular_tax:
        return outcome("required", reason="Line 26 alternative minimum tax is more than zero.", evidence=[who, owe_cite])

    # Test 4: lines 7-13 negative and AMT liability without them
    if total_7_13 < dollars(0):
        r19 = l19 - total_7_13
        pos_r19 = max(dollars(0), r19)
        r20 = min(l20_input, round_dollars(pos_r19 * 0.90))
        r21 = r19 - r20
        if fs == "married_filing_separately" and r21 > dollars(479188):
            add_back = min(round_dollars((r21 - dollars(479188)) * 0.25), dollars(61830))
            r21 = r21 + add_back
        if r21 >= zero_at:
            exemption = dollars(0)
        else:
            over = max(dollars(0), r21 - phase)
            exemption = max(dollars(0), base - round_dollars(over * 0.25))
            if fs != "married_filing_jointly":
                dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
                if dob is None or dob > date("2002-01-01"):
                    child = fact(context, "child_under_24_exemption_applies", type="boolean", label="Does the child under age 24 AMT exemption limit apply?")
                    if child is True:
                        earned = fact(context, "taxpayer_earned_income", type="money", label="Taxpayer's earned income")
                        if earned is None:
                            earned = dollars(0)
                        child_limit = dollars(9750) + earned
                        if exemption > child_limit:
                            exemption = child_limit
        r23 = max(dollars(0), r21 - exemption)
        r24 = round_dollars(r23 * 0.07)
        if r24 > regular_tax:
            return outcome("required", reason="Part I lines 7 through 13 total a negative amount and you would owe AMT without those lines.", evidence=[who, neg_cite, nol_cap_cite, mfs_cite, mfs_rate_cite, mfs_cap_cite, zero_cite_a, zero_cite_b, base_cite_a, base_cite_b, phase_cite_a, phase_cite_b, phase_rate_cite, child_cite, child_joint_cite, child_age_cite, l23_cite, ten_cite])

    # Test 5: line 21 more than line 22 with adjustments on line 4 or lines 7-13l
    if amti > exemption_22:
        has_adjustment = l4 != dollars(0) or l7 != dollars(0) or l8 != dollars(0) or l9 != dollars(0) or l10 != dollars(0) or l11 != dollars(0) or l12 != dollars(0) or l13a_adj != dollars(0) or l13b != dollars(0) or l13c != dollars(0) or l13d != dollars(0) or l13e != dollars(0) or l13f != dollars(0) or l13g != dollars(0) or l13h != dollars(0) or l13i != dollars(0) or l13j != dollars(0) or l13k != dollars(0) or l13l != dollars(0)
        if has_adjustment:
            return outcome("required", reason="Line 21 is more than line 22 and you have adjustments on line 4 or lines 7 through 13l.", evidence=[who, l21_cite])

    return outcome("not_applicable", reason="None of the conditions for attaching Schedule P (540) apply.", evidence=[who, owe_cite, more_two_cite, sec_ac_cite, neg_cite, l21_cite])
