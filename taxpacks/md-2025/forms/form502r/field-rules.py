@field_rule(target="md.source_documents.2025_form_502r.page_1.field_1", type="text", mode="user_entry")
def page_1_taxpayer_first_name(context):
    name = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    return value(name, evidence=[embedded("Your First Name")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_2", type="text", mode="user_entry")
def page_1_taxpayer_middle_initial(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_3", type="text", mode="user_entry")
def page_1_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    return value(last_name, evidence=[embedded("Your Last Name")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_4", type="text", mode="user_entry")
def page_1_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(ssn, evidence=[embedded("Your Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_5", type="text", mode="user_entry")
def page_1_spouse_first_name(context):
    name = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    return value(name, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_6", type="text", mode="user_entry")
def page_1_spouse_middle_initial(context):
    mi = fact(context, "spouse_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_7", type="text", mode="user_entry")
def page_1_spouse_last_name(context):
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_8", type="text", mode="user_entry")
def page_1_spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_9", type="whole_number", mode="user_entry")
def page_1_taxpayer_age(context):
    age = fact(context, "taxpayer_age", type="whole_number", label="Your Age")
    return value(age, evidence=[embedded("Your Age")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_10", type="whole_number", mode="user_entry")
def page_1_spouse_age(context):
    age = fact(context, "spouse_age", type="whole_number", label="Spouse's Age")
    return value(age, evidence=[embedded("Spouse's Age")])

@field_rule(target="md.source_documents.2025_form_502r.page_1.field_11", type="boolean", mode="user_entry")
def page_1_taxpayer_totally_and_permanently_disabled(context):
    disabled = fact(
        context,
        "taxpayer_totally_and_permanently_disabled.occurrence_1",
        type="boolean",
        label="Taxpayer totally and permanently disabled",
        description="Check if you were totally and permanently disabled on the last day of the tax year.",
    )
    return value(
        disabled,
        evidence=[
            embedded("Are you or your spouse totally and permanently disabled? (Check if Yes):"),
            instruction(
                "md.source_documents.2025_form_502r.section_0004",
                "Check the appropriate box if you or your spouse were totally\nand permanently disabled on the last day of the tax year.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502r.page_1.field_12", type="boolean", mode="informational")
def page_1_taxpayer_totally_and_permanently_disabled_informational(context):
    return None


@field_rule(target="md.source_documents.2025_form_502r.page_1.field_13", type="boolean", mode="user_entry")
def page_1_spouse_totally_and_permanently_disabled(context):
    disabled = fact(
        context,
        "spouse_totally_and_permanently_disabled",
        type="boolean",
        label="Spouse totally and permanently disabled",
        description="Check if your spouse was totally and permanently disabled on the last day of the tax year.",
    )
    return value(
        disabled,
        evidence=[
            embedded("Are you or your spouse totally and permanently disabled? (Check if Yes):"),
            instruction(
                "md.source_documents.2025_form_502r.section_0004",
                "Check the appropriate box if you or your spouse were totally\nand permanently disabled on the last day of the tax year.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502r.page_1.field_14", type="money", mode="user_entry")
def page_1_taxpayer_qualified_employee_retirement_system_income(context):
    income = fact(
        context,
        "taxpayer_qualified_employee_retirement_system_income",
        type="money",
        label="Your qualified employee retirement system income (Line 1a)",
        description="Your retirement income received as a pension, annuity, or endowment from an employee retirement system qualified under IRC Sections 401(a), 403, or 457(b), including taxable disability retirement pension or annuity included on Line 1z of federal Form 1040 (excluding IRAs, SEPs, Keogh plans, ineligible deferred compensation plans, and foreign retirement income).",
    )
    return value(
        income,
        evidence=[
            embedded(
                "1. Retirement income received as a pension, annuity or endowment from an \"employee\n"
                "retirement system\" qualified under Sections 401(a), 403 or 457(b) of the Internal\n"
                "Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form\n"
                "1040."
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0009",
                "Retirement income received as a pension, annuity or\n"
                "endowment from an \"employee retirement system\"\n"
                "qualified under Sections 401(a), 403 or 457(b) of the\n"
                "Internal Revenue Code. (Do not include a traditional,\n"
                "Roth, rollover, or SIMPLE individual retirement account or\n"
                "annuity (IRA), a simplified employee plan (SEP), a Keogh\n"
                "plan, an ineligible deferred compensation plan or foreign\n"
                "retirement income.)",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502r.page_1.field_15", type="money", mode="user_entry")
def page_1_spouse_qualified_employee_retirement_system_income(context):
    income = fact(
        context,
        "spouse_qualified_employee_retirement_system_income",
        type="money",
        label="Spouse's qualified employee retirement system income (Line 1b)",
        description="Spouse's retirement income received as a pension, annuity, or endowment from an employee retirement system qualified under IRC Sections 401(a), 403, or 457(b), including taxable disability retirement pension or annuity included on Line 1z of federal Form 1040 (excluding IRAs, SEPs, Keogh plans, ineligible deferred compensation plans, and foreign retirement income).",
    )
    return value(
        income,
        evidence=[
            embedded(
                "1. Retirement income received as a pension, annuity or endowment from an \"employee\n"
                "retirement system\" qualified under Sections 401(a), 403 or 457(b) of the Internal\n"
                "Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form\n"
                "1040."
            ),
            instruction(
                "md.source_documents.2025_form_502r.section_0009",
                "Retirement income received as a pension, annuity or\n"
                "endowment from an \"employee retirement system\"\n"
                "qualified under Sections 401(a), 403 or 457(b) of the\n"
                "Internal Revenue Code. (Do not include a traditional,\n"
                "Roth, rollover, or SIMPLE individual retirement account or\n"
                "annuity (IRA), a simplified employee plan (SEP), a Keogh\n"
                "plan, an ineligible deferred compensation plan or foreign\n"
                "retirement income.)",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_16",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_ira_income_sec_408(context):
    val = fact(
        context,
        "taxpayer_ira_income_sec_408",
        type="money",
        label="An IRA under Section 408 (excluding Section 408(k)) of the Internal Revenue Code. Examples include a SIMPLE IRA under Section 408(p) of the Internal Revenue Code and a traditional IRA - You",
    )
    return value(val, evidence=[embedded("2a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_17",
    type="money",
    mode="user_entry",
)
def page_1_spouse_ira_income_sec_408(context):
    val = fact(
        context,
        "spouse_ira_income_sec_408",
        type="money",
        label="An IRA under Section 408 (excluding Section 408(k)) of the Internal Revenue Code. Examples include a SIMPLE IRA under Section 408(p) of the Internal Revenue Code and a traditional IRA - Spouse",
    )
    return value(val, evidence=[embedded("2b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_18",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_ira_rollover_defined_benefit_plan_income(context):
    val = fact(
        context,
        "taxpayer_ira_rollover_defined_benefit_plan_income",
        type="money",
        label="An IRA consisting entirely of contributions rolled over from a defined benefit plan - You",
    )
    return value(val, evidence=[embedded("3a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_19",
    type="money",
    mode="user_entry",
)
def page_1_spouse_ira_rollover_defined_benefit_plan_income(context):
    val = fact(
        context,
        "spouse_ira_rollover_defined_benefit_plan_income",
        type="money",
        label="An IRA consisting entirely of contributions rolled over from a defined benefit plan - Spouse",
    )
    return value(val, evidence=[embedded("3b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_20",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_sep_income_sec_408k(context):
    val = fact(
        context,
        "taxpayer_sep_income_sec_408k",
        type="money",
        label="A simplified employee pension (SEP) under Section 408(k) of the Internal Revenue Code. - You",
    )
    return value(val, evidence=[embedded("4a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_21",
    type="money",
    mode="user_entry",
)
def page_1_spouse_sep_income_sec_408k(context):
    val = fact(
        context,
        "spouse_sep_income_sec_408k",
        type="money",
        label="A simplified employee pension (SEP) under Section 408(k) of the Internal Revenue Code. - Spouse",
    )
    return value(val, evidence=[embedded("4b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_22",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_roth_ira_income_sec_408a(context):
    val = fact(
        context,
        "taxpayer_roth_ira_income_sec_408a",
        type="money",
        label="A Roth IRA under Section 408A of the Internal Revenue Code. - You",
    )
    return value(val, evidence=[embedded("5a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_23",
    type="money",
    mode="user_entry",
)
def page_1_spouse_roth_ira_income_sec_408a(context):
    val = fact(
        context,
        "spouse_roth_ira_income_sec_408a",
        type="money",
        label="A Roth IRA under Section 408A of the Internal Revenue Code. - Spouse",
    )
    return value(val, evidence=[embedded("5b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_24",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_ineligible_deferred_compensation_sec_457f(context):
    val = fact(
        context,
        "taxpayer_ineligible_deferred_compensation_sec_457f",
        type="money",
        label="An ineligible deferred compensation plan under Section 457(f) of the Internal Revenue Code - You",
    )
    return value(val, evidence=[embedded("6a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_25",
    type="money",
    mode="user_entry",
)
def page_1_spouse_ineligible_deferred_compensation_sec_457f(context):
    val = fact(
        context,
        "spouse_ineligible_deferred_compensation_sec_457f",
        type="money",
        label="An ineligible deferred compensation plan under Section 457(f) of the Internal Revenue Code - Spouse",
    )
    return value(val, evidence=[embedded("6b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_26",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_other_retirement_income(context):
    val = fact(
        context,
        "taxpayer_other_retirement_income",
        type="money",
        label="Other retirement income (for example, a Keogh Plan, also known as an HR-10), including foreign retirement income. - You",
    )
    return value(val, evidence=[embedded("7a.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_27",
    type="money",
    mode="user_entry",
)
def page_1_spouse_other_retirement_income(context):
    val = fact(
        context,
        "spouse_other_retirement_income",
        type="money",
        label="Other retirement income (for example, a Keogh Plan, also known as an HR-10), including foreign retirement income. - Spouse",
    )
    return value(val, evidence=[embedded("7b.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_retirement_income",
)
def page_1_total_retirement_income(context):
    f14 = field(context, "md.source_documents.2025_form_502r.page_1.field_14", type="money", blank="zero")
    f15 = field(context, "md.source_documents.2025_form_502r.page_1.field_15", type="money", blank="zero")
    f16 = field(context, "md.source_documents.2025_form_502r.page_1.field_16", type="money", blank="zero")
    f17 = field(context, "md.source_documents.2025_form_502r.page_1.field_17", type="money", blank="zero")
    f18 = field(context, "md.source_documents.2025_form_502r.page_1.field_18", type="money", blank="zero")
    f19 = field(context, "md.source_documents.2025_form_502r.page_1.field_19", type="money", blank="zero")
    f20 = field(context, "md.source_documents.2025_form_502r.page_1.field_20", type="money", blank="zero")
    f21 = field(context, "md.source_documents.2025_form_502r.page_1.field_21", type="money", blank="zero")
    f22 = field(context, "md.source_documents.2025_form_502r.page_1.field_22", type="money", blank="zero")
    f23 = field(context, "md.source_documents.2025_form_502r.page_1.field_23", type="money", blank="zero")
    f24 = field(context, "md.source_documents.2025_form_502r.page_1.field_24", type="money", blank="zero")
    f25 = field(context, "md.source_documents.2025_form_502r.page_1.field_25", type="money", blank="zero")
    f26 = field(context, "md.source_documents.2025_form_502r.page_1.field_26", type="money", blank="zero")
    f27 = field(context, "md.source_documents.2025_form_502r.page_1.field_27", type="money", blank="zero")

    total = (
        f14 + f15 + f16 + f17 + f18 + f19 + f20 +
        f21 + f22 + f23 + f24 + f25 + f26 + f27
    )
    return value(total, evidence=[embedded("8. Total: Add the amounts in the above columns and enter here.")])

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_29",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_social_security_railroad_retirement_benefits(context):
    benefits = fact(
        context,
        "taxpayer_social_security_railroad_retirement_benefits",
        type="money",
        label="Your Social Security and/or Railroad Retirement benefits (Line 9a)",
        description="Gross amount of Social Security and/or Railroad Retirement benefits (Tier I and Tier II) you received during the tax year (do not enter the taxable amount only).",
    )
    return value(
        benefits,
        evidence=[
            embedded(
                "9. Total benefits you received from Social Security and/or Railroad Retirement, Tier I\n"
                "and Tier II (See Instructions for Part 5)"
            ),
            embedded("9a."),
            instruction(
                "md.source_documents.2025_form_502r.section_0006",
                "Complete Part 5 if you or your spouse received Social Secu\u00ad\n"
                "rity or Railroad Retirement benefits (Tier I or Tier II). Enter\n"
                "the gross amount of those benefits received during the tax\n"
                "year (do not enter the taxable amount only) in the appropri\u00ad\n"
                "ate column.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_30",
    type="money",
    mode="user_entry",
)
def page_1_spouse_social_security_railroad_retirement_benefits(context):
    benefits = fact(
        context,
        "spouse_social_security_railroad_retirement_benefits",
        type="money",
        label="Spouse's Social Security and/or Railroad Retirement benefits (Line 9b)",
        description="Gross amount of Social Security and/or Railroad Retirement benefits (Tier I and Tier II) your spouse received during the tax year (do not enter the taxable amount only).",
    )
    return value(
        benefits,
        evidence=[
            embedded(
                "9. Total benefits you received from Social Security and/or Railroad Retirement, Tier I\n"
                "and Tier II (See Instructions for Part 5)"
            ),
            embedded("9b."),
            instruction(
                "md.source_documents.2025_form_502r.section_0006",
                "Complete Part 5 if you or your spouse received Social Secu\u00ad\n"
                "rity or Railroad Retirement benefits (Tier I or Tier II). Enter\n"
                "the gross amount of those benefits received during the tax\n"
                "year (do not enter the taxable amount only) in the appropri\u00ad\n"
                "ate column.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_31",
    type="money",
    mode="user_entry",
)
def page_1_taxpayer_military_and_public_safety_retirement_subtraction(context):
    amount = fact(
        context,
        "taxpayer_military_and_public_safety_retirement_subtraction",
        type="money",
        label="Your military and public safety retirement subtraction (Line 10a)",
        description="Amount of your military retirement income (Form 502SU code u) and public safety retirement income (Form 502SU code v) subtracted on Maryland Form 502.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "10. Amount of military retirement (from code letter u on Form 502SU) and public safety\n"
                "retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502."
            ),
            embedded("10a."),
            instruction(
                "md.source_documents.2025_form_502r.section_0006",
                "Complete Part 5 if you received military retirement income\n"
                "subtracted using code letter u on Form 502SU, or public\n"
                "safety retirement income subtracted using code letter v on\n"
                "Form 502SU.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_32",
    type="money",
    mode="user_entry",
)
def page_1_spouse_military_and_public_safety_retirement_subtraction(context):
    amount = fact(
        context,
        "spouse_military_and_public_safety_retirement_subtraction",
        type="money",
        label="Spouse's military and public safety retirement subtraction (Line 10b)",
        description="Amount of your spouse's military retirement income (Form 502SU code u) and public safety retirement income (Form 502SU code v) subtracted on Maryland Form 502.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "10. Amount of military retirement (from code letter u on Form 502SU) and public safety\n"
                "retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502."
            ),
            embedded("10b."),
            instruction(
                "md.source_documents.2025_form_502r.section_0006",
                "Complete Part 5 if you received military retirement income\n"
                "subtracted using code letter u on Form 502SU, or public\n"
                "safety retirement income subtracted using code letter v on\n"
                "Form 502SU.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_33",
    type="money",
    mode="calculated",
    provides="taxpayer_pension_exclusion",
)
def page_1_taxpayer_pension_exclusion(context):
    ev_line = embedded("11. Pension Exclusion (from Line 5 of Worksheet 13A)")
    ev_box = embedded("11a.")
    ev_part6 = instruction(
        "md.source_documents.2025_form_502r.section_0007",
        "Complete Part 6 if you or your spouse claimed a pension\n"
        "exclusion on Form 502. Enter the amounts in the appropriate\n"
        "column using the amounts calculated for each spouse on Line\n"
        "5 of the PENSION EXCLUSION COMPUTATION WORKSHEET\n"
        "(13A) which can be found in the Maryland Resident Income\n"
        "Tax Return Instructions.",
    )
    claimed = fact(
        context,
        "pension_exclusion_taxpayer",
        type="boolean",
        label="Claiming Maryland pension exclusion (Worksheet 13A) - Yourself",
        description="Whether you are claiming the Maryland pension exclusion on Form 502, Line 10a using Worksheet 13A of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if not claimed:
        return no_value(evidence=[ev_line, ev_box, ev_part6])

    max_exclusion = fact(
        context,
        "worksheet_13a_maximum_pension_exclusion",
        type="money",
        label="Maximum pension exclusion (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13A)",
        description="Statutory maximum allowable pension exclusion published on Pension Exclusion Computation Worksheet (13A) of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if max_exclusion is None:
        tp_age = fact(context, "taxpayer_age", type="whole_number", label="Taxpayer age")
        tp_dis = fact(context, "taxpayer_totally_and_permanently_disabled", type="boolean", label="Taxpayer totally and permanently disabled")
        if (tp_age is not None and tp_age >= 65) or tp_dis is True:
            max_exclusion = dollars(41200)
        elif tp_age is not None or tp_dis is False:
            return value(dollars(0), evidence=[ev_line, ev_box, ev_part6])
        else:
            return no_value(evidence=[ev_line, ev_box, ev_part6])

    line_1a = field(context, "md.source_documents.2025_form_502r.page_1.field_14", type="money", blank="zero")
    line_9a = field(context, "md.source_documents.2025_form_502r.page_1.field_29", type="money", blank="zero")
    line_10a = field(context, "md.source_documents.2025_form_502r.page_1.field_31", type="money", blank="zero")

    max_after_ss = max(dollars(0), max_exclusion - line_9a)
    qualifying_pension = max(dollars(0), line_1a - line_10a)
    exclusion = min(max_after_ss, qualifying_pension)
    return value(exclusion, evidence=[ev_line, ev_box, ev_part6])


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_34",
    type="money",
    mode="calculated",
    provides="spouse_pension_exclusion",
)
def page_1_spouse_pension_exclusion(context):
    ev_line = embedded("11. Pension Exclusion (from Line 5 of Worksheet 13A)")
    ev_box = embedded("11b.")
    ev_part6 = instruction(
        "md.source_documents.2025_form_502r.section_0007",
        "Complete Part 6 if you or your spouse claimed a pension\n"
        "exclusion on Form 502. Enter the amounts in the appropriate\n"
        "column using the amounts calculated for each spouse on Line\n"
        "5 of the PENSION EXCLUSION COMPUTATION WORKSHEET\n"
        "(13A) which can be found in the Maryland Resident Income\n"
        "Tax Return Instructions.",
    )
    claimed = fact(
        context,
        "pension_exclusion_spouse",
        type="boolean",
        label="Claiming Maryland pension exclusion (Worksheet 13A) - Spouse",
        description="Whether your spouse is claiming the Maryland pension exclusion on Form 502, Line 10a using Worksheet 13A of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if not claimed:
        return no_value(evidence=[ev_line, ev_box, ev_part6])

    max_exclusion = fact(
        context,
        "worksheet_13a_maximum_pension_exclusion",
        type="money",
        label="Maximum pension exclusion (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13A)",
        description="Statutory maximum allowable pension exclusion published on Pension Exclusion Computation Worksheet (13A) of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if max_exclusion is None:
        sp_age = fact(context, "spouse_age", type="whole_number", label="Spouse age")
        sp_dis = fact(context, "spouse_totally_and_permanently_disabled", type="boolean", label="Spouse totally and permanently disabled")
        if (sp_age is not None and sp_age >= 65) or sp_dis is True:
            max_exclusion = dollars(41200)
        elif sp_age is not None or sp_dis is False:
            return value(dollars(0), evidence=[ev_line, ev_box, ev_part6])
        else:
            return no_value(evidence=[ev_line, ev_box, ev_part6])

    line_1b = field(context, "md.source_documents.2025_form_502r.page_1.field_15", type="money", blank="zero")
    line_9b = field(context, "md.source_documents.2025_form_502r.page_1.field_30", type="money", blank="zero")
    line_10b = field(context, "md.source_documents.2025_form_502r.page_1.field_32", type="money", blank="zero")

    max_after_ss = max(dollars(0), max_exclusion - line_9b)
    qualifying_pension = max(dollars(0), line_1b - line_10b)
    exclusion = min(max_after_ss, qualifying_pension)
    return value(exclusion, evidence=[ev_line, ev_box, ev_part6])


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_35",
    type="money",
    mode="calculated",
    provides="taxpayer_ranger_pension_exclusion",
)
def page_1_taxpayer_ranger_pension_exclusion(context):
    ev_line = embedded("12. Retired Forest/Park/Wildlife Ranger pension exclusion (from Line 8 of Worksheet 13E)")
    ev_box = embedded("12a.")
    ev_part7 = instruction(
        "md.source_documents.2025_form_502r.section_0008",
        "Complete Part 7 if you or your spouse claimed the Retired\n"
        "Forest/Park/Wildlife Ranger pension exclusion (from Line 10b\n"
        "on Form 502). Enter the amounts in the appropriate column\n"
        "using the amounts calculated for each spouse on Line 8 of\n"
        "the RETIRED FOREST/PARK/WILDLIFE RANGER PENSION\n"
        "EXCLUSION COMPUTATION WORKSHEET (13E) which can be\n"
        "found in the Maryland Resident Income Tax Return Instructions.",
    )
    claimed = fact(
        context,
        "ranger_pension_exclusion_taxpayer",
        type="boolean",
        label="Claiming Retired Forest/Park/Wildlife Ranger pension exclusion (Worksheet 13E) - Yourself",
        description="Whether you are eligible for and claiming the Retired Forest/Park/Wildlife Ranger pension exclusion on Form 502, Line 10b using Worksheet 13E of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if not claimed:
        return no_value(evidence=[ev_line, ev_box, ev_part7])

    max_exclusion = fact(
        context,
        "worksheet_13e_maximum_ranger_pension_exclusion",
        type="money",
        label="Maximum ranger pension exclusion (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13E)",
        description="Statutory maximum exclusion published on the Retired Forest/Park/Wildlife Ranger Pension Exclusion Computation Worksheet (13E) in the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    ranger_income = fact(
        context,
        "taxpayer_qualifying_ranger_retirement_income",
        type="money",
        label="Your qualifying ranger retirement income (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13E)",
        description="Your retirement income from an employee retirement system attributable to service as a retired forest, park, or wildlife ranger for Worksheet 13E of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if ranger_income is None:
        return no_value(evidence=[ev_line, ev_box, ev_part7])
    ranger_cap = max_exclusion if max_exclusion is not None else dollars(15000)

    line_1a = field(context, "md.source_documents.2025_form_502r.page_1.field_14", type="money")
    line_9a = field(context, "md.source_documents.2025_form_502r.page_1.field_29", type="money", blank="zero")
    line_10a = field(context, "md.source_documents.2025_form_502r.page_1.field_31", type="money", blank="zero")
    line_11a = field(context, "md.source_documents.2025_form_502r.page_1.field_33", type="money", blank="zero")

    # Worksheet 13E: Line 2 = $41,200 SS offset base; Line 6 = $15,000 ranger cap
    max_after_ss = max(dollars(0), dollars(41200) - line_9a)
    if line_1a is not None:
        available_qualified = max(dollars(0), line_1a - line_10a - line_11a)
        qualifying_ranger_income = min(max(dollars(0), ranger_income), available_qualified)
    else:
        qualifying_ranger_income = max(dollars(0), ranger_income - line_10a - line_11a)

    exclusion = min(ranger_cap, min(max_after_ss, qualifying_ranger_income))
    return value(exclusion, evidence=[ev_line, ev_box, ev_part7])


@field_rule(
    target="md.source_documents.2025_form_502r.page_1.field_36",
    type="money",
    mode="calculated",
    provides="spouse_ranger_pension_exclusion",
)
def page_1_spouse_ranger_pension_exclusion(context):
    ev_line = embedded("12. Retired Forest/Park/Wildlife Ranger pension exclusion (from Line 8 of Worksheet 13E)")
    ev_box = embedded("12b.")
    ev_part7 = instruction(
        "md.source_documents.2025_form_502r.section_0008",
        "Complete Part 7 if you or your spouse claimed the Retired\n"
        "Forest/Park/Wildlife Ranger pension exclusion (from Line 10b\n"
        "on Form 502). Enter the amounts in the appropriate column\n"
        "using the amounts calculated for each spouse on Line 8 of\n"
        "the RETIRED FOREST/PARK/WILDLIFE RANGER PENSION\n"
        "EXCLUSION COMPUTATION WORKSHEET (13E) which can be\n"
        "found in the Maryland Resident Income Tax Return Instructions.",
    )
    claimed = fact(
        context,
        "ranger_pension_exclusion_spouse",
        type="boolean",
        label="Claiming Retired Forest/Park/Wildlife Ranger pension exclusion (Worksheet 13E) - Spouse",
        description="Whether your spouse is eligible for and claiming the Retired Forest/Park/Wildlife Ranger pension exclusion on Form 502, Line 10b using Worksheet 13E of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if not claimed:
        return no_value(evidence=[ev_line, ev_box, ev_part7])

    max_exclusion = fact(
        context,
        "worksheet_13e_maximum_ranger_pension_exclusion",
        type="money",
        label="Maximum ranger pension exclusion (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13E)",
        description="Statutory maximum exclusion published on the Retired Forest/Park/Wildlife Ranger Pension Exclusion Computation Worksheet (13E) in the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    ranger_income = fact(
        context,
        "spouse_qualifying_ranger_retirement_income",
        type="money",
        label="Spouse's qualifying ranger retirement income (2025 Maryland Resident Income Tax Return Instructions, Worksheet 13E)",
        description="Your spouse's retirement income from an employee retirement system attributable to service as a retired forest, park, or wildlife ranger for Worksheet 13E of the 2025 Maryland Resident Income Tax Return Instructions.",
    )
    if ranger_income is None:
        return no_value(evidence=[ev_line, ev_box, ev_part7])
    ranger_cap = max_exclusion if max_exclusion is not None else dollars(15000)

    line_1b = field(context, "md.source_documents.2025_form_502r.page_1.field_15", type="money")
    line_9b = field(context, "md.source_documents.2025_form_502r.page_1.field_30", type="money", blank="zero")
    line_10b = field(context, "md.source_documents.2025_form_502r.page_1.field_32", type="money", blank="zero")
    line_11b = field(context, "md.source_documents.2025_form_502r.page_1.field_34", type="money", blank="zero")

    max_after_ss = max(dollars(0), dollars(41200) - line_9b)
    if line_1b is not None:
        available_qualified = max(dollars(0), line_1b - line_10b - line_11b)
        qualifying_ranger_income = min(max(dollars(0), ranger_income), available_qualified)
    else:
        qualifying_ranger_income = max(dollars(0), ranger_income - line_10b - line_11b)

    exclusion = min(ranger_cap, min(max_after_ss, qualifying_ranger_income))
    return value(exclusion, evidence=[ev_line, ev_box, ev_part7])
