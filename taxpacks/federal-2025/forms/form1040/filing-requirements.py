@decision_rule(target="federal.form1040", kind="filing")
def form1040_filing_requirement(context):
    chart_c_quote = instruction(
        "federal.source_documents.i1040gi.section_0016",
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
            reason="Taxpayer meets a Chart C filing requirement (self-employment earnings, church employee income, Schedule 2 tax, or HSA distribution).",
            evidence=[chart_c_quote],
        )

    has_chart_c_obligation = fact(
        context,
        "has_chart_c_obligation",
        type="boolean",
        label="Do any of the conditions in Chart C (Other Situations When You Must File) apply for 2025?",
    )
    if has_chart_c_obligation:
        return outcome(
            "must_file",
            reason="Taxpayer meets at least one condition in Chart C (Other Situations When You Must File).",
            evidence=[chart_c_quote],
        )

    is_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Someone can claim: You as a dependent",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    taxpayer_65_or_older = fact(
        context,
        "taxpayer_born_before_january_2_1961_indicator",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )

    if is_dependent:
        taxpayer_blind = fact(
            context,
            "taxpayer_is_blind",
            type="boolean",
            label="You: Are blind",
        )
        unearned_income = fact(
            context,
            "unearned_income",
            type="money",
            label="Taxpayer's unearned income",
        )
        earned_income = fact(
            context,
            "earned_income",
            type="money",
            label="Taxpayer's earned income",
        )
        if unearned_income is None:
            unearned_income = dollars(0)
        if earned_income is None:
            earned_income = dollars(0)
        gross_income = earned_income + unearned_income

        is_married_dependent = (
            status == "married_filing_jointly"
            or status == "married_filing_separately"
        )
        is_65_or_blind = taxpayer_65_or_older or taxpayer_blind
        is_65_and_blind = taxpayer_65_or_older and taxpayer_blind

        if not is_married_dependent:
            if not is_65_or_blind:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0015",
                    "• Your unearned income was over $1,350.\n• Your earned income was over $15,750.\n• Your gross income was more than the larger of—\n• $1,350, or\n• Your earned income (up to $15,300) plus $450.",
                )
                if earned_income > dollars(15300):
                    earned_limited = dollars(15300)
                else:
                    earned_limited = earned_income
                calc_gross = earned_limited + dollars(450)
                if dollars(1350) > calc_gross:
                    gross_limit = dollars(1350)
                else:
                    gross_limit = calc_gross

                if (
                    unearned_income > dollars(1350)
                    or earned_income > dollars(15750)
                    or gross_income > gross_limit
                ):
                    return outcome(
                        "must_file",
                        reason="Single dependent meets filing requirements under Chart B.",
                        evidence=[limits],
                    )
                else:
                    return outcome(
                        "not_required",
                        reason="Single dependent is not required to file under Chart B.",
                        evidence=[limits],
                    )
            else:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0015",
                    "• Your unearned income was over $3,350 ($5,350 if 65 or older and blind).\n• Your earned income was over $17,750 ($19,750 if 65 or older and blind).\n• Your gross income was more than the larger of—\n• $3,350 ($5,350 if 65 or older and blind), or\n• Your earned income (up to $15,300) plus $2,450 ($4,450 if 65 or older and blind).",
                )
                if is_65_and_blind:
                    unearned_threshold = dollars(5350)
                    earned_threshold = dollars(19750)
                    addition = dollars(4450)
                    base_unearned = dollars(5350)
                else:
                    unearned_threshold = dollars(3350)
                    earned_threshold = dollars(17750)
                    addition = dollars(2450)
                    base_unearned = dollars(3350)

                if earned_income > dollars(15300):
                    earned_limited = dollars(15300)
                else:
                    earned_limited = earned_income
                calc_gross = earned_limited + addition
                if base_unearned > calc_gross:
                    gross_limit = base_unearned
                else:
                    gross_limit = calc_gross

                if (
                    unearned_income > unearned_threshold
                    or earned_income > earned_threshold
                    or gross_income > gross_limit
                ):
                    return outcome(
                        "must_file",
                        reason="Single dependent who is 65 or older or blind meets filing requirements under Chart B.",
                        evidence=[limits],
                    )
                else:
                    return outcome(
                        "not_required",
                        reason="Single dependent who is 65 or older or blind is not required to file under Chart B.",
                        evidence=[limits],
                    )
        else:
            spouse_itemizes = fact(
                context,
                "spouse_itemizes_on_separate_return_indicator",
                type="boolean",
                label="Spouse itemizes on a separate return",
            )
            if not is_65_or_blind:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0015",
                    "• Your unearned income was over $1,350.\n• Your earned income was over $15,750.\n• Your gross income was at least $5 and your spouse files a separate return and itemizes deductions.\n• Your gross income was more than the larger of—\n• $1,350, or\n• Your earned income (up to $15,300) plus $450.",
                )
                if earned_income > dollars(15300):
                    earned_limited = dollars(15300)
                else:
                    earned_limited = earned_income
                calc_gross = earned_limited + dollars(450)
                if dollars(1350) > calc_gross:
                    gross_limit = dollars(1350)
                else:
                    gross_limit = calc_gross

                itemizes_condition = spouse_itemizes and gross_income >= dollars(5)

                if (
                    unearned_income > dollars(1350)
                    or earned_income > dollars(15750)
                    or itemizes_condition
                    or gross_income > gross_limit
                ):
                    return outcome(
                        "must_file",
                        reason="Married dependent meets filing requirements under Chart B.",
                        evidence=[limits],
                    )
                else:
                    return outcome(
                        "not_required",
                        reason="Married dependent is not required to file under Chart B.",
                        evidence=[limits],
                    )
            else:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0015",
                    "• Your unearned income was over $2,950 ($4,550 if 65 or older and blind).\n• Your earned income was over $17,350 ($18,950 if 65 or older and blind).\n• Your gross income was at least $5 and your spouse files a separate return and itemizes deductions.\n• Your gross income was more than the larger of—\n• $2,950 ($4,550 if 65 or older and blind), or\n• Your earned income (up to $15,300) plus $2,050 ($3,650 if 65 or older and blind).",
                )
                if is_65_and_blind:
                    unearned_threshold = dollars(4550)
                    earned_threshold = dollars(18950)
                    addition = dollars(3650)
                    base_unearned = dollars(4550)
                else:
                    unearned_threshold = dollars(2950)
                    earned_threshold = dollars(17350)
                    addition = dollars(2050)
                    base_unearned = dollars(2950)

                if earned_income > dollars(15300):
                    earned_limited = dollars(15300)
                else:
                    earned_limited = earned_income
                calc_gross = earned_limited + addition
                if base_unearned > calc_gross:
                    gross_limit = base_unearned
                else:
                    gross_limit = calc_gross

                itemizes_condition = spouse_itemizes and gross_income >= dollars(5)

                if (
                    unearned_income > unearned_threshold
                    or earned_income > earned_threshold
                    or itemizes_condition
                    or gross_income > gross_limit
                ):
                    return outcome(
                        "must_file",
                        reason="Married dependent who is 65 or older or blind meets filing requirements under Chart B.",
                        evidence=[limits],
                    )
                else:
                    return outcome(
                        "not_required",
                        reason="Married dependent who is 65 or older or blind is not required to file under Chart B.",
                        evidence=[limits],
                    )

    gross_income = fact(
        context,
        "gross_income",
        type="money",
        label="Your gross income",
    )
    if gross_income is None:
        gross_income = semantic_value(context, "total_income", type="money")
    if gross_income is None:
        gross_income = semantic_value(context, "adjusted_gross_income", type="money")
    if gross_income is None:
        gross_income = dollars(0)

    if status == "single":
        if taxpayer_65_or_older:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Single\tunder 65\t$15,750\n\t65 or older\t17,750",
            )
            threshold = dollars(17750)
        else:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Single\tunder 65\t$15,750",
            )
            threshold = dollars(15750)

        if gross_income >= threshold:
            return outcome(
                "must_file",
                reason="Gross income is at least the filing threshold for Single.",
                evidence=[limits],
            )
        else:
            return outcome(
                "not_required",
                reason="Gross income is below the filing threshold for Single.",
                evidence=[limits],
            )

    elif status == "married_filing_jointly":
        spouse_65_or_older = fact(
            context,
            "spouse_born_before_january_2_1961_indicator",
            type="boolean",
            label="Spouse: Was born before January 2, 1961",
        )
        lived_with_spouse = fact(
            context,
            "lived_with_spouse_at_end_of_year",
            type="boolean",
            label="Did you live with your spouse at the end of 2025 (or on the date your spouse died)?",
        )
        if not lived_with_spouse:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "***If you didn’t live with your spouse at the end of 2025 (or on the date your spouse died) and your gross income was at least $5, you must file a return regardless of your age.",
            )
            threshold = dollars(5)
        else:
            if taxpayer_65_or_older and spouse_65_or_older:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0014",
                    "Married filing jointly***\tunder 65 (both spouses)\t$31,500\n\t65 or older (one spouse)\t33,100\n\t65 or older (both spouses)\t34,700",
                )
                threshold = dollars(34700)
            elif taxpayer_65_or_older or spouse_65_or_older:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0014",
                    "Married filing jointly***\tunder 65 (both spouses)\t$31,500\n\t65 or older (one spouse)\t33,100",
                )
                threshold = dollars(33100)
            else:
                limits = instruction(
                    "federal.source_documents.i1040gi.section_0014",
                    "Married filing jointly***\tunder 65 (both spouses)\t$31,500",
                )
                threshold = dollars(31500)

        if gross_income >= threshold:
            return outcome(
                "must_file",
                reason="Gross income is at least the filing threshold for Married Filing Jointly.",
                evidence=[limits],
            )
        else:
            return outcome(
                "not_required",
                reason="Gross income is below the filing threshold for Married Filing Jointly.",
                evidence=[limits],
            )

    elif status == "married_filing_separately":
        limits = instruction(
            "federal.source_documents.i1040gi.section_0014",
            "Married filing separately\tany age\t$5",
        )
        threshold = dollars(5)
        if gross_income >= threshold:
            return outcome(
                "must_file",
                reason="Gross income is at least the filing threshold for Married Filing Separately.",
                evidence=[limits],
            )
        else:
            return outcome(
                "not_required",
                reason="Gross income is below the filing threshold for Married Filing Separately.",
                evidence=[limits],
            )

    elif status == "head_of_household":
        if taxpayer_65_or_older:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Head of household\tunder 65\t$23,625\n\t65 or older\t25,625",
            )
            threshold = dollars(25625)
        else:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Head of household\tunder 65\t$23,625",
            )
            threshold = dollars(23625)

        if gross_income >= threshold:
            return outcome(
                "must_file",
                reason="Gross income is at least the filing threshold for Head of Household.",
                evidence=[limits],
            )
        else:
            return outcome(
                "not_required",
                reason="Gross income is below the filing threshold for Head of Household.",
                evidence=[limits],
            )

    else:
        if taxpayer_65_or_older:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Qualifying surviving spouse\tunder 65\t$31,500\n\t65 or older\t33,100",
            )
            threshold = dollars(33100)
        else:
            limits = instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Qualifying surviving spouse\tunder 65\t$31,500",
            )
            threshold = dollars(31500)

        if gross_income >= threshold:
            return outcome(
                "must_file",
                reason="Gross income is at least the filing threshold for Qualifying Surviving Spouse.",
                evidence=[limits],
            )
        else:
            return outcome(
                "not_required",
                reason="Gross income is below the filing threshold for Qualifying Surviving Spouse.",
                evidence=[limits],
            )
