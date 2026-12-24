@decision_rule(target="federal.form1040sr", kind="filing")
def form1040sr_filing_requirement(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly (even if only one had income)",
            "married_filing_separately": "Married filing separately (MFS)",
            "head_of_household": "Head of household (HOH)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse (QSS)",
        },
    )

    taxpayer_senior = fact(
        context,
        "taxpayer_born_before_cutoff",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )

    spouse_senior = False
    if status == "married_filing_jointly":
        spouse_senior = fact(
            context,
            "spouse_born_before_cutoff",
            type="boolean",
            label="Spouse: Was born before January 2, 1961",
        )

    if not taxpayer_senior and not spouse_senior:
        return outcome(
            "not_required",
            reason="Form 1040-SR is available only if born before January 2, 1961.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0019",
                    "Form 1040-SR is available to you if you were born before January 2, 1961.",
                )
            ],
        )

    chart_c_ev = instruction(
        "federal.source_documents.i1040gi.section_0018",
        "You must file a return if any of the conditions below apply for 2025.",
    )
    se_net_earnings = semantic_value(context, "total_net_earnings_from_self_employment", type="money", blank="zero")
    church_income = fact(context, "church_employee_income", type="money", label="Church employee income from Form W-2") or dollars(0)
    sched2_part1 = semantic_value(context, "total_tax_part_1", type="money", blank="zero")
    sched2_part2 = semantic_value(context, "total_other_taxes", type="money", blank="zero")
    hsa_dist = semantic_value(context, "hsa_net_distributions", type="money", blank="zero")
    if (
        se_net_earnings >= dollars(400)
        or church_income >= dollars(108.28)
        or sched2_part1 > dollars(0)
        or sched2_part2 > dollars(0)
        or hsa_dist > dollars(0)
    ):
        return outcome(
            "must_file",
            reason="You must file a return because a Chart C condition applies (self-employment earnings, church employee income, Schedule 2 tax, or HSA distribution).",
            evidence=[chart_c_ev],
        )

    has_chart_c = fact(
        context,
        "has_chart_c_obligation",
        type="boolean",
        label="Do any of the conditions in Chart C (Other Situations When You Must File) apply for 2025?",
    )
    if has_chart_c:
        return outcome(
            "must_file",
            reason="You must file a return because at least one condition in Chart C applies.",
            evidence=[chart_c_ev],
        )

    claimed_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Someone can claim: You as a dependent",
    )

    if claimed_dependent:
        unearned = (fact(
            context,
            "unearned_income",
            type="money",
            label="Taxpayer's unearned income",
        ) or dollars(0))
        earned = (fact(
            context,
            "earned_income",
            type="money",
            label="Taxpayer's earned income",
        ) or dollars(0))
        gross_fact = fact(
            context,
            "gross_income",
            type="money",
            label="Your gross income",
        )
        gross = max(gross_fact if gross_fact is not None else dollars(0), earned + unearned)
        taxpayer_blind = fact(
            context,
            "taxpayer_is_blind",
            type="boolean",
            label="You: Are blind",
        )

        is_married = (status == "married_filing_jointly" or status == "married_filing_separately")

        if is_married:
            spouse_itemizes = fact(
                context,
                "spouse_itemizes_on_separate_return_indicator",
                type="boolean",
                label="Spouse itemizes on a separate return",
            )
            senior_or_blind = taxpayer_senior or taxpayer_blind
            if senior_or_blind:
                chart_b_married_quote = instruction(
                    "federal.source_documents.i1040gi.section_0017",
                    "• Your unearned income was over $2,950 ($4,550 if 65 or older and blind).\n"
                    "• Your earned income was over $17,350 ($18,950 if 65 or older and blind).\n"
                    "• Your gross income was at least $5 and your spouse files a separate return and itemizes deductions.\n"
                    "• Your gross income was more than the larger of—\n"
                    "• $2,950 ($4,550 if 65 or older and blind), or\n"
                    "• Your earned income (up to $15,300) plus $2,050 ($3,650 if 65 or older and blind).",
                )
                if taxpayer_senior and taxpayer_blind:
                    unearned_limit = dollars(4550)
                    earned_limit = dollars(18950)
                    gross_base = dollars(4550)
                    earned_add = dollars(3650)
                else:
                    unearned_limit = dollars(2950)
                    earned_limit = dollars(17350)
                    gross_base = dollars(2950)
                    earned_add = dollars(2050)
                dep_quote = chart_b_married_quote
            else:
                chart_b_married_no_quote = instruction(
                    "federal.source_documents.i1040gi.section_0017",
                    "• Your unearned income was over $1,350.\n"
                    "• Your earned income was over $15,750.\n"
                    "• Your gross income was at least $5 and your spouse files a separate return and itemizes deductions.\n"
                    "• Your gross income was more than the larger of—\n"
                    "• $1,350, or\n"
                    "• Your earned income (up to $15,300) plus $450.",
                )
                unearned_limit = dollars(1350)
                earned_limit = dollars(15750)
                gross_base = dollars(1350)
                earned_add = dollars(450)
                dep_quote = chart_b_married_no_quote

            earned_capped = dollars(15300) if earned > dollars(15300) else earned
            earned_plus_add = earned_capped + earned_add
            larger_gross = earned_plus_add if earned_plus_add > gross_base else gross_base

            mfs_itemizes_condition = (status == "married_filing_separately" and spouse_itemizes and gross >= dollars(5))

            if unearned > unearned_limit or earned > earned_limit or mfs_itemizes_condition or gross > larger_gross:
                return outcome(
                    "must_file",
                    reason="You must file a return under Chart B for married dependents.",
                    evidence=[dep_quote],
                )
            else:
                return outcome(
                    "not_required",
                    reason="You are not required to file a return under Chart B for married dependents.",
                    evidence=[dep_quote],
                )
        else:
            senior_or_blind = taxpayer_senior or taxpayer_blind
            if senior_or_blind:
                chart_b_single_quote = instruction(
                    "federal.source_documents.i1040gi.section_0017",
                    "• Your unearned income was over $3,350 ($5,350 if 65 or older and blind).\n"
                    "• Your earned income was over $17,750 ($19,750 if 65 or older and blind).\n"
                    "• Your gross income was more than the larger of—\n"
                    "• $3,350 ($5,350 if 65 or older and blind), or\n"
                    "• Your earned income (up to $15,300) plus $2,450 ($4,450 if 65 or older and blind).",
                )
                if taxpayer_senior and taxpayer_blind:
                    unearned_limit = dollars(5350)
                    earned_limit = dollars(19750)
                    gross_base = dollars(5350)
                    earned_add = dollars(4450)
                else:
                    unearned_limit = dollars(3350)
                    earned_limit = dollars(17750)
                    gross_base = dollars(3350)
                    earned_add = dollars(2450)
                dep_quote = chart_b_single_quote
            else:
                chart_b_single_no_quote = instruction(
                    "federal.source_documents.i1040gi.section_0017",
                    "• Your unearned income was over $1,350.\n"
                    "• Your earned income was over $15,750.\n"
                    "• Your gross income was more than the larger of—\n"
                    "• $1,350, or\n"
                    "• Your earned income (up to $15,300) plus $450.",
                )
                unearned_limit = dollars(1350)
                earned_limit = dollars(15750)
                gross_base = dollars(1350)
                earned_add = dollars(450)
                dep_quote = chart_b_single_no_quote

            earned_capped = dollars(15300) if earned > dollars(15300) else earned
            earned_plus_add = earned_capped + earned_add
            larger_gross = earned_plus_add if earned_plus_add > gross_base else gross_base

            if unearned > unearned_limit or earned > earned_limit or gross > larger_gross:
                return outcome(
                    "must_file",
                    reason="You must file a return under Chart B for single dependents.",
                    evidence=[dep_quote],
                )
            else:
                return outcome(
                    "not_required",
                    reason="You are not required to file a return under Chart B for single dependents.",
                    evidence=[dep_quote],
                )

    gross = fact(
        context,
        "gross_income",
        type="money",
        label="Your gross income",
    )
    if gross is None:
        gross = semantic_value(context, "total_income", type="money")
    if gross is None:
        gross = semantic_value(context, "adjusted_gross_income", type="money")
    if gross is None:
        gross = dollars(0)

    if status == "single":
        chart_a_single_quote = instruction(
            "federal.source_documents.i1040gi.section_0016",
            "Single\tunder 65\t$15,750\n\t65 or older\t17,750",
        )
        threshold = dollars(17750) if taxpayer_senior else dollars(15750)
        rule_quote = chart_a_single_quote
    elif status == "head_of_household":
        chart_a_hoh_quote = instruction(
            "federal.source_documents.i1040gi.section_0016",
            "Head of household\tunder 65\t$23,625\n\t65 or older\t25,625",
        )
        threshold = dollars(25625) if taxpayer_senior else dollars(23625)
        rule_quote = chart_a_hoh_quote
    elif status == "qualifying_surviving_spouse":
        chart_a_qss_quote = instruction(
            "federal.source_documents.i1040gi.section_0016",
            "Qualifying surviving spouse\tunder 65\t$31,500\n\t65 or older\t33,100",
        )
        threshold = dollars(33100) if taxpayer_senior else dollars(31500)
        rule_quote = chart_a_qss_quote
    elif status == "married_filing_separately":
        chart_a_mfs_quote = instruction(
            "federal.source_documents.i1040gi.section_0016",
            "Married filing separately\tany age\t$5",
        )
        threshold = dollars(5)
        rule_quote = chart_a_mfs_quote
    else:
        lived_with_spouse = fact(
            context,
            "lived_with_spouse_at_end_of_year",
            type="boolean",
            label="Did you live with your spouse at the end of 2025 (or on the date your spouse died)?",
        )
        if not lived_with_spouse:
            chart_a_mfj_sep_quote = instruction(
                "federal.source_documents.i1040gi.section_0016",
                "***If you didn’t live with your spouse at the end of 2025 (or on the date your spouse died) and your gross income was at least $5, you must file a return regardless of your age.",
            )
            threshold = dollars(5)
            rule_quote = chart_a_mfj_sep_quote
        else:
            chart_a_mfj_quote = instruction(
                "federal.source_documents.i1040gi.section_0016",
                "Married filing jointly***\tunder 65 (both spouses)\t$31,500\n\t65 or older (one spouse)\t33,100\n\t65 or older (both spouses)\t34,700",
            )
            if taxpayer_senior and spouse_senior:
                threshold = dollars(34700)
            elif taxpayer_senior or spouse_senior:
                threshold = dollars(33100)
            else:
                threshold = dollars(31500)
            rule_quote = chart_a_mfj_quote

    if gross >= threshold:
        return outcome(
            "must_file",
            reason="Your gross income is at least the filing threshold in Chart A.",
            evidence=[rule_quote],
        )
    else:
        return outcome(
            "not_required",
            reason="Your gross income is less than the filing threshold in Chart A.",
            evidence=[rule_quote],
        )
