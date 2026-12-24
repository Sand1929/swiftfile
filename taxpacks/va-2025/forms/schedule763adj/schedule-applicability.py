@decision_rule(target="va.schedule763adj", kind="schedule")
def schedule_763_adj(context):
    additions_cite = instruction("va.source_documents.2025_form_763_instructions.section_0001", "Line 3 Total Additions")
    subtractions_cite = instruction("va.source_documents.2025_form_763_instructions.section_0002", "Line 7 Total Subtractions")
    deductions_cite = instruction("va.source_documents.2025_form_763_instructions.section_0005", "Line 9 Total Deductions")
    credit_cite = instruction("va.source_documents.2025_form_763_instructions.section_0010", "This is your Tax Credit for Low-Income")
    penalty_cite = instruction("va.source_documents.2025_form_763_instructions.section_0011", "Add Lines 18 through 20. Enter here and on Form 763, Line")

    zero = dollars(0)

    # High #1: Exclude Form 760 and Form 760PY returns from Schedule 763 ADJ
    nr_vagi_chk = semantic_value(context, "nonresident_virginia_adjusted_gross_income", type="money")
    if nr_vagi_chk is None:
        res_vagi_chk = semantic_value(context, "virginia_adjusted_gross_income", type="money")
        py_vagi_chk = semantic_value(context, "part_year_virginia_adjusted_gross_income", type="money")
        sp_py_chk = semantic_value(context, "spouse_virginia_adjusted_gross_income", type="money")
        if res_vagi_chk is not None or py_vagi_chk is not None or sp_py_chk is not None:
            return outcome(
                "not_applicable",
                reason="Schedule 763 ADJ applies only to Form 763 nonresident returns, not Form 760 or Form 760PY.",
                evidence=[additions_cite],
            )

    add_int = fact(context, "additions.interest_on_obligations_of_other_states", type="money", label="Interest on obligations of other states") or zero
    add_conf = fact(context, "additions.conformity_addition", type="money", label="Conformity addition - See instructions") or zero
    add_1 = fact(context, "additions.other_addition_amount.addition_1", type="money", label="Other additions to adjusted gross income: Amount") or zero
    add_2 = fact(context, "additions.other_addition_amount.addition_2", type="money", label="Other additions to adjusted gross income: Amount") or zero
    adjs_additions = semantic_value(context, "schedule_adjs.additions.total", type="money", blank="zero")
    total_additions = add_int + add_conf + add_1 + add_2 + adjs_additions
    if total_additions > zero:
        return outcome("required", reason="Schedule 763 ADJ reports additions to federal adjusted gross income on Line 3.", evidence=[additions_cite])

    us_ob_total = zero
    has_1 = election(context, "subtractions.us_obligations.holding_1.present", label="Did you have income from a U.S. obligation included in federal AGI?")
    if has_1:
        org_1 = choice(context, "subtractions.us_obligations.holding_1.issuing_organization", label="Holding 1: Issuing organization", options={"Export‑Import Bank of the United States (Export‑Import Bank of Washington)": "Export‑Import Bank of the United States (Export‑Import Bank of Washington)", "Farm Credit Bank": "Farm Credit Bank", "Federal Deposit Insurance Corporation": "Federal Deposit Insurance Corporation", "Federal Home Loan Bank": "Federal Home Loan Bank", "Federal Home Loan Mortgage Corporation (Freddie Mac)": "Federal Home Loan Mortgage Corporation (Freddie Mac)", "Federal Intermediate Credit Bank": "Federal Intermediate Credit Bank", "Federal Land Bank": "Federal Land Bank", "Federal National Mortgage Association (Fannie Mae)": "Federal National Mortgage Association (Fannie Mae)", "Federal Reserve Stock": "Federal Reserve Stock", "Government National Mortgage Association (Ginnie Mae)": "Government National Mortgage Association (Ginnie Mae)", "Governments of Guam, Puerto Rico and Virgin Islands": "Governments of Guam, Puerto Rico and Virgin Islands", "International Bank for Reconstruction and Development": "International Bank for Reconstruction and Development", "Inter‑American Development Bank": "Inter‑American Development Bank", "Resolution Trust Corporation": "Resolution Trust Corporation", "Student Loan Marketing Association (Sallie Mae)": "Student Loan Marketing Association (Sallie Mae)", "Tennessee Valley Authority": "Tennessee Valley Authority", "US Postal Service": "US Postal Service", "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)": "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)", "other_documented": "Other organization (documentation of exemption enclosed)"})
        amt_1 = fact(context, "subtractions.us_obligations.holding_1.income_amount", type="money", label="Holding 1: Income included in federal AGI") or zero
        if org_1 == "other_documented":
            us_ob_total = us_ob_total + amt_1
        elif org_1 is not None:
            st_1 = lookup(context, "va.schedule763adj.us_obligations_tax_status", keys=[org_1], type="text", column="va_tax_status")
            if st_1 == "Exempt":
                us_ob_total = us_ob_total + amt_1
        has_2 = election(context, "subtractions.us_obligations.holding_2.present", label="Do you have another U.S. obligation holding?")
        if has_2:
            org_2 = choice(context, "subtractions.us_obligations.holding_2.issuing_organization", label="Holding 2: Issuing organization", options={"Export‑Import Bank of the United States (Export‑Import Bank of Washington)": "Export‑Import Bank of the United States (Export‑Import Bank of Washington)", "Farm Credit Bank": "Farm Credit Bank", "Federal Deposit Insurance Corporation": "Federal Deposit Insurance Corporation", "Federal Home Loan Bank": "Federal Home Loan Bank", "Federal Home Loan Mortgage Corporation (Freddie Mac)": "Federal Home Loan Mortgage Corporation (Freddie Mac)", "Federal Intermediate Credit Bank": "Federal Intermediate Credit Bank", "Federal Land Bank": "Federal Land Bank", "Federal National Mortgage Association (Fannie Mae)": "Federal National Mortgage Association (Fannie Mae)", "Federal Reserve Stock": "Federal Reserve Stock", "Government National Mortgage Association (Ginnie Mae)": "Government National Mortgage Association (Ginnie Mae)", "Governments of Guam, Puerto Rico and Virgin Islands": "Governments of Guam, Puerto Rico and Virgin Islands", "International Bank for Reconstruction and Development": "International Bank for Reconstruction and Development", "Inter‑American Development Bank": "Inter‑American Development Bank", "Resolution Trust Corporation": "Resolution Trust Corporation", "Student Loan Marketing Association (Sallie Mae)": "Student Loan Marketing Association (Sallie Mae)", "Tennessee Valley Authority": "Tennessee Valley Authority", "US Postal Service": "US Postal Service", "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)": "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)", "other_documented": "Other organization (documentation of exemption enclosed)"})
            amt_2 = fact(context, "subtractions.us_obligations.holding_2.income_amount", type="money", label="Holding 2: Income included in federal AGI") or zero
            if org_2 == "other_documented":
                us_ob_total = us_ob_total + amt_2
            elif org_2 is not None:
                st_2 = lookup(context, "va.schedule763adj.us_obligations_tax_status", keys=[org_2], type="text", column="va_tax_status")
                if st_2 == "Exempt":
                    us_ob_total = us_ob_total + amt_2
            has_3 = election(context, "subtractions.us_obligations.holding_3.present", label="Do you have a third U.S. obligation holding?")
            if has_3:
                org_3 = choice(context, "subtractions.us_obligations.holding_3.issuing_organization", label="Holding 3: Issuing organization", options={"Export‑Import Bank of the United States (Export‑Import Bank of Washington)": "Export‑Import Bank of the United States (Export‑Import Bank of Washington)", "Farm Credit Bank": "Farm Credit Bank", "Federal Deposit Insurance Corporation": "Federal Deposit Insurance Corporation", "Federal Home Loan Bank": "Federal Home Loan Bank", "Federal Home Loan Mortgage Corporation (Freddie Mac)": "Federal Home Loan Mortgage Corporation (Freddie Mac)", "Federal Intermediate Credit Bank": "Federal Intermediate Credit Bank", "Federal Land Bank": "Federal Land Bank", "Federal National Mortgage Association (Fannie Mae)": "Federal National Mortgage Association (Fannie Mae)", "Federal Reserve Stock": "Federal Reserve Stock", "Government National Mortgage Association (Ginnie Mae)": "Government National Mortgage Association (Ginnie Mae)", "Governments of Guam, Puerto Rico and Virgin Islands": "Governments of Guam, Puerto Rico and Virgin Islands", "International Bank for Reconstruction and Development": "International Bank for Reconstruction and Development", "Inter‑American Development Bank": "Inter‑American Development Bank", "Resolution Trust Corporation": "Resolution Trust Corporation", "Student Loan Marketing Association (Sallie Mae)": "Student Loan Marketing Association (Sallie Mae)", "Tennessee Valley Authority": "Tennessee Valley Authority", "US Postal Service": "US Postal Service", "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)": "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)", "other_documented": "Other organization (documentation of exemption enclosed)"})
                amt_3 = fact(context, "subtractions.us_obligations.holding_3.income_amount", type="money", label="Holding 3: Income included in federal AGI") or zero
                if org_3 == "other_documented":
                    us_ob_total = us_ob_total + amt_3
                elif org_3 is not None:
                    st_3 = lookup(context, "va.schedule763adj.us_obligations_tax_status", keys=[org_3], type="text", column="va_tax_status")
                    if st_3 == "Exempt":
                        us_ob_total = us_ob_total + amt_3
                has_4 = election(context, "subtractions.us_obligations.holding_4.present", label="Do you have a fourth U.S. obligation holding?")
                if has_4:
                    org_4 = choice(context, "subtractions.us_obligations.holding_4.issuing_organization", label="Holding 4: Issuing organization", options={"Export‑Import Bank of the United States (Export‑Import Bank of Washington)": "Export‑Import Bank of the United States (Export‑Import Bank of Washington)", "Farm Credit Bank": "Farm Credit Bank", "Federal Deposit Insurance Corporation": "Federal Deposit Insurance Corporation", "Federal Home Loan Bank": "Federal Home Loan Bank", "Federal Home Loan Mortgage Corporation (Freddie Mac)": "Federal Home Loan Mortgage Corporation (Freddie Mac)", "Federal Intermediate Credit Bank": "Federal Intermediate Credit Bank", "Federal Land Bank": "Federal Land Bank", "Federal National Mortgage Association (Fannie Mae)": "Federal National Mortgage Association (Fannie Mae)", "Federal Reserve Stock": "Federal Reserve Stock", "Government National Mortgage Association (Ginnie Mae)": "Government National Mortgage Association (Ginnie Mae)", "Governments of Guam, Puerto Rico and Virgin Islands": "Governments of Guam, Puerto Rico and Virgin Islands", "International Bank for Reconstruction and Development": "International Bank for Reconstruction and Development", "Inter‑American Development Bank": "Inter‑American Development Bank", "Resolution Trust Corporation": "Resolution Trust Corporation", "Student Loan Marketing Association (Sallie Mae)": "Student Loan Marketing Association (Sallie Mae)", "Tennessee Valley Authority": "Tennessee Valley Authority", "US Postal Service": "US Postal Service", "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)": "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)", "other_documented": "Other organization (documentation of exemption enclosed)"})
                    amt_4 = fact(context, "subtractions.us_obligations.holding_4.income_amount", type="money", label="Holding 4: Income included in federal AGI") or zero
                    if org_4 == "other_documented":
                        us_ob_total = us_ob_total + amt_4
                    elif org_4 is not None:
                        st_4 = lookup(context, "va.schedule763adj.us_obligations_tax_status", keys=[org_4], type="text", column="va_tax_status")
                        if st_4 == "Exempt":
                            us_ob_total = us_ob_total + amt_4
                    has_5 = election(context, "subtractions.us_obligations.holding_5.present", label="Do you have a fifth U.S. obligation holding?")
                    if has_5:
                        org_5 = choice(context, "subtractions.us_obligations.holding_5.issuing_organization", label="Holding 5: Issuing organization", options={"Export‑Import Bank of the United States (Export‑Import Bank of Washington)": "Export‑Import Bank of the United States (Export‑Import Bank of Washington)", "Farm Credit Bank": "Farm Credit Bank", "Federal Deposit Insurance Corporation": "Federal Deposit Insurance Corporation", "Federal Home Loan Bank": "Federal Home Loan Bank", "Federal Home Loan Mortgage Corporation (Freddie Mac)": "Federal Home Loan Mortgage Corporation (Freddie Mac)", "Federal Intermediate Credit Bank": "Federal Intermediate Credit Bank", "Federal Land Bank": "Federal Land Bank", "Federal National Mortgage Association (Fannie Mae)": "Federal National Mortgage Association (Fannie Mae)", "Federal Reserve Stock": "Federal Reserve Stock", "Government National Mortgage Association (Ginnie Mae)": "Government National Mortgage Association (Ginnie Mae)", "Governments of Guam, Puerto Rico and Virgin Islands": "Governments of Guam, Puerto Rico and Virgin Islands", "International Bank for Reconstruction and Development": "International Bank for Reconstruction and Development", "Inter‑American Development Bank": "Inter‑American Development Bank", "Resolution Trust Corporation": "Resolution Trust Corporation", "Student Loan Marketing Association (Sallie Mae)": "Student Loan Marketing Association (Sallie Mae)", "Tennessee Valley Authority": "Tennessee Valley Authority", "US Postal Service": "US Postal Service", "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)": "US Treasury bills, notes, bonds & savings bonds (such as Series E, EE, H, HH, etc.)", "other_documented": "Other organization (documentation of exemption enclosed)"})
                        amt_5 = fact(context, "subtractions.us_obligations.holding_5.income_amount", type="money", label="Holding 5: Income included in federal AGI") or zero
                        if org_5 == "other_documented":
                            us_ob_total = us_ob_total + amt_5
                        elif org_5 is not None:
                            st_5 = lookup(context, "va.schedule763adj.us_obligations_tax_status", keys=[org_5], type="text", column="va_tax_status")
                            if st_5 == "Exempt":
                                us_ob_total = us_ob_total + amt_5

    sub_dis_tp = fact(context, "subtractions.federal_disability_income_wages_taxpayer", type="money", label="Federal disability income wages (Yourself)") or zero
    sub_dis_sp = fact(context, "subtractions.federal_disability_income_wages_spouse", type="money", label="Federal disability income wages (Spouse)") or zero
    sub_conf = fact(context, "subtractions.conformity_subtraction", type="money", label="Conformity subtraction") or zero
    sub_1 = fact(context, "subtractions.other_subtraction_amount.subtraction_1", type="money", label="Other subtraction amount 1") or zero
    sub_2 = fact(context, "subtractions.other_subtraction_amount.subtraction_2", type="money", label="Other subtraction amount 2") or zero
    sub_3 = fact(context, "subtractions.other_subtraction_amount.subtraction_3", type="money", label="Other subtraction amount 3") or zero
    adjs_subtractions = semantic_value(context, "schedule_adjs.subtractions.total", type="money", blank="zero")
    total_subtractions = us_ob_total + sub_dis_tp + sub_dis_sp + sub_conf + sub_1 + sub_2 + sub_3 + adjs_subtractions
    if total_subtractions > zero:
        return outcome("required", reason="Schedule 763 ADJ reports subtractions from federal adjusted gross income on Line 7.", evidence=[subtractions_cite])

    ded_1 = fact(context, "deductions.other_deduction_amount.deduction_1", type="money", label="Other deductions from Virginia adjusted gross income: Amount") or zero
    ded_2 = fact(context, "deductions.other_deduction_amount.deduction_2", type="money", label="Other deductions from Virginia adjusted gross income: Amount") or zero
    ded_3 = fact(context, "deductions.other_deduction_amount.deduction_3", type="money", label="Other deductions from Virginia adjusted gross income: Amount") or zero
    adjs_deductions = semantic_value(context, "schedule_adjs.deductions.total", type="money", blank="zero")
    adjs_deductions_is_loss = semantic_value(context, "schedule_adjs.deductions.total.is_loss", type="boolean")
    if adjs_deductions_is_loss:
        total_deductions = ded_1 + ded_2 + ded_3 - adjs_deductions
    else:
        total_deductions = ded_1 + ded_2 + ded_3 + adjs_deductions
    if total_deductions != zero or adjs_deductions_is_loss is True:
        return outcome("required", reason="Schedule 763 ADJ reports deductions from Virginia adjusted gross income on Line 9.", evidence=[deductions_cite])

    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money", blank="zero")
    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
    if form_763_tax > osc_credit:
        sub_code_1 = fact(context, "subtractions.other_subtraction_code.subtraction_1", type="text", label="Other subtraction code 1")
        sub_code_2 = fact(context, "subtractions.other_subtraction_code.subtraction_2", type="text", label="Other subtraction code 2")
        sub_code_3 = fact(context, "subtractions.other_subtraction_code.subtraction_3", type="text", label="Other subtraction code 3")
        sec2_total = semantic_value(context, "personal_exemptions_section_2_total", type="whole_number", blank="zero")
        age_tp = semantic_value(context, "nonresident_age_deduction_taxpayer", type="money", blank="zero")
        age_sp = semantic_value(context, "nonresident_age_deduction_spouse", type="money", blank="zero")
        is_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Claimed as a dependent on another taxpayer's return")
        disq_item = fact(context, "low_income_credit_disqualifying_item_claimed", type="boolean", label="Disqualifying subtraction, exemption, or age deduction claimed")

        disqualified = (
            sub_code_1 in ("28", "38", "39")
            or sub_code_2 in ("28", "38", "39")
            or sub_code_3 in ("28", "38", "39")
            or sec2_total > whole_number(0)
            or age_tp > zero
            or age_sp > zero
            or is_dep is True
            or disq_item is True
        )

        if not disqualified:
            filing_status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "single": "1 = Single",
                    "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
                    "married_filing_separately": "3 = Married, Filing Separate Return",
                    "married_spouse_no_income": "Married, spouse has no income from any source",
                },
            )
            fed_eic = fact(context, "federal_earned_income_credit_amount", type="money", label="Earned Income Credit on federal return Amount claimed") or zero
            has_eic = False
            if fed_eic > zero:
                if filing_status == "married_filing_separately":
                    your_earned = fact(context, "primary_federal_eic_qualifying_earned_income", type="money", label="Your qualifying earned income for federal EIC")
                    combined_earned = fact(context, "combined_federal_eic_qualifying_earned_income", type="money", label="Combined qualifying earned income for federal EIC")
                    if your_earned is not None and combined_earned is not None and your_earned > zero and combined_earned > zero:
                        has_eic = True
                else:
                    has_eic = True
            if has_eic:
                return outcome("required", reason="A Tax Credit for Low-Income Individuals or Virginia Earned Income Credit is claimed on Line 17.", evidence=[credit_cite])

            sec1_total = semantic_value(context, "personal_exemptions_section_1_total", type="whole_number", blank="zero")
            spouse_claiming_sep = False
            if filing_status == "married_filing_separately":
                spouse_claiming_sep = fact(context, "spouse_claiming_low_income_credit_separate_return", type="boolean", label="Spouse claiming Credit for Low-Income Individuals on a separate return") is True

            if sec1_total > whole_number(0) and not spouse_claiming_sep:
                tp_gi = fact(context, "low_income_credit.family_member.guideline_income.taxpayer", type="money", label="Family VAGI: Yourself - Guideline Income")
                sp_gi = fact(context, "low_income_credit.family_member.guideline_income.spouse", type="money", label="Family VAGI: Spouse - Guideline Income")
                d1_gi = fact(context, "low_income_credit.family_member.guideline_income.dependent_1", type="money", label="Family VAGI: Dependent 1 - Guideline Income")
                d2_gi = fact(context, "low_income_credit.family_member.guideline_income.dependent_2", type="money", label="Family VAGI: Dependent 2 - Guideline Income")
                extra_gi = fact(context, "low_income_credit.additional_family_members.guideline_income", type="money", label="Total Guideline Income of additional family members on enclosed schedule")
                extra_cnt = fact(context, "low_income_credit.additional_family_members.count", type="whole_number", label="Number of additional family exemptions on enclosed schedule")

                if tp_gi is not None:
                    line_10 = tp_gi + (sp_gi or zero) + (d1_gi or zero) + (d2_gi or zero) + (extra_gi or zero)
                    line_11 = whole_number(1)
                    if filing_status in ("married_filing_jointly", "married_filing_separately", "married_spouse_no_income") or sp_gi is not None:
                        line_11 = line_11 + whole_number(1)
                    if d1_gi is not None:
                        line_11 = line_11 + whole_number(1)
                    if d2_gi is not None:
                        line_11 = line_11 + whole_number(1)
                    if extra_cnt is not None and extra_cnt > whole_number(0):
                        line_11 = line_11 + extra_cnt
                    base_g = lookup(context, "va.schedule763adj.poverty_guidelines", keys=[line_11], type="money", column="poverty_guideline")
                    if base_g is not None:
                        guideline = base_g
                        if line_11 > whole_number(8):
                            extra_inc = lookup(context, "va.schedule763adj.poverty_guidelines", keys=[line_11], type="money", column="additional_exemption_increment")
                            if extra_inc is not None:
                                guideline = guideline + extra_inc * (line_11 - whole_number(8))
                        if line_10 <= guideline:
                            return outcome("required", reason="A Tax Credit for Low-Income Individuals or Virginia Earned Income Credit is claimed on Line 17.", evidence=[credit_cite])

    is_farmer = fact(context, "qualifying_farmer_fisherman_or_merchant_seaman", type="boolean", label="Qualifying farmer, fisherman or merchant seaman")
    if is_farmer:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax_balance_due", type="money", blank="zero")
    else:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax", type="money", blank="zero")
    penalty_amt = fact(context, "addition_to_tax_penalty_interest.penalty", type="money", label="Penalty") or zero
    interest_amt = fact(context, "addition_to_tax_penalty_interest.interest", type="money", label="Interest (accrued on the tax you owe)") or zero
    penalty_total = addition_to_tax_amt + penalty_amt + interest_amt

    if penalty_total > zero:
        return outcome("required", reason="An addition to tax, penalty, or interest is reported on Lines 18-20.", evidence=[penalty_cite])
    return outcome("not_applicable", reason="No additions, subtractions, deductions, low-income or earned income credit, or addition to tax, penalty, and interest are reported.", evidence=[additions_cite, subtractions_cite, deductions_cite, credit_cite, penalty_cite])
