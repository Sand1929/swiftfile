@field_rule(
    target="federal.source_documents.f8962.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_f8962(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name shown on your return",
    )
    return value(val, evidence=[embedded("Name shown on your return")])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_f8962(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(val, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_3",
    type="boolean",
    mode="user_entry",
)
def married_filing_separately_exception_qualify(context):
    ev = [
        embedded(
            "You cannot take the PTC if your filing status is married filing separately unless you qualify for an exception. See instructions. If you qualify, check the box"
        )
    ]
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
    if status != "married_filing_separately":
        return no_value(evidence=ev)
    val = fact(
        context,
        "married_filing_separately_exception_qualify",
        type="boolean",
        label="You cannot take the PTC if your filing status is married filing separately unless you qualify for an exception. See instructions. If you qualify, check the box",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f8962.page_1.field_4",
    type="whole_number",
    mode="user_entry",
)
def tax_family_size(context):
    val = fact(
        context,
        "tax_family_size",
        type="whole_number",
        label="Tax family size. Enter your tax family size. See instructions",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Tax family size. Enter your tax family size. See instructions"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f8962.page_1.field_5",
    type="money",
    mode="calculated",
    provides="taxpayer_modified_agi",
)
def taxpayer_modified_agi_line_2a(context):
    src_line = instruction(
        "federal.source_documents.i8962.section_0011",
        "Enter your modified AGI on line 2a.",
    )
    src_ws1 = instruction(
        "federal.source_documents.i8962.section_0012",
        "Enter your AGI* from Form 1040, 1040-SR, or",
    )
    src_ws2 = instruction(
        "federal.source_documents.i8962.section_0012",
        "Enter any tax-exempt interest from Form 1040,",
    )
    src_ws3 = instruction(
        "federal.source_documents.i8962.section_0012",
        "Enter any amounts from Form 2555, lines 45 and",
    )
    src_ws4 = instruction(
        "federal.source_documents.i8962.section_0012",
        "than line 6b, subtract line 6b from line 6a and",
    )
    src_ws5 = instruction(
        "federal.source_documents.i8962.section_0012",
        "Add lines 1 through 4.",
    )
    form_text = embedded("Enter your modified AGI")

    agi = semantic_value(context, "adjusted_gross_income", type="money")
    if agi is None:
        return no_value(evidence=[src_line, src_ws1, form_text])

    tax_exempt = fact(
        context,
        "tax_exempt_interest",
        type="money",
        label="Tax-exempt interest (Form 1040, line 2a)",
        description="Tax-exempt interest reported on Form 1040 or 1040-SR, line 2a.",
    )
    if tax_exempt is None:
        tax_exempt = dollars(0)

    form_2555 = fact(
        context,
        "form_2555_foreign_earned_income_amount",
        type="money",
        label="Form 2555 lines 45 and 50 total amount",
        description="Total of the amounts on Form 2555, lines 45 and 50, if you file Form 2555.",
    )
    if form_2555 is None:
        form_2555 = dollars(0)

    ss_gross = fact(
        context,
        "social_security_benefits",
        type="money",
        label="Social security benefits (Form 1040, line 6a)",
        description="Gross social security benefits reported on Form 1040 or 1040-SR, line 6a.",
    )
    if ss_gross is None:
        ss_gross = dollars(0)
    ss_taxable = semantic_value(
        context, "social_security_benefits_taxable_amount", type="money", blank="zero"
    )
    nontaxable_ss = dollars(0)
    if ss_gross > ss_taxable:
        nontaxable_ss = ss_gross - ss_taxable

    total = agi + tax_exempt + form_2555 + nontaxable_ss
    return value(
        total,
        evidence=[src_line, src_ws1, src_ws2, src_ws3, src_ws4, src_ws5, form_text],
    )


@field_rule(
    target="federal.source_documents.f8962.page_1.field_6",
    type="money",
    mode="user_entry",
)
def dependents_modified_agi_line_2b(context):
    val = fact(
        context,
        "dependents_modified_agi",
        type="money",
        label="Enter the total of your dependents’ modified AGI. See instructions",
        description="Combined modified AGI (Worksheet 1-2) of dependents required to file a return because their income meets the filing threshold.",
    )
    return value(
        val,
        evidence=[
            embedded("Enter the total of your dependents’ modified AGI. See instructions")
        ],
    )

@field_rule(
    target="federal.source_documents.f8962.page_1.field_7",
    type="money",
    mode="calculated",
    provides="household_income",
)
def household_income_line_3(context):
    src = instruction(
        "federal.source_documents.i8962.section_0015",
        "Add the amounts on lines 2a and 2b. Combine them even if one or both of them are negative. If the total is less than zero, enter -0- on line 3.",
    )
    form_text = embedded("Household income. Add the amounts on lines 2a and 2b. See instructions")
    line_2a = field(context, "federal.source_documents.f8962.page_1.field_5", type="money")
    line_2b = field(context, "federal.source_documents.f8962.page_1.field_6", type="money", blank="zero")
    if line_2a is None:
        return no_value(evidence=[src, form_text])
    total = line_2a + line_2b
    if total < dollars(0):
        total = dollars(0)
    return value(total, evidence=[src, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_8",
    type="boolean",
    mode="choice",
)
def federal_poverty_table_alaska(context):
    selected = choice(
        context,
        "federal_poverty_table",
        label="State of residence for federal poverty table",
        description="Check the box for your state of residence in 2025. If you moved during 2025 and lived in Alaska and/or Hawaii, or are filing jointly and you and your spouse lived in different states, use the table with the higher dollar amounts for your family size.",
        options={
            "alaska": "Alaska",
            "hawaii": "Hawaii",
            "other_48_states_and_dc": "Other 48 states and DC",
        },
    )
    src = instruction(
        "federal.source_documents.i8962.section_0015",
        "Check the box to indicate your state of residence in 2025.",
    )
    return value(selected == "alaska", evidence=[embedded("Alaska"), src])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_9",
    type="boolean",
    mode="choice",
)
def federal_poverty_table_hawaii(context):
    selected = choice(
        context,
        "federal_poverty_table",
        label="State of residence for federal poverty table",
        description="Check the box for your state of residence in 2025. If you moved during 2025 and lived in Alaska and/or Hawaii, or are filing jointly and you and your spouse lived in different states, use the table with the higher dollar amounts for your family size.",
        options={
            "alaska": "Alaska",
            "hawaii": "Hawaii",
            "other_48_states_and_dc": "Other 48 states and DC",
        },
    )
    src = instruction(
        "federal.source_documents.i8962.section_0015",
        "Check the box to indicate your state of residence in 2025.",
    )
    return value(selected == "hawaii", evidence=[embedded("Hawaii"), src])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_10",
    type="boolean",
    mode="choice",
)
def federal_poverty_table_other_48_states(context):
    selected = choice(
        context,
        "federal_poverty_table",
        label="State of residence for federal poverty table",
        description="Check the box for your state of residence in 2025. If you moved during 2025 and lived in Alaska and/or Hawaii, or are filing jointly and you and your spouse lived in different states, use the table with the higher dollar amounts for your family size.",
        options={
            "alaska": "Alaska",
            "hawaii": "Hawaii",
            "other_48_states_and_dc": "Other 48 states and DC",
        },
    )
    src = instruction(
        "federal.source_documents.i8962.section_0015",
        "Check the box to indicate your state of residence in 2025.",
    )
    return value(
        selected == "other_48_states_and_dc",
        evidence=[embedded("Other 48 states and DC"), src],
    )


