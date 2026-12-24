@field_rule(
    target="federal.source_documents.f8863.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_part_1(context):
    ssn_part_1 = fact(
        context,
        "taxpayer_ssn.part_1",
        type="text",
        label="Your social security number (first 3 digits)",
    )
    if ssn_part_1 is None:
        ssn_part_1 = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn_part_1, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_part_2(context):
    ssn_part_2 = fact(
        context,
        "taxpayer_ssn.part_2",
        type="text",
        label="Your social security number (middle 2 digits)",
    )
    if ssn_part_2 is None:
        ssn_part_2 = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn_part_2, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_part_3(context):
    ssn_part_3 = fact(
        context,
        "taxpayer_ssn.part_3",
        type="text",
        label="Your social security number (last 4 digits)",
    )
    if ssn_part_3 is None:
        ssn_part_3 = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn_part_3, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_5",
    type="money",
    mode="calculated",
    provides="refundable_american_opportunity_credit_student_total",
)
def refundable_american_opportunity_credit_student_total(context):
    line_30 = field(
        context,
        "federal.source_documents.f8863.page_2.field_50",
        type="money",
        blank="zero",
    )
    return value(
        line_30,
        evidence=[
            instruction(
                "federal.source_documents.i8863.section_0016",
                "Enter the amount from Part III, line 30.",
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f8863.page_1.field_6",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_phaseout_threshold",
)
def aoc_phaseout_threshold_line_2(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    amounts = embedded("Enter $180,000 if married filing jointly; or $90,000 if single, head of household,")
    qss = embedded("or qualifying surviving spouse")
    mfs = instruction(
        "federal.source_documents.i8863.section_0007",
        "Your filing status is married filing separately.",
    )
    if status == "married_filing_jointly":
        return value(dollars(180000), evidence=[amounts])
    if status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        return value(dollars(90000), evidence=[amounts, qss])
    return no_value(evidence=[amounts, mfs])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_7",
    type="money",
    mode="copied",
)
def aoc_magi_line_3(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    src = instruction(
        "federal.source_documents.i8863.section_0016",
        "Enter your MAGI.",
    )
    form_text = embedded("Enter the amount from Form 1040 or 1040-SR, line 11b. But if you\u2019re filing")
    if agi is None:
        return no_value(evidence=[src, form_text])
    excludes = fact(
        context,
        "education_credit_excluded_income_indicator",
        type="boolean",
        label="Filing Form 2555 or 4563, or excluding Puerto Rico income?",
        description="Check if you are filing Form 2555 or Form 4563, or are excluding income from Puerto Rico.",
    )
    if excludes:
        excluded = fact(
            context,
            "education_credit_excluded_income_amount",
            type="money",
            label="Excluded income to add back for MAGI (per Pub. 970)",
            description="Amount of income excluded on Form 2555, Form 4563, or from Puerto Rico, figured per Pub. 970.",
        )
        if excluded is None:
            excluded = dollars(0)
        return value(
            agi + excluded,
            evidence=[
                src,
                form_text,
                embedded("Form 2555 or 4563, or you\u2019re excluding income from Puerto Rico, see Pub."),
            ],
        )
    return value(agi, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_8",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_income_limit_difference",
)
def aoc_income_limit_difference_line_4(context):
    line_2 = field(context, "federal.source_documents.f8863.page_1.field_6", type="money")
    line_3 = field(context, "federal.source_documents.f8863.page_1.field_7", type="money")
    src = embedded("Subtract line 3 from line 2. If zero or less, stop; you can\u2019t take any education")
    if line_2 is None or line_3 is None:
        return no_value(evidence=[src])
    diff = line_2 - line_3
    if diff <= dollars(0):
        return no_value(evidence=[src])
    return value(diff, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_9",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_phaseout_range",
)
def aoc_phaseout_range_line_5(context):
    amounts = embedded("Enter $20,000 if married filing jointly; or $10,000 if single, head of household,")
    qss = embedded("or qualifying surviving spouse")
    mfs = instruction(
        "federal.source_documents.i8863.section_0007",
        "Your filing status is married filing separately.",
    )
    line_4 = field(context, "federal.source_documents.f8863.page_1.field_8", type="money")
    if line_4 is None or line_4 <= dollars(0):
        return no_value(evidence=[amounts])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return value(dollars(20000), evidence=[amounts])
    if status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        return value(dollars(10000), evidence=[amounts, qss])
    return no_value(evidence=[amounts, mfs])

@field_rule(
    target="federal.source_documents.f8863.page_1.field_10",
    type="text",
    mode="calculated",
    provides="american_opportunity_credit_phaseout_multiplier_integer",
)
def american_opportunity_credit_phaseout_multiplier_integer(context):
    line_4 = field(
        context,
        "federal.source_documents.f8863.page_1.field_8",
        type="money",
    )
    line_5 = field(
        context,
        "federal.source_documents.f8863.page_1.field_9",
        type="money",
    )
    src = embedded("• Equal to or more than line 5, enter 1.000 on line 6; or")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[src])
    if line_5 == dollars(0):
        return value(text("1"), evidence=[src])
    if line_4 >= line_5:
        return value(text("1"), evidence=[src])
    val = (line_4 * 2000 + line_5) // (line_5 * 2)
    if val >= 1000:
        return value(text("1"), evidence=[src])
    return value(text("0"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_11",
    type="text",
    mode="calculated",
    provides="american_opportunity_credit_phaseout_multiplier_decimal",
)
def american_opportunity_credit_phaseout_multiplier_decimal(context):
    line_4 = field(
        context,
        "federal.source_documents.f8863.page_1.field_8",
        type="money",
    )
    line_5 = field(
        context,
        "federal.source_documents.f8863.page_1.field_9",
        type="money",
    )
    src = embedded(
        "• Less than line 5, divide line 4 by line 5. Enter the result as a decimal (rounded to at least"
    )
    if line_4 is None or line_5 is None:
        return no_value(evidence=[src])
    if line_5 == dollars(0):
        return value(text("000"), evidence=[src])
    if line_4 >= line_5:
        return value(text("000"), evidence=[src])
    val = (line_4 * 2000 + line_5) // (line_5 * 2)
    if val >= 1000:
        return value(text("000"), evidence=[src])
    d1 = digit(val, 1, 3)
    d2 = digit(val, 2, 3)
    d3 = digit(val, 3, 3)
    return value(text(d1 + d2 + d3), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_12",
    type="boolean",
    mode="user_entry",
)
def under_age_24_cannot_take_refundable_credit(context):
    ev = [
        embedded(
            "Multiply line 1 by line 6. Caution: If you were under age 24 at the end of the year and meet the"
        )
    ]
    line_7 = field(context, "federal.source_documents.f8863.page_1.field_13", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=ev)
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return no_value(evidence=ev)
    born_before_1961 = fact(
        context,
        "taxpayer_born_before_january_2_1961_indicator",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )
    if born_before_1961 == True:
        return no_value(evidence=ev)
    box = fact(
        context,
        "under_age_24_cannot_take_refundable_credit",
        type="boolean",
        label="Caution: If you were under age 24 at the end of the year and meet the conditions described in the instructions, you can’t take the refundable American opportunity credit; skip line 8, enter the amount from line 7 on line 9, and check this box",
    )
    return value(box, evidence=ev)


@field_rule(
    target="federal.source_documents.f8863.page_1.field_13",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_tentative_amount",
)
def american_opportunity_credit_tentative_amount(context):
    src = embedded(
        "Multiply line 1 by line 6. Caution: If you were under age 24 at the end of the year and meet the"
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    # 26 U.S.C. § 25A(g)(6) & § 25A(g)(3): MFS filers and dependents claimed on another return are disqualified from AOTC.
    if status == "married_filing_separately":
        return value(dollars(0), evidence=[src])
    claimed_as_dep = fact(
        context,
        "taxpayer_actually_claimed_as_dependent_by_another",
        type="boolean",
        label="Are you actually claimed as a dependent on another person's tax return?",
    )
    if claimed_as_dep:
        return value(dollars(0), evidence=[src])
    line_1 = field(
        context,
        "federal.source_documents.f8863.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f8863.page_1.field_8",
        type="money",
    )
    line_5 = field(
        context,
        "federal.source_documents.f8863.page_1.field_9",
        type="money",
    )
    if line_4 is None or line_5 is None:
        return no_value(evidence=[src])
    if line_5 == dollars(0) or line_4 >= line_5:
        multiplier_thousandths = 1000
    else:
        multiplier_thousandths = min(
            1000, (line_4 * 2000 + line_5) // (line_5 * 2)
        )
    result = round_cents(line_1 * multiplier_thousandths / 1000)
    return value(result, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_14",
    type="money",
    mode="calculated",
    provides="refundable_american_opportunity_credit",
)
def refundable_american_opportunity_credit(context):
    line_7 = field(
        context,
        "federal.source_documents.f8863.page_1.field_13",
        type="money",
    )
    box_checked = field(
        context,
        "federal.source_documents.f8863.page_1.field_12",
        type="boolean",
    )
    src = embedded(
        "Refundable American opportunity credit. Multiply line 7 by 40% (0.40). Enter the amount here and"
    )
    if line_7 is None:
        return no_value(evidence=[src])
    if box_checked:
        return no_value(evidence=[src])
    result = round_cents(line_7 * 40 / 100)
    return value(result, evidence=[src])

@field_rule(
    target="federal.source_documents.f8863.page_1.field_15",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_remaining_amount",
)
def american_opportunity_credit_remaining_amount(context):
    line_7 = field(
        context,
        "federal.source_documents.f8863.page_1.field_13",
        type="money",
    )
    line_8 = field(
        context,
        "federal.source_documents.f8863.page_1.field_14",
        type="money",
        blank="zero",
    )
    src = embedded(
        "Subtract line 8 from line 7. Enter here and on line 2 of the Credit Limit Worksheet. See instructions"
    )
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_16",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_student_total",
)
def lifetime_learning_credit_student_total(context):
    line_31 = field(
        context,
        "federal.source_documents.f8863.page_2.field_51",
        type="money",
        blank="zero",
    )
    src = instruction(
        "federal.source_documents.i8863.section_0017",
        "Enter the amount from Part III, line 31.",
    )
    return value(line_31, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_17",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_qualifying_expenses_limit",
)
def lifetime_learning_credit_qualifying_expenses_limit(context):
    src = embedded("Enter the smaller of line 10 or $10,000")
    line_10 = field(
        context,
        "federal.source_documents.f8863.page_1.field_16",
        type="money",
    )
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[src])
    return value(min(line_10, dollars(10000)), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_18",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_tentative_amount",
)
def lifetime_learning_credit_tentative_amount(context):
    src = embedded("Multiply line 11 by 20% (0.20)")
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[src])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    # 26 U.S.C. § 25A(g)(6) & § 25A(g)(3): MFS filers and dependents claimed on another return are disqualified from LLC.
    if status == "married_filing_separately":
        return value(dollars(0), evidence=[src])
    claimed_as_dep = fact(
        context,
        "taxpayer_actually_claimed_as_dependent_by_another",
        type="boolean",
        label="Are you actually claimed as a dependent on another person's tax return?",
    )
    if claimed_as_dep:
        return value(dollars(0), evidence=[src])
    line_11 = field(
        context,
        "federal.source_documents.f8863.page_1.field_17",
        type="money",
        blank="zero",
    )
    return value(round_cents(line_11 * 20 / 100), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_19",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_phaseout_threshold",
)
def lifetime_learning_credit_phaseout_threshold(context):
    src = embedded(
        "Enter $180,000 if married filing jointly; or $90,000 if single, head of household,"
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[src])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return value(dollars(180000), evidence=[src])
    if status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        return value(dollars(90000), evidence=[src])
    return no_value(evidence=[src])

@field_rule(
    target="federal.source_documents.f8863.page_1.field_20",
    type="money",
    mode="copied",
)
def llc_magi_line_14(context):
    src = instruction(
        "federal.source_documents.i8863.section_0017",
        "Generally, your MAGI is the amount on your Form 1040 or\n1040-SR, line 11b.",
    )
    form_text = embedded("Enter the amount from Form 1040 or 1040-SR, line 11b")
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[src, form_text])
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    if agi is None:
        return no_value(evidence=[src, form_text])
    excludes = fact(
        context,
        "education_credit_excluded_income_indicator",
        type="boolean",
        label="Filing Form 2555 or 4563, or excluding Puerto Rico income?",
        description="Check if you are filing Form 2555 or Form 4563, or are excluding income from Puerto Rico.",
    )
    if excludes:
        excluded = fact(
            context,
            "education_credit_excluded_income_amount",
            type="money",
            label="Excluded income to add back for MAGI (per Pub. 970)",
            description="Amount of income excluded on Form 2555, Form 4563, or from Puerto Rico, figured per Pub. 970.",
        )
        if excluded is None:
            excluded = dollars(0)
        extra = instruction(
            "federal.source_documents.i8863.section_0017",
            "you must include on line 14 the amount of income you\nexcluded.",
        )
        return value(agi + excluded, evidence=[src, form_text, extra])
    return value(agi, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_21",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_income_limit_difference",
)
def llc_income_limit_difference_line_15(context):
    src = embedded(
        "Subtract line 14 from line 13. If zero or less, skip lines 16 and 17, enter -0- on line 18, and go to line 19"
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[src])
    line_13 = field(context, "federal.source_documents.f8863.page_1.field_19", type="money")
    line_14 = field(context, "federal.source_documents.f8863.page_1.field_20", type="money")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[src])
    diff = line_13 - line_14
    if diff <= dollars(0):
        return no_value(evidence=[src])
    return value(diff, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_22",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_phaseout_range",
)
def llc_phaseout_range_line_16(context):
    amounts = embedded(
        "Enter $20,000 if married filing jointly; or $10,000 if single, head of household, or qualifying surviving spouse"
    )
    skip = embedded(
        "Subtract line 14 from line 13. If zero or less, skip lines 16 and 17, enter -0- on line 18, and go to line 19"
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[amounts, skip])
    line_15 = field(context, "federal.source_documents.f8863.page_1.field_21", type="money")
    if line_15 is None:
        return no_value(evidence=[amounts, skip])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return value(dollars(20000), evidence=[amounts])
    if status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        return value(dollars(10000), evidence=[amounts])
    mfs = instruction(
        "federal.source_documents.i8863.section_0007",
        "Your filing status is married filing separately.",
    )
    return no_value(evidence=[amounts, mfs])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_23",
    type="text",
    mode="calculated",
    provides="lifetime_learning_credit_phaseout_multiplier_integer",
)
def llc_phaseout_multiplier_integer_line_17(context):
    eq = embedded("• Equal to or more than line 16, enter 1.000 on line 17 and go to line 18; or")
    less = embedded(
        "• Less than line 16, divide line 15 by line 16. Enter the result as a decimal (rounded to at least three places)."
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[eq, less])
    line_15 = field(context, "federal.source_documents.f8863.page_1.field_21", type="money")
    line_16 = field(context, "federal.source_documents.f8863.page_1.field_22", type="money")
    if line_15 is None or line_16 is None or line_16 == dollars(0):
        return no_value(evidence=[eq, less])
    if line_15 >= line_16:
        return value(text("1"), evidence=[eq])
    val = (line_15 * 2000 + line_16) // (line_16 * 2)
    if val >= 1000:
        return value(text("1"), evidence=[eq, less])
    return value(text("0"), evidence=[less])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_24",
    type="text",
    mode="calculated",
    provides="lifetime_learning_credit_phaseout_multiplier_decimal",
)
def llc_phaseout_multiplier_decimal_line_17(context):
    eq = embedded("• Equal to or more than line 16, enter 1.000 on line 17 and go to line 18; or")
    less = embedded(
        "• Less than line 16, divide line 15 by line 16. Enter the result as a decimal (rounded to at least three places)."
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[eq, less])
    line_15 = field(context, "federal.source_documents.f8863.page_1.field_21", type="money")
    line_16 = field(context, "federal.source_documents.f8863.page_1.field_22", type="money")
    if line_15 is None or line_16 is None or line_16 == dollars(0):
        return no_value(evidence=[eq, less])
    if line_15 >= line_16:
        return value(text("000"), evidence=[eq])
    val = (line_15 * 2000 + line_16) // (line_16 * 2)
    if val >= 1000:
        return value(text("000"), evidence=[eq, less])
    d1 = digit(val, 1, 3)
    d2 = digit(val, 2, 3)
    d3 = digit(val, 3, 3)
    return value(text(d1 + d2 + d3), evidence=[less])

