@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_1",
    type="text",
    mode="calculated",
    provides="taxpayer_name",
)
def schedule_760py_adj_taxpayer_name(context):
    form_source = embedded("Your Name")
    existing_name = semantic_value(context, "taxpayer.name", type="text")
    if existing_name is not None and existing_name != "":
        return value(existing_name, evidence=[form_source])
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
    )
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
    )
    suffix = fact(
        context,
        "primary_taxpayer_suffix",
        type="text",
        label="Your suffix",
    )
    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name == "":
        return no_value(evidence=[form_source])
    return value(full_name, evidence=[form_source])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_760py_adj_taxpayer_ssn(context):
    form_source = embedded("Your SSN")
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[form_source])
    return value(ssn, evidence=[form_source])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_3",
    type="money",
    mode="user_entry",
)
def schedule_760py_adj_line_1_spouse_interest_obligations_other_states(context):
    col_source = embedded("B Spouse\nFiling Status 4 ONLY")
    line_source = embedded(
        "Interest earned while a Virginia resident on obligations of other states, exempt from\n"
        "federal income tax, but not from state tax"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "Enter the interest earned while a Virginia resident that was\n"
        "not included in federal adjusted gross income, less related\n"
        "expenses to the extent not deducted in determining federal\n"
        "taxable income, on obliga tions of any state other than Virginia,\n"
        "or of a political subdivision of any such state unless created\n"
        "by compact or agreement to which this state is a party.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Virginia Form 760PY filing status",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on this combined return",
        },
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[col_source])
    amount = fact(
        context,
        "spouse_interest_obligations_other_states",
        type="money",
        label="Spouse's interest on obligations of other states (earned while a Virginia resident)",
        description="Spouse's federally tax-exempt interest earned while a Virginia resident on obligations of states other than Virginia (Filing Status 4 only), less related non-deducted expenses.",
    )
    if amount is None:
        return no_value(evidence=[col_source, line_source, inst_source])
    return value(amount, evidence=[col_source, line_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_760py_adj_line_1_primary_interest_obligations_other_states(context):
    col_source = embedded("A You\nInclude Spouse if Filing Status 2")
    line_source = embedded(
        "Interest earned while a Virginia resident on obligations of other states, exempt from\n"
        "federal income tax, but not from state tax"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "Enter the interest earned while a Virginia resident that was\n"
        "not included in federal adjusted gross income, less related\n"
        "expenses to the extent not deducted in determining federal\n"
        "taxable income, on obliga tions of any state other than Virginia,\n"
        "or of a political subdivision of any such state unless created\n"
        "by compact or agreement to which this state is a party.",
    )
    amount = fact(
        context,
        "primary_interest_obligations_other_states",
        type="money",
        label="Your interest on obligations of other states (earned while a Virginia resident)",
        description="Federally tax-exempt interest earned while a Virginia resident on obligations of states other than Virginia (include spouse if Filing Status 2), less related non-deducted expenses.",
    )
    if amount is None:
        return no_value(evidence=[col_source, line_source, inst_source])
    return value(amount, evidence=[col_source, line_source, inst_source])

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_5",
    type="money",
    mode="user_entry",
)
def spouse_conformity_addition(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_conformity_addition",
        type="money",
        label="Spouse's conformity addition",
        description=(
            "Spouse's conformity addition (total of bonus depreciation and other conformity "
            "additions from the Line 2a Conformity worksheet, Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded(
                "2a. Conformity addition. See instructions........................................................................ 2a"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "Total of Lines A and B: Enter the\n"
                "total of Lines A and B here and on\n"
                "C.\n\n"
                "Schedule 760PY ADJ, Line 2a.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_6",
    type="money",
    mode="user_entry",
)
def primary_conformity_addition(context):
    amount = fact(
        context,
        "primary_conformity_addition",
        type="money",
        label="Your conformity addition",
        description=(
            "Your conformity addition (total of bonus depreciation and other conformity additions "
            "from the Line 2a Conformity worksheet). Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded(
                "2a. Conformity addition. See instructions........................................................................ 2a"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "Total of Lines A and B: Enter the\n"
                "total of Lines A and B here and on\n"
                "C.\n\n"
                "Schedule 760PY ADJ, Line 2a.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_7",
    type="text",
    mode="user_entry",
)
def other_addition_code_2b(context):
    code = fact(
        context,
        "other_addition_code_2b",
        type="text",
        label="Other addition code (Line 2b)",
        description=(
            "2-digit addition code from the Form 760PY instructions for the other addition "
            "reported on Line 2b."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_8",
    type="money",
    mode="user_entry",
)
def spouse_other_addition_amount_2b(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_other_addition_amount_2b",
        type="money",
        label="Spouse's other addition amount (Line 2b)",
        description=(
            "Spouse's amount for the other addition to federal adjusted gross income reported on "
            "Line 2b (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_9",
    type="money",
    mode="user_entry",
)
def primary_other_addition_amount_2b(context):
    amount = fact(
        context,
        "primary_other_addition_amount_2b",
        type="money",
        label="Your other addition amount (Line 2b)",
        description=(
            "Amount for the other addition to federal adjusted gross income reported on Line 2b. "
            "Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_10",
    type="text",
    mode="user_entry",
)
def other_addition_code_2c(context):
    code = fact(
        context,
        "other_addition_code_2c",
        type="text",
        label="Other addition code (Line 2c)",
        description=(
            "2-digit addition code from the Form 760PY instructions for the other addition "
            "reported on Line 2c."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_11",
    type="money",
    mode="user_entry",
)
def spouse_other_addition_amount_2c(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_other_addition_amount_2c",
        type="money",
        label="Spouse's other addition amount (Line 2c)",
        description=(
            "Spouse's amount for the other addition to federal adjusted gross income reported on "
            "Line 2c (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_12",
    type="money",
    mode="user_entry",
)
def primary_other_addition_amount_2c(context):
    amount = fact(
        context,
        "primary_other_addition_amount_2c",
        type="money",
        label="Your other addition amount (Line 2c)",
        description=(
            "Amount for the other addition to federal adjusted gross income reported on Line 2c. "
            "Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("2b\u20132c. Refer to Form 760PY Instructions for Other Addition Codes."),
            embedded("2c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "On Lines 2b-2c, enter the 2-digit code listed below, followed\n"
                "by the amount, for any additions to federal adjusted gross\n"
                "income.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_13",
    type="money",
    mode="calculated",
    provides="spouse_total_additions",
)
def spouse_total_additions(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    line_1 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_11",
        type="money",
        blank="zero",
    )
    py_adjs_additions = semantic_value(
        context,
        "spouse_total_conformity_additions",
        type="money",
        blank="zero",
    )
    total = line_1 + line_2a + line_2b + line_2c + py_adjs_additions
    return value(
        total,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Total Additions. Add Lines 1, 2a - 2c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "Add Lines 1 through 2c and enter the total in the box. Enter\n"
                "this amount on Line 2 of Form 760PY.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n"
                "2b-2c of Schedule 760PY ADJ, use the supplemental\n"
                "Schedule PY ADJS to provide the code and amount\n"
                "for each addition in excess of two. Enter the total of all\n"
                "additions on Line 3 of Schedule 760PY ADJ and check\n\n"
                "the box at the bottom of the form.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_14",
    type="money",
    mode="calculated",
    provides="primary_total_additions",
)
def primary_total_additions(context):
    line_1 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_12",
        type="money",
        blank="zero",
    )
    py_adjs_additions = semantic_value(
        context,
        "taxpayer_total_conformity_additions",
        type="money",
        blank="zero",
    )
    total = line_1 + line_2a + line_2b + line_2c + py_adjs_additions
    return value(
        total,
        evidence=[
            embedded("A You"),
            embedded("Total Additions. Add Lines 1, 2a - 2c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "Add Lines 1 through 2c and enter the total in the box. Enter\n"
                "this amount on Line 2 of Form 760PY.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n"
                "2b-2c of Schedule 760PY ADJ, use the supplemental\n"
                "Schedule PY ADJS to provide the code and amount\n"
                "for each addition in excess of two. Enter the total of all\n"
                "additions on Line 3 of Schedule 760PY ADJ and check\n\n"
                "the box at the bottom of the form.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_15",
    type="money",
    mode="user_entry",
)
def spouse_us_obligations_income(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_us_obligations_income",
        type="money",
        label="Spouse's income from U.S. obligations (received while a Virginia resident)",
        description=(
            "Income (interest, dividends, or gains) received by your spouse while a Virginia "
            "resident from obligations or securities of the United States exempt from state "
            "income tax but not from federal tax (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded(
                "Income (interest, dividends or gains) received while a Virginia resident from obligations"
            ),
            embedded(
                "or securities of the U.S. exempt from state income tax, but not from federal tax."
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the amount of income received while a resident of\n"
                "Virginia (interest, dividends and gain) derived from obligations\n"
                "or the sale or exchange of obligations of the United States",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_16",
    type="money",
    mode="user_entry",
)
def primary_us_obligations_income(context):
    amount = fact(
        context,
        "primary_us_obligations_income",
        type="money",
        label="Your income from U.S. obligations (received while a Virginia resident)",
        description=(
            "Income (interest, dividends, or gains) received while a Virginia resident from "
            "obligations or securities of the United States exempt from state income tax but "
            "not from federal tax. Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded(
                "Income (interest, dividends or gains) received while a Virginia resident from obligations"
            ),
            embedded(
                "or securities of the U.S. exempt from state income tax, but not from federal tax."
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the amount of income received while a resident of\n"
                "Virginia (interest, dividends and gain) derived from obligations\n"
                "or the sale or exchange of obligations of the United States",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_17",
    type="money",
    mode="calculated",
    provides="primary_disability_subtraction",
)
def primary_disability_subtraction(context):
    line_5a_form = embedded(
        "5a. Enter YOUR disability subtraction on Line 5a, Column A.......................................... 5a"
    )
    line_5a_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "You Enter YOUR disability subtraction on Line 5a, Column A.",
    )
    age_excl_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "NOTE: Eligible taxpayers may claim EITHER this disability\n"
        "income subtraction OR the age deduction on Form 760PY,\n"
        "Line 4. If you are married filing a joint return, each spouse\n"
        "may claim, if eligible, either an age deduction or disability\n"
        "subtraction. Use the one that benefits you the most.",
    )
    cap_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Enter the amount of disability income reported as wages\n"
        "(or payments in lieu of wages) on your federal return for\n"
        "permanent and total disability received while a Virginia\n"
        "resident. On joint returns, each spouse can qualify for the\n"
        "deduction. Individuals can deduct up to $20,000 of disability\n"
        "income as defined under IRC § 22(c)(2)(b)(iii).",
    )
    age_deduction = semantic_value(
        context,
        "qualifying_age_deduction",
        type="money",
        blank="zero",
    )
    if age_deduction > dollars(0):
        return no_value(evidence=[line_5a_form, age_excl_inst])
    amount = fact(
        context,
        "primary_disability_income_wages",
        type="money",
        label="Your qualifying disability income (while a Virginia resident)",
        description=(
            "Disability income reported as wages (or payments in lieu of wages) on your "
            "federal return for permanent and total disability received while a Virginia "
            "resident."
        ),
    )
    if amount is None:
        return no_value(evidence=[line_5a_form, line_5a_inst, cap_inst])
    subtraction = min(max(amount, dollars(0)), dollars(20000))
    return value(
        subtraction,
        evidence=[line_5a_form, line_5a_inst, cap_inst, age_excl_inst],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_18",
    type="money",
    mode="calculated",
    provides="spouse_disability_subtraction_filing_status_4",
)
def spouse_disability_subtraction_filing_status_4(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    line_5b_form_1 = embedded(
        "5b. Enter SPOUSE’S disability subtraction on Line 5b, Column B if claiming Filing"
    )
    line_5b_form_2 = embedded(
        "Status 4 or Line 5b, Column A if claiming Filing Status 2........................................... 5b"
    )
    line_5b_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Spouse, Filing Status 4 Enter SPOUSE’S disability\n"
        "subtraction on Line 5b, Column B.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst])
    age_excl_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "NOTE: Eligible taxpayers may claim EITHER this disability\n"
        "income subtraction OR the age deduction on Form 760PY,\n"
        "Line 4. If you are married filing a joint return, each spouse\n"
        "may claim, if eligible, either an age deduction or disability\n"
        "subtraction. Use the one that benefits you the most.",
    )
    cap_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Enter the amount of disability income reported as wages\n"
        "(or payments in lieu of wages) on your federal return for\n"
        "permanent and total disability received while a Virginia\n"
        "resident. On joint returns, each spouse can qualify for the\n"
        "deduction. Individuals can deduct up to $20,000 of disability\n"
        "income as defined under IRC § 22(c)(2)(b)(iii).",
    )
    age_deduction = semantic_value(
        context,
        "spouse_qualifying_age_deduction_filing_status_4",
        type="money",
        blank="zero",
    )
    if age_deduction > dollars(0):
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, age_excl_inst])
    amount = fact(
        context,
        "spouse_disability_income_wages",
        type="money",
        label="Spouse's qualifying disability income (while a Virginia resident)",
        description=(
            "Spouse's disability income reported as wages (or payments in lieu of wages) on "
            "the federal return for permanent and total disability received while a Virginia "
            "resident."
        ),
    )
    if amount is None:
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst, cap_inst])
    subtraction = min(max(amount, dollars(0)), dollars(20000))
    return value(
        subtraction,
        evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst, cap_inst, age_excl_inst],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_19",
    type="money",
    mode="calculated",
    provides="spouse_disability_subtraction_filing_status_2",
)
def spouse_disability_subtraction_filing_status_2(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    line_5b_form_1 = embedded(
        "5b. Enter SPOUSE’S disability subtraction on Line 5b, Column B if claiming Filing"
    )
    line_5b_form_2 = embedded(
        "Status 4 or Line 5b, Column A if claiming Filing Status 2........................................... 5b"
    )
    line_5b_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Spouse, Filing Status 2 Enter SPOUSE’S disability\n"
        "subtraction on Line 5b, Column A.",
    )
    if filing_status != "married_filing_jointly":
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst])
    age_excl_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "NOTE: Eligible taxpayers may claim EITHER this disability\n"
        "income subtraction OR the age deduction on Form 760PY,\n"
        "Line 4. If you are married filing a joint return, each spouse\n"
        "may claim, if eligible, either an age deduction or disability\n"
        "subtraction. Use the one that benefits you the most.",
    )
    cap_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Enter the amount of disability income reported as wages\n"
        "(or payments in lieu of wages) on your federal return for\n"
        "permanent and total disability received while a Virginia\n"
        "resident. On joint returns, each spouse can qualify for the\n"
        "deduction. Individuals can deduct up to $20,000 of disability\n"
        "income as defined under IRC § 22(c)(2)(b)(iii).",
    )
    age_deduction = semantic_value(
        context,
        "spouse_qualifying_age_deduction",
        type="money",
        blank="zero",
    )
    if age_deduction > dollars(0):
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, age_excl_inst])
    amount = fact(
        context,
        "spouse_disability_income_wages",
        type="money",
        label="Spouse's qualifying disability income (while a Virginia resident)",
        description=(
            "Spouse's disability income reported as wages (or payments in lieu of wages) on "
            "the federal return for permanent and total disability received while a Virginia "
            "resident."
        ),
    )
    if amount is None:
        return no_value(evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst, cap_inst])
    subtraction = min(max(amount, dollars(0)), dollars(20000))
    return value(
        subtraction,
        evidence=[line_5b_form_1, line_5b_form_2, line_5b_inst, cap_inst, age_excl_inst],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_20",
    type="money",
    mode="user_entry",
)
def spouse_conformity_subtraction(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_conformity_subtraction",
        type="money",
        label="Spouse's conformity subtraction",
        description=(
            "Spouse's conformity subtraction (total of bonus depreciation and other conformity "
            "subtractions from the Line 6a Conformity worksheet, Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded(
                "6a. Conformity subtraction.............................................................................................. 6a"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "C. Total of Lines A and B: Enter the\n\n"
                "total of Lines A and B here and on\n"
                "Schedule 760PY ADJ Line 6a.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_21",
    type="money",
    mode="user_entry",
)
def primary_conformity_subtraction(context):
    amount = fact(
        context,
        "primary_conformity_subtraction",
        type="money",
        label="Your conformity subtraction",
        description=(
            "Your conformity subtraction (total of bonus depreciation and other conformity "
            "subtractions from the Line 6a Conformity worksheet). Include spouse if Filing "
            "Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded(
                "6a. Conformity subtraction.............................................................................................. 6a"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "C. Total of Lines A and B: Enter the\n\n"
                "total of Lines A and B here and on\n"
                "Schedule 760PY ADJ Line 6a.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_22",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_6b(context):
    code = fact(
        context,
        "other_subtraction_code_6b",
        type="text",
        label="Other subtraction code (Line 6b)",
        description=(
            "2-digit subtraction code from the Form 760PY instructions for the other "
            "subtraction reported on Line 6b."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_23",
    type="money",
    mode="user_entry",
)
def spouse_other_subtraction_amount_6b(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_other_subtraction_amount_6b",
        type="money",
        label="Spouse's other subtraction amount (Line 6b)",
        description=(
            "Spouse's amount for the other subtraction from federal adjusted gross income "
            "received while a Virginia resident reported on Line 6b (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_24",
    type="money",
    mode="user_entry",
)
def primary_other_subtraction_amount_6b(context):
    amount = fact(
        context,
        "primary_other_subtraction_amount_6b",
        type="money",
        label="Your other subtraction amount (Line 6b)",
        description=(
            "Amount for the other subtraction from federal adjusted gross income received while "
            "a Virginia resident reported on Line 6b. Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_25",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_6c(context):
    code = fact(
        context,
        "other_subtraction_code_6c",
        type="text",
        label="Other subtraction code (Line 6c)",
        description=(
            "2-digit subtraction code from the Form 760PY instructions for the other "
            "subtraction reported on Line 6c."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_26",
    type="money",
    mode="user_entry",
)
def spouse_other_subtraction_amount_6c(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_other_subtraction_amount_6c",
        type="money",
        label="Spouse's other subtraction amount (Line 6c)",
        description=(
            "Spouse's amount for the other subtraction from federal adjusted gross income "
            "received while a Virginia resident reported on Line 6c (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_27",
    type="money",
    mode="user_entry",
)
def primary_other_subtraction_amount_6c(context):
    amount = fact(
        context,
        "primary_other_subtraction_amount_6c",
        type="money",
        label="Your other subtraction amount (Line 6c)",
        description=(
            "Amount for the other subtraction from federal adjusted gross income received while "
            "a Virginia resident reported on Line 6c. Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_28",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_6d(context):
    code = fact(
        context,
        "other_subtraction_code_6d",
        type="text",
        label="Other subtraction code (Line 6d)",
        description=(
            "2-digit subtraction code from the Form 760PY instructions for the other "
            "subtraction reported on Line 6d."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6d."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_29",
    type="money",
    mode="user_entry",
)
def spouse_other_subtraction_amount_6d(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_other_subtraction_amount_6d",
        type="money",
        label="Spouse's other subtraction amount (Line 6d)",
        description=(
            "Spouse's amount for the other subtraction from federal adjusted gross income "
            "received while a Virginia resident reported on Line 6d (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6d."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_30",
    type="money",
    mode="user_entry",
)
def primary_other_subtraction_amount_6d(context):
    amount = fact(
        context,
        "primary_other_subtraction_amount_6d",
        type="money",
        label="Your other subtraction amount (Line 6d)",
        description=(
            "Amount for the other subtraction from federal adjusted gross income received while "
            "a Virginia resident reported on Line 6d. Include spouse if Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("6b\u20136d. See Form 760PY Instructions for Other Subtraction Codes."),
            embedded("6d."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "Enter the code and subtraction amount on Lines 6b - 6d to\n"
                "the extent included in federal adjusted gross income and\n"
                "received while a Virginia resident.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_31",
    type="money",
    mode="calculated",
    provides="spouse_total_subtractions",
)
def spouse_total_subtractions(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    line_4 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_6a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_6c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_29",
        type="money",
        blank="zero",
    )
    py_adjs_subtractions = semantic_value(
        context,
        "spouse_total_conformity_subtractions",
        type="money",
        blank="zero",
    )
    total = (
        line_4
        + line_5b
        + line_6a
        + line_6b
        + line_6c
        + line_6d
        + py_adjs_subtractions
    )
    return value(
        total,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Total subtractions. Add Lines 4, 5a, 5b, and 6a - 6d."),
            embedded(
                "Enter here and on Form 760PY, Line 8...............................................................................7"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "If you have more than 3 subtractions on Lines 6b-6d of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each subtraction\n"
                "in excess of 3. Enter the total of all subtractions on Line 7\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form. Be sure to enclose Schedule PY ADJS with\n"
                "your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_32",
    type="money",
    mode="calculated",
    provides="primary_total_subtractions",
)
def primary_total_subtractions(context):
    line_4 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_5a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_6c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_30",
        type="money",
        blank="zero",
    )
    py_adjs_subtractions = semantic_value(
        context,
        "taxpayer_total_conformity_subtractions",
        type="money",
        blank="zero",
    )
    total = (
        line_4
        + line_5a
        + line_5b
        + line_6a
        + line_6b
        + line_6c
        + line_6d
        + py_adjs_subtractions
    )
    return value(
        total,
        evidence=[
            embedded("A You"),
            embedded("Total subtractions. Add Lines 4, 5a, 5b, and 6a - 6d."),
            embedded(
                "Enter here and on Form 760PY, Line 8...............................................................................7"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "If you have more than 3 subtractions on Lines 6b-6d of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each subtraction\n"
                "in excess of 3. Enter the total of all subtractions on Line 7\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form. Be sure to enclose Schedule PY ADJS with\n"
                "your return.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_33",
    type="text",
    mode="user_entry",
)
def deduction_code_8a(context):
    code = fact(
        context,
        "deduction_code_8a",
        type="text",
        label="Deduction code (Line 8a)",
        description=(
            "3-digit deduction code from the Form 760PY instructions for the deduction from "
            "Virginia adjusted gross income reported on Line 8a."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("8. Deduction codes. See Form 760PY Instructions for Deduction Codes."),
            embedded("8a."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_34",
    type="money",
    mode="user_entry",
)
def spouse_deduction_amount_8a(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_deduction_amount_8a",
        type="money",
        label="Spouse's deduction amount (Line 8a)",
        description=(
            "Spouse's deduction from Virginia adjusted gross income paid while or pertaining to "
            "Virginia residency reported on Line 8a (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8a."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_35",
    type="money",
    mode="user_entry",
)
def primary_deduction_amount_8a(context):
    amount = fact(
        context,
        "primary_deduction_amount_8a",
        type="money",
        label="Your deduction amount (Line 8a)",
        description=(
            "Amount for the deduction from Virginia adjusted gross income paid while or "
            "pertaining to your residency in Virginia reported on Line 8a. Include spouse if "
            "Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8a."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_36",
    type="text",
    mode="user_entry",
)
def deduction_code_8b(context):
    code = fact(
        context,
        "deduction_code_8b",
        type="text",
        label="Deduction code (Line 8b)",
        description=(
            "3-digit deduction code from the Form 760PY instructions for the deduction from "
            "Virginia adjusted gross income reported on Line 8b."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("8. Deduction codes. See Form 760PY Instructions for Deduction Codes."),
            embedded("8b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_37",
    type="money",
    mode="user_entry",
)
def spouse_deduction_amount_8b(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_deduction_amount_8b",
        type="money",
        label="Spouse's deduction amount (Line 8b)",
        description=(
            "Spouse's deduction from Virginia adjusted gross income paid while or pertaining to "
            "Virginia residency reported on Line 8b (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_38",
    type="money",
    mode="user_entry",
)
def primary_deduction_amount_8b(context):
    amount = fact(
        context,
        "primary_deduction_amount_8b",
        type="money",
        label="Your deduction amount (Line 8b)",
        description=(
            "Amount for the deduction from Virginia adjusted gross income paid while or "
            "pertaining to your residency in Virginia reported on Line 8b. Include spouse if "
            "Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8b."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_39",
    type="text",
    mode="user_entry",
)
def deduction_code_8c(context):
    code = fact(
        context,
        "deduction_code_8c",
        type="text",
        label="Deduction code (Line 8c)",
        description=(
            "3-digit deduction code from the Form 760PY instructions for the deduction from "
            "Virginia adjusted gross income reported on Line 8c."
        ),
    )
    return value(
        code,
        evidence=[
            embedded("8. Deduction codes. See Form 760PY Instructions for Deduction Codes."),
            embedded("8c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_40",
    type="money",
    mode="user_entry",
)
def spouse_deduction_amount_8c(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    amount = fact(
        context,
        "spouse_deduction_amount_8c",
        type="money",
        label="Spouse's deduction amount (Line 8c)",
        description=(
            "Spouse's deduction from Virginia adjusted gross income paid while or pertaining to "
            "Virginia residency reported on Line 8c (Filing Status 4 only)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_41",
    type="money",
    mode="user_entry",
)
def primary_deduction_amount_8c(context):
    amount = fact(
        context,
        "primary_deduction_amount_8c",
        type="money",
        label="Your deduction amount (Line 8c)",
        description=(
            "Amount for the deduction from Virginia adjusted gross income paid while or "
            "pertaining to your residency in Virginia reported on Line 8c. Include spouse if "
            "Filing Status 2."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            embedded("Deductions from Virginia Adjusted Gross Income"),
            embedded("8c."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "On Lines 8a-8c, enter the 3-digit code from the list below in\n"
                "the boxes on Schedule 760PY ADJ, followed by the amount,\n"
                "for any deductions from Virginia adjusted gross income paid\n"
                "while or pertaining to your residency in Virginia.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_42",
    type="boolean",
    mode="calculated",
    provides="schedule_py_adjs_attached",
)
def schedule_py_adjs_attached(context):
    taxpayer_additions = semantic_value(
        context,
        "taxpayer_total_conformity_additions",
        type="money",
        blank="zero",
    )
    spouse_additions = semantic_value(
        context,
        "spouse_total_conformity_additions",
        type="money",
        blank="zero",
    )
    taxpayer_subtractions = semantic_value(
        context,
        "taxpayer_total_conformity_subtractions",
        type="money",
        blank="zero",
    )
    spouse_subtractions = semantic_value(
        context,
        "spouse_total_conformity_subtractions",
        type="money",
        blank="zero",
    )
    taxpayer_deductions = semantic_value(
        context,
        "taxpayer_total_conformity_deductions",
        type="money",
        blank="zero",
    )
    spouse_deductions = semantic_value(
        context,
        "spouse_total_conformity_deductions",
        type="money",
        blank="zero",
    )
    used = (
        taxpayer_additions != dollars(0)
        or spouse_additions != dollars(0)
        or taxpayer_subtractions != dollars(0)
        or spouse_subtractions != dollars(0)
        or taxpayer_deductions != dollars(0)
        or spouse_deductions != dollars(0)
    )
    return value(
        boolean(used),
        evidence=[
            embedded(
                "If you are claiming more additions, subtractions or deductions than the Schedule\n"
                "760PY ADJ allows, use Schedule PY ADJS. Refer to the instructions for Other Codes.\n"
                "Check this box"
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n"
                "2b-2c of Schedule 760PY ADJ, use the supplemental\n"
                "Schedule PY ADJS to provide the code and amount\n"
                "for each addition in excess of two. Enter the total of all\n"
                "additions on Line 3 of Schedule 760PY ADJ and check\n\n"
                "the box at the bottom of the form.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0002",
                "If you have more than 3 subtractions on Lines 6b-6d of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each subtraction\n"
                "in excess of 3. Enter the total of all subtractions on Line 7\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "If you have more than 3 deductions on Lines 8a-8c of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each deduction\n"
                "in excess of 3. Enter the total of all subtractions on Line 9\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_43",
    type="money",
    mode="calculated",
    provides="spouse_total_deductions",
)
def spouse_total_deductions(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    col_b_evidence = embedded("Filing Status 4 ONLY")
    if filing_status != "married_filing_combined":
        return no_value(evidence=[embedded("B Spouse"), col_b_evidence])
    line_8a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_37",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_40",
        type="money",
        blank="zero",
    )
    py_adjs_deductions = semantic_value(
        context,
        "spouse_total_conformity_deductions",
        type="money",
        blank="zero",
    )
    total = line_8a + line_8b + line_8c + py_adjs_deductions
    return value(
        total,
        evidence=[
            embedded("B Spouse"),
            col_b_evidence,
            embedded("Total Deductions. Add Lines 8a - 8c."),
            embedded("Enter here and on 760PY, Line 14"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "Filing status 4 filers, enter the total for Column A and Column\n"
                "B in the applicable column of Form 760PY, Line 14. All other\n"
                "filers, enter the total from Column A on Line 14, Column A\n"
                "of Form 760PY.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "If you have more than 3 deductions on Lines 8a-8c of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each deduction\n"
                "in excess of 3. Enter the total of all subtractions on Line 9\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form. Be sure to enclose Schedule PY ADJS with\n"
                "your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_1.field_44",
    type="money",
    mode="calculated",
    provides="primary_total_deductions",
)
def primary_total_deductions(context):
    line_8a = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_41",
        type="money",
        blank="zero",
    )
    py_adjs_deductions = semantic_value(
        context,
        "taxpayer_total_conformity_deductions",
        type="money",
        blank="zero",
    )
    total = line_8a + line_8b + line_8c + py_adjs_deductions
    return value(
        total,
        evidence=[
            embedded("A You"),
            embedded("Total Deductions. Add Lines 8a - 8c."),
            embedded("Enter here and on 760PY, Line 14"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "Filing status 4 filers, enter the total for Column A and Column\n"
                "B in the applicable column of Form 760PY, Line 14. All other\n"
                "filers, enter the total from Column A on Line 14, Column A\n"
                "of Form 760PY.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0003",
                "If you have more than 3 deductions on Lines 8a-8c of\n"
                "Schedule 760PY ADJ, use the supplemental Schedule PY\n"
                "ADJS to provide the code and amount for each deduction\n"
                "in excess of 3. Enter the total of all subtractions on Line 9\n"
                "of Schedule 760PY ADJ and check the box at the bottom\n"
                "of the form. Be sure to enclose Schedule PY ADJS with\n"
                "your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_760py_adj_page_2_taxpayer_name(context):
    name = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_1",
        type="text",
    )
    source = embedded("Your Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_2",
    type="text",
    mode="copied",
)
def schedule_760py_adj_page_2_primary_taxpayer_ssn(context):
    ssn = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_2",
        type="text",
    )
    source = embedded("Your SSN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_3",
    type="text",
    mode="user_entry",
)
def primary_family_vagi_name(context):
    name = fact(
        context,
        "primary_family_vagi_name",
        type="text",
        label="Your name (Family VAGI)",
        description="Your name for the Family VAGI section of Schedule 760PY ADJ.",
    )
    return value(
        name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("You"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_4",
    type="text",
    mode="user_entry",
)
def primary_family_vagi_ssn(context):
    ssn = fact(
        context,
        "primary_family_vagi_ssn",
        type="text",
        label="Your Social Security Number (Family VAGI)",
        description=(
            "Your Social Security Number for the Family VAGI section of Schedule 760PY ADJ."
        ),
    )
    return value(
        ssn,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("You"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_5",
    type="money",
    mode="user_entry",
)
def primary_family_vagi_guideline_income(context):
    income = fact(
        context,
        "primary_family_vagi_guideline_income",
        type="money",
        label="Your Guideline Income (Family VAGI)",
        description=(
            "Your Guideline Income for the entire taxable year from Line 12 of the "
            "Guideline Income Worksheet in the Form 760PY instructions."
        ),
    )
    return value(
        income,
        evidence=[
            embedded("Family VAGI"),
            embedded("Guideline Income"),
            embedded("You"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your name, Social Security Number and Guideline\nIncome.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0005",
                "Guideline Income. Deduct Line\n"
                "11 from Line 4. Enter here and\n"
                "on Schedule 760PY ADJ for the\n"
                "appropriate person.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_6",
    type="text",
    mode="user_entry",
)
def spouse_family_vagi_name(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    married_only_evidence = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0006",
        "Filing Statuses 2, 3, and 4 must also complete\nspouse’s information.",
    )
    if filing_status == "single":
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Spouse"),
                married_only_evidence,
            ]
        )
    name = fact(
        context,
        "spouse_family_vagi_name",
        type="text",
        label="Spouse's name (Family VAGI)",
        description=(
            "Your spouse's name for the Family VAGI section of Schedule 760PY ADJ "
            "(required for Filing Statuses 2, 3, and 4)."
        ),
    )
    return value(
        name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("Spouse"),
            married_only_evidence,
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your spouse’s name, Social Security Number and\n"
                "Guideline Income. All married taxpayers, regardless of filing\n"
                "jointly or separately, must complete this line.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_7",
    type="text",
    mode="user_entry",
)
def spouse_family_vagi_ssn(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    married_only_evidence = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0006",
        "Filing Statuses 2, 3, and 4 must also complete\nspouse’s information.",
    )
    if filing_status == "single":
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Spouse"),
                married_only_evidence,
            ]
        )
    ssn = fact(
        context,
        "spouse_family_vagi_ssn",
        type="text",
        label="Spouse's Social Security Number (Family VAGI)",
        description=(
            "Your spouse's Social Security Number for the Family VAGI section of "
            "Schedule 760PY ADJ (required for Filing Statuses 2, 3, and 4)."
        ),
    )
    return value(
        ssn,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Spouse"),
            married_only_evidence,
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your spouse’s name, Social Security Number and\n"
                "Guideline Income. All married taxpayers, regardless of filing\n"
                "jointly or separately, must complete this line.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_8",
    type="money",
    mode="user_entry",
)
def spouse_family_vagi_guideline_income(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married filing jointly",
            "married_filing_separately": "3 - Married filing separately",
            "married_filing_combined": "4 - Married filing separately on a combined return",
        },
    )
    married_only_evidence = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0006",
        "Filing Statuses 2, 3, and 4 must also complete\nspouse’s information.",
    )
    if filing_status == "single":
        return no_value(
            evidence=[
                embedded("Family VAGI"),
                embedded("Spouse"),
                married_only_evidence,
            ]
        )
    income = fact(
        context,
        "spouse_family_vagi_guideline_income",
        type="money",
        label="Spouse's Guideline Income (Family VAGI)",
        description=(
            "Your spouse's Guideline Income for the entire taxable year from Line 12 of "
            "the Guideline Income Worksheet in the Form 760PY instructions (required for "
            "Filing Statuses 2, 3, and 4)."
        ),
    )
    return value(
        income,
        evidence=[
            embedded("Family VAGI"),
            embedded("Guideline Income"),
            embedded("Spouse"),
            married_only_evidence,
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter your spouse’s name, Social Security Number and\n"
                "Guideline Income. All married taxpayers, regardless of filing\n"
                "jointly or separately, must complete this line.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0005",
                "Guideline Income. Deduct Line\n"
                "11 from Line 4. Enter here and\n"
                "on Schedule 760PY ADJ for the\n"
                "appropriate person.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_9",
    type="text",
    mode="user_entry",
)
def dependent_1_family_vagi_name(context):
    name = fact(
        context,
        "dependent_1_family_vagi_name",
        type="text",
        label="Dependent 1 name (Family VAGI)",
        description=(
            "Name of your first dependent for the Family VAGI section of Schedule 760PY "
            "ADJ (including dependents not claimed as an exemption on your return if "
            "Filing Status 3)."
        ),
    )
    return value(
        name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the name and Social Security Number for each\n"
                "dependent claimed as an exemption on your return and,\n"
                "if any of your dependents had income, enter the Guideline\n"
                "Income for each dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_10",
    type="text",
    mode="user_entry",
)
def dependent_1_family_vagi_ssn(context):
    ssn = fact(
        context,
        "dependent_1_family_vagi_ssn",
        type="text",
        label="Dependent 1 Social Security Number (Family VAGI)",
        description=(
            "Social Security Number of your first dependent for the Family VAGI section "
            "of Schedule 760PY ADJ (including dependents not claimed as an exemption on "
            "your return if Filing Status 3)."
        ),
    )
    return value(
        ssn,
        evidence=[
            embedded("Family VAGI"),
            embedded("Social Security Number (SSN)"),
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the name and Social Security Number for each\n"
                "dependent claimed as an exemption on your return and,\n"
                "if any of your dependents had income, enter the Guideline\n"
                "Income for each dependent.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_11",
    type="money",
    mode="user_entry",
)
def dependent_1_family_vagi_guideline_income(context):
    income = fact(
        context,
        "dependent_1_family_vagi_guideline_income",
        type="money",
        label="Dependent 1 Guideline Income (Family VAGI)",
        description=(
            "Guideline Income for the entire taxable year for your first dependent from "
            "Line 12 of the Guideline Income Worksheet in the Form 760PY instructions, if "
            "the dependent had income."
        ),
    )
    return value(
        income,
        evidence=[
            embedded("Family VAGI"),
            embedded("Guideline Income"),
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the name and Social Security Number for each\n"
                "dependent claimed as an exemption on your return and,\n"
                "if any of your dependents had income, enter the Guideline\n"
                "Income for each dependent.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0005",
                "Guideline Income. Deduct Line\n"
                "11 from Line 4. Enter here and\n"
                "on Schedule 760PY ADJ for the\n"
                "appropriate person.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_12",
    type="text",
    mode="user_entry",
)
def dependent_2_family_vagi_name(context):
    name = fact(
        context,
        "dependent_2_family_vagi_name",
        type="text",
        label="Dependent 2 name (Family VAGI)",
        description=(
            "Name of your second dependent for the Family VAGI section of Schedule 760PY "
            "ADJ (including dependents not claimed as an exemption on your return if "
            "Filing Status 3)."
        ),
    )
    return value(
        name,
        evidence=[
            embedded("Family VAGI"),
            embedded("Name"),
            embedded("Dependent"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the name and Social Security Number for each\n"
                "dependent claimed as an exemption on your return and,\n"
                "if any of your dependents had income, enter the Guideline\n"
                "Income for each dependent.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_13",
    type="text",
    mode="user_entry",
)
def schedule_760py_adj_family_vagi_dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_2_family_vagi_ssn",
        type="text",
        label="Family VAGI - Dependent 2 - Social Security Number (SSN)",
    )
    return value(
        val,
        evidence=[
            embedded("Second Dependent Social Security Number"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the name and Social Security Number for each\ndependent claimed as an exemption on your return and,\nif any of your dependents had income, enter the Guideline\nIncome for each dependent.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_14",
    type="money",
    mode="user_entry",
)
def schedule_760py_adj_family_vagi_dependent_2_guideline_income(context):
    val = fact(
        context,
        "dependent_2_family_vagi_guideline_income",
        type="money",
        label="Family VAGI - Dependent 2 - Guideline Income",
        description="Guideline Income for your second dependent, from Line 12 of the Guideline Income Worksheet in the Form 760PY instructions.",
    )
    return value(
        val,
        evidence=[
            embedded("second dependent guideline income"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0005",
                "Guideline Income. Deduct Line\n11 from Line 4. Enter here and\non Schedule 760PY ADJ for the\nappropriate person.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_15",
    type="money",
    mode="calculated",
    provides="total_family_guideline_income",
)
def schedule_760py_adj_line_10_total_family_guideline_income(context):
    you = field(context, "va.source_documents.2025_schedule_760py_adj.page_2.field_5", type="money", blank="zero")
    spouse = field(context, "va.source_documents.2025_schedule_760py_adj.page_2.field_8", type="money", blank="zero")
    dep_1 = field(context, "va.source_documents.2025_schedule_760py_adj.page_2.field_11", type="money", blank="zero")
    dep_2 = field(context, "va.source_documents.2025_schedule_760py_adj.page_2.field_14", type="money", blank="zero")
    enclosed = fact(
        context,
        "enclosed_schedule_additional_family_guideline_income",
        type="money",
        label="Guideline Income of additional family members on enclosed schedule",
        description="Total Guideline Income (from the Form 760PY instructions' Guideline Income Worksheet) for any additional dependents listed on a schedule enclosed with Schedule 760PY ADJ. Enter 0 if none.",
    )
    if enclosed is None:
        enclosed = dollars(0)
    total = you + spouse + dep_1 + dep_2 + enclosed
    return value(
        total,
        evidence=[
            embedded("10. Total Family Guideline Income (Be sure to include information from enclosed schedule, if"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Total the Guideline Income Worksheet for each family\nmember (each exemption reported and from any additional\nschedule enclosed).",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "If more room is needed, enclose a schedule with the name,\nSSN and Guideline Income for each additional dependent.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_16",
    type="whole_number",
    mode="calculated",
    provides="total_family_guideline_exemptions",
)
def schedule_760py_adj_line_11_total_family_guideline_exemptions(context):
    you_name = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_3",
        type="text",
    )
    you_ssn = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_4",
        type="text",
    )
    you_income = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_5",
        type="money",
    )
    spouse_name = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_6",
        type="text",
    )
    spouse_ssn = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_7",
        type="text",
    )
    spouse_income = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_8",
        type="money",
    )
    dep_1_name = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_9",
        type="text",
    )
    dep_1_ssn = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_10",
        type="text",
    )
    dep_1_income = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_11",
        type="money",
    )
    dep_2_name = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_12",
        type="text",
    )
    dep_2_ssn = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_13",
        type="text",
    )
    dep_2_income = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_14",
        type="money",
    )
    additional_exemptions = fact(
        context,
        "enclosed_schedule_additional_family_exemptions",
        type="whole_number",
        label="Number of additional exemptions on enclosed schedule",
        description=(
            "Number of additional dependents listed on a schedule enclosed with "
            "Schedule 760PY ADJ if more room was needed in the Family VAGI table. "
            "Enter 0 if none."
        ),
    )
    count = whole_number(0)
    if (
        (you_name is not None and you_name != "")
        or (you_ssn is not None and you_ssn != "")
        or you_income is not None
    ):
        count = count + whole_number(1)
    if (
        (spouse_name is not None and spouse_name != "")
        or (spouse_ssn is not None and spouse_ssn != "")
        or spouse_income is not None
    ):
        count = count + whole_number(1)
    if (
        (dep_1_name is not None and dep_1_name != "")
        or (dep_1_ssn is not None and dep_1_ssn != "")
        or (dep_1_income is not None and dep_1_income != dollars(0))
    ):
        count = count + whole_number(1)
    if (
        (dep_2_name is not None and dep_2_name != "")
        or (dep_2_ssn is not None and dep_2_ssn != "")
        or (dep_2_income is not None and dep_2_income != dollars(0))
    ):
        count = count + whole_number(1)
    if additional_exemptions is not None and additional_exemptions > whole_number(0):
        count = count + additional_exemptions
    return value(
        count,
        evidence=[
            embedded(
                "11. Enter the total number of exemptions reported in the table above and on any enclosed schedule."
            ),
            embedded(
                "• If more room is needed, enclose a schedule with the name, SSN and Guideline Income for each additional dependent."
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "Enter the total number of exemptions listed above and on\n"
                "any enclosed schedule.",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0006",
                "If more room is needed, enclose a schedule with the name,\n"
                "SSN and Guideline Income for each additional dependent.",
            ),
        ],
    )

@field_rule(target='va.source_documents.2025_schedule_760py_adj.page_2.field_17', type='whole_number', mode='calculated', provides='schedule_760py_adj_line_12_qualifying_exemptions')
def schedule_760py_adj_line_12_qualifying_exemptions(context):
    line_12_form = embedded('12. If you qualify, enter the number of personal and dependent exemptions reported on your Form\n760PY (see instructions)')
    line_12_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'If you are eligible based on the table above, enter the number\nof personal and dependent exemptions from Form 760PY.\nDo not include exemptions for age 65 or older and blind.')
    disqualifier_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0004', 'The Tax Credit for Low-Income Individuals or Virginia Earned\nIncome Credit may NOT be claimed if you, your spouse, or\nany dependent claims any of the following:\n\n• Virginia National Guard subtraction (Subtraction Code 28);\n• Basic military subtraction (Subtraction Code 38);\n• State and federal employees subtraction for earnings of\n$15,000 or less (Subtraction Code 39);\n• Exemption for blind taxpayers or taxpayers age 65 and\nover;\n• the Age Deduction; or\n• You are claimed as a dependent on another taxpayer’s\nreturn.')
    your_info_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Enter your name, Social Security Number and Guideline\nIncome. Filing Statuses 2, 3, and 4 must also complete\nspouse’s information.')
    eligibility_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Using the number on Line 11 as Eligible Exemptions, compare\nthe dollar amount on Line 10 to the Poverty Guideline Table\nbelow. If Line 10 is greater than the Guideline amount, you do\nnot qualify for the Credit for Low-Income Individuals.')
    poverty_table_max_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', '8*')
    poverty_footnote_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', '* For each additional person, spouse and dependent\nexemption, add $5,500 to the Poverty Guidelines.')
    mfs_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0004', 'If you and your spouse file separate returns, only one\nspouse may claim the Credit for Low-Income Individuals.\nIf qualified, both may claim their proportionate share of\nthe Virginia Earned Income Tax Credit.')
    code_6b = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_22', type='text')
    code_6c = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_25', type='text')
    code_6d = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_28', type='text')
    disqualifying_codes = (text('28'), text('38'), text('39'))
    if code_6b in disqualifying_codes or code_6c in disqualifying_codes or code_6d in disqualifying_codes:
        return no_value(evidence=[line_12_form, disqualifier_inst])
    primary_age_blind = semantic_value(context, 'prorated_exemptions.total_age_65_and_blind_count', type='whole_number', blank='zero')
    spouse_age_blind = semantic_value(context, 'spouse.prorated_exemptions.total_age_65_and_blind_count', type='whole_number', blank='zero')
    f760py_a_age_65 = semantic_value(context, 'form760py_exemptions_a_age_65', type='whole_number', blank='zero')
    f760py_a_blind = semantic_value(context, 'form760py_exemptions_a_blind', type='whole_number', blank='zero')
    f760py_b_age_65 = semantic_value(context, 'form760py_exemptions_b_age_65', type='whole_number', blank='zero')
    f760py_b_blind = semantic_value(context, 'form760py_exemptions_b_blind', type='whole_number', blank='zero')
    if primary_age_blind > whole_number(0) or spouse_age_blind > whole_number(0) or f760py_a_age_65 > whole_number(0) or (f760py_a_blind > whole_number(0)) or (f760py_b_age_65 > whole_number(0)) or (f760py_b_blind > whole_number(0)):
        return no_value(evidence=[line_12_form, disqualifier_inst])
    primary_age_deduction = semantic_value(context, 'qualifying_age_deduction', type='money', blank='zero')
    spouse_age_deduction = semantic_value(context, 'spouse_qualifying_age_deduction', type='money', blank='zero')
    spouse_age_deduction_fs4 = semantic_value(context, 'spouse_qualifying_age_deduction_filing_status_4', type='money', blank='zero')
    if primary_age_deduction > dollars(0) or spouse_age_deduction > dollars(0) or spouse_age_deduction_fs4 > dollars(0):
        return no_value(evidence=[line_12_form, disqualifier_inst])
    primary_guideline_income = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_5', type='money')
    if primary_guideline_income is None:
        return no_value(evidence=[line_12_form, your_info_inst])
    filing_status = choice(context, 'filing_status', label='Filing status', description='Virginia Form 760PY filing status.', options={'single': '1 - Single', 'married_filing_jointly': '2 - Married filing jointly', 'married_filing_separately': '3 - Married filing separately', 'married_filing_combined': '4 - Married filing separately on a combined return'})
    if filing_status in ('married_filing_jointly', 'married_filing_separately', 'married_filing_combined'):
        spouse_guideline_income = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_8', type='money')
        if spouse_guideline_income is None:
            return no_value(evidence=[line_12_form, your_info_inst])
    line_10 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_15', type='money')
    line_11 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_16', type='whole_number')
    if line_10 is None or line_11 is None or line_11 <= whole_number(0):
        return no_value(evidence=[line_12_form, eligibility_inst])
    if line_11 <= whole_number(8):
        guideline = lookup(context, 'va.schedule760pyadj.poverty_guidelines', keys=[line_11], type='money', column='poverty_guideline')
    else:
        base_guideline = lookup(context, 'va.schedule760pyadj.poverty_guidelines', keys=[whole_number(8)], type='money', column='poverty_guideline')
        if base_guideline is None:
            return no_value(evidence=[line_12_form, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst])
        guideline = base_guideline + (line_11 - whole_number(8)) * dollars(5500)
    if guideline is None or line_10 > guideline:
        return no_value(evidence=[line_12_form, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst])
    is_dependent = fact(context, 'is_dependent_on_another_return', type='boolean', label="Dependent on another's return", description="Whether you are claimed as a dependent on another taxpayer's return.")
    if is_dependent:
        return no_value(evidence=[line_12_form, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst, disqualifier_inst])
    disqualifying_item_claimed = fact(context, 'low_income_credit_disqualifying_item_claimed', type='boolean', label='Disqualifying subtraction, exemption, or age deduction claimed', description='Whether you, your spouse, or any dependent claimed Subtraction Code 28, 38, or 39 (including on Schedule PY ADJS or a separate return), an exemption for age 65 or older or blind, or the Age Deduction.')
    if disqualifying_item_claimed:
        return no_value(evidence=[line_12_form, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst, disqualifier_inst])
    if filing_status == 'married_filing_separately':
        spouse_claiming_low_income = fact(context, 'spouse_claiming_low_income_credit_separate_return', type='boolean', label='Spouse claiming Credit for Low-Income Individuals on a separate return', description='Whether your spouse is claiming the Virginia Credit for Low-Income Individuals on a separate return.')
        if spouse_claiming_low_income:
            return no_value(evidence=[line_12_form, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst, mfs_inst])
    primary_exemptions = semantic_value(context, 'prorated_exemptions.total_personal_and_dependents_count', type='whole_number', blank='zero')
    spouse_exemptions = semantic_value(context, 'spouse.prorated_exemptions.total_personal_and_dependents_count', type='whole_number', blank='zero')
    f760py_a_personal = semantic_value(context, 'form760py_exemptions_a_personal', type='whole_number', blank='zero')
    f760py_a_dependents = semantic_value(context, 'form760py_exemptions_a_dependents', type='whole_number', blank='zero')
    f760py_b_personal = semantic_value(context, 'form760py_exemptions_b_personal', type='whole_number', blank='zero')
    f760py_b_dependents = semantic_value(context, 'form760py_exemptions_b_dependents', type='whole_number', blank='zero')
    form760py_exemptions = f760py_a_personal + f760py_a_dependents + f760py_b_personal + f760py_b_dependents
    qualifying_exemptions = max(form760py_exemptions, primary_exemptions + spouse_exemptions)
    return value(qualifying_exemptions, evidence=[line_12_form, line_12_inst, eligibility_inst, poverty_table_max_inst, poverty_footnote_inst, disqualifier_inst])

@field_rule(target='va.source_documents.2025_schedule_760py_adj.page_2.field_18', type='money', mode='calculated', provides='exemptions_times_300')
def schedule_760py_adj_line_13_exemptions_times_300(context):
    line_12 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_17', type='whole_number', blank='zero')
    result = line_12 * dollars(300)
    return value(result, evidence=[embedded('13. Multiply Line 12 by $300. Enter the result on Line 13 and proceed to Line 14'), instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Multiply the number of exemptions reported on Line 12 by\n$300. If you do not qualify for the Tax Credit for Low-Income\nIndividuals but claimed an Earned Income Tax Credit on your\nfederal return, enter $0 on Line 13 and proceed to Line 14.')])

@field_rule(target='va.source_documents.2025_schedule_760py_adj.page_2.field_19', type='money', mode='user_entry')
def schedule_760py_adj_line_14_federal_earned_income_credit(context):
    eic = fact(context, 'federal_earned_income_credit_amount', type='money', label='Earned Income Credit claimed on your federal return', description='Full amount of Earned Income Tax Credit claimed on your federal return. Enter $0 if you did not claim an Earned Income Credit on your federal return.')
    sources = [embedded('14. Enter the amount of Earned Income Credit claimed on your federal return. If you did not claim an\nEarned Income Credit on your federal return, enter $0. If you are married filing separately, see\nthe instructions.'), instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Enter the amount of Earned Income Tax Credit claimed on\nyour federal return. If you did not claim this credit on your\nfederal return, enter $0.')]
    if eic is None:
        return no_value(evidence=[embedded('14. Enter the amount of Earned Income Credit claimed on your federal return. If you did not claim an\nEarned Income Credit on your federal return, enter $0. If you are married filing separately, see\nthe instructions.'), instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Enter the amount of Earned Income Tax Credit claimed on\nyour federal return. If you did not claim this credit on your\nfederal return, enter $0.')])
    return value(eic, evidence=[embedded('14. Enter the amount of Earned Income Credit claimed on your federal return. If you did not claim an\nEarned Income Credit on your federal return, enter $0. If you are married filing separately, see\nthe instructions.'), instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Enter the amount of Earned Income Tax Credit claimed on\nyour federal return. If you did not claim this credit on your\nfederal return, enter $0.')])

@field_rule(target='va.source_documents.2025_schedule_760py_adj.page_2.field_20', type='money', mode='calculated', provides='virginia_earned_income_credit_calculated')
def schedule_760py_adj_line_15_virginia_earned_income_credit(context):
    line_15_form = embedded('15. Multiply Line 14 by 20% (.20)')
    line_15_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Multiply Line 14 by 20% (.20).')
    disqualifier_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0004', 'The Tax Credit for Low-Income Individuals or Virginia Earned\nIncome Credit may NOT be claimed if you, your spouse, or\nany dependent claims any of the following:\n\n• Virginia National Guard subtraction (Subtraction Code 28);\n• Basic military subtraction (Subtraction Code 38);\n• State and federal employees subtraction for earnings of\n$15,000 or less (Subtraction Code 39);\n• Exemption for blind taxpayers or taxpayers age 65 and\nover;\n• the Age Deduction; or\n• You are claimed as a dependent on another taxpayer’s\nreturn.')
    mfs_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'When a taxpayer using the married\nfiling separately status computes the Virginia Earned Income\nTax Credit, the taxpayer must first determine the proportion\nof the earned income that was used to qualify for the federal\nEarned Income Tax Credit. That proportion must then be\nmultiplied by the total Virginia Earned Income Tax Credit,\nwhich is 20% of the federal Earned Income Tax Credit. The\nspouses may then claim theeir proportional share of the credit\non their separate returns.')
    line_14 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_19', type='money', blank='zero')
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[line_15_form, line_15_inst])
    code_6b = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_22', type='text')
    code_6c = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_25', type='text')
    code_6d = field(context, 'va.source_documents.2025_schedule_760py_adj.page_1.field_28', type='text')
    disqualifying_codes = (text('28'), text('38'), text('39'))
    if code_6b in disqualifying_codes or code_6c in disqualifying_codes or code_6d in disqualifying_codes:
        return value(dollars(0), evidence=[line_15_form, line_15_inst, disqualifier_inst])
    primary_age_blind = semantic_value(context, 'prorated_exemptions.total_age_65_and_blind_count', type='whole_number', blank='zero')
    spouse_age_blind = semantic_value(context, 'spouse.prorated_exemptions.total_age_65_and_blind_count', type='whole_number', blank='zero')
    f760py_a_age_65 = semantic_value(context, 'form760py_exemptions_a_age_65', type='whole_number', blank='zero')
    f760py_a_blind = semantic_value(context, 'form760py_exemptions_a_blind', type='whole_number', blank='zero')
    f760py_b_age_65 = semantic_value(context, 'form760py_exemptions_b_age_65', type='whole_number', blank='zero')
    f760py_b_blind = semantic_value(context, 'form760py_exemptions_b_blind', type='whole_number', blank='zero')
    if primary_age_blind > whole_number(0) or spouse_age_blind > whole_number(0) or f760py_a_age_65 > whole_number(0) or (f760py_a_blind > whole_number(0)) or (f760py_b_age_65 > whole_number(0)) or (f760py_b_blind > whole_number(0)):
        return value(dollars(0), evidence=[line_15_form, line_15_inst, disqualifier_inst])
    primary_age_deduction = semantic_value(context, 'qualifying_age_deduction', type='money', blank='zero')
    spouse_age_deduction = semantic_value(context, 'spouse_qualifying_age_deduction', type='money', blank='zero')
    spouse_age_deduction_fs4 = semantic_value(context, 'spouse_qualifying_age_deduction_filing_status_4', type='money', blank='zero')
    if primary_age_deduction > dollars(0) or spouse_age_deduction > dollars(0) or spouse_age_deduction_fs4 > dollars(0):
        return value(dollars(0), evidence=[line_15_form, line_15_inst, disqualifier_inst])
    is_dependent = fact(context, 'is_dependent_on_another_return', type='boolean', label="Dependent on another's return", description="Whether you are claimed as a dependent on another taxpayer's return.")
    if is_dependent:
        return value(dollars(0), evidence=[line_15_form, line_15_inst, disqualifier_inst])
    disqualifying_item_claimed = fact(context, 'low_income_credit_disqualifying_item_claimed', type='boolean', label='Disqualifying subtraction, exemption, or age deduction claimed', description='Whether you, your spouse, or any dependent claimed Subtraction Code 28, 38, or 39 (including on Schedule PY ADJS or a separate return), an exemption for age 65 or older or blind, or the Age Deduction.')
    if disqualifying_item_claimed:
        return value(dollars(0), evidence=[line_15_form, line_15_inst, disqualifier_inst])
    filing_status = choice(context, 'filing_status', label='Filing status', description='Virginia Form 760PY filing status.', options={'single': '1 - Single', 'married_filing_jointly': '2 - Married filing jointly', 'married_filing_separately': '3 - Married filing separately', 'married_filing_combined': '4 - Married filing separately on a combined return'})
    base_va_eic = line_14 * 0.2
    if filing_status == 'married_filing_separately':
        your_earned_income = fact(context, 'primary_federal_eic_qualifying_earned_income', type='money', label='Your qualifying earned income for federal EIC', description='Your portion of earned income used to qualify for the federal Earned Income Tax Credit (required for Married Filing Separately proration).')
        combined_earned_income = fact(context, 'combined_federal_eic_qualifying_earned_income', type='money', label='Combined qualifying earned income for federal EIC', description='Total combined earned income used to qualify for the federal Earned Income Tax Credit (required for Married Filing Separately proration).')
        if your_earned_income is None or combined_earned_income is None or combined_earned_income <= dollars(0) or (your_earned_income <= dollars(0)):
            return value(dollars(0), evidence=[line_15_form, line_15_inst, mfs_inst])
        proportion = your_earned_income / combined_earned_income
        if proportion > 1:
            return value(round_dollars(base_va_eic), evidence=[line_15_form, line_15_inst, mfs_inst])
        prorated_va_eic = round_dollars(base_va_eic * proportion)
        return value(prorated_va_eic, evidence=[line_15_form, line_15_inst, mfs_inst])
    rounded_va_eic = round_dollars(base_va_eic)
    return value(rounded_va_eic, evidence=[line_15_form, line_15_inst])

@field_rule(target='va.source_documents.2025_schedule_760py_adj.page_2.field_21', type='money', mode='calculated', provides='greater_of_line_13_or_line_15')
def schedule_760py_adj_line_16_greater_of_line_13_or_line_15(context):
    line_13 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_18', type='money', blank='zero')
    line_15 = field(context, 'va.source_documents.2025_schedule_760py_adj.page_2.field_20', type='money', blank='zero')
    greater_amount = max(line_13, line_15)
    return value(greater_amount, evidence=[embedded('16. Enter the greater of Line 13 or Line 15'), instruction('va.source_documents.2025_form_760py_instructions.section_0006', 'Enter the greater of Line 13 or 15.')])

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_22",
    type="money",
    mode="calculated",
    provides="credit_amount_low_income_or_eic",
)
def schedule_760py_adj_line_17_credit_amount(context):
    line_17_form_1 = embedded(
        "17. Enter here and on Form 760PY, Line 23 the lesser of the amount on Line 16 above or the"
    )
    line_17_form_2 = embedded(
        "amount on Form 760PY, Line 18 reduced by any Credit Paid to Another State computed on"
    )
    line_17_form_3 = embedded(
        "Schedule OSC. This is your credit amount......................................................................................17"
    )
    line_17_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0006",
        "Compare the amount of tax on Form 760PY, Line 18, reduced\n"
        "by any Credit Paid to Another State computed on Schedule\n"
        "OSC, to the amount on Schedule 760PY ADJ, Line 16. Enter\n"
        "the lower amount on Line 17. This is your Tax Credit. Also,\n"
        "enter this amount on Form 760PY, Line 23.",
    )
    disqualifiers_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0004",
        "The Tax Credit for Low-Income Individuals or Virginia Earned\n"
        "Income Credit may NOT be claimed if you, your spouse, or\n"
        "any dependent claims any of the following:\n\n"
        "\u2022 Virginia National Guard subtraction (Subtraction Code 28);\n"
        "\u2022 Basic military subtraction (Subtraction Code 38);\n"
        "\u2022 State and federal employees subtraction for earnings of\n"
        "$15,000 or less (Subtraction Code 39);\n"
        "\u2022 Exemption for blind taxpayers or taxpayers age 65 and\n"
        "over;\n"
        "\u2022 the Age Deduction; or\n"
        "\u2022 You are claimed as a dependent on another taxpayer\u2019s\n"
        "return.",
    )

    line_16 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_21",
        type="money",
        blank="zero",
    )
    if line_16 <= dollars(0):
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, line_17_inst],
        )

    code_6b = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_22",
        type="text",
    )
    code_6c = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_25",
        type="text",
    )
    code_6d = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_1.field_28",
        type="text",
    )
    disqualifying_codes = (text("28"), text("38"), text("39"))
    if (
        code_6b in disqualifying_codes
        or code_6c in disqualifying_codes
        or code_6d in disqualifying_codes
    ):
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, disqualifiers_inst],
        )

    primary_age_blind = semantic_value(
        context,
        "prorated_exemptions.total_age_65_and_blind_count",
        type="whole_number",
        blank="zero",
    )
    spouse_age_blind = semantic_value(
        context,
        "spouse.prorated_exemptions.total_age_65_and_blind_count",
        type="whole_number",
        blank="zero",
    )
    ex_a_age_65 = semantic_value(
        context,
        "form760py_exemptions_a_age_65",
        type="whole_number",
        blank="zero",
    )
    ex_a_blind = semantic_value(
        context,
        "form760py_exemptions_a_blind",
        type="whole_number",
        blank="zero",
    )
    ex_b_age_65 = semantic_value(
        context,
        "form760py_exemptions_b_age_65",
        type="whole_number",
        blank="zero",
    )
    ex_b_blind = semantic_value(
        context,
        "form760py_exemptions_b_blind",
        type="whole_number",
        blank="zero",
    )
    if (
        primary_age_blind > whole_number(0)
        or spouse_age_blind > whole_number(0)
        or ex_a_age_65 > whole_number(0)
        or ex_a_blind > whole_number(0)
        or ex_b_age_65 > whole_number(0)
        or ex_b_blind > whole_number(0)
    ):
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, disqualifiers_inst],
        )

    primary_age_deduction = semantic_value(
        context,
        "qualifying_age_deduction",
        type="money",
        blank="zero",
    )
    spouse_age_deduction_fs2 = semantic_value(
        context,
        "spouse_qualifying_age_deduction",
        type="money",
        blank="zero",
    )
    spouse_age_deduction_fs4 = semantic_value(
        context,
        "spouse_qualifying_age_deduction_filing_status_4",
        type="money",
        blank="zero",
    )
    if (
        primary_age_deduction > dollars(0)
        or spouse_age_deduction_fs2 > dollars(0)
        or spouse_age_deduction_fs4 > dollars(0)
    ):
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, disqualifiers_inst],
        )

    is_dependent = fact(
        context,
        "is_dependent_on_another_return",
        type="boolean",
        label="Dependent on another's return",
        description="Whether you are claimed as a dependent on another taxpayer's return.",
    )
    if is_dependent:
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, disqualifiers_inst],
        )

    other_disqualifier = fact(
        context,
        "low_income_credit_disqualifying_item_claimed",
        type="boolean",
        label=(
            "Disqualifying subtraction on Schedule PY ADJS or disqualifying item on "
            "spouse's separate or dependent's return"
        ),
        description=(
            "Whether you or your spouse claim Subtraction Code 28 (Virginia National Guard), "
            "38 (basic military), or 39 (state and federal employees earning $15,000 or less) "
            "on Schedule PY ADJS, or your spouse (on a separate return) or any dependent "
            "(on the dependent's own return) claims Subtraction Code 28, 38, or 39, an "
            "exemption for age 65 and over or blind, or the Age Deduction."
        ),
    )
    if other_disqualifier:
        return value(
            dollars(0),
            evidence=[line_17_form_1, line_17_form_2, line_17_form_3, disqualifiers_inst],
        )

    form_760py_line_18 = semantic_value(
        context,
        "total_tax",
        type="money",
        blank="zero",
    )
    schedule_osc_credit = semantic_value(
        context,
        "total_credit",
        type="money",
        blank="zero",
    )
    net_tax_limit = max(form_760py_line_18 - schedule_osc_credit, dollars(0))
    credit = min(line_16, net_tax_limit)
    return value(
        credit,
        evidence=[
            line_17_form_1,
            line_17_form_2,
            line_17_form_3,
            line_17_inst,
            disqualifiers_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_23",
    type="money",
    mode="copied",
)
def schedule_760py_adj_line_18_addition_to_tax(context):
    line_18_form = embedded(
        "18. Addition to tax..................................................................................................................................18"
    )
    line_18_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0007",
        "Enter the amount of the addition to tax computed on Form\n"
        "760C (for individuals, estates and trusts) or Form 760F (for\n"
        "farmers, fishermen or merchant seamen).",
    )
    is_farmer_fisherman_seaman = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman, or merchant seaman",
        description=(
            "Whether you are a qualifying farmer, fisherman, or merchant seaman computing "
            "the addition to tax on Form 760F instead of Form 760C."
        ),
    )
    if is_farmer_fisherman_seaman:
        addition = semantic_value(
            context,
            "addition_to_tax_balance_due",
            type="money",
        )
    else:
        addition = semantic_value(
            context,
            "addition_to_tax",
            type="money",
        )
    if addition is None:
        return no_value(evidence=[line_18_form, line_18_inst])
    return value(
        round_dollars(addition),
        evidence=[line_18_form, line_18_inst],
    )


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_24",
    type="choice",
    mode="choice",
)
def schedule_760py_adj_line_19_late_filing_penalty_checkbox(context):
    selected = choice(
        context,
        "penalty_type",
        label="Penalty type",
        description=(
            "Type of penalty reported on Line 19 (Late Filing Penalty if filed more than "
            "6 months after the due date, or Extension Penalty if filed within 6 months "
            "after the due date with more than 10% of total tax liability due)."
        ),
        options={
            "late_filing_penalty": "Late Filing Penalty",
            "extension_penalty": "Extension Penalty",
        },
    )
    line_19_form = embedded(
        "19. Penalty.........................................................."
    )
    box_form = embedded("Late Filing Penalty")
    if selected == "late_filing_penalty":
        return value(
            selected,
            evidence=[
                line_19_form,
                box_form,
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0007",
                    "Late filing penalty: If you file your return more than 6 months\n"
                    "after the due date, no extension provisions apply, and you\n"
                    "must compute a late filing penalty of 30% of the tax due with\n"
                    "your return.",
                ),
            ],
        )
    return no_value(evidence=[line_19_form, box_form])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_25",
    type="choice",
    mode="choice",
)
def schedule_760py_adj_line_19_extension_penalty_checkbox(context):
    selected = choice(
        context,
        "penalty_type",
        label="Penalty type",
        description=(
            "Type of penalty reported on Line 19 (Late Filing Penalty if filed more than "
            "6 months after the due date, or Extension Penalty if filed within 6 months "
            "after the due date with more than 10% of total tax liability due)."
        ),
        options={
            "late_filing_penalty": "Late Filing Penalty",
            "extension_penalty": "Extension Penalty",
        },
    )
    line_19_form = embedded(
        "19. Penalty.........................................................."
    )
    box_form = embedded("Extension Penalty")
    if selected == "extension_penalty":
        return value(
            selected,
            evidence=[
                line_19_form,
                box_form,
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0007",
                    "Extension penalty: If you file your return within 6 months after\n"
                    "the due date and the amount of tax due with the return is\n"
                    "more than 10% of your total tax liability, you must compute an\n"
                    "extension penalty on the balance of tax due.",
                ),
            ],
        )
    return no_value(evidence=[line_19_form, box_form])


@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_26",
    type="money",
    mode="user_entry",
)
def schedule_760py_adj_line_19_penalty_amount(context):
    amount = fact(
        context,
        "penalty_amount",
        type="money",
        label="Penalty amount (Line 19)",
        description=(
            "Extension penalty or late filing penalty due on Line 19 (see Form 760PY "
            "instructions for Line 19 Penalty)."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded(
                "19. Penalty.........................................................."
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0007",
                "Depending on when you file your return, you\n"
                "may be required to compute an extension penalty or a late\n"
                "filing penalty.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_27",
    type="money",
    mode="user_entry",
)
def schedule_760py_adj_line_20(context):
    val = fact(
        context,
        "interest_accrued",
        type="money",
        label="20. Interest (accrued on the tax you owe).",
    )
    return value(
        val,
        evidence=[
            embedded("20. Interest (accrued on the tax you owe)..............................................................................................20"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0007",
                "Enter the amount on Schedule 760PY ADJ, Line 20.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_760py_adj.page_2.field_28",
    type="money",
    mode="calculated",
    provides="total_addition_to_tax_penalty_and_interest",
)
def schedule_760py_adj_line_21(context):
    line_18 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "va.source_documents.2025_schedule_760py_adj.page_2.field_27",
        type="money",
        blank="zero",
    )
    total = line_18 + line_19 + line_20
    return value(
        total,
        evidence=[
            embedded("21. Total Addition to Tax, Penalty, and Interest (add Lines 18-20). Enter here and on Form 760PY,"),
            embedded("Line 32.............................................................................................................................................21"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0007",
                "Enter the total of Lines 18 through 20.",
            ),
        ],
    )