@field_rule(
    target="federal.source_documents.f8962.page_1.field_11",
    type="money",
    mode="calculated",
    provides="federal_poverty_line_amount",
)
def federal_poverty_line_line_4(context):
    form_text = embedded(
        "Federal poverty line. Enter the federal poverty line amount from Table 1-1, 1-2, or 1-3. See instructions."
    )
    src = instruction(
        "federal.source_documents.i8962.section_0015",
        "Enter on line 4 the amount from Table 1-1, 1-2, or 1-3 that represents the federal poverty line for your state of residence for the family size you entered on line 1 of Form 8962.",
    )
    size = field(context, "federal.source_documents.f8962.page_1.field_4", type="whole_number")
    state = choice(
        context,
        "federal_poverty_table",
        label="State of residence for federal poverty table",
        description="Check the box for your state of residence in 2025. If you moved during 2025 and lived in Alaska and/or Hawaii, or are filing jointly and you and your spouse lived in different states, use the table with the higher dollar amounts for your family size.",
        options={
            "alaska": "Alaska",
            "hawaii": "Hawaii",
            "other_48_states_and_dc": "Other 48 states and DC",
        },
    )
    if size is None or size < 1 or state is None:
        return no_value(evidence=[src, form_text])

    if state == "alaska":
        note = instruction(
            "federal.source_documents.i8962.section_0017",
            "If your family size was more than 8 people, add $6,730 for each additional person.",
        )
        if size > 8:
            base = lookup(context, "federal.form8962.table_1_2", keys=[8], type="money", column="poverty_line_amount")
            if base is None:
                return no_value(evidence=[src, note, form_text])
            return value(base + dollars(6730) * (size - 8), evidence=[src, note, form_text])
        amt = lookup(context, "federal.form8962.table_1_2", keys=[size], type="money", column="poverty_line_amount")
        if amt is None:
            return no_value(evidence=[src, note, form_text])
        return value(amt, evidence=[src, note, form_text])

    if state == "hawaii":
        note = instruction(
            "federal.source_documents.i8962.section_0018",
            "If your family size was more than 8, add $6,190 for each additional person.",
        )
        if size > 8:
            base = lookup(context, "federal.form8962.table_1_3", keys=[8], type="money", column="amount")
            if base is None:
                return no_value(evidence=[src, note, form_text])
            return value(base + dollars(6190) * (size - 8), evidence=[src, note, form_text])
        amt = lookup(context, "federal.form8962.table_1_3", keys=[size], type="money", column="amount")
        if amt is None:
            return no_value(evidence=[src, note, form_text])
        return value(amt, evidence=[src, note, form_text])

    note = instruction(
        "federal.source_documents.i8962.section_0016",
        "If your family size was more than 8 people, add $5,380 for each additional person.",
    )
    if size > 8:
        base = lookup(context, "federal.form8962.table_1_1", keys=[8], type="money", column="fpl_amount")
        if base is None:
            return no_value(evidence=[src, note, form_text])
        return value(base + dollars(5380) * (size - 8), evidence=[src, note, form_text])
    amt = lookup(context, "federal.form8962.table_1_1", keys=[size], type="money", column="fpl_amount")
    if amt is None:
        return no_value(evidence=[src, note, form_text])
    return value(amt, evidence=[src, note, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_12",
    type="rate",
    mode="calculated",
    provides="household_income_poverty_line_percentage",
)
def household_income_percentage_of_poverty_line_line_5(context):
    form_text = embedded("Household income as a percentage of federal poverty line (see instructions)")
    src_line = instruction(
        "federal.source_documents.i8962.section_0019",
        "Figure your household income as a percentage of the\nfederal poverty line using Worksheet 2.",
    )
    src_ws12 = instruction(
        "federal.source_documents.i8962.section_0020",
        "1. Enter the amount from line 3 of Form\n8962",
    )
    src_ws3 = instruction(
        "federal.source_documents.i8962.section_0020",
        "3. Multiply the amount on line 2 by 4.0",
    )
    src_400 = instruction(
        "federal.source_documents.i8962.section_0020",
        "more than 400% of the federal poverty line.",
    )
    src_yes = instruction(
        "federal.source_documents.i8962.section_0020",
        "Enter 401 here and on line 5 of Form 8962.",
    )
    src_no = instruction(
        "federal.source_documents.i8962.section_0020",
        "Divide the amount on line 1 above\nby the amount on line 2 above. Do not\nround; instead, multiply this number by 100\n(to express it as a percentage) and then\ndrop any numbers after the decimal point.",
    )

    ws1 = field(context, "federal.source_documents.f8962.page_1.field_7", type="money")
    ws2 = field(context, "federal.source_documents.f8962.page_1.field_11", type="money")
    if ws1 is None or ws2 is None or ws2 <= dollars(0):
        return no_value(evidence=[src_line, src_ws12, form_text])

    ws3 = ws2 * 4.0

    if ws1 > ws3:
        return value(401 / 100, evidence=[src_line, src_ws12, src_ws3, src_400, src_yes, src_no, form_text])

    pct = 0
    if ws1 >= ws2 * 4:
        pct = 400
    else:
        for h in range(0, 4):
            for u in range(0, 100):
                k = h * 100 + u
                if ws1 * 100 >= ws2 * k:
                    pct = k
    return value(pct / 100, evidence=[src_line, src_ws12, src_ws3, src_400, src_no, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_13",
    type="rate",
    mode="calculated",
    provides="applicable_figure",
)
def applicable_figure_line_7(context):
    form_text = embedded(
        "Applicable figure. Using your line 5 percentage, locate your \u201capplicable figure\u201d on the table in the instructions"
    )
    src_line = instruction(
        "federal.source_documents.i8962.section_0025",
        "Enter on line 7 the decimal number from Table 2 that\napplies to the amount you entered on line 5.",
    )
    src_pct = instruction(
        "federal.source_documents.i8962.section_0020",
        "multiply this number by 100",
    )
    src_low = instruction(
        "federal.source_documents.i8962.section_0026",
        "If the amount on line 5 is 150 or less, your applicable figure is 0.0000.",
    )
    src_high_a = instruction(
        "federal.source_documents.i8962.section_0026",
        "If the amount on line 5 is 400 or more, your applicable",
    )
    src_high_b = instruction(
        "federal.source_documents.i8962.section_0026",
        "figure is 0.0850.",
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
    if status == "married_filing_separately":
        mfs_exc = field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean")
        if not mfs_exc:
            return no_value(evidence=[src_line, form_text])

    line_5 = field(context, "federal.source_documents.f8962.page_1.field_12", type="rate")
    if line_5 is None:
        return no_value(evidence=[src_line, form_text])
    if line_5 < 1.0:
        is_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: You as a dependent")
        if is_dep:
            return no_value(evidence=[src_line, form_text])
        qual_below_100 = fact(
            context,
            "ptc_below_100_fpl_exception_met",
            type="boolean",
            label="Do you meet all requirements of a below-100%-FPL exception (Estimated household income at least 100% of FPL with APTC paid, OR lawfully present alien ineligible for Medicaid)?",
        )
        if not qual_below_100:
            return no_value(evidence=[src_line, form_text])

    # Line 5 is stored as a ratio; convert to the whole-number percentage
    # (multiply by 100 and drop any digits after the decimal point).
    if line_5 >= 400 / 100:
        return value(0.0850, evidence=[src_line, src_pct, src_high_a, src_high_b, form_text])

    pct = 0
    for h in range(0, 4):
        for u in range(0, 100):
            k = h * 100 + u
            if k / 100 <= line_5:
                pct = k

    if pct <= 150:
        return value(0.0000, evidence=[src_line, src_pct, src_low, form_text])

    figure = lookup(
        context,
        "federal.form8962.table_2",
        keys=[pct],
        type="rate",
        column="applicable_figure",
    )
    if figure is None:
        return no_value(evidence=[src_line, src_pct, form_text])
    return value(figure, evidence=[src_line, src_pct, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_14",
    type="money",
    mode="calculated",
    provides="annual_contribution_amount",
)
def annual_contribution_amount_line_8a(context):
    form_text = embedded("Annual contribution amount. Multiply line 3 by")
    src = instruction(
        "federal.source_documents.i8962.section_0027",
        "Multiply line 3 by line 7 and enter the result on line 8a,",
    )
    src_round = instruction(
        "federal.source_documents.i8962.section_0027",
        "rounded to the nearest whole dollar amount.",
    )
    line_3 = field(context, "federal.source_documents.f8962.page_1.field_7", type="money")
    line_7 = field(context, "federal.source_documents.f8962.page_1.field_13", type="rate")
    if line_3 is None or line_7 is None:
        return no_value(evidence=[src, form_text])
    return value(round_dollars(line_3 * line_7), evidence=[src, src_round, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_15",
    type="money",
    mode="calculated",
    provides="monthly_contribution_amount",
)
def monthly_contribution_amount_line_8b(context):
    form_text = embedded("Monthly contribution amount. Divide line 8a")
    src = instruction(
        "federal.source_documents.i8962.section_0028",
        "Divide line 8a by 12.0 and enter the result on line 8b,",
    )
    src_round = instruction(
        "federal.source_documents.i8962.section_0028",
        "rounded to the nearest whole dollar amount.",
    )
    line_8a = field(context, "federal.source_documents.f8962.page_1.field_14", type="money")
    if line_8a is None:
        return no_value(evidence=[src, form_text])
    return value(round_dollars(line_8a / 12), evidence=[src, src_round, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_16",
    type="boolean",
    mode="choice",
)
def line_9_allocate_or_alternative_yes(context):
    selected = choice(
        context,
        "allocate_policy_amounts_or_alternative_calculation",
        label="Allocating policy amounts or using alternative calculation for year of marriage?",
        description="Answer Yes if you must allocate Form 1095-A policy amounts with another taxpayer (Part IV) or want to elect the alternative calculation for year of marriage (Part V).",
        options={"yes": "Yes", "no": "No"},
    )
    return value(
        selected == "yes",
        evidence=[
            embedded(
                "Yes. Skip to Part IV, Allocation of Policy Amounts, or Part V, Alternative Calculation for Year of Marriage."
            ),
            instruction(
                "federal.source_documents.i8962.section_0029",
                "If both (1) and (2) above apply, check “Yes.”",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f8962.page_1.field_17",
    type="boolean",
    mode="choice",
)
def line_9_allocate_or_alternative_no(context):
    selected = choice(
        context,
        "allocate_policy_amounts_or_alternative_calculation",
        label="Allocating policy amounts or using alternative calculation for year of marriage?",
        description="Answer Yes if you must allocate Form 1095-A policy amounts with another taxpayer (Part IV) or want to elect the alternative calculation for year of marriage (Part V).",
        options={"yes": "Yes", "no": "No"},
    )
    return value(
        selected == "no",
        evidence=[
            embedded("No. Continue to line 10."),
            instruction(
                "federal.source_documents.i8962.section_0029",
                "and go to line 10.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f8962.page_1.field_18",
    type="boolean",
    mode="choice",
)
def line_10_use_annual_ptc_yes(context):
    ev = [
        embedded(
            "Yes. Continue to line 11. Compute your annual PTC. Then skip lines 12\u201323 and continue to line 24."
        ),
        instruction(
            "federal.source_documents.i8962.section_0033",
            "Check \u201cYes\u201d and continue to\nline 11 if all of the following apply for each qualified health\nplan you or a member of your tax family was enrolled in for\n2025.",
        ),
    ]
    line_9_yes = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if line_9_yes is True:
        return value(False, evidence=ev)
    selected = choice(
        context,
        "use_annual_ptc_calculation",
        label="Full-year coverage with no monthly changes (use annual PTC calculation)?",
        description="Answer Yes only if, for each qualified health plan, you were enrolled all 12 months of 2025 and both the enrollment premium and the correct applicable SLCSP premium were the same every month. Answer No if you were enrolled fewer than 12 months, any of those amounts changed, or you completed Part IV.",
        options={"yes": "Yes", "no": "No"},
    )
    return value(selected == "yes", evidence=ev)


@field_rule(
    target="federal.source_documents.f8962.page_1.field_19",
    type="boolean",
    mode="choice",
)
def line_10_use_annual_ptc_no(context):
    ev = [
        embedded(
            "No. Continue to lines 12\u201323. Compute your monthly PTC and continue to line 24."
        ),
        instruction(
            "federal.source_documents.i8962.section_0033",
            "Otherwise, check \u201cNo\u201d and continue to lines 12\nthrough 23.",
        ),
    ]
    line_9_yes = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if line_9_yes is True:
        return value(True, evidence=ev)
    selected = choice(
        context,
        "use_annual_ptc_calculation",
        label="Full-year coverage with no monthly changes (use annual PTC calculation)?",
        description="Answer Yes only if, for each qualified health plan, you were enrolled all 12 months of 2025 and both the enrollment premium and the correct applicable SLCSP premium were the same every month. Answer No if you were enrolled fewer than 12 months, any of those amounts changed, or you completed Part IV.",
        options={"yes": "Yes", "no": "No"},
    )
    return value(selected == "no", evidence=ev)

@field_rule(
    target="federal.source_documents.f8962.page_1.field_20",
    type="money",
    mode="user_entry",
)
def annual_enrollment_premiums_line_11a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Annual enrollment premiums (Form(s) 1095-A, line 33A)')])
    form_text = embedded("(a) Annual enrollment premiums (Form(s) 1095-A, line 33A)")
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (a). Enter the annual enrollment premiums from\nForm 1095-A, line 33, column A.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if not annual:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "annual_enrollment_premiums",
        type="money",
        label="Annual enrollment premiums (Form(s) 1095-A, line 33A)",
        description="Total of line 33, column A, from all your Forms 1095-A (annual enrollment premiums, including the portion paid by APTC).",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_21",
    type="money",
    mode="user_entry",
)
def annual_applicable_slcsp_premium_line_11b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Annual applicable SLCSP premium (Form(s) 1095-A, line 33B)')])
    form_text = embedded("(b) Annual applicable SLCSP premium (Form(s) 1095-A, line 33B)")
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (b). Enter the annual applicable SLCSP\npremium from Form 1095-A, line 33, column B.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if not annual:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "annual_applicable_slcsp_premium",
        type="money",
        label="Annual applicable SLCSP premium (Form(s) 1095-A, line 33B)",
        description="Annual applicable second lowest cost silver plan premium from Form 1095-A, line 33, column B. If several Forms 1095-A cover the same coverage family in one state, use only one form's amount; add amounts for plans in different states.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_22",
    type="money",
    mode="copied",
)
def annual_contribution_amount_line_11c(context):
    form_text = embedded("(c) Annual contribution amount (line 8a)")
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (c). Enter the amount from line 8a of Form 8962.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if not annual:
        return no_value(evidence=[gate, form_text])
    line_8a = field(context, "federal.source_documents.f8962.page_1.field_14", type="money")
    if line_8a is None:
        return no_value(evidence=[src, form_text])
    return value(line_8a, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_23",
    type="money",
    mode="calculated",
    provides="annual_maximum_premium_assistance",
)
def annual_maximum_premium_assistance_line_11d(context):
    form_text = embedded(
        "(d) Annual maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)"
    )
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_21", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_22", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_24",
    type="money",
    mode="calculated",
    provides="annual_ptc_allowed",
)
def annual_ptc_allowed_line_11e(context):
    form_text = embedded("(e) Annual PTC allowed (smaller of (a) or (d))")
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (e). Enter the lesser of the amount in column (a)\nor the amount in column (d).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_20", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_23", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text])
    return value(min(col_a, col_d), evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_25",
    type="money",
    mode="user_entry",
)
def annual_advance_payment_of_ptc_line_11f(context):
    form_text = embedded("(f) Annual advance payment of PTC (Form(s) 1095-A, line 33C)")
    src = instruction(
        "federal.source_documents.i8962.section_0034",
        "Column (f). Enter the APTC amount from Form 1095-A,\nline 33, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if not annual:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "annual_advance_payment_of_ptc",
        type="money",
        label="Annual advance payment of PTC (Form(s) 1095-A, line 33C)",
        description="Total advance premium tax credit from line 33, column C, of all your Forms 1095-A.",
    )
    return value(val, evidence=[src, gate, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_26",
    type="money",
    mode="user_entry",
)
def january_monthly_enrollment_premiums_line_12a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "monthly_enrollment_premiums",
        type="money",
        label="January monthly enrollment premiums (Form(s) 1095-A, line 21, column A)",
        description="January enrollment premiums from Form 1095-A, line 21, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_27",
    type="money",
    mode="user_entry",
)
def january_monthly_applicable_slcsp_premium_line_12b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "monthly_applicable_slcsp_premium",
        type="money",
        label="January monthly applicable SLCSP premium (Form(s) 1095-A, line 21, column B)",
        description="January applicable second lowest cost silver plan premium from Form 1095-A, line 21, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_28",
    type="money",
    mode="copied",
)
def january_monthly_contribution_amount_line_12c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_26", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_27", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    jan_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY"]
    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in jan_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in jan_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_29",
    type="money",
    mode="calculated",
    provides="monthly_maximum_premium_assistance",
)
def january_monthly_maximum_premium_assistance_line_12d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_27", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_28", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_30",
    type="money",
    mode="calculated",
    provides="monthly_ptc_allowed",
)
def january_monthly_ptc_allowed_line_12e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_26", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_29", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_january_taxpayer_enrollment_premium", type="money", label="Part V January taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_january_taxpayer_slcsp", type="money", label="Part V January taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_january_spouse_enrollment_premium", type="money", label="Part V January spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_january_spouse_slcsp", type="money", label="Part V January spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_31",
    type="money",
    mode="user_entry",
)
def january_monthly_advance_payment_of_ptc_line_12f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("12 January")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "monthly_advance_payment_of_ptc",
        type="money",
        label="January advance payment of PTC (Form(s) 1095-A, line 21, column C)",
        description="January advance premium tax credit from Form 1095-A, line 21, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_32",
    type="money",
    mode="user_entry",
)
def february_monthly_enrollment_premiums_line_13a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "february_monthly_enrollment_premiums",
        type="money",
        label="February monthly enrollment premiums (Form(s) 1095-A, line 22, column A)",
        description="February enrollment premiums from Form 1095-A, line 22, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_33",
    type="money",
    mode="user_entry",
)
def february_monthly_applicable_slcsp_premium_line_13b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "february_monthly_applicable_slcsp_premium",
        type="money",
        label="February monthly applicable SLCSP premium (Form(s) 1095-A, line 22, column B)",
        description="February applicable second lowest cost silver plan premium from Form 1095-A, line 22, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_34",
    type="money",
    mode="copied",
)
def february_monthly_contribution_amount_line_13c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_32", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_33", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    jan_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY"]
    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop is not None and not (tp_stop in jan_codes) and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop is not None and not (sp_stop in jan_codes) and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_35",
    type="money",
    mode="calculated",
    provides="february_monthly_maximum_premium_assistance",
)
def february_monthly_maximum_premium_assistance_line_13d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_33", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_34", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_36",
    type="money",
    mode="calculated",
    provides="february_monthly_ptc_allowed",
)
def february_monthly_ptc_allowed_line_13e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_32", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_35", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_february_taxpayer_enrollment_premium", type="money", label="Part V February taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_february_taxpayer_slcsp", type="money", label="Part V February taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_february_spouse_enrollment_premium", type="money", label="Part V February spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_february_spouse_slcsp", type="money", label="Part V February spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_37",
    type="money",
    mode="user_entry",
)
def february_monthly_advance_payment_of_ptc_line_13f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("13 February")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "february_monthly_advance_payment_of_ptc",
        type="money",
        label="February advance payment of PTC (Form(s) 1095-A, line 22, column C)",
        description="February advance premium tax credit from Form 1095-A, line 22, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_38",
    type="money",
    mode="user_entry",
)
def march_monthly_enrollment_premiums_line_14a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "march_monthly_enrollment_premiums",
        type="money",
        label="March monthly enrollment premiums (Form(s) 1095-A, line 23, column A)",
        description="March enrollment premiums from Form 1095-A, line 23, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_39",
    type="money",
    mode="user_entry",
)
def march_monthly_applicable_slcsp_premium_line_14b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "march_monthly_applicable_slcsp_premium",
        type="money",
        label="March monthly applicable SLCSP premium (Form(s) 1095-A, line 23, column B)",
        description="March applicable second lowest cost silver plan premium from Form 1095-A, line 23, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_40",
    type="money",
    mode="copied",
)
def march_monthly_contribution_amount_line_14c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_38", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_39", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    before_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                    "02", "2", "Feb", "February", "FEB", "FEBRUARY"]
    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop is not None and not (tp_stop in before_codes) and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop is not None and not (sp_stop in before_codes) and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_41",
    type="money",
    mode="calculated",
    provides="march_monthly_maximum_premium_assistance",
)
def march_monthly_maximum_premium_assistance_line_14d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_39", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_40", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_42",
    type="money",
    mode="calculated",
    provides="march_monthly_ptc_allowed",
)
def march_monthly_ptc_allowed_line_14e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_38", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_41", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_march_taxpayer_enrollment_premium", type="money", label="Part V March taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_march_taxpayer_slcsp", type="money", label="Part V March taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_march_spouse_enrollment_premium", type="money", label="Part V March spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_march_spouse_slcsp", type="money", label="Part V March spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_43",
    type="money",
    mode="user_entry",
)
def march_monthly_advance_payment_of_ptc_line_14f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("14 March")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "march_monthly_advance_payment_of_ptc",
        type="money",
        label="March advance payment of PTC (Form(s) 1095-A, line 23, column C)",
        description="March advance premium tax credit from Form 1095-A, line 23, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_44",
    type="money",
    mode="user_entry",
)
def april_monthly_enrollment_premiums_line_15a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "april_monthly_enrollment_premiums",
        type="money",
        label="April monthly enrollment premiums (Form(s) 1095-A, line 24, column A)",
        description="April enrollment premiums from Form 1095-A, line 24, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_45",
    type="money",
    mode="user_entry",
)
def april_monthly_applicable_slcsp_premium_line_15b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "april_monthly_applicable_slcsp_premium",
        type="money",
        label="April monthly applicable SLCSP premium (Form(s) 1095-A, line 24, column B)",
        description="April applicable second lowest cost silver plan premium from Form 1095-A, line 24, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_46",
    type="money",
    mode="copied",
)
def april_monthly_contribution_amount_line_15c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_44", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_45", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    before_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                    "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                    "03", "3", "Mar", "March", "MAR", "MARCH"]
    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop is not None and not (tp_stop in before_codes) and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop is not None and not (sp_stop in before_codes) and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_47",
    type="money",
    mode="calculated",
    provides="april_monthly_maximum_premium_assistance",
)
def april_monthly_maximum_premium_assistance_line_15d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_45", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_46", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_48",
    type="money",
    mode="calculated",
    provides="april_monthly_ptc_allowed",
)
def april_monthly_ptc_allowed_line_15e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_44", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_47", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_april_taxpayer_enrollment_premium", type="money", label="Part V April taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_april_taxpayer_slcsp", type="money", label="Part V April taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_april_spouse_enrollment_premium", type="money", label="Part V April spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_april_spouse_slcsp", type="money", label="Part V April spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_49",
    type="money",
    mode="user_entry",
)
def april_monthly_advance_payment_of_ptc_line_15f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("15 April")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "april_monthly_advance_payment_of_ptc",
        type="money",
        label="April advance payment of PTC (Form(s) 1095-A, line 24, column C)",
        description="April advance premium tax credit from Form 1095-A, line 24, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_50",
    type="money",
    mode="user_entry",
)
def may_monthly_enrollment_premiums_line_16a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "may_monthly_enrollment_premiums",
        type="money",
        label="May monthly enrollment premiums (Form(s) 1095-A, line 25, column A)",
        description="May enrollment premiums from Form 1095-A, line 25, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_51",
    type="money",
    mode="user_entry",
)
def may_monthly_applicable_slcsp_premium_line_16b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "may_monthly_applicable_slcsp_premium",
        type="money",
        label="May monthly applicable SLCSP premium (Form(s) 1095-A, line 25, column B)",
        description="May applicable second lowest cost silver plan premium from Form 1095-A, line 25, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_52",
    type="money",
    mode="copied",
)
def may_monthly_contribution_amount_line_16c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_50", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_51", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    before_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                    "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                    "03", "3", "Mar", "March", "MAR", "MARCH",
                    "04", "4", "Apr", "April", "APR", "APRIL"]
    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop is not None and not (tp_stop in before_codes) and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop is not None and not (sp_stop in before_codes) and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_53",
    type="money",
    mode="calculated",
    provides="may_monthly_maximum_premium_assistance",
)
def may_monthly_maximum_premium_assistance_line_16d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_51", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_52", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_54",
    type="money",
    mode="calculated",
    provides="may_monthly_ptc_allowed",
)
def may_monthly_ptc_allowed_line_16e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_50", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_53", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_may_taxpayer_enrollment_premium", type="money", label="Part V May taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_may_taxpayer_slcsp", type="money", label="Part V May taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_may_spouse_enrollment_premium", type="money", label="Part V May spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_may_spouse_slcsp", type="money", label="Part V May spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_55",
    type="money",
    mode="user_entry",
)
def may_monthly_advance_payment_of_ptc_line_16f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("16 May")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "may_monthly_advance_payment_of_ptc",
        type="money",
        label="May advance payment of PTC (Form(s) 1095-A, line 25, column C)",
        description="May advance premium tax credit from Form 1095-A, line 25, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_56",
    type="money",
    mode="user_entry",
)
def june_monthly_enrollment_premiums_line_17a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "june_monthly_enrollment_premiums",
        type="money",
        label="June monthly enrollment premiums (Form(s) 1095-A, line 26, column A)",
        description="June enrollment premiums from Form 1095-A, line 26, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_57",
    type="money",
    mode="user_entry",
)
def june_monthly_applicable_slcsp_premium_line_17b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "june_monthly_applicable_slcsp_premium",
        type="money",
        label="June monthly applicable SLCSP premium (Form(s) 1095-A, line 26, column B)",
        description="June applicable second lowest cost silver plan premium from Form 1095-A, line 26, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_58",
    type="money",
    mode="copied",
)
def june_monthly_contribution_amount_line_17c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_56", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_57", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    # Months on or before June (valid start months for a period covering June)
    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE"]
    # Months on or after June (valid stop months for a period covering June)
    stop_codes = ["06", "6", "Jun", "June", "JUN", "JUNE",
                  "07", "7", "Jul", "July", "JUL", "JULY",
                  "08", "8", "Aug", "August", "AUG", "AUGUST",
                  "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                  "10", "Oct", "October", "OCT", "OCTOBER",
                  "11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_59",
    type="money",
    mode="calculated",
    provides="june_monthly_maximum_premium_assistance",
)
def june_monthly_maximum_premium_assistance_line_17d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_57", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_58", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_60",
    type="money",
    mode="calculated",
    provides="june_monthly_ptc_allowed",
)
def june_monthly_ptc_allowed_line_17e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_56", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_59", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_june_taxpayer_enrollment_premium", type="money", label="Part V June taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_june_taxpayer_slcsp", type="money", label="Part V June taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_june_spouse_enrollment_premium", type="money", label="Part V June spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_june_spouse_slcsp", type="money", label="Part V June spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_61",
    type="money",
    mode="user_entry",
)
def june_monthly_advance_payment_of_ptc_line_17f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("17 June")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "june_monthly_advance_payment_of_ptc",
        type="money",
        label="June advance payment of PTC (Form(s) 1095-A, line 26, column C)",
        description="June advance premium tax credit from Form 1095-A, line 26, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_62",
    type="money",
    mode="user_entry",
)
def july_monthly_enrollment_premiums_line_18a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "july_monthly_enrollment_premiums",
        type="money",
        label="July monthly enrollment premiums (Form(s) 1095-A, line 27, column A)",
        description="July enrollment premiums from Form 1095-A, line 27, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_63",
    type="money",
    mode="user_entry",
)
def july_monthly_applicable_slcsp_premium_line_18b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "july_monthly_applicable_slcsp_premium",
        type="money",
        label="July monthly applicable SLCSP premium (Form(s) 1095-A, line 27, column B)",
        description="July applicable second lowest cost silver plan premium from Form 1095-A, line 27, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_64",
    type="money",
    mode="copied",
)
def july_monthly_contribution_amount_line_18c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_62", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_63", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY"]
    stop_codes = ["07", "7", "Jul", "July", "JUL", "JULY",
                  "08", "8", "Aug", "August", "AUG", "AUGUST",
                  "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                  "10", "Oct", "October", "OCT", "OCTOBER",
                  "11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_65",
    type="money",
    mode="calculated",
    provides="july_monthly_maximum_premium_assistance",
)
def july_monthly_maximum_premium_assistance_line_18d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_63", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_64", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_66",
    type="money",
    mode="calculated",
    provides="july_monthly_ptc_allowed",
)
def july_monthly_ptc_allowed_line_18e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_62", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_65", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_july_taxpayer_enrollment_premium", type="money", label="Part V July taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_july_taxpayer_slcsp", type="money", label="Part V July taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_july_spouse_enrollment_premium", type="money", label="Part V July spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_july_spouse_slcsp", type="money", label="Part V July spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_67",
    type="money",
    mode="user_entry",
)
def july_monthly_advance_payment_of_ptc_line_18f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("18 July")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "july_monthly_advance_payment_of_ptc",
        type="money",
        label="July advance payment of PTC (Form(s) 1095-A, line 27, column C)",
        description="July advance premium tax credit from Form 1095-A, line 27, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_68",
    type="money",
    mode="user_entry",
)
def august_monthly_enrollment_premiums_line_19a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "august_monthly_enrollment_premiums",
        type="money",
        label="August monthly enrollment premiums (Form(s) 1095-A, line 28, column A)",
        description="August enrollment premiums from Form 1095-A, line 28, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_69",
    type="money",
    mode="user_entry",
)
def august_monthly_applicable_slcsp_premium_line_19b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "august_monthly_applicable_slcsp_premium",
        type="money",
        label="August monthly applicable SLCSP premium (Form(s) 1095-A, line 28, column B)",
        description="August applicable second lowest cost silver plan premium from Form 1095-A, line 28, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_70",
    type="money",
    mode="copied",
)
def august_monthly_contribution_amount_line_19c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_68", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_69", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY",
                   "08", "8", "Aug", "August", "AUG", "AUGUST"]
    stop_codes = ["08", "8", "Aug", "August", "AUG", "AUGUST",
                  "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                  "10", "Oct", "October", "OCT", "OCTOBER",
                  "11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_71",
    type="money",
    mode="calculated",
    provides="august_monthly_maximum_premium_assistance",
)
def august_monthly_maximum_premium_assistance_line_19d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_69", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_70", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_72",
    type="money",
    mode="calculated",
    provides="august_monthly_ptc_allowed",
)
def august_monthly_ptc_allowed_line_19e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_68", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_71", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_august_taxpayer_enrollment_premium", type="money", label="Part V August taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_august_taxpayer_slcsp", type="money", label="Part V August taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_august_spouse_enrollment_premium", type="money", label="Part V August spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_august_spouse_slcsp", type="money", label="Part V August spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_73",
    type="money",
    mode="user_entry",
)
def august_monthly_advance_payment_of_ptc_line_19f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("19 August")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "august_monthly_advance_payment_of_ptc",
        type="money",
        label="August advance payment of PTC (Form(s) 1095-A, line 28, column C)",
        description="August advance premium tax credit from Form 1095-A, line 28, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_74",
    type="money",
    mode="user_entry",
)
def september_monthly_enrollment_premiums_line_20a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "september_monthly_enrollment_premiums",
        type="money",
        label="September monthly enrollment premiums (Form(s) 1095-A, line 29, column A)",
        description="September enrollment premiums from Form 1095-A, line 29, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_75",
    type="money",
    mode="user_entry",
)
def september_monthly_applicable_slcsp_premium_line_20b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "september_monthly_applicable_slcsp_premium",
        type="money",
        label="September monthly applicable SLCSP premium (Form(s) 1095-A, line 29, column B)",
        description="September applicable second lowest cost silver plan premium from Form 1095-A, line 29, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_76",
    type="money",
    mode="copied",
)
def september_monthly_contribution_amount_line_20c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_74", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_75", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY",
                   "08", "8", "Aug", "August", "AUG", "AUGUST",
                   "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER"]
    stop_codes = ["09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                  "10", "Oct", "October", "OCT", "OCTOBER",
                  "11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_77",
    type="money",
    mode="calculated",
    provides="september_monthly_maximum_premium_assistance",
)
def september_monthly_maximum_premium_assistance_line_20d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_75", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_76", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_78",
    type="money",
    mode="calculated",
    provides="september_monthly_ptc_allowed",
)
def september_monthly_ptc_allowed_line_20e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_74", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_77", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_september_taxpayer_enrollment_premium", type="money", label="Part V September taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_september_taxpayer_slcsp", type="money", label="Part V September taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_september_spouse_enrollment_premium", type="money", label="Part V September spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_september_spouse_slcsp", type="money", label="Part V September spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_79",
    type="money",
    mode="user_entry",
)
def september_monthly_advance_payment_of_ptc_line_20f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("20 September")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "september_monthly_advance_payment_of_ptc",
        type="money",
        label="September advance payment of PTC (Form(s) 1095-A, line 29, column C)",
        description="September advance premium tax credit from Form 1095-A, line 29, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_80",
    type="money",
    mode="user_entry",
)
def october_monthly_enrollment_premiums_line_21a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "october_monthly_enrollment_premiums",
        type="money",
        label="October monthly enrollment premiums (Form(s) 1095-A, line 30, column A)",
        description="October enrollment premiums from Form 1095-A, line 30, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_81",
    type="money",
    mode="user_entry",
)
def october_monthly_applicable_slcsp_premium_line_21b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "october_monthly_applicable_slcsp_premium",
        type="money",
        label="October monthly applicable SLCSP premium (Form(s) 1095-A, line 30, column B)",
        description="October applicable second lowest cost silver plan premium from Form 1095-A, line 30, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_82",
    type="money",
    mode="copied",
)
def october_monthly_contribution_amount_line_21c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_80", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_81", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY",
                   "08", "8", "Aug", "August", "AUG", "AUGUST",
                   "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                   "10", "Oct", "October", "OCT", "OCTOBER"]
    stop_codes = ["10", "Oct", "October", "OCT", "OCTOBER",
                  "11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_83",
    type="money",
    mode="calculated",
    provides="october_monthly_maximum_premium_assistance",
)
def october_monthly_maximum_premium_assistance_line_21d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_81", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_82", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_84",
    type="money",
    mode="calculated",
    provides="october_monthly_ptc_allowed",
)
def october_monthly_ptc_allowed_line_21e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_80", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_83", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_october_taxpayer_enrollment_premium", type="money", label="Part V October taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_october_taxpayer_slcsp", type="money", label="Part V October taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_october_spouse_enrollment_premium", type="money", label="Part V October spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_october_spouse_slcsp", type="money", label="Part V October spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_85",
    type="money",
    mode="user_entry",
)
def october_monthly_advance_payment_of_ptc_line_21f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("21 October")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "october_monthly_advance_payment_of_ptc",
        type="money",
        label="October advance payment of PTC (Form(s) 1095-A, line 30, column C)",
        description="October advance premium tax credit from Form 1095-A, line 30, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_86",
    type="money",
    mode="user_entry",
)
def november_monthly_enrollment_premiums_line_22a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "november_monthly_enrollment_premiums",
        type="money",
        label="November monthly enrollment premiums (Form(s) 1095-A, line 31, column A)",
        description="November enrollment premiums from Form 1095-A, line 31, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_87",
    type="money",
    mode="user_entry",
)
def november_monthly_applicable_slcsp_premium_line_22b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "november_monthly_applicable_slcsp_premium",
        type="money",
        label="November monthly applicable SLCSP premium (Form(s) 1095-A, line 31, column B)",
        description="November applicable second lowest cost silver plan premium from Form 1095-A, line 31, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_88",
    type="money",
    mode="copied",
)
def november_monthly_contribution_amount_line_22c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_86", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_87", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY",
                   "08", "8", "Aug", "August", "AUG", "AUGUST",
                   "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                   "10", "Oct", "October", "OCT", "OCTOBER",
                   "11", "Nov", "November", "NOV", "NOVEMBER"]
    stop_codes = ["11", "Nov", "November", "NOV", "NOVEMBER",
                  "12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_89",
    type="money",
    mode="calculated",
    provides="november_monthly_maximum_premium_assistance",
)
def november_monthly_maximum_premium_assistance_line_22d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_87", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_88", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_90",
    type="money",
    mode="calculated",
    provides="november_monthly_ptc_allowed",
)
def november_monthly_ptc_allowed_line_22e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_86", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_89", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_november_taxpayer_enrollment_premium", type="money", label="Part V November taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_november_taxpayer_slcsp", type="money", label="Part V November taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_november_spouse_enrollment_premium", type="money", label="Part V November spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_november_spouse_slcsp", type="money", label="Part V November spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_91",
    type="money",
    mode="user_entry",
)
def november_monthly_advance_payment_of_ptc_line_22f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("22 November")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "november_monthly_advance_payment_of_ptc",
        type="money",
        label="November advance payment of PTC (Form(s) 1095-A, line 31, column C)",
        description="November advance premium tax credit from Form 1095-A, line 31, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_92",
    type="money",
    mode="user_entry",
)
def december_monthly_enrollment_premiums_line_23a(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)')])
    form_text = embedded("(a) Monthly enrollment premiums (Form(s) 1095-A, lines 21–32, column A)")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (a). Enter on lines 12 through 23, column (a),\nthe amount of the monthly premiums reported on Form\n1095-A, lines 21 through 32, column A, for the\ncorresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "december_monthly_enrollment_premiums",
        type="money",
        label="December monthly enrollment premiums (Form(s) 1095-A, line 32, column A)",
        description="December enrollment premiums from Form 1095-A, line 32, column A, added together if you have more than one Form 1095-A, plus any allocated amounts from Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_93",
    type="money",
    mode="user_entry",
)
def december_monthly_applicable_slcsp_premium_line_23b(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)')])
    form_text = embedded("(b) Monthly applicable SLCSP premium (Form(s) 1095-A, lines 21–32, column B)")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (b). Enter on lines 12 through 23, column (b),\nthe amount of the monthly applicable SLCSP premium\nreported on Form 1095-A, lines 21 through 32, column B,\nfor the corresponding month.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "december_monthly_applicable_slcsp_premium",
        type="money",
        label="December monthly applicable SLCSP premium (Form(s) 1095-A, line 32, column B)",
        description="December applicable second lowest cost silver plan premium from Form 1095-A, line 32, column B (corrected if missing or wrong; one form's amount per state coverage family, plus allocations from Part IV).",
    )
    return value(val, evidence=[src, gate, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_94",
    type="money",
    mode="copied",
)
def december_monthly_contribution_amount_line_23c(context):
    form_text = embedded("(c) Monthly contribution amount (amount from line 8b or alternative marriage monthly calculation)")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (c). If you did not complete Part V, enter on lines\n12 through 23, column (c), your monthly contribution\namount from line 8b.",
    )
    blank_rule = instruction(
        "federal.source_documents.i8962.section_0035",
        "If columns (a) and (b) of any of lines\n12 through 23 are blank, leave column (c) of the\ncorresponding line blank.",
    )
    part_v = instruction(
        "federal.source_documents.i8962.section_0035",
        "If you completed Part V, see Pub. 974 for how to\ncomplete column (c).",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_92", type="money")
    col_b = field(context, "federal.source_documents.f8962.page_1.field_93", type="money")
    if col_a is None and col_b is None:
        return no_value(evidence=[blank_rule, form_text, row_text])

    start_codes = ["01", "1", "Jan", "January", "JAN", "JANUARY",
                   "02", "2", "Feb", "February", "FEB", "FEBRUARY",
                   "03", "3", "Mar", "March", "MAR", "MARCH",
                   "04", "4", "Apr", "April", "APR", "APRIL",
                   "05", "5", "May", "MAY",
                   "06", "6", "Jun", "June", "JUN", "JUNE",
                   "07", "7", "Jul", "July", "JUL", "JULY",
                   "08", "8", "Aug", "August", "AUG", "AUGUST",
                   "09", "9", "Sep", "Sept", "September", "SEP", "SEPT", "SEPTEMBER",
                   "10", "Oct", "October", "OCT", "OCTOBER",
                   "11", "Nov", "November", "NOV", "NOVEMBER",
                   "12", "Dec", "December", "DEC", "DECEMBER"]
    stop_codes = ["12", "Dec", "December", "DEC", "DECEMBER"]

    tp_size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    sp_size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    tp_covers = False
    sp_covers = False
    tp_amt = None
    sp_amt = None
    if tp_size is not None:
        tp_start = field(context, "federal.source_documents.f8962.page_2.field_33", type="text")
        tp_stop = field(context, "federal.source_documents.f8962.page_2.field_34", type="text")
        tp_amt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
        if tp_start in start_codes and tp_stop in stop_codes and tp_amt is not None:
            tp_covers = True
    if sp_size is not None:
        sp_start = field(context, "federal.source_documents.f8962.page_2.field_37", type="text")
        sp_stop = field(context, "federal.source_documents.f8962.page_2.field_38", type="text")
        sp_amt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
        if sp_start in start_codes and sp_stop in stop_codes and sp_amt is not None:
            sp_covers = True

    if tp_covers and sp_covers:
        return value(tp_amt + sp_amt, evidence=[part_v, form_text, row_text])
    if tp_covers:
        return value(tp_amt, evidence=[part_v, form_text, row_text])
    if sp_covers:
        return value(sp_amt, evidence=[part_v, form_text, row_text])

    line_8b = field(context, "federal.source_documents.f8962.page_1.field_15", type="money")
    if line_8b is None:
        return no_value(evidence=[src, form_text, row_text])
    return value(line_8b, evidence=[src, blank_rule, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_95",
    type="money",
    mode="calculated",
    provides="december_monthly_maximum_premium_assistance",
)
def december_monthly_maximum_premium_assistance_line_23d(context):
    form_text = embedded("(d) Monthly maximum premium assistance (subtract (c) from (b); if zero or less, enter -0-)")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (d). Subtract the amount in column (c) from the\namount in column (b). If the result is zero or less, enter -0-.",
    )
    col_b = field(context, "federal.source_documents.f8962.page_1.field_93", type="money")
    col_c = field(context, "federal.source_documents.f8962.page_1.field_94", type="money", blank="zero")
    if col_b is None:
        return no_value(evidence=[src, form_text, row_text])
    result = col_b - col_c
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_96",
    type="money",
    mode="calculated",
    provides="december_monthly_ptc_allowed",
)
def december_monthly_ptc_allowed_line_23e(context):
    form_text = embedded("(e) Monthly PTC allowed (smaller of (a) or (d))")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (e). Enter for each month the lesser of the\namount in column (a) or the amount in column (d) for that\nmonth.",
    )
    col_a = field(context, "federal.source_documents.f8962.page_1.field_92", type="money")
    col_d = field(context, "federal.source_documents.f8962.page_1.field_95", type="money")
    if col_a is None or col_d is None:
        return no_value(evidence=[src, form_text, row_text])
    # Pub. 974 Part V: when both spouses have separate pre-marriage coverage in the same month,
    # compute each spouse's PTC independently (min(prem, max(0, slcsp - alt_contrib))) before summing.
    tp_alt = field(context, "federal.source_documents.f8962.page_2.field_32", type="money")
    sp_alt = field(context, "federal.source_documents.f8962.page_2.field_36", type="money")
    if tp_alt is not None and sp_alt is not None:
        tp_prem = fact(context, "part_v_december_taxpayer_enrollment_premium", type="money", label="Part V December taxpayer pre-marriage enrollment premium")
        tp_slcsp = fact(context, "part_v_december_taxpayer_slcsp", type="money", label="Part V December taxpayer pre-marriage SLCSP")
        sp_prem = fact(context, "part_v_december_spouse_enrollment_premium", type="money", label="Part V December spouse pre-marriage enrollment premium")
        sp_slcsp = fact(context, "part_v_december_spouse_slcsp", type="money", label="Part V December spouse pre-marriage SLCSP")
        if tp_prem is not None and tp_slcsp is not None and sp_prem is not None and sp_slcsp is not None:
            tp_ptc = min(tp_prem, max(dollars(0), tp_slcsp - tp_alt))
            sp_ptc = min(sp_prem, max(dollars(0), sp_slcsp - sp_alt))
            return value(tp_ptc + sp_ptc, evidence=[src, form_text, row_text])
    return value(min(col_a, col_d), evidence=[src, form_text, row_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_97",
    type="money",
    mode="user_entry",
)
def december_monthly_advance_payment_of_ptc_line_23f(context):
    form_text = embedded("(f) Monthly advance payment of PTC (Form(s) 1095-A, lines 21–32, column C)")
    row_text = embedded("23 December")
    src = instruction(
        "federal.source_documents.i8962.section_0035",
        "Column (f). Enter on lines 12 through 23, column (f), the\namount of the monthly APTC reported on Form 1095-A,\nlines 21 through 32, column C.",
    )
    gate = instruction(
        "federal.source_documents.i8962.section_0034",
        "Note: If you checked “Yes” on line 10 and you are\ncompleting line 11, do not complete lines 12 through 23.",
    )
    monthly = field(context, "federal.source_documents.f8962.page_1.field_19", type="boolean")
    if not monthly:
        return no_value(evidence=[gate, form_text, row_text])
    val = fact(
        context,
        "december_monthly_advance_payment_of_ptc",
        type="money",
        label="December advance payment of PTC (Form(s) 1095-A, line 32, column C)",
        description="December advance premium tax credit from Form 1095-A, line 32, column C, added together if you have more than one Form 1095-A, including only amounts allocated to you in Part IV.",
    )
    return value(val, evidence=[src, gate, form_text, row_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_98",
    type="money",
    mode="calculated",
    provides="total_ptc_allowed",
)
def total_ptc_line_24(context):
    form_text = embedded("24 Total PTC. Enter the amount from line 11, column (e), or add lines 12 through 23, column (e), and enter the total here")
    src = instruction(
        "federal.source_documents.i8962.section_0036",
        "Enter the amount from line 11(e) or add lines 12(e)",
    )
    mfs_src = instruction(
        "federal.source_documents.i8962.section_0035",
        "\u201c-0- \u201d on line 24, and enter the total of lines 12 through 23,",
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
    if status == "married_filing_separately":
        exception = field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean")
        if not exception:
            return value(dollars(0), evidence=[mfs_src, embedded("If you qualify, check the box"), form_text])
    line_5 = field(context, "federal.source_documents.f8962.page_1.field_12", type="rate")
    if line_5 is not None and line_5 < 1.0:
        is_dep = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: You as a dependent")
        if is_dep:
            return value(dollars(0), evidence=[src, form_text])
        qual_below_100 = fact(
            context,
            "ptc_below_100_fpl_exception_met",
            type="boolean",
            label="Do you meet all requirements of a below-100%-FPL exception (Estimated household income at least 100% of FPL with APTC paid, OR lawfully present alien ineligible for Medicaid)?",
        )
        if not qual_below_100:
            return value(dollars(0), evidence=[src, form_text])
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if annual:
        line_11e = field(context, "federal.source_documents.f8962.page_1.field_24", type="money")
        if line_11e is None:
            return no_value(evidence=[src, form_text])
        return value(line_11e, evidence=[src, form_text])
    m1 = field(context, "federal.source_documents.f8962.page_1.field_30", type="money", blank="zero")
    m2 = field(context, "federal.source_documents.f8962.page_1.field_36", type="money", blank="zero")
    m3 = field(context, "federal.source_documents.f8962.page_1.field_42", type="money", blank="zero")
    m4 = field(context, "federal.source_documents.f8962.page_1.field_48", type="money", blank="zero")
    m5 = field(context, "federal.source_documents.f8962.page_1.field_54", type="money", blank="zero")
    m6 = field(context, "federal.source_documents.f8962.page_1.field_60", type="money", blank="zero")
    m7 = field(context, "federal.source_documents.f8962.page_1.field_66", type="money", blank="zero")
    m8 = field(context, "federal.source_documents.f8962.page_1.field_72", type="money", blank="zero")
    m9 = field(context, "federal.source_documents.f8962.page_1.field_78", type="money", blank="zero")
    m10 = field(context, "federal.source_documents.f8962.page_1.field_84", type="money", blank="zero")
    m11 = field(context, "federal.source_documents.f8962.page_1.field_90", type="money", blank="zero")
    m12 = field(context, "federal.source_documents.f8962.page_1.field_96", type="money", blank="zero")
    total = m1 + m2 + m3 + m4 + m5 + m6 + m7 + m8 + m9 + m10 + m11 + m12
    return value(total, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_99",
    type="money",
    mode="calculated",
    provides="total_advance_payment_of_ptc",
)
def total_advance_payment_line_25(context):
    form_text = embedded("25 Advance payment of PTC. Enter the amount from line 11, column (f), or add lines 12 through 23, column (f), and enter the total here")
    src = instruction(
        "federal.source_documents.i8962.section_0038",
        "Enter the amount from line 11(f) or add lines 12(f) through",
    )
    annual = field(context, "federal.source_documents.f8962.page_1.field_18", type="boolean")
    if annual:
        line_11f = field(context, "federal.source_documents.f8962.page_1.field_25", type="money")
        if line_11f is None:
            return no_value(evidence=[src, form_text])
        return value(line_11f, evidence=[src, form_text])
    m1 = field(context, "federal.source_documents.f8962.page_1.field_31", type="money", blank="zero")
    m2 = field(context, "federal.source_documents.f8962.page_1.field_37", type="money", blank="zero")
    m3 = field(context, "federal.source_documents.f8962.page_1.field_43", type="money", blank="zero")
    m4 = field(context, "federal.source_documents.f8962.page_1.field_49", type="money", blank="zero")
    m5 = field(context, "federal.source_documents.f8962.page_1.field_55", type="money", blank="zero")
    m6 = field(context, "federal.source_documents.f8962.page_1.field_61", type="money", blank="zero")
    m7 = field(context, "federal.source_documents.f8962.page_1.field_67", type="money", blank="zero")
    m8 = field(context, "federal.source_documents.f8962.page_1.field_73", type="money", blank="zero")
    m9 = field(context, "federal.source_documents.f8962.page_1.field_79", type="money", blank="zero")
    m10 = field(context, "federal.source_documents.f8962.page_1.field_85", type="money", blank="zero")
    m11 = field(context, "federal.source_documents.f8962.page_1.field_91", type="money", blank="zero")
    m12 = field(context, "federal.source_documents.f8962.page_1.field_97", type="money", blank="zero")
    total = m1 + m2 + m3 + m4 + m5 + m6 + m7 + m8 + m9 + m10 + m11 + m12
    return value(total, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_100",
    type="money",
    mode="calculated",
    provides="net_ptc",
)
def net_ptc_line_26(context):
    form_text = embedded("26 Net PTC. If line 24 is greater than line 25, subtract line 25 from line 24. Enter the difference here and on Schedule 3 (Form 1040), line 9. If line 24 equals line 25, enter -0-. Stop here. If line 25 is greater than line 24, leave this line blank and continue to line 27")
    src = instruction(
        "federal.source_documents.i8962.section_0039",
        "If line 24 is greater than line 25, subtract line 25 from",
    )
    src_eq = instruction(
        "federal.source_documents.i8962.section_0039",
        "line 25, enter -0- on line 26 and skip lines 27 through 29.",
    )
    src_blank = instruction(
        "federal.source_documents.i8962.section_0039",
        "If line 25 is greater than line 24, leave line 26 blank and",
    )
    line_24 = field(context, "federal.source_documents.f8962.page_1.field_98", type="money")
    line_25 = field(context, "federal.source_documents.f8962.page_1.field_99", type="money", blank="zero")
    if line_24 is None:
        return no_value(evidence=[src, form_text])
    if line_24 > line_25:
        line_9_yes = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
        if line_9_yes is True:
            l35a = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
            l36a = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
            if l35a is not None or l36a is not None:
                return value(dollars(0), evidence=[src, form_text])
        return value(line_24 - line_25, evidence=[src, form_text])
    if line_24 == line_25:
        return value(dollars(0), evidence=[src_eq, form_text])
    return no_value(evidence=[src_blank, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_1.field_101",
    type="money",
    mode="calculated",
    provides="excess_advance_payment_of_ptc",
)
def excess_advance_payment_line_27(context):
    form_text = embedded("27 Excess advance payment of PTC. If line 25 is greater than line 24, subtract line 24 from line 25. Enter the difference here")
    src = instruction(
        "federal.source_documents.i8962.section_0041",
        "If line 25 is greater than line 24, subtract line 24 from",
    )
    line_24 = field(context, "federal.source_documents.f8962.page_1.field_98", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f8962.page_1.field_99", type="money")
    if line_25 is None:
        return no_value(evidence=[src, form_text])
    if line_25 > line_24:
        return value(line_25 - line_24, evidence=[src, form_text])
    return no_value(evidence=[src, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_1.field_102",
    type="money",
    mode="calculated",
    provides="repayment_limitation",
)
def repayment_limitation_f8962(context):
    form_text = embedded("Repayment limitation (see instructions)")
    src = instruction(
        "federal.source_documents.i8962.section_0042",
        "Enter the appropriate amount from\nTable 5 on line 28.",
    )
    src_400 = instruction(
        "federal.source_documents.i8962.section_0042",
        "If your entry on Form 8962, line 5, is 400 or more, there\nis no repayment limitation.",
    )
    src_blank = instruction(
        "federal.source_documents.i8962.section_0042",
        "Leave line 28 blank and enter the\namount from line 27 on line 29.",
    )
    src_band_200 = instruction(
        "federal.source_documents.i8962.section_0043",
        "At least 200 but less than\n300",
    )
    src_band_300 = instruction(
        "federal.source_documents.i8962.section_0043",
        "At least 300 but less than\n400",
    )
    src_table = instruction(
        "federal.source_documents.i8962.section_0043",
        "THEN enter on line 28 . . . . . .",
    )

    line_27 = field(context, "federal.source_documents.f8962.page_1.field_101", type="money")
    if line_27 is None:
        return no_value(evidence=[src, form_text])

    line_5 = field(context, "federal.source_documents.f8962.page_1.field_12", type="rate")
    if line_5 is None:
        return no_value(evidence=[src, form_text])

    hundred = 400 - 300
    scaled = line_5 * hundred
    if scaled >= 400:
        return no_value(evidence=[src_400, src_blank, src_band_300, form_text])

    key_pct = hundred
    if scaled >= 300:
        key_pct = 300
    elif scaled >= 200:
        key_pct = 200

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Your filing status for 2025.",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status is None:
        return no_value(evidence=[src, src_table, form_text])

    key_status = "other"
    if status == "single":
        key_status = "single"

    limit = lookup(
        context,
        "federal.form8962.table_5",
        keys=[key_pct, key_status],
        type="money",
        column="repayment_limitation",
    )
    if limit is None:
        return no_value(evidence=[src, src_table, form_text])
    return value(
        limit,
        evidence=[src, src_band_200, src_band_300, src_table, src_400, form_text],
    )

@field_rule(
    target="federal.source_documents.f8962.page_1.field_103",
    type="money",
    mode="calculated",
    provides="excess_advance_ptc_repayment",
)
def excess_advance_ptc_repayment_line_29(context):
    form_text = embedded(
        "Excess advance PTC repayment. Enter the smaller of line 27 or line 28 here and on Schedule 2 (Form 1040), line 1a"
    )
    src = instruction(
        "federal.source_documents.i8962.section_0044",
        "Enter the smaller of line 27 or line 28.",
    )
    src_blank = instruction(
        "federal.source_documents.i8962.section_0044",
        "If line 28 is blank,\nenter the amount from line 27 on line 29.",
    )
    line_27 = field(context, "federal.source_documents.f8962.page_1.field_101", type="money")
    if line_27 is None:
        return no_value(evidence=[src, form_text])
    line_28 = field(context, "federal.source_documents.f8962.page_1.field_102", type="money")
    if line_28 is None:
        return value(line_27, evidence=[src_blank, form_text])
    return value(min(line_27, line_28), evidence=[src, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_1",
    type="text",
    mode="user_entry",
)
def allocation_1_policy_number_line_30a(context):
    form_text = embedded("(a) Policy Number (Form 1095-A, line 2)")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Marketplace-assigned policy number from Form 1095-A,",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_policy_number",
        type="text",
        label="Allocation 1: policy number (Form 1095-A, line 2)",
        description="Marketplace-assigned policy number from Form 1095-A, line 2, for the first policy you are allocating with another taxpayer. If longer than 15 characters, enter only the last 15.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_2",
    type="text",
    mode="user_entry",
)
def allocation_1_other_taxpayer_ssn_line_30b(context):
    form_text = embedded("(b) SSN of other taxpayer")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "taxpayer with whom you are allocating policy amounts.",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_other_taxpayer_ssn",
        type="text",
        label="Allocation 1: SSN of the other taxpayer",
        description="SSN of the taxpayer with whom you are allocating policy amounts for the first allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_3",
    type="text",
    mode="user_entry",
)
def allocation_1_start_month_line_30c(context):
    form_text = embedded("(c) Allocation start month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (c). Enter the first month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_start_month",
        type="text",
        label="Allocation 1: start month (two digits, e.g. 01)",
        description="First month you are allocating policy amounts for the first allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_4",
    type="text",
    mode="user_entry",
)
def allocation_1_stop_month_line_30d(context):
    form_text = embedded("(d) Allocation stop month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (d). Enter the last month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_stop_month",
        type="text",
        label="Allocation 1: stop month (two digits, e.g. 06)",
        description="Last month you are allocating policy amounts for the first allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_5",
    type="rate",
    mode="user_entry",
)
def allocation_1_premium_percentage_line_30e(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(e) Premium Percentage')])
    form_text = embedded("(e) Premium Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "enter your allocation percentage for that policy in column (e).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_premium_percentage",
        type="rate",
        label="Allocation 1: premium allocation percentage",
        description="Your allocation percentage of the enrollment premiums (Form 1095-A, column A) as a decimal rounded to two places, e.g. 0.40. Leave blank if your allocation situation does not allocate enrollment premiums.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_6",
    type="rate",
    mode="user_entry",
)
def allocation_1_slcsp_percentage_line_30f(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(f) SLCSP Percentage')])
    form_text = embedded("(f) SLCSP Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (f). If your allocation",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_slcsp_percentage",
        type="rate",
        label="Allocation 1: SLCSP allocation percentage",
        description="Your allocation percentage of the applicable SLCSP premium (Form 1095-A, column B) as a decimal rounded to two places, e.g. 0.67. Only for Allocation Situation 1 or 4; otherwise leave blank.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_7",
    type="rate",
    mode="user_entry",
)
def allocation_1_aptc_percentage_line_30g(context):
    form_text = embedded("(g) Advance Payment of the PTC")
    form_text2 = embedded("Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared a policy with another taxpayer in one of the",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "allocation percentage for that policy in column (g).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text, form_text2])
    val = fact(
        context,
        "allocation_advance_payment_ptc_percentage",
        type="rate",
        label="Allocation 1: APTC allocation percentage",
        description="Your allocation percentage of the advance PTC (Form 1095-A, column C) as a decimal rounded to two places, e.g. 0.80. Leave blank if your allocation situation does not allocate APTC.",
    )
    return value(val, evidence=[src, gate, form_text, form_text2])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_8",
    type="text",
    mode="user_entry",
)
def allocation_2_policy_number_line_31a(context):
    form_text = embedded("(a) Policy Number (Form 1095-A, line 2)")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Marketplace-assigned policy number from Form 1095-A,",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_policy_number",
        type="text",
        label="Allocation 2: policy number (Form 1095-A, line 2)",
        description="Marketplace-assigned policy number from Form 1095-A, line 2, for the second separate allocation, if any. If longer than 15 characters, enter only the last 15. Leave blank if you have no second allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_9",
    type="text",
    mode="user_entry",
)
def allocation_2_other_taxpayer_ssn_line_31b(context):
    form_text = embedded("(b) SSN of other taxpayer")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "taxpayer with whom you are allocating policy amounts.",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_other_taxpayer_ssn",
        type="text",
        label="Allocation 2: SSN of the other taxpayer",
        description="SSN of the taxpayer with whom you are allocating policy amounts for the second allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_10",
    type="text",
    mode="user_entry",
)
def allocation_2_start_month_line_31c(context):
    form_text = embedded("(c) Allocation start month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (c). Enter the first month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_start_month",
        type="text",
        label="Allocation 2: start month (two digits, e.g. 07)",
        description="First month you are allocating policy amounts for the second allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_11",
    type="text",
    mode="user_entry",
)
def allocation_2_stop_month_line_31d(context):
    form_text = embedded("(d) Allocation stop month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (d). Enter the last month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_stop_month",
        type="text",
        label="Allocation 2: stop month (two digits, e.g. 12)",
        description="Last month you are allocating policy amounts for the second allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_12",
    type="rate",
    mode="user_entry",
)
def allocation_2_premium_percentage_line_31e(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(e) Premium Percentage')])
    form_text = embedded("(e) Premium Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "enter your allocation percentage for that policy in column (e).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_premium_percentage",
        type="rate",
        label="Allocation 2: premium allocation percentage",
        description="Your allocation percentage of the enrollment premiums (Form 1095-A, column A) for the second allocation, as a decimal rounded to two places, e.g. 0.40. Leave blank if your allocation situation does not allocate enrollment premiums.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_13",
    type="rate",
    mode="user_entry",
)
def allocation_2_slcsp_percentage_line_31f(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(f) SLCSP Percentage')])
    form_text = embedded("(f) SLCSP Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (f). If your allocation",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_2_slcsp_percentage",
        type="rate",
        label="Allocation 2: SLCSP allocation percentage",
        description="Your allocation percentage of the applicable SLCSP premium (Form 1095-A, column B) for the second allocation, as a decimal rounded to two places, e.g. 0.67. Only for Allocation Situation 1 or 4; otherwise leave blank.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_14",
    type="rate",
    mode="user_entry",
)
def allocation_2_aptc_percentage_line_31g(context):
    form_text = embedded("(g) Advance Payment of the PTC")
    form_text2 = embedded("Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "allocation percentage for that policy in column (g).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text, form_text2])
    val = fact(
        context,
        "allocation_2_advance_payment_ptc_percentage",
        type="rate",
        label="Allocation 2: APTC allocation percentage",
        description="Your allocation percentage of the advance PTC (Form 1095-A, column C) for the second allocation, as a decimal rounded to two places, e.g. 0.80. Leave blank if your allocation situation does not allocate APTC.",
    )
    return value(val, evidence=[src, gate, form_text, form_text2])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_15",
    type="text",
    mode="user_entry",
)
def allocation_3_policy_number_line_32a(context):
    form_text = embedded("(a) Policy Number (Form 1095-A, line 2)")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Marketplace-assigned policy number from Form 1095-A,",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_policy_number",
        type="text",
        label="Allocation 3: policy number (Form 1095-A, line 2)",
        description="Marketplace-assigned policy number from Form 1095-A, line 2, for the third separate allocation, if any. If longer than 15 characters, enter only the last 15. Leave blank if you have no third allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_16",
    type="text",
    mode="user_entry",
)
def allocation_3_other_taxpayer_ssn_line_32b(context):
    form_text = embedded("(b) SSN of other taxpayer")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "taxpayer with whom you are allocating policy amounts.",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_other_taxpayer_ssn",
        type="text",
        label="Allocation 3: SSN of the other taxpayer",
        description="SSN of the taxpayer with whom you are allocating policy amounts for the third allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_17",
    type="text",
    mode="user_entry",
)
def allocation_3_start_month_line_32c(context):
    form_text = embedded("(c) Allocation start month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (c). Enter the first month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_start_month",
        type="text",
        label="Allocation 3: start month (two digits, e.g. 01)",
        description="First month you are allocating policy amounts for the third allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_18",
    type="text",
    mode="user_entry",
)
def allocation_3_stop_month_line_32d(context):
    form_text = embedded("(d) Allocation stop month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (d). Enter the last month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_stop_month",
        type="text",
        label="Allocation 3: stop month (two digits, e.g. 12)",
        description="Last month you are allocating policy amounts for the third allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_19",
    type="rate",
    mode="user_entry",
)
def allocation_3_premium_percentage_line_32e(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(e) Premium Percentage')])
    form_text = embedded("(e) Premium Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "enter your allocation percentage for that policy in column (e).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_premium_percentage",
        type="rate",
        label="Allocation 3: premium allocation percentage",
        description="Your allocation percentage of the enrollment premiums (Form 1095-A, column A) for the third allocation, as a decimal rounded to two places, e.g. 0.40. Leave blank if your allocation situation does not allocate enrollment premiums.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_20",
    type="rate",
    mode="user_entry",
)
def allocation_3_slcsp_percentage_line_32f(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(f) SLCSP Percentage')])
    form_text = embedded("(f) SLCSP Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (f). If your allocation",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_3_slcsp_percentage",
        type="rate",
        label="Allocation 3: SLCSP allocation percentage",
        description="Your allocation percentage of the applicable SLCSP premium (Form 1095-A, column B) for the third allocation, as a decimal rounded to two places, e.g. 0.67. Only for Allocation Situation 1 or 4; otherwise leave blank.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_21",
    type="rate",
    mode="user_entry",
)
def allocation_3_aptc_percentage_line_32g(context):
    form_text = embedded("(g) Advance Payment of the PTC")
    form_text2 = embedded("Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "allocation percentage for that policy in column (g).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text, form_text2])
    val = fact(
        context,
        "allocation_3_advance_payment_ptc_percentage",
        type="rate",
        label="Allocation 3: APTC allocation percentage",
        description="Your allocation percentage of the advance PTC (Form 1095-A, column C) for the third allocation, as a decimal rounded to two places, e.g. 0.80. Leave blank if your allocation situation does not allocate APTC.",
    )
    return value(val, evidence=[src, gate, form_text, form_text2])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_22",
    type="text",
    mode="user_entry",
)
def allocation_4_policy_number_line_33a(context):
    form_text = embedded("(a) Policy Number (Form 1095-A, line 2)")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Marketplace-assigned policy number from Form 1095-A,",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_policy_number",
        type="text",
        label="Allocation 4: policy number (Form 1095-A, line 2)",
        description="Marketplace-assigned policy number from Form 1095-A, line 2, for the fourth separate allocation, if any. If longer than 15 characters, enter only the last 15. Leave blank if you have no fourth allocation.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_23",
    type="text",
    mode="user_entry",
)
def allocation_4_other_taxpayer_ssn_line_33b(context):
    form_text = embedded("(b) SSN of other taxpayer")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "taxpayer with whom you are allocating policy amounts.",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_other_taxpayer_ssn",
        type="text",
        label="Allocation 4: SSN of the other taxpayer",
        description="SSN of the taxpayer with whom you are allocating policy amounts for the fourth allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_24",
    type="text",
    mode="user_entry",
)
def allocation_4_start_month_line_33c(context):
    form_text = embedded("(c) Allocation start month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (c). Enter the first month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_start_month",
        type="text",
        label="Allocation 4: start month (two digits, e.g. 01)",
        description="First month you are allocating policy amounts for the fourth allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_25",
    type="text",
    mode="user_entry",
)
def allocation_4_stop_month_line_33d(context):
    form_text = embedded("(d) Allocation stop month")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (d). Enter the last month",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_stop_month",
        type="text",
        label="Allocation 4: stop month (two digits, e.g. 12)",
        description="Last month you are allocating policy amounts for the fourth allocation, if any.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_26",
    type="rate",
    mode="user_entry",
)
def allocation_4_premium_percentage_line_33e(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(e) Premium Percentage')])
    form_text = embedded("(e) Premium Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "enter your allocation percentage for that policy in column (e).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_premium_percentage",
        type="rate",
        label="Allocation 4: premium allocation percentage",
        description="Your allocation percentage of the enrollment premiums (Form 1095-A, column A) for the fourth allocation, as a decimal rounded to two places, e.g. 0.40. Leave blank if your allocation situation does not allocate enrollment premiums.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_27",
    type="rate",
    mode="user_entry",
)
def allocation_4_slcsp_percentage_line_33f(context):
    _mfs_st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if _mfs_st == "married_filing_separately":
        if not field(context, "federal.source_documents.f8962.page_1.field_3", type="boolean"):
            return no_value(evidence=[embedded('(f) SLCSP Percentage')])
    form_text = embedded("(f) SLCSP Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "Lines 30 through 33, column (f). If your allocation",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text])
    val = fact(
        context,
        "allocation_4_slcsp_percentage",
        type="rate",
        label="Allocation 4: SLCSP allocation percentage",
        description="Your allocation percentage of the applicable SLCSP premium (Form 1095-A, column B) for the fourth allocation, as a decimal rounded to two places, e.g. 0.67. Only for Allocation Situation 1 or 4; otherwise leave blank.",
    )
    return value(val, evidence=[src, gate, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_28",
    type="rate",
    mode="user_entry",
)
def allocation_4_aptc_percentage_line_33g(context):
    form_text = embedded("(g) Advance Payment of the PTC")
    form_text2 = embedded("Percentage")
    gate = instruction(
        "federal.source_documents.i8962.section_0052",
        "If you shared multiple policies during the year or must",
    )
    src = instruction(
        "federal.source_documents.i8962.section_0052",
        "allocation percentage for that policy in column (g).",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not allocating:
        return no_value(evidence=[gate, form_text, form_text2])
    val = fact(
        context,
        "allocation_4_advance_payment_ptc_percentage",
        type="rate",
        label="Allocation 4: APTC allocation percentage",
        description="Your allocation percentage of the advance PTC (Form 1095-A, column C) for the fourth allocation, as a decimal rounded to two places, e.g. 0.80. Leave blank if your allocation situation does not allocate APTC.",
    )
    return value(val, evidence=[src, gate, form_text, form_text2])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_29",
    type="boolean",
    mode="choice",
)
def line_34_completed_allocations_yes(context):
    form_text = embedded(
        "Yes. Multiply the amounts on Form 1095-A by the allocation percentages entered by policy. Add all allocated policy amounts and"
    )
    src = instruction(
        "federal.source_documents.i8962.section_0053",
        "If you have completed your required allocations of policy\namounts shown on Forms 1095-A using lines 30 through\n33, check \u201cYes\u201d on line 34.",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    policy_1 = field(context, "federal.source_documents.f8962.page_2.field_1", type="text")
    if not allocating or policy_1 is None:
        return no_value(evidence=[src, form_text])
    selected = choice(
        context,
        "completed_all_policy_amount_allocations",
        label="Did lines 30 through 33 cover all your required policy allocations?",
        description="Answer Yes if all your required allocations of Form 1095-A policy amounts fit on lines 30 through 33. Answer No if you must make more than four allocations; you must then attach a statement with the same information for each additional allocation.",
        options={"yes": "Yes", "no": "No"},
    )
    return value(selected == "yes", evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_30",
    type="boolean",
    mode="choice",
)
def line_34_completed_allocations_no(context):
    form_text = embedded("No. See the instructions to report additional policy amount allocations.")
    src = instruction(
        "federal.source_documents.i8962.section_0053",
        "If you must make more than\nfour allocations of policy amounts shown on Forms\n1095-A, check \u201cNo\u201d on line 34",
    )
    allocating = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    policy_1 = field(context, "federal.source_documents.f8962.page_2.field_1", type="text")
    if not allocating or policy_1 is None:
        return no_value(evidence=[src, form_text])
    selected = choice(
        context,
        "completed_all_policy_amount_allocations",
        label="Did lines 30 through 33 cover all your required policy allocations?",
        description="Answer Yes if all your required allocations of Form 1095-A policy amounts fit on lines 30 through 33. Answer No if you must make more than four allocations; you must then attach a statement with the same information for each additional allocation.",
        options={"yes": "Yes", "no": "No"},
    )
    return value(selected == "no", evidence=[src, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_31",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_alternative_family_size_line_35a(context):
    form_text = embedded("(a) Alternative family size")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 35. Complete line 35, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not part_v:
        return no_value(evidence=[src, form_text])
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
    if status != "married_filing_jointly":
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "taxpayer_alternative_family_size",
        type="whole_number",
        label="Line 35(a): alternative family size for your SSN (Pub. 974)",
        description="Alternative family size for your SSN, as figured under Alternative Calculation for Year of Marriage in Pub. 974. Leave blank if you are not electing the alternative calculation.",
    )
    return value(val, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_32",
    type="money",
    mode="calculated",
    provides="taxpayer_alternative_monthly_contribution_amount",
)
def taxpayer_alternative_monthly_contribution_line_35b(context):
    form_text = embedded("(b) Alternative monthly")
    form_text2 = embedded("contribution amount")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 35. Complete line 35, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text, form_text2])
    amt = fact(
        context,
        "pub_974_taxpayer_alternative_monthly_contribution_amount",
        type="money",
        label="Alternative monthly contribution amount for your SSN from the Pub. 974 Alternative Calculation for Year of Marriage worksheet",
        description="The alternative monthly contribution amount for your SSN figured using Pub. 974, Alternative Calculation for Year of Marriage.",
    )
    if amt is None:
        return no_value(evidence=[src, form_text, form_text2])
    return value(round_dollars(amt), evidence=[src, form_text, form_text2])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_33",
    type="text",
    mode="user_entry",
)
def taxpayer_alternative_start_month_line_35c(context):
    form_text = embedded("(c) Alternative start month")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 35. Complete line 35, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "taxpayer_alternative_start_month",
        type="text",
        label="Line 35(c): alternative start month for your SSN (two digits, e.g. 01)",
        description="First month for which the alternative entries for your SSN apply, per Pub. 974 Alternative Calculation for Year of Marriage.",
    )
    return value(val, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_34",
    type="text",
    mode="user_entry",
)
def taxpayer_alternative_stop_month_line_35d(context):
    form_text = embedded("(d) Alternative stop month")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 35. Complete line 35, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_31", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "taxpayer_alternative_stop_month",
        type="text",
        label="Line 35(d): alternative stop month for your SSN (two digits, e.g. 06)",
        description="Last month for which the alternative entries for your SSN apply, per Pub. 974 Alternative Calculation for Year of Marriage.",
    )
    return value(val, evidence=[src, form_text])