@field_rule(
    target="federal.source_documents.f8863.page_1.field_25",
    type="money",
    mode="calculated",
    provides="lifetime_learning_credit_tentative_amount_after_phaseout",
)
def llc_tentative_amount_after_phaseout_line_18(context):
    src = embedded(
        "Multiply line 12 by line 17. Enter here and on line 1 of the Credit Limit Worksheet. See instructions"
    )
    skip = embedded(
        "Subtract line 14 from line 13. If zero or less, skip lines 16 and 17, enter -0- on line 18, and go to line 19"
    )
    full = embedded("• Equal to or more than line 16, enter 1.000 on line 17 and go to line 18; or")
    part = embedded(
        "• Less than line 16, divide line 15 by line 16. Enter the result as a decimal (rounded to at least three places)."
    )
    line_10 = field(context, "federal.source_documents.f8863.page_1.field_16", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return value(dollars(0), evidence=[src, skip])
    line_12 = field(
        context,
        "federal.source_documents.f8863.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_15 = field(context, "federal.source_documents.f8863.page_1.field_21", type="money")
    line_16 = field(context, "federal.source_documents.f8863.page_1.field_22", type="money")
    if line_15 is None or line_15 <= dollars(0):
        return value(dollars(0), evidence=[src, skip])
    if line_16 is None:
        return no_value(evidence=[src, part])
    if line_16 == dollars(0) or line_15 >= line_16:
        thousandths = 1000
    else:
        thousandths = min(1000, (line_15 * 2000 + line_16) // (line_16 * 2))
    result = round_cents(line_12 * thousandths / 1000)
    return value(result, evidence=[src, full, part])


@field_rule(
    target="federal.source_documents.f8863.page_1.field_26",
    type="money",
    mode="calculated",
    provides="nonrefundable_education_credits",
)
def nonrefundable_education_credits_line_19(context):
    ws_line_1 = field(
        context,
        "federal.source_documents.f8863.page_1.field_25",
        type="money",
        blank="zero",
    )
    ws_line_2 = field(
        context,
        "federal.source_documents.f8863.page_1.field_15",
        type="money",
        blank="zero",
    )
    ws_line_3 = ws_line_1 + ws_line_2
    ws_line_4 = semantic_value(context, "tax_before_credits", type="money", blank="zero")
    foreign = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    dependent_care = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    elderly = semantic_value(context, "credit_for_elderly_or_disabled", type="money", blank="zero")
    f8978 = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    ws_line_5 = foreign + dependent_care + elderly + f8978
    ws_line_6 = ws_line_4 - ws_line_5
    result = max(dollars(0), min(ws_line_3, ws_line_6))
    return value(
        result,
        evidence=[
            embedded(
                "Nonrefundable education credits. Enter the amount from line 7 of the Credit Limit Worksheet (see instructions) here and on Schedule 3 (Form 1040), line 3"
            ),
            instruction(
                "federal.source_documents.i8863.section_0017",
                "Enter the amount from line 7 of the Credit Limit Worksheet",
            ),
            instruction("federal.source_documents.i8863.section_0018", "3. Add lines 1 and 2"),
            instruction(
                "federal.source_documents.i8863.section_0018",
                "Schedule 3 (Form 1040), lines 1, 2,\n6d, and 6l",
            ),
            instruction("federal.source_documents.i8863.section_0018", "6. Subtract line 5 from line 4"),
            instruction("federal.source_documents.i8863.section_0018", "7. Enter the smaller of line 3 or line 6"),
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_2_part_1(context):
    ssn = fact(
        context,
        "taxpayer_ssn.part_1",
        type="text",
        label="Your social security number (first 3 digits)",
        description="First part (3 digits) of your social security number, page 2.",
    )
    if ssn is None:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_2_part_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn.part_2",
        type="text",
        label="Your social security number (middle 2 digits)",
        description="Middle part (2 digits) of your social security number, page 2.",
    )
    if ssn is None:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])

@field_rule(
    target="federal.source_documents.f8863.page_2.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_occurrence_6(context):
    ssn = fact(
        context,
        "taxpayer_ssn.part_3",
        type="text",
        label="Your social security number (last 4 digits)",
    )
    if ssn is None:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_5",
    type="text",
    mode="user_entry",
)
def student_name(context):
    name = fact(
        context,
        "student_name",
        type="text",
        label="Student name (as shown on page 1 of your tax return)",
    )
    return value(
        name,
        evidence=[
            embedded("Student name (as shown on page 1 of your tax return)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_6",
    type="text",
    mode="user_entry",
)
def student_ssn_occurrence_1(context):
    ssn = fact(
        context,
        "student_ssn.occurrence_1",
        type="text",
        label="Student social security number (as shown on page 1 of your tax return)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Student social security number (as shown on page 1 of")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_7",
    type="text",
    mode="user_entry",
)
def student_ssn_occurrence_2(context):
    ssn = fact(
        context,
        "student_ssn.occurrence_2",
        type="text",
        label="Student social security number (as shown on page 1 of your tax return)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Student social security number (as shown on page 1 of")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_8",
    type="text",
    mode="user_entry",
)
def student_ssn_occurrence_3(context):
    ssn = fact(
        context,
        "student_ssn.occurrence_3",
        type="text",
        label="Student social security number (as shown on page 1 of your tax return)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Student social security number (as shown on page 1 of")
        ],
    )

