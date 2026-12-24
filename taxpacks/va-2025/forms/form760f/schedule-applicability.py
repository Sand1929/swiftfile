@decision_rule(target="va.form760f", kind="schedule")
def form_760f_farmer_fisherman_seaman_addition_to_tax(context):
    threshold_cite = instruction("va.source_documents.2025_form_760f.section_0002", "If your Virginia adjusted gross income (VAGI) is below the filing")
    threshold_cite_2 = instruction("va.source_documents.2025_form_760f.section_0002", "threshold, you are not required to complete this form because you")
    liability_cite = instruction("va.source_documents.2025_form_760f.section_0006", "on Line 3 is $150 or less.")
    liability_cite_2 = instruction("va.source_documents.2025_form_760f.section_0002", "If your Virginia income tax liability is $150 or less after subtracting")
    test1_cite = instruction("va.source_documents.2025_form_760f.section_0002", "If you do not meet Test 1, use Form 760C.")
    both_tests_cite = instruction("va.source_documents.2025_form_760f.section_0002", "If you meet both of the following tests, do not file this form because")
    test2_cite = instruction("va.source_documents.2025_form_760f.section_0002", "and paid the entire tax due by March 1, 2026.")
    required_cite = instruction("va.source_documents.2025_form_760f.section_0002", "If not, you may owe an addition to tax computed")

    meets_test_1 = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
    )
    if not meets_test_1:
        return outcome(
            "not_applicable",
            reason="Self-employment farming, fishing, or merchant seaman income is less than two-thirds of gross income; use Form 760C instead.",
            evidence=[test1_cite],
        )

    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
    cr_credits = semantic_value(context, "total_current_year_credits", type="money", blank="zero")
    net_tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    total_tax_760py = semantic_value(context, "total_tax", type="money")
    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")

    liability = None
    if net_tax_760 is not None:
        low_income = semantic_value(
            context,
            "credit_for_low_income_individuals_or_earned_income_credit",
            type="money",
            blank="zero",
        )
        liability = max(dollars(0), net_tax_760 - (low_income + osc_credit + cr_credits))
    elif total_tax_760py is not None:
        low_income = semantic_value(
            context,
            "credit_amount_low_income_or_eic",
            type="money",
            blank="zero",
        )
        liability = max(dollars(0), total_tax_760py - (low_income + osc_credit + cr_credits))
    elif tax_763 is not None:
        low_income = semantic_value(
            context,
            "low_income_credit.credit_amount",
            type="money",
            blank="zero",
        )
        liability = max(dollars(0), tax_763 - (low_income + osc_credit + cr_credits))
    else:
        tax_770 = fact(
            context,
            "form_770_line_4_tax",
            type="money",
            label="Form 770, Line 4 tax",
        )
        if tax_770 is not None:
            credits_770 = fact(
                context,
                "form_770_line_5_credits",
                type="money",
                label="Form 770, Line 5 credits",
            )
            if credits_770 is None:
                credits_770 = dollars(0)
            liability = max(dollars(0), tax_770 - credits_770)

    if liability is not None:
        if liability <= dollars(150):
            return outcome(
                "not_applicable",
                reason="Line 3 income tax liability after credits is $150 or less; no addition to tax is owed.",
                evidence=[liability_cite, liability_cite_2],
            )

    res_vagi = semantic_value(context, "virginia_adjusted_gross_income", type="money")
    res_vagi_is_loss = semantic_value(context, "virginia_adjusted_gross_income_is_loss", type="boolean")
    py_vagi = semantic_value(context, "part_year_virginia_adjusted_gross_income", type="money")
    spouse_py_vagi = semantic_value(context, "spouse_virginia_adjusted_gross_income", type="money")
    nr_vagi = semantic_value(context, "nonresident_virginia_adjusted_gross_income", type="money")

    if res_vagi_is_loss is True:
        return outcome(
            "not_applicable",
            reason="VAGI is a loss and therefore below the filing threshold, so no return or Form 760F is required.",
            evidence=[threshold_cite, threshold_cite_2],
        )

    vagi = None
    threshold_key = None
    needs_threshold_test = False

    if res_vagi is not None:
        vagi = res_vagi
        needs_threshold_test = True
    elif py_vagi is not None:
        needs_threshold_test = True
        if spouse_py_vagi is not None and spouse_py_vagi != dollars(0):
            vagi = py_vagi + spouse_py_vagi
            threshold_key = "married_filing_joint"
        else:
            vagi = py_vagi
    elif spouse_py_vagi is not None:
        vagi = spouse_py_vagi
        threshold_key = "married_filing_joint"
        needs_threshold_test = True
    elif nr_vagi is not None:
        vagi = nr_vagi
        needs_threshold_test = True
    else:
        is_form_770 = fact(
            context,
            "is_estate_or_trust_filing_form_770",
            type="boolean",
            label="Are you filing Form 770 for an estate or trust?",
        )
        if not is_form_770:
            vagi = fact(
                context,
                "form_760f_virginia_adjusted_gross_income",
                type="money",
                label="Virginia adjusted gross income (VAGI) for the taxable year",
            )
            needs_threshold_test = True

    if needs_threshold_test:
        if threshold_key is None:
            filing_status = choice(
                context,
                "filing_status",
                label="Virginia filing status",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married, filing joint return",
                    "married_filing_separately": "Married, filing separate return",
                    "married_filing_combined": "Married, filing separately on this combined return (Form 760PY Filing Status 4)",
                    "married_spouse_no_income": "Married, spouse has no income from any source (Form 763)",
                },
            )
            if (
                filing_status == "married_filing_jointly"
                or filing_status == "married_filing_combined"
                or filing_status == "married_filing_joint"
                or filing_status == "joint"
                or filing_status == "2"
                or filing_status == "4"
            ):
                threshold_key = "married_filing_joint"
            elif (
                filing_status == "married_filing_separately"
                or filing_status == "married_spouse_no_income"
                or filing_status == "married_filing_separate"
                or filing_status == "3"
            ):
                threshold_key = "married_filing_separate"
            else:
                threshold_key = "single"

        threshold = lookup(
            context,
            "va.form760f.filing_thresholds",
            keys=[threshold_key],
            type="money",
            column="vagi_threshold",
        )
        if threshold is not None and vagi is not None:
            if vagi < threshold:
                return outcome(
                    "not_applicable",
                    reason="VAGI is below the filing threshold for your filing status, so no return or Form 760F is required.",
                    evidence=[threshold_cite, threshold_cite_2],
                )

    meets_test_2 = fact(
        context,
        "filed_and_paid_entire_tax_by_march_1_2026",
        type="boolean",
        label="Did you file your Form 760, 760PY, 763, or 770 and pay the entire tax due by March 1, 2026?",
    )
    if meets_test_2:
        return outcome(
            "not_applicable",
            reason="You meet both Test 1 and Test 2, so you do not owe an addition to tax and should not file Form 760F.",
            evidence=[both_tests_cite, test2_cite],
        )

    # M1: Check if timely withholding/estimated payments already cover 66 2/3% of current tax
    # (or 100% of prior-year tax) with no exception claimed -> no underpayment, Form 760F not needed.
    if liability is not None and liability > dollars(150):
        pay_d = fact(
            context,
            "tax_withheld_and_estimated_payments.dollars",
            type="money",
            label="Virginia tax withheld and estimated tax paid by January 15, 2026 (dollars)",
        )
        if pay_d is not None:
            pay_c = fact(
                context,
                "tax_withheld_and_estimated_payments.cents",
                type="whole_number",
                label="Virginia tax withheld and estimated tax paid by January 15, 2026 (cents)",
            ) or 0
            timely_paid = pay_d + cents(pay_c)
            req_2_3 = round_cents(liability * 2 / 3)
            prior_d = fact(
                context,
                "prior_year_tax_liability_after_credits.dollars",
                type="money",
                label="2024 Virginia income tax liability after credits (dollars)",
            )
            if prior_d is not None:
                prior_c = fact(
                    context,
                    "prior_year_tax_liability_after_credits.cents",
                    type="whole_number",
                    label="2024 Virginia income tax liability after credits (cents)",
                ) or 0
                req_amt = min(req_2_3, prior_d + cents(prior_c))
            else:
                req_amt = req_2_3
            if timely_paid >= req_amt:
                return outcome(
                    "not_applicable",
                    reason="Timely withholding and estimated payments cover the required installment; there is no underpayment and Form 760F is not required.",
                    evidence=[required_cite],
                )

    return outcome(
        "required",
        reason="Qualifying farmer, fisherman, or merchant seaman who did not file and pay in full by March 1, 2026; complete Form 760F to determine any addition to tax.",
        evidence=[required_cite, both_tests_cite, test2_cite],
    )
