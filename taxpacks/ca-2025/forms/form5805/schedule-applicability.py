@decision_rule(target="ca.form5805", kind="schedule")
def form5805_applicability(context):
    is_farmer_or_fisherman = fact(context, "is_farmer_or_fisherman", type="boolean", label="Is at least two-thirds of your 2024 or 2025 gross income from farming or fishing?")
    if is_farmer_or_fisherman:
        farmer_cite = instruction("ca.source_documents.2025_5805_instructions.section_0008", "at least two-thirds (2/3) of your annual gross income for 2024 or 2025 is")
        form_5805f_cite = instruction("ca.source_documents.2025_5805_instructions.section_0008", "Use form FTB 5805F, Underpayment")
        return outcome("not_applicable", reason="Qualifying farmers and fishermen use form FTB 5805F instead of form FTB 5805.", evidence=[farmer_cite, form_5805f_cite])

    form_type = choice(context, "ca.form5805.return_form_type", label="Which 2025 California return are you filing?", options={"form_540": "Form 540", "form_540nr": "Form 540NR", "form_541": "Form 541"})
    part_i_required = instruction("ca.source_documents.2025_5805_instructions.section_0003", 'Important: If you answer "Yes" to any of the questions in Part I')

    if form_type == "form_541":
        death = choice(context, "ca.form5805.date_of_death_less_than_two_years", label="For estates and trusts: Was the date of death less than two years from the end of the taxable year?", options={"no": "No", "yes": "Yes"})
        if death == "yes":
            return outcome("required", reason="Estate/trust with date of death less than two years before year end (Part I, Question 4 answered Yes).", evidence=[part_i_required, instruction("ca.source_documents.2025_5805_instructions.section_0006", "complete Part I only and attach form FTB 5805 to the back of your tax return.")])

    is_mfs = False
    if form_type == "form_540nr":
        fs = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP", "single": "Single"})
        is_mfs = fs == "married_filing_separately"
    elif form_type == "form_540":
        fs = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP", "single": "Single"})
        is_mfs = fs == "married_filing_separately"

    elective = instruction("ca.source_documents.2025_5805_instructions.section_0003", "Generally, you do not have to complete this form.")
    threshold_cite = instruction("ca.source_documents.2025_5805_instructions.section_0001", "at least $500 ($250 if married/registered domestic")
    if is_mfs:
        threshold = dollars(250)
    else:
        threshold = dollars(500)

    if form_type == "form_540":
        l48 = semantic_value(context, "tax_less_credits", type="money", blank="zero")
        l34 = semantic_value(context, "additional_tax", type="money", blank="zero")
        l61 = semantic_value(context, "form540.alternative_minimum_tax", type="money", blank="zero")
        l62 = semantic_value(context, "behavioral_health_services_tax", type="money", blank="zero")
        l63 = semantic_value(context, "other_taxes_and_credit_recapture", type="money", blank="zero")
        if l63 > dollars(0):
            irc_453a = fact(context, "ca.form5805.irc_section_453a_interest", type="money", label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73")
            interest = irc_453a if irc_453a is not None else dollars(0)
        else:
            interest = dollars(0)
        line1 = max(dollars(0), l48 - l34) + l61 + l62 + interest
        w71 = fact(context, "ca_income_tax_withheld", type="money", label="California income tax withheld (Form 540, line 71)")
        w73 = fact(context, "withholding_form_592b_or_593", type="money", label="Withholding from Form 592-B and/or Form 593 (Form 540, line 73)")
        line3 = (w71 if w71 is not None else dollars(0)) + (w73 if w73 is not None else dollars(0))
        ca_agi_2025 = semantic_value(context, "ca_adjusted_gross_income", type="money")
        est_raw = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
        est_paid = est_raw if est_raw is not None else dollars(0)
    elif form_type == "form_540nr":
        l63 = semantic_value(context, "ca.form540nr.tax_after_credits", type="money", blank="zero")
        l41 = semantic_value(context, "ca.form540nr.other_taxes", type="money", blank="zero")
        l71 = semantic_value(context, "ca.form540nr.alternative_minimum_tax", type="money", blank="zero")
        l72 = semantic_value(context, "ca.form540nr.behavioral_health_services_tax", type="money", blank="zero")
        l73 = semantic_value(context, "ca.form540nr.other_taxes_and_credit_recapture", type="money", blank="zero")
        if l73 > dollars(0):
            irc_453a = fact(context, "ca.form5805.irc_section_453a_interest", type="money", label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73")
            interest = irc_453a if irc_453a is not None else dollars(0)
        else:
            interest = dollars(0)
        line1 = max(dollars(0), l63 - l41) + l71 + l72 + interest
        w81 = fact(context, "ca.form540nr.ca_income_tax_withheld", type="money", label="California income tax withheld (Form 540NR, line 81)")
        w83 = fact(context, "ca.form540nr.withholding_form_592b_593", type="money", label="Withholding from Form 592-B and/or Form 593 (Form 540NR, line 83)")
        line3 = (w81 if w81 is not None else dollars(0)) + (w83 if w83 is not None else dollars(0))
        ca_agi_2025 = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
        est_raw = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
        est_paid = est_raw if est_raw is not None else dollars(0)
    elif form_type == "form_541":
        l28 = fact(context, "ca.form5805.form_541_line_28_tax", type="money", label="2025 Form 541, line 28 tax liability")
        if l28 is None:
            return outcome("not_applicable", reason="Tax less withholding (line 4) is below the threshold; no penalty is owed.", evidence=[threshold_cite, elective])
        l21b = fact(context, "ca.form5805.form_541_line_21b_excluded_tax", type="money", label="2025 Form 541, line 21b tax on lump-sum and accumulation distributions")
        line1 = max(dollars(0), l28 - (l21b if l21b is not None else dollars(0)))
        w29 = fact(context, "ca.form5805.form_541_line_29_withholding", type="money", label="California income tax withheld (Form 541, line 29)")
        w31 = fact(context, "ca.form5805.form_541_line_31_withholding", type="money", label="Withholding from Form 592-B and/or Form 593 (Form 541, line 31)")
        line3 = (w29 if w29 is not None else dollars(0)) + (w31 if w31 is not None else dollars(0))
        ca_agi_2025 = fact(context, "ca.form541.california_agi", type="money", label="2025 Form 541 California adjusted gross income (AGI)")
        est_raw = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
        est_paid = est_raw if est_raw is not None else dollars(0)
    else:
        return outcome("not_applicable", reason="California return form type is not specified; no penalty is owed.", evidence=[threshold_cite, elective])

    line4 = line1 - line3
    if line4 < threshold:
        return outcome("not_applicable", reason="Tax less withholding (line 4) is below the threshold; no penalty is owed.", evidence=[threshold_cite, elective])

    filed_full_year_2024 = fact(context, "ca.form5805.filed_full_year_2024_return", type="boolean", label="Filed a 2024 California tax return for a full 12-month taxable year")
    prior_year_tax = fact(context, "ca.form5805.prior_year_2024_tax_liability", type="money", label="2024 California tax liability from 2024 Form 540, Form 540NR, or Form 541")
    if prior_year_tax is not None:
        prior_year_cite = instruction("ca.source_documents.2025_5805_instructions.section_0001", "was less than $500 ($250 for married/RDP ﬁling separately) you are not subject to the underpayment of estimated tax")
        if filed_full_year_2024 and prior_year_tax <= dollars(0):
            side_1_important_cite = instruction("ca.source_documents.2025_5805_instructions.section_0007", 'listed in the box labeled "Important" on Side 1 of form FTB 5805.')
            return outcome("not_applicable", reason="2024 return covered a full 12 months with no tax liability; no penalty is owed.", evidence=[side_1_important_cite, prior_year_cite, elective])
        if prior_year_tax < threshold:
            return outcome("not_applicable", reason="2024 tax liability was below the threshold; no penalty is owed.", evidence=[prior_year_cite, elective])

        prior_year_withholding = fact(context, "ca.form5805.prior_year_2024_withholding_and_credits", type="money", label="2024 California withholding and refundable credits (excluding estimated tax payments)")
        if prior_year_withholding is None:
            prior_year_withholding = dollars(0)
        if prior_year_tax - prior_year_withholding < threshold:
            return outcome("not_applicable", reason="2024 tax liability less withholding and credits was below the threshold; no penalty is owed.", evidence=[prior_year_cite, elective])

    waiver = choice(context, "ca.form5805.penalty_waiver_requested", label="Are you requesting a waiver of the penalty?", options={"no": "No", "yes": "Yes"})
    if waiver == "yes":
        return outcome("required", reason="Penalty waiver requested (Part I, Question 1 answered Yes).", evidence=[part_i_required, instruction("ca.source_documents.2025_5805_instructions.section_0004", 'Check the "Yes" box on form FTB 5805, Part I, Question 1')])

    annualized = choice(context, "ca.form5805.annualized_income_installment_method_used", label="Did you use the annualized income installment method?", options={"no": "No", "yes": "Yes"})
    if annualized == "yes":
        return outcome("required", reason="Annualized income installment method used (Part I, Question 2 answered Yes).", evidence=[part_i_required, instruction("ca.source_documents.2025_5805_instructions.section_0005", "you must complete form FTB 5805, including Side 3 and Side 4.")])

    uneven = choice(context, "ca.form5805.withholding_not_equal_installments", label="Was your California withholding not withheld in equal installments and can you show the actual amounts and dates withheld?", options={"na": "N/A", "no": "No", "yes": "Yes"})
    if uneven == "yes":
        return outcome("required", reason="Uneven withholding shown (Part I, Question 3 answered Yes).", evidence=[part_i_required, instruction("ca.source_documents.2025_5805_instructions.section_0020", 'But if you answer "Yes" for any question on')])

    line2 = round_dollars(line1 * 0.90)
    high_agi_threshold = dollars(500000) if is_mfs else dollars(1000000)
    if ca_agi_2025 is not None and ca_agi_2025 >= high_agi_threshold:
        line6 = line2
    elif filed_full_year_2024 and prior_year_tax is not None:
        ca_agi_2024 = fact(context, "prior_year_2024_california_agi", type="money", label="2024 California adjusted gross income (AGI)")
        agi_2024_threshold = dollars(75000) if is_mfs else dollars(150000)
        if ca_agi_2024 is not None and ca_agi_2024 > agi_2024_threshold:
            line5 = round_dollars(prior_year_tax * 1.10)
        else:
            line5 = prior_year_tax
        line6 = min(line2, line5)
    else:
        line6 = line2

    made_late_payment = fact(context, "ca.form5805.estimated_tax_payment_made_late", type="boolean", label="Made any 2025 estimated tax payment late")
    use_regular_method = made_late_payment is True
    if not use_regular_method:
        if form_type == "form_540nr":
            fy_end_dec = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
        else:
            fy_end_dec = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
        if fy_end_dec is not None and fy_end_dec.strip() != "":
            use_regular_method = True
    if not use_regular_method and est_paid > dollars(0):
        in_req_inst_dec = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were your 2025 estimated tax payments made in four timely installments matching 30% / 40% / 0% / 30%?",
        )
        if in_req_inst_dec is False:
            use_regular_method = True
        else:
            p1_chk = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_1", type="money", label="Estimated tax paid by 4/15/25 (including 2024 overpayment applied)")
            p2_chk = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_2", type="money", label="Estimated tax paid after 4/15/25 and by 6/15/25")
            p4_chk = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_4", type="money", label="Estimated tax paid after 9/15/25 and by 1/15/26 (including tax paid with return filed before 2/1/26)")
            if p4_chk is not None and p4_chk > dollars(0) and (p1_chk is None or p1_chk == dollars(0)) and (p2_chk is None or p2_chk == dollars(0)):
                use_regular_method = True
    if use_regular_method:
        regular_method_cite = instruction("ca.source_documents.2025_5805_instructions.section_0014", "You made any estimated tax payment late.")
        no_regular_penalty_cite = instruction("ca.source_documents.2025_5805_instructions.section_0020", "If line 8 is zero for all payment periods, you do not owe a penalty.")
        req_a = round_dollars(line6 * 0.30)
        req_b = round_dollars(line6 * 0.40)
        req_c = dollars(0)
        req_d = round_dollars(line6 * 0.30)
        wh_a = round_dollars(line3 * 0.30)
        wh_b = round_dollars(line3 * 0.40)
        wh_c = dollars(0)
        wh_d = round_dollars(line3 * 0.30)
        est_a = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_1", type="money", label="Estimated tax paid by 4/15/25 (including 2024 overpayment applied)")
        est_b = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_2", type="money", label="Estimated tax paid after 4/15/25 and by 6/15/25")
        est_c = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_3", type="money", label="Estimated tax paid after 6/15/25 and by 9/15/25")
        est_d = fact(context, "ca.form5805.worksheet_ii.estimated_tax_paid.period_4", type="money", label="Estimated tax paid after 9/15/25 and by 1/15/26 (including tax paid with return filed before 2/1/26)")
        paid_a = wh_a + (est_a if est_a is not None else dollars(0))
        paid_b = wh_b + (est_b if est_b is not None else dollars(0))
        paid_c = wh_c + (est_c if est_c is not None else dollars(0))
        paid_d = wh_d + (est_d if est_d is not None else dollars(0))
        if req_a >= paid_a:
            l8_a = req_a - paid_a
            l9_a = dollars(0)
        else:
            l8_a = dollars(0)
            l9_a = paid_a - req_a
        l4_b = paid_b + l9_a
        l5_b = l8_a
        l6_b = max(dollars(0), l4_b - l5_b)
        l7_b = (l5_b - l4_b) if l6_b == dollars(0) else dollars(0)
        if req_b >= l6_b:
            l8_b = req_b - l6_b
            l9_b = dollars(0)
        else:
            l8_b = dollars(0)
            l9_b = l6_b - req_b
        l4_c = paid_c + l9_b
        l5_c = l7_b + l8_b
        l6_c = max(dollars(0), l4_c - l5_c)
        l7_c = (l5_c - l4_c) if l6_c == dollars(0) else dollars(0)
        if req_c >= l6_c:
            l8_c = req_c - l6_c
            l9_c = dollars(0)
        else:
            l8_c = dollars(0)
            l9_c = l6_c - req_c
        l4_d = paid_d + l9_c
        l5_d = l7_c + l8_c
        l6_d = max(dollars(0), l4_d - l5_d)
        l8_d = (req_d - l6_d) if req_d >= l6_d else dollars(0)
        if l8_a <= dollars(0) and l8_b <= dollars(0) and l8_c <= dollars(0) and l8_d <= dollars(0):
            return outcome("not_applicable", reason="Regular-method underpayment is zero for all payment periods; no penalty is owed.", evidence=[regular_method_cite, no_regular_penalty_cite, elective])
        underpayment_cite = instruction("ca.source_documents.2025_5805_instructions.section_0021", "Figure the penalty by applying the appropriate rate against each underpayment shown on line 8.")
    else:
        line10_cite = instruction("ca.source_documents.2025_5805_instructions.section_0014", "If you can use the short method, complete Part II, line 1 through line 10")
        line9 = line3 + est_paid
        line10 = line6 - line9
        if line10 <= dollars(0):
            return outcome("not_applicable", reason="Total underpayment on line 10 is zero or less; no penalty is owed.", evidence=[line10_cite, elective])
        underpayment_cite = line10_cite

    wants = election(context, "ca.form5805.elect_to_file", label="Do you want to complete and attach form FTB 5805 to figure your underpayment penalty yourself?")
    if wants:
        return outcome("optional", reason="An underpayment remains and you elected to figure the penalty on form FTB 5805.", evidence=[elective, underpayment_cite])
    return outcome("not_applicable", reason="Not required and you chose not to file; the FTB will figure any penalty and bill you.", evidence=[elective])