@field_rule(
    target="federal.source_documents.f8863.page_2.field_9",
    type="text",
    mode="user_entry",
)
def first_educational_institution_name(context):
    val = fact(
        context,
        "first_educational_institution_name",
        type="text",
        label="Name of first educational institution",
    )
    return value(
        val,
        evidence=[
            embedded("a Name of first educational institution")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_10",
    type="text",
    mode="user_entry",
)
def first_educational_institution_address(context):
    val = fact(
        context,
        "first_educational_institution_address",
        type="text",
        label="(1) Address. Number and street (or P.O. box). City, town or post office, state, and ZIP code. If a foreign address, see instructions.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "(1) Address. Number and street (or P.O. box). City, town or"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_11",
    type="boolean",
    mode="choice",
)
def first_educational_institution_received_form_1098t_current_year_yes(context):
    ans = choice(
        context,
        "first_educational_institution_received_form_1098t_current_year",
        label="(2) Did the student receive Form 1098-T from this institution for 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded("(2) Did the student receive Form 1098-T")
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_12",
    type="boolean",
    mode="choice",
)
def first_educational_institution_received_form_1098t_current_year_no(context):
    ans = choice(
        context,
        "first_educational_institution_received_form_1098t_current_year",
        label="(2) Did the student receive Form 1098-T from this institution for 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded("(2) Did the student receive Form 1098-T")
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_13",
    type="boolean",
    mode="choice",
)
def first_educational_institution_received_form_1098t_prior_year_box_7_yes(context):
    ans = choice(
        context,
        "first_educational_institution_received_form_1098t_prior_year_box_7",
        label="(3) Did the student receive Form 1098-T from this institution for 2024 with box 7 checked?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded("(3) Did the student receive Form 1098-T")
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_14",
    type="boolean",
    mode="choice",
)
def first_educational_institution_received_form_1098t_prior_year_box_7_no(context):
    ans = choice(
        context,
        "first_educational_institution_received_form_1098t_prior_year_box_7",
        label="(3) Did the student receive Form 1098-T from this institution for 2024 with box 7 checked?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded("(3) Did the student receive Form 1098-T")
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_15",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_1(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_1",
        type="text",
        label="First educational institution EIN digit 1",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_16",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_2(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_2",
        type="text",
        label="First educational institution EIN digit 2",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_17",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_3(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_3",
        type="text",
        label="First educational institution EIN digit 3",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_18",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_4(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_4",
        type="text",
        label="First educational institution EIN digit 4",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_19",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_5(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_5",
        type="text",
        label="First educational institution EIN digit 5",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_20",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_6(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_6",
        type="text",
        label="First educational institution EIN digit 6",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_21",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_7(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_7",
        type="text",
        label="First educational institution EIN digit 7",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_22",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_8(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_8",
        type="text",
        label="First educational institution EIN digit 8",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_23",
    type="text",
    mode="user_entry",
)
def first_educational_institution_ein_digit_9(context):
    digit_val = fact(
        context,
        "first_educational_institution_ein.digit_9",
        type="text",
        label="First educational institution EIN digit 9",
    )
    return value(
        digit_val,
        evidence=[
            embedded("(4)")
        ],
    )

@field_rule(
    target="federal.source_documents.f8863.page_2.field_24",
    type="text",
    mode="user_entry",
)
def second_educational_institution_name(context):
    val = fact(
        context,
        "second_educational_institution_name",
        type="text",
        label="b Name of second educational institution (if any)",
    )
    return value(
        val,
        evidence=[embedded("b Name of second educational institution (if any)")],
    )


@field_rule(
    target="federal.source_documents.f8863.page_2.field_25",
    type="text",
    mode="user_entry",
)
def second_educational_institution_address(context):
    ev = [embedded("(1) Address. Number and street (or P.O. box). City, town or")]
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=ev)
    val = fact(
        context,
        "second_educational_institution_address",
        type="text",
        label="(1) Address. Number and street (or P.O. box). City, town or post office, state, and ZIP code. If a foreign address, see instructions.",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f8863.page_2.field_26",
    type="choice",
    mode="choice",
)
def second_educational_institution_received_form_1098t_current_year_yes(context):
    src = embedded("(2) Did the student receive Form 1098-T")
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[src])
    ans = choice(
        context,
        "second_educational_institution_received_form_1098t_current_year",
        label="(2) Did the student receive Form 1098-T from this institution for 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_27",
    type="choice",
    mode="choice",
)
def second_educational_institution_received_form_1098t_current_year_no(context):
    src = embedded("(2) Did the student receive Form 1098-T")
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[src])
    ans = choice(
        context,
        "second_educational_institution_received_form_1098t_current_year",
        label="(2) Did the student receive Form 1098-T from this institution for 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_28",
    type="choice",
    mode="choice",
)
def second_educational_institution_received_form_1098t_prior_year_box_7_yes(context):
    src = embedded("(3) Did the student receive Form 1098-T")
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[src])
    ans = choice(
        context,
        "second_educational_institution_received_form_1098t_prior_year_box_7",
        label="(3) Did the student receive Form 1098-T from this institution for 2024 with box 7 checked?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_29",
    type="choice",
    mode="choice",
)
def second_educational_institution_received_form_1098t_prior_year_box_7_no(context):
    src = embedded("(3) Did the student receive Form 1098-T")
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[src])
    ans = choice(
        context,
        "second_educational_institution_received_form_1098t_prior_year_box_7",
        label="(3) Did the student receive Form 1098-T from this institution for 2024 with box 7 checked?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_30",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_1(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_1",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_31",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_2(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_2",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_32",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_3(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_3",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_33",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_4(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_4",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_34",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_5(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_5",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_35",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_6(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_6",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_36",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_7(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_7",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_37",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_8(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_8",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_38",
    type="text",
    mode="user_entry",
)
def second_educational_institution_ein_occurrence_9(context):
    inst2 = field(context, "federal.source_documents.f8863.page_2.field_24", type="text")
    if inst2 is None or inst2 == "":
        return no_value(evidence=[embedded("(4)")])
    digit_val = fact(
        context,
        "second_educational_institution_ein.occurrence_9",
        type="text",
        label="(4) Enter the institution’s employer identification number (EIN) if you’re claiming the American opportunity credit or if you checked “Yes” in (2) or (3). You can get the EIN from Form 1098-T or from the institution.",
    )
    return value(digit_val, evidence=[embedded("(4)")])

@field_rule(
    target="federal.source_documents.f8863.page_2.field_39",
    type="boolean",
    mode="choice",
)
def american_opportunity_credit_claimed_4_prior_years_yes(context):
    ans = choice(
        context,
        "american_opportunity_credit_claimed_4_prior_years",
        label="Has the American opportunity credit been claimed for this student for any 4 prior tax years?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded(
        "Has the American opportunity credit been claimed for this student for any 4 prior tax years?"
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_40",
    type="boolean",
    mode="choice",
)
def american_opportunity_credit_claimed_4_prior_years_no(context):
    ans = choice(
        context,
        "american_opportunity_credit_claimed_4_prior_years",
        label="Has the American opportunity credit been claimed for this student for any 4 prior tax years?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    src = embedded(
        "Has the American opportunity credit been claimed for this student for any 4 prior tax years?"
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_41",
    type="boolean",
    mode="choice",
)
def student_enrolled_at_least_half_time_yes(context):
    src = embedded(
        "Was the student enrolled at least half-time for at least one academic period that began or is treated as having begun in 2025 at an eligible educational institution in a program leading toward a postsecondary degree, certificate, or other recognized postsecondary educational credential?"
    )
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    if line_23_no != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_enrolled_at_least_half_time",
        label="Was the student enrolled at least half-time for at least one academic period that began or is treated as having begun in 2025 at an eligible educational institution in a program leading toward a postsecondary degree, certificate, or other recognized postsecondary educational credential?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_42",
    type="boolean",
    mode="choice",
)
def student_enrolled_at_least_half_time_no(context):
    src = embedded(
        "Was the student enrolled at least half-time for at least one academic period that began or is treated as having begun in 2025 at an eligible educational institution in a program leading toward a postsecondary degree, certificate, or other recognized postsecondary educational credential?"
    )
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    if line_23_no != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_enrolled_at_least_half_time",
        label="Was the student enrolled at least half-time for at least one academic period that began or is treated as having begun in 2025 at an eligible educational institution in a program leading toward a postsecondary degree, certificate, or other recognized postsecondary educational credential?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])

@field_rule(
    target="federal.source_documents.f8863.page_2.field_43",
    type="boolean",
    mode="choice",
)
def student_completed_first_4_years_postsecondary_education_yes(context):
    src = embedded(
        "Did the student complete the first 4 years of postsecondary education before 2025?"
    )
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    if line_24_yes != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_completed_first_4_years_postsecondary_education",
        label="Did the student complete the first 4 years of postsecondary education before 2025?",
        description="Check Yes if the educational institution awarded the student 4 years of academic credit for postsecondary coursework completed before 2025 (disregard credit awarded solely for proficiency exams).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_44",
    type="boolean",
    mode="choice",
)
def student_completed_first_4_years_postsecondary_education_no(context):
    src = embedded(
        "Did the student complete the first 4 years of postsecondary education before 2025?"
    )
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    if line_24_yes != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_completed_first_4_years_postsecondary_education",
        label="Did the student complete the first 4 years of postsecondary education before 2025?",
        description="Check Yes if the educational institution awarded the student 4 years of academic credit for postsecondary coursework completed before 2025 (disregard credit awarded solely for proficiency exams).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_45",
    type="boolean",
    mode="choice",
)
def student_felony_drug_conviction_yes(context):
    src = embedded(
        "Was the student convicted, before the end of 2025, of a felony for possession or distribution of a controlled substance?"
    )
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    if line_25_no != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_felony_drug_conviction",
        label="Was the student convicted, before the end of 2025, of a felony for possession or distribution of a controlled substance?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "yes"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_46",
    type="boolean",
    mode="choice",
)
def student_felony_drug_conviction_no(context):
    src = embedded(
        "Was the student convicted, before the end of 2025, of a felony for possession or distribution of a controlled substance?"
    )
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    if line_25_no != True:
        return no_value(evidence=[src])
    ans = choice(
        context,
        "student_felony_drug_conviction",
        label="Was the student convicted, before the end of 2025, of a felony for possession or distribution of a controlled substance?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans is None:
        return no_value(evidence=[src])
    return value(boolean(ans == "no"), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_47",
    type="money",
    mode="user_entry",
)
def american_opportunity_credit_qualified_expenses_line_27(context):
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    line_26_no = field(context, "federal.source_documents.f8863.page_2.field_46", type="boolean")
    form_text = embedded(
        "Adjusted qualified education expenses (see instructions). Don\u2019t enter more than $4,000"
    )
    gate = instruction(
        "federal.source_documents.i8863.section_0020",
        "If you checked \u201cNo,\u201d complete lines 27 through 30 for\nthis student.",
    )
    src = instruction(
        "federal.source_documents.i8863.section_0024",
        "Don\u2019t enter more than\n$4,000.",
    )
    eligible = (
        line_23_no == True
        and line_24_yes == True
        and line_25_no == True
        and line_26_no == True
    )
    if not eligible:
        return no_value(evidence=[form_text, gate])
    expenses = fact(
        context,
        "american_opportunity_credit_qualified_expenses",
        type="money",
        label="Student's adjusted qualified education expenses for the American opportunity credit",
        description="Figure with the Adjusted Qualified Education Expenses Worksheet in the Form 8863 instructions: qualified tuition, fees, and course materials paid in 2025, reduced by tax-free educational assistance and refunds.",
    )
    if expenses is None:
        return no_value(evidence=[form_text, gate, src])
    return value(min(expenses, dollars(4000)), evidence=[form_text, gate, src])

@field_rule(
    target="federal.source_documents.f8863.page_2.field_48",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_expenses_exceeding_threshold",
)
def aoc_expenses_exceeding_threshold_line_28(context):
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    line_26_no = field(context, "federal.source_documents.f8863.page_2.field_46", type="boolean")
    src = embedded("Subtract $2,000 from line 27. If zero or less, enter -0-")
    eligible = (
        line_23_no == True
        and line_24_yes == True
        and line_25_no == True
        and line_26_no == True
    )
    if not eligible:
        return no_value(evidence=[src])
    line_27 = field(context, "federal.source_documents.f8863.page_2.field_47", type="money")
    if line_27 is None:
        return no_value(evidence=[src])
    diff = line_27 - dollars(2000)
    if diff <= dollars(0):
        return value(dollars(0), evidence=[src])
    return value(diff, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_49",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_percentage_of_expenses_exceeding_threshold",
)
def aoc_percentage_of_excess_line_29(context):
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    line_26_no = field(context, "federal.source_documents.f8863.page_2.field_46", type="boolean")
    src = embedded("Multiply line 28 by 25% (0.25)")
    eligible = (
        line_23_no == True
        and line_24_yes == True
        and line_25_no == True
        and line_26_no == True
    )
    if not eligible:
        return no_value(evidence=[src])
    line_28 = field(context, "federal.source_documents.f8863.page_2.field_48", type="money")
    if line_28 is None:
        return no_value(evidence=[src])
    return value(round_cents(line_28 * 0.25), evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_50",
    type="money",
    mode="calculated",
    provides="american_opportunity_credit_student_amount",
)
def aoc_student_amount_line_30(context):
    line_23_no = field(context, "federal.source_documents.f8863.page_2.field_40", type="boolean")
    line_24_yes = field(context, "federal.source_documents.f8863.page_2.field_41", type="boolean")
    line_25_no = field(context, "federal.source_documents.f8863.page_2.field_44", type="boolean")
    line_26_no = field(context, "federal.source_documents.f8863.page_2.field_46", type="boolean")
    src = embedded(
        "If line 28 is zero, enter the amount from line 27. Otherwise, add $2,000 to the amount on line 29 and"
    )
    eligible = (
        line_23_no == True
        and line_24_yes == True
        and line_25_no == True
        and line_26_no == True
    )
    if not eligible:
        return no_value(evidence=[src])
    line_27 = field(context, "federal.source_documents.f8863.page_2.field_47", type="money")
    line_28 = field(context, "federal.source_documents.f8863.page_2.field_48", type="money")
    if line_27 is None or line_28 is None:
        return no_value(evidence=[src])
    if line_28 == dollars(0):
        return value(line_27, evidence=[src])
    line_29 = field(
        context, "federal.source_documents.f8863.page_2.field_49", type="money", blank="zero"
    )
    return value(dollars(2000) + line_29, evidence=[src])


@field_rule(
    target="federal.source_documents.f8863.page_2.field_51",
    type="money",
    mode="user_entry",
)
def lifetime_learning_credit_qualified_expenses_line_31(context):
    line_30 = field(context, "federal.source_documents.f8863.page_2.field_50", type="money")
    form_text = embedded(
        "Adjusted qualified education expenses (see instructions). Include the total of all amounts from all"
    )
    skip = instruction(
        "federal.source_documents.i8863.section_0021",
        "If you complete lines 27 through 30 for\nthis student, don\u2019t complete line 31.",
    )
    src = instruction(
        "federal.source_documents.i8863.section_0027",
        "Enter the student\u2019s adjusted qualified education expenses\non line 31.",
    )
    if line_30 is not None and line_30 > dollars(0):
        return no_value(evidence=[form_text, skip])
    expenses = fact(
        context,
        "lifetime_learning_credit_qualified_expenses",
        type="money",
        label="Student's adjusted qualified education expenses for the lifetime learning credit",
        description="Figure with the Adjusted Qualified Education Expenses Worksheet in the Form 8863 instructions: qualified tuition and required fees paid in 2025, reduced by tax-free educational assistance and refunds.",
    )
    if expenses is None:
        return no_value(evidence=[form_text, src])
    return value(expenses, evidence=[form_text, src, skip])
