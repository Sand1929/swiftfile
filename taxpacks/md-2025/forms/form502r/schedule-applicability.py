@decision_rule(target="md.form502r", kind="schedule")
def form502r_schedule_requirement(context):
    pension_10a_tp = fact(
        context,
        "pension_exclusion_taxpayer",
        type="boolean",
        label="Pension exclusion from worksheet (13A) Yourself",
    )
    pension_10a_sp = fact(
        context,
        "pension_exclusion_spouse",
        type="boolean",
        label="Pension exclusion from worksheet (13A) Spouse",
    )
    pension_10a_amt = semantic_value(
        context,
        "pension_exclusion_amount",
        type="money",
        blank="zero",
    )

    if pension_10a_tp or pension_10a_sp or pension_10a_amt > dollars(0):
        return outcome(
            "required",
            reason="Taxpayer or spouse claimed a pension exclusion on Line 10a of Form 502.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "Complete Form 502R if you or your spouse were required to file a 2025\nForm 502 AND:",
                ),
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "3. Claimed a pension exclusion on Line 10a of Form 502; or",
                ),
            ],
        )

    ranger_10b_tp = fact(
        context,
        "ranger_pension_exclusion_taxpayer",
        type="boolean",
        label="Ranger pension exclusion from worksheet (13E) Yourself",
    )
    ranger_10b_sp = fact(
        context,
        "ranger_pension_exclusion_spouse",
        type="boolean",
        label="Ranger pension exclusion from worksheet (13E) Spouse",
    )
    ranger_10b_amt = semantic_value(
        context,
        "ranger_pension_exclusion_amount",
        type="money",
        blank="zero",
    )

    if ranger_10b_tp or ranger_10b_sp or ranger_10b_amt > dollars(0):
        return outcome(
            "required",
            reason="Taxpayer or spouse claimed a retired ranger pension exclusion on Line 10b of Form 502.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "Complete Form 502R if you or your spouse were required to file a 2025\nForm 502 AND:",
                ),
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "4. Claimed a pension exclusion on Line 10b of Form 502.",
                ),
            ],
        )

    ss_rr_502 = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Taxable Social Security and RR benefits (Tier I, II and supplemental) included in Line 1.",
    )
    ss_rr_tp = fact(
        context,
        "taxpayer_social_security_railroad_retirement_benefits",
        type="money",
        label="Total benefits you received from Social Security and/or Railroad Retirement, Tier I and Tier II (See Instructions for Part 5) - You",
    )
    ss_rr_sp = fact(
        context,
        "spouse_social_security_railroad_retirement_benefits",
        type="money",
        label="Total benefits you received from Social Security and/or Railroad Retirement, Tier I and Tier II (See Instructions for Part 5) - Spouse",
    )

    has_ss_or_rr_income = (
        (ss_rr_502 is not None and ss_rr_502 > dollars(0))
        or (ss_rr_tp is not None and ss_rr_tp > dollars(0))
        or (ss_rr_sp is not None and ss_rr_sp > dollars(0))
    )

    if has_ss_or_rr_income:
        return outcome(
            "required",
            reason="Taxpayer or spouse received income from Social Security or Railroad Retirement (Tier I or Tier II).",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "Complete Form 502R if you or your spouse were required to file a 2025\nForm 502 AND:",
                ),
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "2. Received any income during the tax year (taxable or non-taxable)\nfrom Social Security or Railroad Retirement (Tier I or Tier II);",
                ),
            ],
        )

    tp_qual = fact(
        context,
        "taxpayer_qualified_employee_retirement_system_income",
        type="money",
        label="Retirement income received as a pension, annuity or endowment from an \"employee retirement system\" qualified under Sections 401(a), 403 or 457(b) of the Internal Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form 1040. - You",
    )
    sp_qual = fact(
        context,
        "spouse_qualified_employee_retirement_system_income",
        type="money",
        label="Retirement income received as a pension, annuity or endowment from an \"employee retirement system\" qualified under Sections 401(a), 403 or 457(b) of the Internal Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form 1040. - Spouse",
    )
    tp_ira = fact(
        context,
        "taxpayer_ira_income_sec_408",
        type="money",
        label="An IRA under Section 408 (excluding Section 408(k)) of the Internal Revenue Code. Examples include a SIMPLE IRA under Section 408(p) of the Internal Revenue Code and a traditional IRA - You",
    )
    sp_ira = fact(
        context,
        "spouse_ira_income_sec_408",
        type="money",
        label="An IRA under Section 408 (excluding Section 408(k)) of the Internal Revenue Code. Examples include a SIMPLE IRA under Section 408(p) of the Internal Revenue Code and a traditional IRA - Spouse",
    )
    tp_rollover = fact(
        context,
        "taxpayer_ira_rollover_defined_benefit_plan_income",
        type="money",
        label="An IRA consisting entirely of contributions rolled over from a defined benefit plan - You",
    )
    sp_rollover = fact(
        context,
        "spouse_ira_rollover_defined_benefit_plan_income",
        type="money",
        label="An IRA consisting entirely of contributions rolled over from a defined benefit plan - Spouse",
    )
    tp_sep = fact(
        context,
        "taxpayer_sep_income_sec_408k",
        type="money",
        label="A simplified employee pension (SEP) under Section 408(k) of the Internal Revenue Code. - You",
    )
    sp_sep = fact(
        context,
        "spouse_sep_income_sec_408k",
        type="money",
        label="A simplified employee pension (SEP) under Section 408(k) of the Internal Revenue Code. - Spouse",
    )
    tp_roth = fact(
        context,
        "taxpayer_roth_ira_income_sec_408a",
        type="money",
        label="A Roth IRA under Section 408A of the Internal Revenue Code. - You",
    )
    sp_roth = fact(
        context,
        "spouse_roth_ira_income_sec_408a",
        type="money",
        label="A Roth IRA under Section 408A of the Internal Revenue Code. - Spouse",
    )
    tp_inelig = fact(
        context,
        "taxpayer_ineligible_deferred_compensation_sec_457f",
        type="money",
        label="An ineligible deferred compensation plan under Section 457(f) of the Internal Revenue Code - You",
    )
    sp_inelig = fact(
        context,
        "spouse_ineligible_deferred_compensation_sec_457f",
        type="money",
        label="An ineligible deferred compensation plan under Section 457(f) of the Internal Revenue Code - Spouse",
    )
    tp_other = fact(
        context,
        "taxpayer_other_retirement_income",
        type="money",
        label="Other retirement income (for example, a Keogh Plan, also known as an HR-10), including foreign retirement income. - You",
    )
    sp_other = fact(
        context,
        "spouse_other_retirement_income",
        type="money",
        label="Other retirement income (for example, a Keogh Plan, also known as an HR-10), including foreign retirement income. - Spouse",
    )
    tp_mil_pub = fact(
        context,
        "taxpayer_military_and_public_safety_retirement_subtraction",
        type="money",
        label="Amount of military retirement (from code letter u on Form 502SU) and public safety retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502. - You",
    )
    sp_mil_pub = fact(
        context,
        "spouse_military_and_public_safety_retirement_subtraction",
        type="money",
        label="Amount of military retirement (from code letter u on Form 502SU) and public safety retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502. - Spouse",
    )

    has_pension_or_ira_income = (
        (tp_qual is not None and tp_qual > dollars(0))
        or (sp_qual is not None and sp_qual > dollars(0))
        or (tp_ira is not None and tp_ira > dollars(0))
        or (sp_ira is not None and sp_ira > dollars(0))
        or (tp_rollover is not None and tp_rollover > dollars(0))
        or (sp_rollover is not None and sp_rollover > dollars(0))
        or (tp_sep is not None and tp_sep > dollars(0))
        or (sp_sep is not None and sp_sep > dollars(0))
        or (tp_roth is not None and tp_roth > dollars(0))
        or (sp_roth is not None and sp_roth > dollars(0))
        or (tp_inelig is not None and tp_inelig > dollars(0))
        or (sp_inelig is not None and sp_inelig > dollars(0))
        or (tp_other is not None and tp_other > dollars(0))
        or (sp_other is not None and sp_other > dollars(0))
        or (tp_mil_pub is not None and tp_mil_pub > dollars(0))
        or (sp_mil_pub is not None and sp_mil_pub > dollars(0))
    )

    if has_pension_or_ira_income:
        return outcome(
            "required",
            reason="Taxpayer or spouse reported income from a pension, annuity, or IRA.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "Complete Form 502R if you or your spouse were required to file a 2025\nForm 502 AND:",
                ),
                instruction(
                    "md.source_documents.2025_form_502r.section_0001",
                    "1. Reported income from a pension, annuity or individual retire\u00ad\nment account or annuity (IRA) on your federal income tax re\u00ad\nturn (Lines 4b and 5b of federal Form 1040);",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer and spouse do not have retirement income, Social Security benefits, or pension exclusions requiring Form 502R.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502r.section_0001",
                "Complete Form 502R if you or your spouse were required to file a 2025\nForm 502 AND:",
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0001",
                "1. Reported income from a pension, annuity or individual retire\u00ad\nment account or annuity (IRA) on your federal income tax re\u00ad\nturn (Lines 4b and 5b of federal Form 1040);",
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0001",
                "2. Received any income during the tax year (taxable or non-taxable)\nfrom Social Security or Railroad Retirement (Tier I or Tier II);",
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0001",
                "3. Claimed a pension exclusion on Line 10a of Form 502; or",
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0001",
                "4. Claimed a pension exclusion on Line 10b of Form 502.",
            ),
        ],
    )
