@decision_rule(target="ca.form3514", kind="schedule")
def form3514_schedule_decision(context):
    attach_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0013",
        "Attach the completed form FTB 3514 to your Form 540 or 540 2EZ, California Resident Income Tax Return, or Form 540NR, California Nonresident or Part-Year Resident Income Tax Return, if you claim the California EITC.",
    )
    agi_limit_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "a. In taxable year 2025, is the amount on federal Form 1040, U.S. Individual\n\nIncome Tax Return, or Form 1040-SR, U.S. Income Tax Return for Seniors, line\n11b (federal AGI) less than $32,901?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    mfs_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "If your ﬁling status is married/RDP ﬁling separately or HOH and you do not\nmeet these requirements, stop here, you cannot take the credit.",
    )
    form_2555_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "e. Are you ﬁling federal Form 2555, Foreign Earned Income?\n\nYes Stop here, you cannot take the credit.\nNo Continue.",
    )
    nonresident_alien_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "f. Were you or your spouse/RDP a nonresident alien for any part of 2025?\n\nYes If your ﬁling status is married/RDP ﬁling jointly, continue. Otherwise, stop\nhere; you cannot take the credit.\nNo Continue.",
    )
    residency_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "g. If you are ﬁling Form 540NR, did you and your spouse/RDP live in California\n\nfor at least 183 days (or at least 184 days if it is a leap year)?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    qual_child_other_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "f. Could you be a qualifying child of another person for 2025? (Answer “No” if\n\nthe other person is not required to ﬁle, and is not ﬁling, a 2025 tax return or is\nﬁling a 2025 tax return only to claim a refund of withheld income tax or\nestimated tax paid. Get federal Pub. 596 for examples.)\nYes Stop here, you cannot take the credit.",
    )
    yctc_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "You have been allowed the California EITC on this form if your California\nearned income is greater than zero or you would otherwise have been allowed\nthe California EITC but you have earned income of zero dollars or less (see\nadditional requirements after these bullet points).\nYou have at least one qualifying child for the California EITC.\nYour qualifying child is younger than six years old as of the last day of the\ntaxable year.",
    )
    fytc_cite = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "This is the amount of your allowable FYTC to claim on your tax return. This amount\nshould also be entered on Form 540, line 77; or Form 540 2EZ, line 23c.",
    )

    agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    agi_540nr = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    income_2ez = semantic_value(context, "total_income", type="money")
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")

    if agi_540nr is not None or name_540nr is not None:
        return_form = "form_540nr"
    elif agi_540 is not None:
        return_form = "form_540"
    elif income_2ez is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="Which California individual income tax return are you filing?",
            options={
                "form_540": "Form 540",
                "form_540_2ez": "Form 540 2EZ",
                "form_540nr": "Form 540NR",
            },
        )

    if return_form == "form_540nr":
        fed_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income (AGI) from Form 540NR, line 13")
    else:
        fed_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income (AGI)")

    if fed_agi is not None and fed_agi >= dollars(32901):
        return outcome(
            "not_applicable",
            reason="Federal adjusted gross income is $32,901 or more, exceeding the 2025 California EITC, YCTC, and FYTC income limit.",
            evidence=[attach_cite, agi_limit_cite],
        )

    if return_form == "form_540nr":
        feie_2555 = semantic_value(context, "schedule_ca_540nr_foreign_earned_income_exclusion_additions", type="money", blank="zero")
        housing_2555 = semantic_value(context, "ca_schedule_ca_540nr_housing_deduction_form_2555_subtractions", type="money", blank="zero")
        if feie_2555 > dollars(0) or housing_2555 > dollars(0):
            return outcome(
                "not_applicable",
                reason="Taxpayers filing federal Form 2555 cannot claim the California EITC, YCTC, or FYTC.",
                evidence=[attach_cite, form_2555_cite],
            )
    elif return_form == "form_540":
        feie_2555 = semantic_value(context, "foreign_earned_income_exclusion_additions", type="money", blank="zero")
        housing_2555 = semantic_value(context, "housing_deduction_form_2555_subtractions", type="money", blank="zero")
        if feie_2555 > dollars(0) or housing_2555 > dollars(0):
            return outcome(
                "not_applicable",
                reason="Taxpayers filing federal Form 2555 cannot claim the California EITC, YCTC, or FYTC.",
                evidence=[attach_cite, form_2555_cite],
            )

    filing_2555 = fact(
        context,
        "filing_federal_form_2555",
        type="boolean",
        label="Are you filing federal Form 2555, Foreign Earned Income?",
    )
    if filing_2555:
        return outcome(
            "not_applicable",
            reason="Taxpayers filing federal Form 2555 cannot claim the California EITC, YCTC, or FYTC.",
            evidence=[attach_cite, form_2555_cite],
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

    if filing_status != "married_filing_jointly":
        nonresident_alien = fact(
            context,
            "nonresident_alien_any_part_of_year",
            type="boolean",
            label="Were you or your spouse/RDP a nonresident alien for any part of 2025?",
        )
        if nonresident_alien:
            return outcome(
                "not_applicable",
                reason="Nonresident alien not filing a joint return cannot claim CalEITC.",
                evidence=[attach_cite, nonresident_alien_cite],
            )
        is_qual_child_other = fact(
            context,
            "taxpayer_is_qualifying_child_of_another_person",
            type="boolean",
            label="Could you be a qualifying child of another person for 2025?",
        )
        if is_qual_child_other:
            return outcome(
                "not_applicable",
                reason="A taxpayer who is a qualifying child of another person cannot claim CalEITC.",
                evidence=[attach_cite, qual_child_other_cite],
            )

    if return_form == "form_540nr":
        days_in_ca = fact(
            context,
            "taxpayer_days_lived_in_california",
            type="whole_number",
            label="Days lived in California in 2025",
        )
        if days_in_ca is None or days_in_ca < 183:
            return outcome(
                "not_applicable",
                reason="Form 540NR filer did not live in California for at least 183 days in 2025.",
                evidence=[attach_cite, residency_cite],
            )
        if filing_status == "married_filing_jointly":
            spouse_days_in_ca = fact(
                context,
                "spouse_days_lived_in_california",
                type="whole_number",
                label="Days spouse/RDP lived in California in 2025",
            )
            if spouse_days_in_ca is None or spouse_days_in_ca < 183:
                return outcome(
                    "not_applicable",
                    reason="Spouse/RDP on Form 540NR joint return did not live in California for at least 183 days in 2025.",
                    evidence=[attach_cite, residency_cite],
                )
    else:
        main_home_ca = fact(
            context,
            "main_home_in_california_more_than_half_year",
            type="boolean",
            label="Was your main home in California for more than half of 2025?",
        )
        if main_home_ca is False:
            return outcome(
                "not_applicable",
                reason="Main home was not in California for more than half of 2025.",
                evidence=[attach_cite, residency_cite],
            )

    # Step 2 investment income limit ($4,814)
    if return_form == "form_540nr":
        inv_int = fact(context, "taxable_interest", type="money", label="Taxable interest (federal)")
        inv_div = fact(context, "ordinary_dividends", type="money", label="Ordinary dividends (federal)")
        inv_te = fact(context, "tax_exempt_interest", type="money", label="Tax-exempt interest")
        inv_cg = fact(context, "capital_gain_or_loss_federal_amount", type="money", label="Capital gain or (loss) (federal)")
        inv_4797 = fact(context, "federal_form_4797_line_7", type="money", label="Federal Form 4797, line 7 (or line 9) gain")
        inv_1099_b3 = dollars(0)
    elif return_form == "form_540_2ez":
        inv_int = fact(context, "total_interest_income", type="money", label="Total interest income")
        inv_div = fact(context, "total_dividend_income", type="money", label="Total dividend income")
        inv_te = fact(context, "federal_form_1099_int_box_8", type="money", label="Tax-exempt interest (Form 1099-INT, box 8)")
        inv_cg = fact(context, "capital_gain_distributions", type="money", label="Capital gain distributions")
        inv_4797 = dollars(0)
        inv_1099_b3 = fact(context, "federal_form_1099_int_box_3", type="money", label="Interest on U.S. Savings Bonds and Treasury obligations (Form 1099-INT, box 3)")
    else:
        inv_int = fact(context, "taxable_interest", type="money", label="Taxable interest (federal)")
        inv_div = fact(context, "ordinary_dividends", type="money", label="Ordinary dividends (federal)")
        inv_te = fact(context, "tax_exempt_interest_federal", type="money", label="Tax-exempt interest (federal)")
        inv_cg = fact(context, "capital_gain_or_loss_federal", type="money", label="Capital gain or (loss) (federal)")
        inv_4797 = fact(context, "federal_form_4797_line_7", type="money", label="Federal Form 4797, line 7 (or line 9) gain")
        inv_1099_b3 = dollars(0)
    rental_net = dollars(0)
    if return_form != "form_540_2ez":
        if fact(context, "completed_federal_form_4797_lines_8_and_9", type="boolean", label="Completed federal Form 4797 lines 8 and 9"):
            inv_4797 = fact(context, "federal_form_4797_line_9", type="money", label="Federal Form 4797 line 9 gain")
        if return_form == "form_540nr":
            rent = fact(context, "personal_property_rental_income_federal_amount", type="money", label="Personal property rent")
            expense = fact(context, "personal_property_rental_expenses_federal_amount", type="money", label="Personal property rental expenses")
        else:
            rent = fact(context, "income_from_rental_of_personal_property_federal", type="money", label="Personal property rent")
            expense = fact(context, "deductible_expenses_rental_personal_property_federal", type="money", label="Personal property rental expenses")
        if rent is not None and rent > dollars(0):
            rental_net = max(dollars(0), rent - (expense if expense is not None else dollars(0)))
    cg_net = max(
        dollars(0),
        (inv_cg if inv_cg is not None and inv_cg > dollars(0) else dollars(0))
        - (inv_4797 if inv_4797 is not None and inv_4797 > dollars(0) else dollars(0)),
    )
    inv_passive = fact(context, "federal_schedule_1_line_5_passive_net_income", type="money", label="Passive net income (federal Schedule 1, line 5)")
    inv_8814_1b = fact(context, "federal_form_8814_line_1b", type="money", label="Child's tax-exempt interest (federal Form 8814, line 1b)")
    inv_8814_12 = fact(context, "federal_form_8814_line_12", type="money", label="Child's interest and dividends (federal Form 8814, line 12)")
    inv_div_12 = fact(context, "federal_form_1099_div_box_12", type="money", label="Exempt-interest dividends (Form 1099-DIV, box 12)")
    investment_income = (
        (inv_int if inv_int is not None else dollars(0))
        + (inv_div if inv_div is not None else dollars(0))
        + (inv_te if inv_te is not None else dollars(0))
        + (inv_1099_b3 if inv_1099_b3 is not None else dollars(0))
        + (inv_div_12 if return_form == "form_540_2ez" and inv_div_12 is not None else dollars(0))
        + rental_net
        + (inv_passive if inv_passive is not None and inv_passive > dollars(0) else dollars(0))
        + (inv_8814_1b if inv_8814_1b is not None and inv_8814_1b > dollars(0) else dollars(0))
        + (inv_8814_12 if inv_8814_12 is not None and inv_8814_12 > dollars(0) else dollars(0))
        + cg_net
    )
    if investment_income > dollars(4814):
        return outcome(
            "not_applicable",
            reason="Investment income exceeds the $4,814 limit for 2025 California EITC, YCTC, and FYTC.",
            evidence=[attach_cite, agi_limit_cite],
        )

    young_cutoff = date("2020-01-02")
    c1_dob = fact(context, "qualifying_child_1_date_of_birth", type="date", label="Qualifying child 1 date of birth")
    c1_days = fact(context, "qualifying_child_1_days_lived_in_california", type="whole_number", label="Qualifying child 1 days lived in California")
    c2_dob = fact(context, "qualifying_child_2_date_of_birth", type="date", label="Qualifying child 2 date of birth")
    c2_days = fact(context, "qualifying_child_2_days_lived_in_california", type="whole_number", label="Qualifying child 2 days lived in California")
    c3_dob = fact(context, "qualifying_child_3_date_of_birth", type="date", label="Qualifying child 3 date of birth")
    c3_days = fact(context, "qualifying_child_3_days_lived_in_california", type="whole_number", label="Qualifying child 3 days lived in California")

    has_qual_child = (
        (c1_dob is not None and (c1_days is None or c1_days >= 183))
        or (c2_dob is not None and (c2_days is None or c2_days >= 183))
        or (c3_dob is not None and (c3_days is None or c3_days >= 183))
    )
    has_young_child = (
        (c1_dob is not None and c1_dob >= young_cutoff and c1_days is not None and c1_days >= 183)
        or (c2_dob is not None and c2_dob >= young_cutoff and c2_days is not None and c2_days >= 183)
        or (c3_dob is not None and c3_dob >= young_cutoff and c3_days is not None and c3_days >= 183)
    )

    if filing_status == "married_filing_separately":
        separated_rule = fact(
            context,
            "separated_filing_separately_claiming_caleitc",
            type="boolean",
            label="Meet the special rule for separated spouses/RDPs claiming CalEITC?",
        )
        if not separated_rule or not has_qual_child:
            return outcome(
                "not_applicable",
                reason="Married/RDP filing separately taxpayers who do not meet the separated spouse/RDP exception with a qualifying child cannot claim CalEITC.",
                evidence=[attach_cite, mfs_cite],
            )

    if not has_qual_child:
        if return_form == "form_540nr":
            tp_dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if filing_status == "married_filing_jointly" else None
            can_be_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here")
        elif return_form == "form_540_2ez":
            tp_dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if filing_status == "married_filing_jointly" else None
            can_be_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Can someone claim you as a dependent?")
        else:
            tp_dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if filing_status == "married_filing_jointly" else None
            can_be_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here")
        if can_be_dep and filing_status != "married_filing_jointly":
            return outcome(
                "not_applicable",
                reason="A taxpayer without a qualifying child who can be claimed as a dependent cannot claim CalEITC.",
                evidence=[attach_cite, qual_child_other_cite],
            )
        age_cutoff_18 = date("2008-01-01")
        tp_18 = tp_dob is None or tp_dob <= age_cutoff_18
        sp_18 = filing_status == "married_filing_jointly" and (sp_dob is not None and sp_dob <= age_cutoff_18)
        if not tp_18 and not sp_18:
            return outcome(
                "not_applicable",
                reason="Neither taxpayer nor spouse/RDP is at least age 18 at the end of 2025 without a qualifying child.",
                evidence=[attach_cite, agi_limit_cite],
            )

    wages = fact(context, "california_wages_salaries_tips", type="money", label="California wages, salaries, tips, and other employee compensation")
    if wages is None:
        wages = dollars(0)
    ihss = fact(context, "in_home_supportive_services_payments", type="money", label="In-Home Supportive Services (IHSS) payments excluded from earned income")
    if ihss is None:
        ihss = dollars(0)
    inmate_nqdc = fact(context, "inmate_wages_or_nonqualified_deferred_compensation", type="money", label="Prison inmate wages or nonqualified deferred compensation")
    if inmate_nqdc is None:
        inmate_nqdc = dollars(0)
    combat_pay = fact(context, "nontaxable_combat_pay", type="money", label="Nontaxable combat pay")
    if combat_pay is None:
        combat_pay = dollars(0)
    if return_form == "form_540nr":
        business_inc = fact(context, "business_income_or_loss_federal_amount", type="money", label="Business income or (loss)")
        farm_inc = fact(context, "farm_income_or_loss_federal_amount", type="money", label="Farm income or (loss)")
        se_tax_ded = fact(context, "deductible_part_of_self_employment_tax_federal_amount", type="money", label="Deductible part of self-employment tax")
    else:
        business_inc = fact(context, "business_income_or_loss_federal", type="money", label="Business income or (loss)")
        farm_inc = fact(context, "farm_income_or_loss_federal", type="money", label="Farm income or (loss)")
        se_tax_ded = fact(context, "deductible_part_of_self_employment_tax_federal", type="money", label="Deductible part of self-employment tax")
    if business_inc is None:
        business_inc = dollars(0)
    if farm_inc is None:
        farm_inc = dollars(0)
    if se_tax_ded is None:
        se_tax_ded = dollars(0)
    se_k1 = fact(context, "federal_schedule_k1_1065_box_14_code_a_self_employment_earnings", type="money", label="Self-employment earnings from Schedule K-1 (1065), box 14, code A")
    if se_k1 is None:
        se_k1 = dollars(0)

    earned_income = wages - ihss - inmate_nqdc + combat_pay + business_inc + farm_inc + se_k1 - se_tax_ded

    fytc_primary = fact(context, "foster_youth_tax_credit_claimed_by_primary_taxpayer", type="boolean", label="Primary taxpayer claiming Foster Youth Tax Credit")
    fytc_spouse = fact(context, "foster_youth_tax_credit_claimed_by_spouse", type="boolean", label="Spouse/RDP claiming Foster Youth Tax Credit")
    claims_fytc = bool(fytc_primary) or bool(fytc_spouse)

    if earned_income > dollars(0) and earned_income < dollars(32901):
        return outcome(
            "required",
            reason="Form FTB 3514 is required to claim the California Earned Income Tax Credit, Young Child Tax Credit, or Foster Youth Tax Credit.",
            evidence=[attach_cite, agi_limit_cite],
        )

    if has_young_child and earned_income <= dollars(0) and fed_agi is not None:
        combat_not_elected = fact(context, "nontaxable_combat_pay_not_elected_for_eitc", type="money", label="Nontaxable combat pay not elected for EITC")
        non_ca_wages = fact(context, "wages_not_subject_to_california_withholding", type="money", label="Wages not subject to California withholding")
        line_23a_wages = (
            wages
            + combat_pay
            + (combat_not_elected if combat_not_elected is not None else dollars(0))
            + (non_ca_wages if non_ca_wages is not None else dollars(0))
        )
        if line_23a_wages <= dollars(35640):
            net_loss_over = fact(
                context,
                "yctc_total_net_loss_exceeds_35640",
                type="boolean",
                label="Do total net losses exceed $35,640?",
            )
            if not net_loss_over:
                return outcome(
                    "required",
                    reason="Taxpayer with zero or negative earned income and a qualifying child under age 6 meets the Young Child Tax Credit requirements for Form FTB 3514.",
                    evidence=[attach_cite, yctc_cite],
                )

    if claims_fytc and earned_income > dollars(0) and earned_income < dollars(32901):
        return outcome(
            "required",
            reason="Taxpayer is claiming the Foster Youth Tax Credit on Form FTB 3514.",
            evidence=[attach_cite, fytc_cite],
        )

    return outcome(
        "not_applicable",
        reason="Form FTB 3514 is not applicable because no qualifying California Earned Income Tax Credit, Young Child Tax Credit, or Foster Youth Tax Credit eligibility inputs are present.",
        evidence=[attach_cite],
    )
