@decision_rule(target="va.form760c", kind="schedule")
def form760c_underpayment_of_estimated_tax(context):
    line1 = instruction("va.source_documents.2025_form_760c_instructions.section_0007", "Line 1 - Start with the tax liability reported on your income tax return.")
    threshold = instruction("va.source_documents.2025_form_760c_instructions.section_0002", "subtracting the Spouse Tax Adjustment and tax credits is $150 or less, or")
    farmer_rule = instruction("va.source_documents.2025_form_760c_instructions.section_0003", "If you meet BOTH of the following tests, do not file this form; you do not")
    farmer_test1 = instruction("va.source_documents.2025_form_760c_instructions.section_0003", "and/or being a merchant seaman is at least two-thirds of your annual")
    farmer_760f = instruction("va.source_documents.2025_form_760c_instructions.section_0003", "Test 2, use Form 760F, Underpayment of Estimated Tax by Farmers,")
    must_file = instruction("va.source_documents.2025_form_760c_instructions.section_0002", "any installment due date, you must file Form 760C. The form must be")
    less_than_four = instruction("va.source_documents.2025_form_760c_instructions.section_0002", "You must also file Form 760C if you\nwere liable to make payments for less than four installment periods during\nthe year (see the instructions for Line 5).")

    resident_tax = semantic_value(context, "net_amount_of_tax", type="money", blank="zero") or dollars(0)
    part_year_tax = semantic_value(context, "total_tax", type="money", blank="zero") or dollars(0)
    nonresident_tax = semantic_value(context, "nonresident_income_tax", type="money", blank="zero") or dollars(0)

    resident_low_income = semantic_value(context, "credit_for_low_income_individuals_or_earned_income_credit", type="money", blank="zero") or dollars(0)
    part_year_low_income = semantic_value(context, "credit_amount_low_income_or_eic", type="money", blank="zero") or dollars(0)
    nonresident_low_income = semantic_value(context, "low_income_credit.credit_amount", type="money", blank="zero") or dollars(0)

    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero") or dollars(0)
    cr_credit = semantic_value(context, "total_current_year_credits", type="money", blank="zero") or dollars(0)

    tax = resident_tax + part_year_tax + nonresident_tax
    credits = resident_low_income + part_year_low_income + nonresident_low_income + osc_credit + cr_credit
    liability = tax - credits
    if liability < dollars(0):
        liability = dollars(0)

    if liability <= dollars(150):
        return outcome("not_applicable", reason="Income tax liability after the Spouse Tax Adjustment and tax credits is $150 or less.", evidence=[line1, threshold])

    farmer = fact(context, "qualifying_farmer_fisherman_or_merchant_seaman", type="boolean", label="Qualifying farmer, fisherman or merchant seaman")
    if farmer:
        return outcome("not_applicable", reason="At least two-thirds of gross income is from self-employment as a farmer, fisherman, or merchant seaman. Either no addition to tax is owed, or Form 760F is used instead of Form 760C.", evidence=[farmer_rule, farmer_test1, farmer_760f])

    is_fiscal_year = fact(
        context,
        "fiscal_year_filer",
        type="boolean",
        label="and check here",
    )
    periods_liable = None
    if is_fiscal_year:
        periods_liable = fact(
            context,
            "fiscal_year_payments_required",
            type="whole_number",
            label="Number of payments required for fiscal year",
        )
    else:
        date_received = fact(
            context,
            "date_income_received",
            type="date",
            label="Date when income subject to estimated tax was first received in 2025",
        )
        if date_received is not None:
            periods_liable = lookup(
                context,
                "va.form760c.payments_required_table",
                keys=[date_received],
                type="whole_number",
                column="payments_required",
            )

    if periods_liable is not None and periods_liable < 4:
        return outcome("required", reason="Taxpayer was liable to make estimated tax payments for fewer than four installment periods, so Form 760C must be filed.", evidence=[line1, threshold, less_than_four])

    ninety_pct = liability * 0.9
    prior_year_tax = fact(
        context,
        "prior_year_income_tax_liability_after_spouse_tax_adjustment_and_tax_credits",
        type="money",
        label="2024 Income Tax Liability After Spouse Tax Adjustment and Tax Credits",
    )
    if prior_year_tax is not None:
        required_annual = min(ninety_pct, prior_year_tax)
    else:
        required_annual = ninety_pct

    w_a = fact(context, "income_tax_withheld.col_a", type="money", label="Enter the Income Tax Withheld for Each Installment Period")
    w_b = fact(context, "income_tax_withheld.col_b", type="money", label="Enter the Income Tax Withheld for Each Installment Period")
    w_c = fact(context, "income_tax_withheld.col_c", type="money", label="Enter the Income Tax Withheld for Each Installment Period")
    w_d = fact(context, "income_tax_withheld.col_d", type="money", label="Enter the Income Tax Withheld for Each Installment Period")
    c_a = fact(context, "prior_year_overpayment_credit.col_a", type="money", label="Enter the Overpayment Credit From Your 2024 Income Tax Return")
    c_b = fact(context, "prior_year_overpayment_credit.col_b", type="money", label="Enter the Overpayment Credit From Your 2024 Income Tax Return")
    c_c = fact(context, "prior_year_overpayment_credit.col_c", type="money", label="Enter the Overpayment Credit From Your 2024 Income Tax Return")
    c_d = fact(context, "prior_year_overpayment_credit.col_d", type="money", label="Enter the Overpayment Credit From Your 2024 Income Tax Return")
    t_a = fact(context, "timely_installment_payment.col_a", type="money", label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column")
    t_b = fact(context, "timely_installment_payment.col_b", type="money", label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column")
    t_c = fact(context, "timely_installment_payment.col_c", type="money", label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column")
    t_d = fact(context, "timely_installment_payment.col_d", type="money", label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column")

    has_period_entries = (
        w_a is not None
        or w_b is not None
        or w_c is not None
        or w_d is not None
        or c_a is not None
        or c_b is not None
        or c_c is not None
        or c_d is not None
        or t_a is not None
        or t_b is not None
        or t_c is not None
        or t_d is not None
    )

    if has_period_entries:
        installment_req = required_annual / 4
        pay_1 = (w_a or dollars(0)) + (c_a or dollars(0)) + (t_a or dollars(0))
        pay_2 = (w_b or dollars(0)) + (c_b or dollars(0)) + (t_b or dollars(0))
        pay_3 = (w_c or dollars(0)) + (c_c or dollars(0)) + (t_c or dollars(0))
        pay_4 = (w_d or dollars(0)) + (c_d or dollars(0)) + (t_d or dollars(0))

        under_1 = installment_req - pay_1
        carry_1 = max(dollars(0), pay_1 - installment_req)
        eff_2 = pay_2 + carry_1
        under_2 = installment_req - eff_2
        carry_2 = max(dollars(0), eff_2 - installment_req)
        eff_3 = pay_3 + carry_2
        under_3 = installment_req - eff_3
        carry_3 = max(dollars(0), eff_3 - installment_req)
        eff_4 = pay_4 + carry_3
        under_4 = installment_req - eff_4

        has_underpayment = under_1 > dollars(0) or under_2 > dollars(0) or under_3 > dollars(0) or under_4 > dollars(0)
    else:
        est_paid = fact(context, "estimated_tax_payments", type="money", label="Estimated tax payments for taxable year 2025 (from Form 760ES)") or dollars(0)
        if resident_tax > dollars(0):
            tp_w = fact(context, "taxpayer_virginia_withholding", type="money", label="Your Virginia income tax withheld") or dollars(0)
            sp_w = fact(context, "spouse_virginia_withholding", type="money", label="Spouse's Virginia income tax withheld") or dollars(0)
            prior_cr = fact(context, "prior_year_overpayment_applied_to_estimated_tax", type="money", label="2024 overpayment credited to 2025 estimated tax") or dollars(0)
            return_timely_payments = tp_w + sp_w + est_paid + prior_cr
        elif part_year_tax > dollars(0):
            tp_w = fact(context, "virginia_tax_withheld.primary_taxpayer", type="money", label="Your Virginia income tax withheld") or dollars(0)
            sp_w = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld") or dollars(0)
            prior_cr = fact(context, "prior_year_overpayment_credited", type="money", label="2024 overpayment credited to 2025 estimated tax") or dollars(0)
            return_timely_payments = tp_w + sp_w + est_paid + prior_cr
        else:
            tp_w = fact(context, "taxpayer_virginia_tax_withheld", type="money", label="Your Virginia income tax withheld") or dollars(0)
            sp_w = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld") or dollars(0)
            prior_cr = fact(context, "prior_year_overpayment_credited_to_estimated_tax", type="money", label="2024 overpayment credited to 2025 estimated tax") or dollars(0)
            return_timely_payments = tp_w + sp_w + est_paid + prior_cr
        has_underpayment = return_timely_payments < required_annual

    if has_underpayment:
        return outcome("required", reason="Tax was underpaid as of at least one installment due date, so Form 760C must be filed.", evidence=[line1, threshold, must_file])

    return outcome("not_applicable", reason="No installment period was underpaid and estimated tax liability was not limited to fewer than four installment periods.", evidence=[line1, threshold, must_file, less_than_four])
