@decision_rule(target="federal.scheduler", kind="schedule")
def credit_for_elderly_or_disabled_schedule(context):
    claim_cite = instruction(
        "federal.source_documents.i1040sr.section_0013",
        "Jesse can claim the credit. He enters $8 on Schedule R,\nline 22, and Schedule 3 (Form 1040), line 6d, and attaches a\ncompleted Schedule R to his tax return.",
    )
    limits_cite = instruction(
        "federal.source_documents.i1040sr.section_0007",
        "If your AGI or your nontaxable pensions, annuities, or\ndisability income are equal to or more than the income\nlimits, you can’t take the credit.",
    )
    who_cite = instruction(
        "federal.source_documents.i1040sr.section_0005",
        "You can take the credit for the elderly or the disabled if you meet\nboth of the following requirements.",
    )
    tax_limit_cite = instruction(
        "federal.source_documents.i1040sr.section_0012",
        "Subtract line 2 from line 1. Enter this amount on Schedule R (Form 1040), line 21. If\nzero or less, stop; you can’t take this credit",
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    if status == "married_filing_jointly":
        max_agi = dollars(25000)
    elif status == "married_filing_separately":
        max_agi = dollars(12500)
    elif status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        max_agi = dollars(17500)
    else:
        return outcome(
            "not_applicable",
            reason="Filing status is missing or ineligible for Schedule R.",
            evidence=[who_cite, limits_cite],
        )
    if agi >= max_agi:
        return outcome(
            "not_applicable",
            reason="AGI equals or exceeds the maximum Table 1 income limit for this filing status.",
            evidence=[limits_cite],
        )

    dual_status = fact(context, "dual_status_alien_indicator", type="boolean", label="You are a dual-status alien")
    nra = fact(context, "schedule_r_nonresident_alien_any_part_of_year", type="boolean", label="Were you (or your spouse if filing jointly) a nonresident alien at any time during 2025?")
    if dual_status or nra:
        treat_as_resident = False
        if status == "married_filing_jointly":
            treat_as_resident = fact(
                context,
                "schedule_r_elect_treat_nonresident_spouse_as_us_resident",
                type="boolean",
                label="Did you elect to treat the nonresident or dual-status spouse(s) as U.S. resident(s) for the entire year?",
            ) == True
        if not treat_as_resident:
            return outcome(
                "not_applicable",
                reason="Nonresident aliens and dual-status aliens generally cannot take the credit for the elderly or the disabled.",
                evidence=[who_cite],
            )

    selected = choice(
        context,
        "filing_status_and_age_box",
        label="Schedule R Part I: filing status and age box",
        options={
            "1": "Single, Head of household, or Qualifying surviving spouse: You were 65 or older",
            "2": "Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability",
            "3": "Married filing jointly: Both spouses were 65 or older",
            "4": "Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability",
            "5": "Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability",
            "6": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability",
            "7": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability",
            "8": "Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025",
            "9": "Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025",
        },
    )

    if status in ("single", "head_of_household", "qualifying_surviving_spouse") and selected not in ["1", "2"]:
        return outcome("not_applicable", reason="Selected Schedule R Part I box is inconsistent with filing status.", evidence=[who_cite])
    if status == "married_filing_jointly" and selected not in ["3", "4", "5", "6", "7"]:
        return outcome("not_applicable", reason="Selected Schedule R Part I box is inconsistent with filing status.", evidence=[who_cite])
    if status == "married_filing_separately" and selected not in ["8", "9"]:
        return outcome("not_applicable", reason="Selected Schedule R Part I box is inconsistent with filing status.", evidence=[who_cite])

    if selected in ["1", "2"]:
        initial_amount = dollars(5000)
        income_limit_base = dollars(7500)
    elif selected in ["3", "5", "6"]:
        initial_amount = dollars(7500)
        income_limit_base = dollars(10000)
    elif selected in ["4", "7"]:
        initial_amount = dollars(5000)
        income_limit_base = dollars(10000)
    elif selected in ["8", "9"]:
        initial_amount = dollars(3750)
        income_limit_base = dollars(5000)
    else:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not meet any Part I qualifying filing status, age, or disability category for Schedule R.",
            evidence=[who_cite, limits_cite],
        )

    if selected in ["2", "9"]:
        reached_mra = fact(
            context,
            "taxpayer_reached_mandatory_retirement_age_before_2025",
            type="boolean",
            label="Had you reached mandatory retirement age before January 1, 2025?",
        )
        if reached_mra:
            return outcome("not_applicable", reason="Taxpayer reached mandatory retirement age before January 1, 2025.", evidence=[who_cite])
        own_dis = (fact(
            context,
            "taxpayer_disability_income",
            type="money",
            label="Your taxable disability income",
        ) or dollars(0))
        if own_dis <= dollars(0):
            return outcome("not_applicable", reason="Taxpayer had no taxable disability income for 2025.", evidence=[who_cite, limits_cite])
        base_amount = min(initial_amount, own_dis)
    elif selected == "4":
        who = choice(
            context,
            "schedule_r_spouse_under_65",
            label="Which spouse was under 65 and retired on permanent and total disability?",
            options={"taxpayer": "You", "spouse": "Your spouse"},
        )
        if who == "spouse":
            sp_mra = fact(context, "spouse_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had your spouse reached mandatory retirement age before January 1, 2025?")
            if sp_mra:
                return outcome("not_applicable", reason="Disabled spouse reached mandatory retirement age before January 1, 2025.", evidence=[who_cite])
            amt_dis = fact(context, "spouse_disability_income", type="money", label="Your spouse's taxable disability income") or dollars(0)
        elif who == "taxpayer":
            tp_mra = fact(context, "taxpayer_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had you reached mandatory retirement age before January 1, 2025?")
            if tp_mra:
                return outcome("not_applicable", reason="Disabled taxpayer reached mandatory retirement age before January 1, 2025.", evidence=[who_cite])
            amt_dis = fact(context, "taxpayer_disability_income", type="money", label="Your taxable disability income") or dollars(0)
        else:
            return outcome("not_applicable", reason="Cannot determine which spouse retired on permanent and total disability for Box 4.", evidence=[who_cite])
        if amt_dis <= dollars(0):
            return outcome("not_applicable", reason="Disabled spouse had no taxable disability income for 2025.", evidence=[who_cite, limits_cite])
        base_amount = min(initial_amount, amt_dis)
    elif selected == "5":
        tp_mra = fact(context, "taxpayer_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had you reached mandatory retirement age before January 1, 2025?")
        sp_mra = fact(context, "spouse_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had your spouse reached mandatory retirement age before January 1, 2025?")
        own_dis = (fact(context, "taxpayer_disability_income", type="money", label="Your taxable disability income") or dollars(0)) if not tp_mra else dollars(0)
        sp_dis = (fact(context, "spouse_disability_income", type="money", label="Your spouse's taxable disability income") or dollars(0)) if not sp_mra else dollars(0)
        tp_qual = (not tp_mra) and own_dis > dollars(0)
        sp_qual = (not sp_mra) and sp_dis > dollars(0)
        if not tp_qual and not sp_qual:
            return outcome("not_applicable", reason="Neither spouse meets the under-65 disability and mandatory retirement age requirements.", evidence=[who_cite])
        if tp_qual and sp_qual:
            base_amount = min(dollars(7500), own_dis + sp_dis)
        elif tp_qual:
            base_amount = min(dollars(5000), own_dis)
        else:
            base_amount = min(dollars(5000), sp_dis)
    elif selected == "6":
        who = choice(
            context,
            "schedule_r_spouse_under_65",
            label="Which spouse was under 65 and retired on permanent and total disability?",
            options={"taxpayer": "You", "spouse": "Your spouse"},
        )
        if who == "spouse":
            sp_mra = fact(context, "spouse_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had your spouse reached mandatory retirement age before January 1, 2025?")
            amt_dis = (fact(context, "spouse_disability_income", type="money", label="Your spouse's taxable disability income") or dollars(0)) if not sp_mra else dollars(0)
            if sp_mra or amt_dis <= dollars(0):
                base_amount = dollars(5000)
            else:
                base_amount = min(initial_amount, dollars(5000) + amt_dis)
        elif who == "taxpayer":
            tp_mra = fact(context, "taxpayer_reached_mandatory_retirement_age_before_2025", type="boolean", label="Had you reached mandatory retirement age before January 1, 2025?")
            amt_dis = (fact(context, "taxpayer_disability_income", type="money", label="Your taxable disability income") or dollars(0)) if not tp_mra else dollars(0)
            if tp_mra or amt_dis <= dollars(0):
                base_amount = dollars(5000)
            else:
                base_amount = min(initial_amount, dollars(5000) + amt_dis)
        else:
            return outcome(
                "not_applicable",
                reason="Cannot determine taxable disability income for Schedule R Part I box 6.",
                evidence=[who_cite, limits_cite],
            )
    else:
        base_amount = initial_amount

    ss_nontax = (fact(
        context,
        "nontaxable_social_security_railroad_benefits",
        type="money",
        label="Nontaxable social security and tier 1 railroad retirement benefits",
    ) or dollars(0))
    pensions_nontax = (fact(
        context,
        "nontaxable_pensions_annuities_disability_benefits",
        type="money",
        label="Nontaxable veterans' pensions and other excluded pensions, annuities, or disability benefits",
    ) or dollars(0))
    nontaxable = ss_nontax + pensions_nontax

    excess_agi = max(agi - income_limit_base, dollars(0))
    half_excess = excess_agi / 2
    reduction = nontaxable + half_excess

    if base_amount <= reduction:
        return outcome(
            "not_applicable",
            reason="Taxpayer's AGI or nontaxable benefits reduce the Schedule R base amount to zero or less.",
            evidence=[limits_cite],
        )

    tax_before_credits = semantic_value(context, "tax_before_credits", type="money", blank="zero")
    ftc = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    care = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    adj = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    tax_limit = tax_before_credits - (ftc + care + adj)
    if tax_limit <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Tax liability limit on Schedule R line 21 is zero or less, so the credit cannot be taken.",
            evidence=[tax_limit_cite, limits_cite],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for the credit for the elderly or the disabled and must attach Schedule R to the return.",
        evidence=[claim_cite, who_cite],
    )
