@decision_rule(target="federal.schedulese", kind="schedule")
def schedule_se_requirement(context):
    who_must_4c = instruction("federal.source_documents.i1040sse.section_0006", "The amount on line 4c of Schedule SE is $400 or more, or")
    who_must_church = instruction("federal.source_documents.i1040sse.section_0006", "You had church employee income of $108.28 or more.")
    crp_low_4c = instruction("federal.source_documents.i1040sse.section_0015", "If both lines 4a and 4c are less than $400 and you have an amount on")
    crp_file = instruction("federal.source_documents.i1040sse.section_0015", "If the total of lines 1a and 2 is $434 or more, file Schedule SE")
    crp_no_file = instruction("federal.source_documents.i1040sse.section_0015", "If the total of lines 1a and 2 is less than $434, don’t file Schedule SE")
    tip = instruction("federal.source_documents.i1040sse.section_0006", "Even if you had a loss or a small amount of income from")

    exempt_4029 = fact(context, "self_employment_tax_exemption_form_4029", type="boolean", label="Exempt from self-employment tax — Form 4029")
    if exempt_4029:
        return outcome("not_applicable", reason="Exempt from self-employment tax under approved Form 4029.", evidence=[who_must_4c])
    exempt_4361 = fact(context, "self_employment_tax_exemption_form_4361", type="boolean", label="Exempt from self-employment tax — Form 4361")
    if exempt_4361:
        other_se_4361 = fact(context, "minister_form_4361_other_se_income_flag", type="boolean", label="Did you have other net earnings from self-employment of $400 or more not covered by Form 4361?")
        if not other_se_4361:
            return outcome("not_applicable", reason="Exempt from self-employment tax under approved Form 4361 with no other SE income.", evidence=[who_must_4c])
    church = (fact(context, "church_employee_income", type="money", label="Enter your church employee income from Form W-2. See instructions for definition of church employee income") or dollars(0))
    exempt_intl = fact(context, "self_employment_tax_exempt_international_agreement", type="boolean", label="Is your self-employment income exempt from U.S. SE tax under an international social security agreement?")
    if exempt_intl and church < dollars(108.28):
        return outcome("not_applicable", reason="Self-employment income is exempt under an international social security agreement.", evidence=[who_must_4c])

    schedule_f = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
    k1_farm = (fact(context, "farm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Farm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A") or dollars(0))
    line_1a = schedule_f + k1_farm

    receiving_ss = fact(context, "received_social_security_retirement_or_disability_benefits", type="boolean", label="Were you receiving social security retirement or disability benefits when you received Conservation Reserve Program payments?")
    line_1b = dollars(0)
    if receiving_ss:
        line_1b = (fact(context, "conservation_reserve_program_payments", type="money", label="Conservation Reserve Program payments included on Schedule F, line 4b, or listed on Schedule K-1 (Form 1065), box 20, code AQ (subtracted)") or dollars(0))

    statutory = fact(context, "statutory_employee", type="boolean", label='Was your Schedule C income reported on Form W-2 with the "Statutory employee" box checked?')
    schedule_c = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
    sched_c_se = dollars(0) if statutory else schedule_c
    k1_nonfarm = (fact(context, "nonfarm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Nonfarm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A") or dollars(0))
    minister = (fact(context, "minister_religious_order_se_earnings", type="money", label="Salaries and other income for services as a minister, member of a religious order, or Christian Science practitioner subject to SE tax") or dollars(0))
    housing = (fact(context, "minister_housing_allowance_or_rental_value", type="money", label="Rental value of a home or housing allowance (including utilities) furnished to you as a minister") or dollars(0))
    meals = (fact(context, "minister_meals_and_lodging_value", type="money", label="Value of meals and lodging provided to you, your spouse, and dependents for your employer's convenience (ministers)") or dollars(0))
    minister_expenses = (fact(context, "minister_unreimbursed_church_employee_expenses", type="money", label="Allowable unreimbursed business expenses you incurred as a minister employed by a church") or dollars(0))
    foreign_gov = (fact(context, "us_citizen_foreign_government_employee_income", type="money", label="Income as a U.S. citizen employed by a foreign government or international organization for services in the U.S. or its territories") or dollars(0))
    line_2 = sched_c_se + k1_nonfarm + minister + housing + meals + foreign_gov - minister_expenses

    ch11 = (fact(context, "chapter_11_bankruptcy_se_net_profit_or_loss", type="money", label="Chapter 11 bankruptcy net profit or (loss) from self-employment") or dollars(0))
    community_spouse = (fact(context, "community_income_taxed_to_spouse", type="money", label="Community income taxed to spouse (net profit or loss allocated to your spouse from the business you carried on)") or dollars(0))
    notary = (fact(context, "exempt_notary_net_profit", type="money", label="Net profit as a notary public included on Schedule C (exempt from SE tax)") or dollars(0))
    exempt_community = (fact(context, "exempt_community_income_allocated", type="money", label="Exempt community income allocated to you from a business your spouse carried on") or dollars(0))
    line_3 = line_1a - line_1b + line_2 + ch11 + community_spouse - notary - exempt_community

    if line_3 > dollars(0):
        line_4a = line_3 * 0.9235
    else:
        line_4a = line_3

    if line_4a >= dollars(400):
        return outcome("required", reason="Schedule SE line 4c is $400 or more.", evidence=[who_must_4c])

    if church >= dollars(108.28):
        return outcome("required", reason="Church employee income is $108.28 or more.", evidence=[who_must_church])

    if line_1b > dollars(0):
        if line_1a + line_2 >= dollars(434):
            return outcome("required", reason="Line 1b has CRP payments and lines 1a and 2 total $434 or more; file Schedule SE completed through line 4c.", evidence=[crp_low_4c, crp_file])

    # Check optional methods eligibility inline (never read Schedule SE's own outputs)
    farm_gross = semantic_value(context, "gross_farm_income", type="money", blank="zero") + (fact(context, "farm_partnership_gross_farm_income_k1_box_14_code_b", type="money", label="Farm partnership gross farm income, Schedule K-1 (Form 1065), box 14, code B") or dollars(0))
    nonfarm_gross_sc = dollars(0) if statutory else semantic_value(context, "gross_income", type="money", blank="zero")
    nonfarm_gross = nonfarm_gross_sc + (fact(context, "nonfarm_partnership_gross_income_k1_box_14_code_c", type="money", label="Nonfarm partnership gross nonfarm income, Schedule K-1 (Form 1065), box 14, code C") or dollars(0))

    opt_net_total = dollars(0)
    farm_opt_applies = False
    nonfarm_opt_applies = False
    farm_opt = election(context, "elect_farm_optional_method", label="Use the farm optional method (Schedule SE, Part II)?")
    if farm_opt and (farm_gross <= dollars(10860) or (line_1a - line_1b) < dollars(7840)):
        opt_farm = min(dollars(7240), max(dollars(0), farm_gross * 2 / 3))
        opt_net_total = opt_net_total + opt_farm
        farm_opt_applies = True
    nonfarm_opt = election(context, "elect_nonfarm_optional_method", label="Use the nonfarm optional method (Schedule SE, Part II, line 17)?")
    if nonfarm_opt:
        nf_net = sched_c_se + k1_nonfarm
        if nf_net < dollars(7840) and nf_net < nonfarm_gross * 0.72189:
            reg_3yr = fact(context, "net_se_earnings_400_in_2_of_prior_3_years", type="boolean", label="Did you have net earnings from self-employment of $400 or more in at least 2 of the 3 prior tax years?")
            under_5 = fact(context, "nonfarm_optional_method_used_fewer_than_five_times", type="boolean", label="Have you used the nonfarm optional method fewer than five times in prior years?")
            if reg_3yr and under_5:
                cap_16 = max(dollars(0), dollars(7240) - opt_net_total)
                opt_nf = min(cap_16, max(dollars(0), nonfarm_gross * 2 / 3))
                opt_net_total = opt_net_total + opt_nf
                nonfarm_opt_applies = True

    if opt_net_total > dollars(0):
        eff_1a = dollars(0) if farm_opt_applies else line_1a
        eff_1b = dollars(0) if farm_opt_applies else line_1b
        eff_2 = dollars(0) if nonfarm_opt_applies else line_2
        eff_3 = eff_1a - eff_1b + eff_2 + ch11 + community_spouse - notary - exempt_community
        eff_4a = (eff_3 * 0.9235) if eff_3 > dollars(0) else eff_3
        if (max(dollars(0), eff_4a) + opt_net_total) >= dollars(400):
            return outcome("required", reason="Optional method produces net self-employment earnings of $400 or more.", evidence=[crp_no_file, tip])

    non_exempt_se = line_3 != dollars(0)
    has_non_exempt_gross = (farm_gross > dollars(0)) or (nonfarm_gross > dollars(0) and (notary == dollars(0) and exempt_community == dollars(0) or non_exempt_se))
    if non_exempt_se or has_non_exempt_gross:
        return outcome("optional", reason="You have a loss or small self-employment income below the filing thresholds; filing Schedule SE with an optional method may benefit you.", evidence=[tip, who_must_4c])

    return outcome("not_applicable", reason="Line 4c is under $400, church employee income is under $108.28, and no CRP or optional-method condition applies.", evidence=[who_must_4c, who_must_church, crp_no_file])