@field_rule(
    target="federal.source_documents.f8962.page_2.field_35",
    type="whole_number",
    mode="user_entry",
)
def spouse_alternative_family_size_line_36a(context):
    form_text = embedded("(a) Alternative family size")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 36. Complete line 36, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    if not part_v:
        return no_value(evidence=[src, form_text])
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
    if status != "married_filing_jointly":
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "spouse_alternative_family_size",
        type="whole_number",
        label="Line 36(a): alternative family size for your spouse's SSN (Pub. 974)",
        description="Alternative family size for your spouse's SSN, as figured under Alternative Calculation for Year of Marriage in Pub. 974. Leave blank if you are not electing the alternative calculation.",
    )
    return value(val, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_36",
    type="money",
    mode="calculated",
    provides="spouse_alternative_monthly_contribution_amount",
)
def spouse_alternative_monthly_contribution_line_36b(context):
    form_text = embedded("(b) Alternative monthly")
    form_text2 = embedded("contribution amount")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 36. Complete line 36, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text, form_text2])
    amt = fact(
        context,
        "pub_974_spouse_alternative_monthly_contribution_amount",
        type="money",
        label="Alternative monthly contribution amount for your spouse's SSN from the Pub. 974 Alternative Calculation for Year of Marriage worksheet",
        description="The alternative monthly contribution amount for your spouse's SSN figured using Pub. 974, Alternative Calculation for Year of Marriage.",
    )
    if amt is None:
        return no_value(evidence=[src, form_text, form_text2])
    return value(round_dollars(amt), evidence=[src, form_text, form_text2])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_37",
    type="text",
    mode="user_entry",
)
def spouse_alternative_start_month_line_36c(context):
    form_text = embedded("36")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 36. Complete line 36, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "spouse_alternative_start_month",
        type="text",
        label="Line 36(c): alternative start month for your spouse's SSN (two digits, e.g. 01)",
        description="First month for which the alternative entries for your spouse's SSN apply, per Pub. 974 Alternative Calculation for Year of Marriage.",
    )
    return value(val, evidence=[src, form_text])


@field_rule(
    target="federal.source_documents.f8962.page_2.field_38",
    type="text",
    mode="user_entry",
)
def spouse_alternative_stop_month_line_36d(context):
    form_text = embedded("(d) Alternative stop month")
    src = instruction(
        "federal.source_documents.i8962.section_0056",
        "Line 36. Complete line 36, columns (a) through (d), as\nindicated in Pub. 974 under Alternative Calculation for\nYear of Marriage.",
    )
    part_v = field(context, "federal.source_documents.f8962.page_1.field_16", type="boolean")
    size = field(context, "federal.source_documents.f8962.page_2.field_35", type="whole_number")
    if not part_v or size is None:
        return no_value(evidence=[src, form_text])
    val = fact(
        context,
        "spouse_alternative_stop_month",
        type="text",
        label="Line 36(d): alternative stop month for your spouse's SSN (two digits, e.g. 06)",
        description="Last month for which the alternative entries for your spouse's SSN apply, per Pub. 974 Alternative Calculation for Year of Marriage.",
    )
    return value(val, evidence=[src, form_text])
