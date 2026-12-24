@decision_rule(target="ny.formit21059", kind="schedule")
def underpayment_of_estimated_tax(context):
    no_prior_year_tax = fact(
        context,
        "prior_year_no_tax_liability",
        type="boolean",
        label="Did you have no New York State, New York City, Yonkers, or MCTMT tax liability for the full 12-month preceding tax year?",
    )
    if no_prior_year_tax:
        return outcome(
            "not_applicable",
            reason="Taxpayer had no New York State tax liability for the preceding 12-month tax year.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105_9i_2025.section_0004",
                    "You will not have to pay a penalty or complete this form if you did not\nhave any tax liability for 2024, and the preceding tax year was a tax\nyear of 12 months and you were a New York State resident or you\nwere a nonresident who had New York source income or a part-year\nresident who had New York source income.",
                )
            ],
        )

    threshold_citation = instruction(
        "ny.source_documents.it2105_9i_2025.section_0004",
        "Line 15 – If this line is less than $300, you do not owe a penalty\nand do not need to complete Form IT-2105.9. If this line is $300 or\nmore and you are subject to more than one of the following taxes\n(New York State, New York City, Yonkers, or MCTMT), complete the\nfollowing worksheet to see if you may owe a penalty.",
    )
    prepaid_citation = instruction(
        "ny.source_documents.it2105_9i_2025.section_0004",
        "If the amount on line 14 is equal to or more than the amount on line\n17, you will not have to complete or submit Form IT-2105.9.",
    )
    required_citation = instruction(
        "ny.source_documents.it2105_9i_2025.section_0001",
        "Use Part 1 to see if you prepaid enough of your required annual tax\npayment. If you did not, use Part 2 or Part 3 to compute the penalty.",
    )

    line_1 = fact(
        context,
        "total_tax_before_withholding_and_estimated_tax_payments",
        type="money",
        label="Total tax from your 2025 return before withholding and estimated tax payments (caution: see instructions)",
    )
    if line_1 is None:
        it201_nys = semantic_value(context, "total_nys_taxes", type="money")
        it201_other = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_mctmt", type="money")
        if it201_nys is not None or it201_other is not None:
            line_1 = (
                semantic_value(context, "total_nys_taxes", type="money", blank="zero")
                + semantic_value(context, "total_nyc_yonkers_taxes_surcharges_mctmt", type="money", blank="zero")
            )
        else:
            it203_nys = semantic_value(context, "total_new_york_state_taxes", type="money")
            it203_other = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_and_mctmt", type="money")
            if it203_nys is not None or it203_other is not None:
                line_1 = (
                    semantic_value(context, "total_new_york_state_taxes", type="money", blank="zero")
                    + semantic_value(context, "total_nyc_yonkers_taxes_surcharges_and_mctmt", type="money", blank="zero")
                )

    if line_1 is None:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not meet conditions requiring Form IT-2105.9.",
            evidence=[prepaid_citation],
        )

    line_2 = semantic_value(context, "empire_state_child_credit", type="money", blank="zero")
    line_3_raw = fact(
        context,
        "nys_nyc_child_and_dependent_care_credit",
        type="money",
        label="NYS/NYC child and dependent care credit",
    )
    line_3 = line_3_raw if line_3_raw is not None else dollars(0)
    line_4 = semantic_value(context, "nys_earned_income_credit", type="money", blank="zero")
    line_5_raw = fact(
        context,
        "nys_noncustodial_parent_eic",
        type="money",
        label="NYS noncustodial parent EIC",
    )
    line_5 = line_5_raw if line_5_raw is not None else dollars(0)
    line_6 = semantic_value(context, "real_property_tax_credit", type="money", blank="zero")
    line_7_raw = fact(
        context,
        "college_tuition_credit",
        type="money",
        label="College tuition credit",
    )
    line_7 = line_7_raw if line_7_raw is not None else dollars(0)
    line_7a_raw = fact(
        context,
        "total_star_credit",
        type="money",
        label="Enter the total amount of STAR credit (see instructions)",
    )
    line_7a = line_7a_raw if line_7a_raw is not None else dollars(0)
    line_8_raw = fact(
        context,
        "nyc_school_tax_credit",
        type="money",
        label="NY City school tax credit (from Form IT-201, lines 69 and 69a, or Form IT-203, lines 60 and 60a)",
    )
    line_8 = line_8_raw if line_8_raw is not None else dollars(0)
    line_9_raw = fact(
        context,
        "nyc_earned_income_credit",
        type="money",
        label="NY City earned income credit (from Form IT-201, line 70)",
    )
    line_9 = line_9_raw if line_9_raw is not None else dollars(0)
    line_9a = semantic_value(context, "nyc_income_tax_elimination_credit", type="money", blank="zero")
    line_10_raw = fact(
        context,
        "other_refundable_credits",
        type="money",
        label="Other refundable credits (from Form IT-201, line 71; Form IT-203, line 61; or Form IT-205, line 33)",
    )
    line_10 = line_10_raw if line_10_raw is not None else dollars(0)

    line_11 = (
        line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_7a
        + line_8
        + line_9
        + line_9a
        + line_10
    )
    line_12 = line_1 - line_11
    line_13 = line_12 * 0.90

    withholding_raw = fact(
        context,
        "income_taxes_withheld",
        type="money",
        label="Income taxes withheld (from Form IT-201, lines 72, 73, and 74; Form IT-203, lines 62, 63, and 64; or Form IT-205, lines 34, 35, and 36)",
    )
    if withholding_raw is not None:
        withholding = withholding_raw
    else:
        nys_wh = fact(context, "total_nys_tax_withheld", type="money", label="Total New York State tax withheld")
        nyc_wh = fact(context, "total_nyc_tax_withheld", type="money", label="Total New York City tax withheld")
        it203_nys_wh = fact(context, "total_new_york_state_tax_withheld", type="money", label="Total New York State tax withheld")
        it203_nyc_wh = fact(context, "total_new_york_city_tax_withheld", type="money", label="Total New York City tax withheld")
        yonkers_wh = fact(context, "total_yonkers_tax_withheld", type="money", label="Total Yonkers tax withheld")
        withholding = (
            (nys_wh if nys_wh is not None else (it203_nys_wh if it203_nys_wh is not None else dollars(0)))
            + (nyc_wh if nyc_wh is not None else (it203_nyc_wh if it203_nyc_wh is not None else dollars(0)))
            + (yonkers_wh if yonkers_wh is not None else dollars(0))
        )

    line_15 = line_12 - withholding
    if line_15 < dollars(300):
        return outcome(
            "not_applicable",
            reason="Tax due after deducting tax withheld is less than $300.",
            evidence=[threshold_citation],
        )

    prior_year_tax = fact(
        context,
        "prior_year_tax",
        type="money",
        label="Enter your 2024 tax (caution: see instructions)",
    )
    if prior_year_tax is None:
        line_17 = line_13
    else:
        line_17 = min(line_13, prior_year_tax)

    if withholding >= line_17:
        return outcome(
            "not_applicable",
            reason="Amount of tax withheld is equal to or more than the required annual payment.",
            evidence=[prepaid_citation],
        )

    return outcome(
        "required",
        reason="Amount of tax withheld is less than the required annual payment, so Form IT-2105.9 must be completed and submitted.",
        evidence=[required_citation],
    )
