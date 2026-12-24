@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_1",
    type="money",
    mode="user_entry",
)
def spouse_expected_va_adjusted_gross_income_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_1_a = embedded(
        "1. Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus"
    )
    line_1_b = embedded(
        "additions to and subtractions from federal adjusted gross income)."
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[spouse_col, status_4_only, status_4_form, line_1_a, line_1_b]
        )
    amount = fact(
        context,
        "spouse_expected_va_adjusted_gross_income_dollars",
        type="money",
        label="Spouse's expected 2025 Virginia adjusted gross income (dollars)",
        description="Whole dollar portion of spouse's expected Virginia adjusted gross income subject to tax in 2025 (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        amount,
        evidence=[spouse_col, status_4_only, status_4_form, line_1_a, line_1_b],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_2",
    type="whole_number",
    mode="user_entry",
)
def spouse_expected_va_adjusted_gross_income_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_1_a = embedded(
        "1. Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus"
    )
    line_1_b = embedded(
        "additions to and subtractions from federal adjusted gross income)."
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[spouse_col, status_4_only, status_4_form, line_1_a, line_1_b]
        )
    cents_part = fact(
        context,
        "spouse_expected_va_adjusted_gross_income_cents",
        type="whole_number",
        label="Spouse's expected 2025 Virginia adjusted gross income (cents)",
        description="Cents portion (0 to 99) of spouse's expected Virginia adjusted gross income subject to tax in 2025 (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        cents_part,
        evidence=[spouse_col, status_4_only, status_4_form, line_1_a, line_1_b],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_3",
    type="money",
    mode="user_entry",
)
def taxpayer_expected_va_adjusted_gross_income_dollars(context):
    amount = fact(
        context,
        "taxpayer_expected_va_adjusted_gross_income_dollars",
        type="money",
        label="Expected 2025 Virginia adjusted gross income (dollars)",
        description="Whole dollar portion of your expected Virginia adjusted gross income subject to tax in 2025 (includes combined income if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        amount,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "1. Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus"
            ),
            embedded(
                "additions to and subtractions from federal adjusted gross income)."
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_4",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_expected_va_adjusted_gross_income_cents(context):
    cents_part = fact(
        context,
        "taxpayer_expected_va_adjusted_gross_income_cents",
        type="whole_number",
        label="Expected 2025 Virginia adjusted gross income (cents)",
        description="Cents portion (0 to 99) of your expected Virginia adjusted gross income subject to tax in 2025 (includes combined income if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        cents_part,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "1. Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus"
            ),
            embedded(
                "additions to and subtractions from federal adjusted gross income)."
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_5",
    type="money",
    mode="user_entry",
)
def spouse_itemized_or_standard_deduction_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_2a_a = embedded(
        "2a. If you will itemize deductions on your 2025 federal return, enter the estimated total of those deductions,"
    )
    line_2a_b = embedded(
        "less state and local tax (Conformity adjustments should be made where applicable)."
    )
    line_2b_a = embedded(
        "2b. If you will not itemize deductions, enter the standard deductionamount for your filing status."
    )
    line_2b_b = embedded(
        "Information on standard deduction thresholds is available on the website at www.tax.virginia.gov."
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[
                spouse_col,
                status_4_only,
                status_4_form,
                line_2a_a,
                line_2a_b,
                line_2b_a,
                line_2b_b,
            ]
        )
    amount = fact(
        context,
        "spouse_itemized_or_standard_deduction_dollars",
        type="money",
        label="Spouse's expected 2025 itemized or standard deduction (dollars)",
        description="Whole dollar portion of spouse's estimated 2025 Virginia itemized deductions (federal itemized deductions less state and local tax, with conformity adjustments) or standard deduction (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        amount,
        evidence=[
            spouse_col,
            status_4_only,
            status_4_form,
            line_2a_a,
            line_2a_b,
            line_2b_a,
            line_2b_b,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_6",
    type="whole_number",
    mode="user_entry",
)
def spouse_itemized_or_standard_deduction_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_2a_a = embedded(
        "2a. If you will itemize deductions on your 2025 federal return, enter the estimated total of those deductions,"
    )
    line_2a_b = embedded(
        "less state and local tax (Conformity adjustments should be made where applicable)."
    )
    line_2b_a = embedded(
        "2b. If you will not itemize deductions, enter the standard deductionamount for your filing status."
    )
    line_2b_b = embedded(
        "Information on standard deduction thresholds is available on the website at www.tax.virginia.gov."
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[
                spouse_col,
                status_4_only,
                status_4_form,
                line_2a_a,
                line_2a_b,
                line_2b_a,
                line_2b_b,
            ]
        )
    cents_part = fact(
        context,
        "spouse_itemized_or_standard_deduction_cents",
        type="whole_number",
        label="Spouse's expected 2025 itemized or standard deduction (cents)",
        description="Cents portion (0 to 99) of spouse's estimated 2025 Virginia itemized or standard deduction (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        cents_part,
        evidence=[
            spouse_col,
            status_4_only,
            status_4_form,
            line_2a_a,
            line_2a_b,
            line_2b_a,
            line_2b_b,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_7",
    type="money",
    mode="user_entry",
)
def taxpayer_itemized_or_standard_deduction_dollars(context):
    amount = fact(
        context,
        "taxpayer_itemized_or_standard_deduction_dollars",
        type="money",
        label="Expected 2025 itemized or standard deduction (dollars)",
        description="Whole dollar portion of your estimated 2025 Virginia itemized deductions (federal itemized deductions less state and local tax, with conformity adjustments) or standard deduction (includes combined deduction if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        amount,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "2a. If you will itemize deductions on your 2025 federal return, enter the estimated total of those deductions,"
            ),
            embedded(
                "less state and local tax (Conformity adjustments should be made where applicable)."
            ),
            embedded(
                "2b. If you will not itemize deductions, enter the standard deductionamount for your filing status."
            ),
            embedded(
                "Information on standard deduction thresholds is available on the website at www.tax.virginia.gov."
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_8",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_itemized_or_standard_deduction_cents(context):
    cents_part = fact(
        context,
        "taxpayer_itemized_or_standard_deduction_cents",
        type="whole_number",
        label="Expected 2025 itemized or standard deduction (cents)",
        description="Cents portion (0 to 99) of your estimated 2025 Virginia itemized or standard deduction (includes combined deduction if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        cents_part,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "2a. If you will itemize deductions on your 2025 federal return, enter the estimated total of those deductions,"
            ),
            embedded(
                "less state and local tax (Conformity adjustments should be made where applicable)."
            ),
            embedded(
                "2b. If you will not itemize deductions, enter the standard deductionamount for your filing status."
            ),
            embedded(
                "Information on standard deduction thresholds is available on the website at www.tax.virginia.gov."
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_9",
    type="money",
    mode="user_entry",
)
def spouse_expected_child_and_dependent_care_expenses_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_3 = embedded(
        "3. Expected amount of qualifying child and dependent care expenses"
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_3])
    amount = fact(
        context,
        "spouse_expected_child_and_dependent_care_expenses_dollars",
        type="money",
        label="Spouse's expected 2025 qualifying child and dependent care expenses (dollars)",
        description="Whole dollar portion of spouse's expected qualifying child and dependent care expenses for 2025 (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(amount, evidence=[spouse_col, status_4_only, status_4_form, line_3])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_10",
    type="whole_number",
    mode="user_entry",
)
def spouse_expected_child_and_dependent_care_expenses_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_3 = embedded(
        "3. Expected amount of qualifying child and dependent care expenses"
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_3])
    cents_part = fact(
        context,
        "spouse_expected_child_and_dependent_care_expenses_cents",
        type="whole_number",
        label="Spouse's expected 2025 qualifying child and dependent care expenses (cents)",
        description="Cents portion (0 to 99) of spouse's expected qualifying child and dependent care expenses for 2025 (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        cents_part, evidence=[spouse_col, status_4_only, status_4_form, line_3]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_11",
    type="money",
    mode="user_entry",
)
def taxpayer_expected_child_and_dependent_care_expenses_dollars(context):
    amount = fact(
        context,
        "taxpayer_expected_child_and_dependent_care_expenses_dollars",
        type="money",
        label="Expected 2025 qualifying child and dependent care expenses (dollars)",
        description="Whole dollar portion of your expected qualifying child and dependent care expenses for 2025 (includes combined expenses if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        amount,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "3. Expected amount of qualifying child and dependent care expenses"
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_12",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_expected_child_and_dependent_care_expenses_cents(context):
    cents_part = fact(
        context,
        "taxpayer_expected_child_and_dependent_care_expenses_cents",
        type="whole_number",
        label="Expected 2025 qualifying child and dependent care expenses (cents)",
        description="Cents portion (0 to 99) of your expected qualifying child and dependent care expenses for 2025 (includes combined expenses if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        cents_part,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "3. Expected amount of qualifying child and dependent care expenses"
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_13",
    type="money",
    mode="user_entry",
)
def spouse_personal_exemptions_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_4 = embedded(
        '4. Personal exemptions (Personal exemptions X $930. Exemptions for "65 or older" & "Blind" X $800)'
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_4])
    amount = fact(
        context,
        "spouse_personal_exemptions_dollars",
        type="money",
        label="Spouse's 2025 personal exemptions amount (dollars)",
        description='Whole dollar portion of spouse\'s 2025 Virginia personal exemptions ($930 per personal exemption plus $800 per "65 or older" or "Blind" exemption, adjusted if part-year resident; Column A, Form 760PY Filing Status 4 only).',
    )
    return value(amount, evidence=[spouse_col, status_4_only, status_4_form, line_4])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_14",
    type="whole_number",
    mode="user_entry",
)
def spouse_personal_exemptions_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_4 = embedded(
        '4. Personal exemptions (Personal exemptions X $930. Exemptions for "65 or older" & "Blind" X $800)'
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_4])
    cents_part = fact(
        context,
        "spouse_personal_exemptions_cents",
        type="whole_number",
        label="Spouse's 2025 personal exemptions amount (cents)",
        description="Cents portion (0 to 99) of spouse's 2025 Virginia personal exemptions (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        cents_part, evidence=[spouse_col, status_4_only, status_4_form, line_4]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_15",
    type="money",
    mode="user_entry",
)
def taxpayer_personal_exemptions_dollars(context):
    amount = fact(
        context,
        "taxpayer_personal_exemptions_dollars",
        type="money",
        label="2025 personal exemptions amount (dollars)",
        description='Whole dollar portion of your 2025 Virginia personal exemptions ($930 per personal exemption plus $800 per "65 or older" or "Blind" exemption, adjusted if part-year resident; includes combined exemptions if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).',
    )
    return value(
        amount,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                '4. Personal exemptions (Personal exemptions X $930. Exemptions for "65 or older" & "Blind" X $800)'
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_16",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_personal_exemptions_cents(context):
    cents_part = fact(
        context,
        "taxpayer_personal_exemptions_cents",
        type="whole_number",
        label="2025 personal exemptions amount (cents)",
        description="Cents portion (0 to 99) of your 2025 Virginia personal exemptions (includes combined exemptions if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        cents_part,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                '4. Personal exemptions (Personal exemptions X $930. Exemptions for "65 or older" & "Blind" X $800)'
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_17",
    type="whole_number",
    mode="calculated",
    provides="spouse_total_deductions_and_exemptions_dollars",
)
def spouse_total_deductions_and_exemptions_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_5 = embedded("5. Add Line 2a OR Line 2b, Line 3 and Line 4")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_5])
    line_2_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_2_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_6",
        type="whole_number",
        blank="zero",
    )
    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_10",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_14",
        type="whole_number",
        blank="zero",
    )
    line_2 = line_2_dollars + cents(line_2_cents)
    line_3 = line_3_dollars + cents(line_3_cents)
    line_4 = line_4_dollars + cents(line_4_cents)
    total = truncate_cents(line_2 + line_3 + line_4)
    rounded = round_dollars(total)
    if rounded > total:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number(whole / dollars(1)),
        evidence=[spouse_col, status_4_only, status_4_form, line_5],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_18",
    type="whole_number",
    mode="calculated",
    provides="spouse_total_deductions_and_exemptions_cents",
)
def spouse_total_deductions_and_exemptions_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_5 = embedded("5. Add Line 2a OR Line 2b, Line 3 and Line 4")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_5])
    line_2_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_2_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_6",
        type="whole_number",
        blank="zero",
    )
    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_10",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_14",
        type="whole_number",
        blank="zero",
    )
    line_2 = line_2_dollars + cents(line_2_cents)
    line_3 = line_3_dollars + cents(line_3_cents)
    line_4 = line_4_dollars + cents(line_4_cents)
    total = truncate_cents(line_2 + line_3 + line_4)
    rounded = round_dollars(total)
    if rounded > total:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((total - whole) / cents(1)),
        evidence=[spouse_col, status_4_only, status_4_form, line_5],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_19",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_total_deductions_and_exemptions_dollars",
)
def taxpayer_total_deductions_and_exemptions_dollars(context):
    line_2_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_7",
        type="money",
        blank="zero",
    )
    line_2_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_8",
        type="whole_number",
        blank="zero",
    )
    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_12",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_16",
        type="whole_number",
        blank="zero",
    )
    line_2 = line_2_dollars + cents(line_2_cents)
    line_3 = line_3_dollars + cents(line_3_cents)
    line_4 = line_4_dollars + cents(line_4_cents)
    total = truncate_cents(line_2 + line_3 + line_4)
    rounded = round_dollars(total)
    if rounded > total:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number(whole / dollars(1)),
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded("5. Add Line 2a OR Line 2b, Line 3 and Line 4"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_20",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_total_deductions_and_exemptions_cents",
)
def taxpayer_total_deductions_and_exemptions_cents(context):
    line_2_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_7",
        type="money",
        blank="zero",
    )
    line_2_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_8",
        type="whole_number",
        blank="zero",
    )
    line_3_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_3_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_12",
        type="whole_number",
        blank="zero",
    )
    line_4_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_4_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_16",
        type="whole_number",
        blank="zero",
    )
    line_2 = line_2_dollars + cents(line_2_cents)
    line_3 = line_3_dollars + cents(line_3_cents)
    line_4 = line_4_dollars + cents(line_4_cents)
    total = truncate_cents(line_2 + line_3 + line_4)
    rounded = round_dollars(total)
    if rounded > total:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((total - whole) / cents(1)),
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded("5. Add Line 2a OR Line 2b, Line 3 and Line 4"),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_21",
    type="whole_number",
    mode="calculated",
    provides="spouse_estimated_va_taxable_income_dollars",
)
def spouse_estimated_va_taxable_income_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_6 = embedded("6. Estimated Virginia Taxable Income (Line 1 less Line 5)")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_6])
    line_1_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_1",
        type="money",
        blank="zero",
    )
    line_1_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_2",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_17",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_18",
        type="whole_number",
        blank="zero",
    )
    line_1 = line_1_dollars + cents(line_1_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    taxable = truncate_cents(max(dollars(0), line_1 - line_5))
    rounded = round_dollars(taxable)
    if rounded > taxable:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number(whole / dollars(1)),
        evidence=[spouse_col, status_4_only, status_4_form, line_6],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_22",
    type="whole_number",
    mode="calculated",
    provides="spouse_estimated_va_taxable_income_cents",
)
def spouse_estimated_va_taxable_income_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_6 = embedded("6. Estimated Virginia Taxable Income (Line 1 less Line 5)")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[spouse_col, status_4_only, status_4_form, line_6])
    line_1_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_1",
        type="money",
        blank="zero",
    )
    line_1_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_2",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_17",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_18",
        type="whole_number",
        blank="zero",
    )
    line_1 = line_1_dollars + cents(line_1_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    taxable = truncate_cents(max(dollars(0), line_1 - line_5))
    rounded = round_dollars(taxable)
    if rounded > taxable:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((taxable - whole) / cents(1)),
        evidence=[spouse_col, status_4_only, status_4_form, line_6],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_23",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_estimated_va_taxable_income_dollars",
)
def taxpayer_estimated_va_taxable_income_dollars(context):
    line_1_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_3",
        type="money",
        blank="zero",
    )
    line_1_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_4",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_19",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_20",
        type="whole_number",
        blank="zero",
    )
    line_1 = line_1_dollars + cents(line_1_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    taxable = truncate_cents(max(dollars(0), line_1 - line_5))
    rounded = round_dollars(taxable)
    if rounded > taxable:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number(whole / dollars(1)),
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded("6. Estimated Virginia Taxable Income (Line 1 less Line 5)"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_24",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_estimated_va_taxable_income_cents",
)
def taxpayer_estimated_va_taxable_income_cents(context):
    line_1_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_3",
        type="money",
        blank="zero",
    )
    line_1_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_4",
        type="whole_number",
        blank="zero",
    )
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_19",
        type="whole_number",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_20",
        type="whole_number",
        blank="zero",
    )
    line_1 = line_1_dollars + cents(line_1_cents)
    line_5 = dollars(line_5_dollars) + cents(line_5_cents)
    taxable = truncate_cents(max(dollars(0), line_1 - line_5))
    rounded = round_dollars(taxable)
    if rounded > taxable:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((taxable - whole) / cents(1)),
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded("6. Estimated Virginia Taxable Income (Line 1 less Line 5)"),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_25",
    type="money",
    mode="calculated",
    provides="spouse_va_income_tax_dollars",
)
def spouse_va_income_tax_dollars(context):
    col_a_spouse = embedded("SPOUSE USE")
    col_a_only = embedded("A ONLY when using")
    col_a_status = embedded("filing Status 4 on")
    line_7_text = embedded(
        "7. Virginia Income Tax for the amount on Line 6 (See Tax Rate Schedule in Section III)."
    )
    native_label = embedded(
        "SPOUSE - Virginia Income Tax for the amount on Line 6"
    )
    schedule_heading = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "IF YOUR VIRGINIA TAXABLE INCOME IS:",
    )
    schedule_tax = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "your tax\nis...",
    )
    schedule_excess = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "of excess",
    )
    line_6_d = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_21",
        type="whole_number",
    )
    line_6_c = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_22",
        type="whole_number",
    )
    if line_6_d is None and line_6_c is None:
        return no_value(evidence=[col_a_spouse, col_a_only, col_a_status])
    if line_6_d is None:
        line_6_d = whole_number(0)
    if line_6_c is None:
        line_6_c = whole_number(0)
    taxable_income = max(dollars(0), dollars(line_6_d) + cents(line_6_c))
    base_tax = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(
            evidence=[
                col_a_spouse,
                col_a_only,
                col_a_status,
                line_7_text,
                native_label,
                schedule_heading,
                schedule_tax,
                schedule_excess,
            ]
        )
    raw_tax = max(dollars(0), base_tax + rate * (taxable_income - excess_over))
    floored = truncate_cents(raw_tax)
    frac = raw_tax - floored
    if frac + frac >= cents(1):
        tax = floored + cents(1)
    else:
        tax = floored
    rounded = round_dollars(tax)
    if rounded > tax:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole,
        evidence=[
            col_a_spouse,
            col_a_only,
            col_a_status,
            line_7_text,
            native_label,
            schedule_heading,
            schedule_tax,
            schedule_excess,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_26",
    type="whole_number",
    mode="calculated",
    provides="spouse_va_income_tax_cents",
)
def spouse_va_income_tax_cents(context):
    col_a_spouse = embedded("SPOUSE USE")
    col_a_only = embedded("A ONLY when using")
    col_a_status = embedded("filing Status 4 on")
    line_7_text = embedded(
        "7. Virginia Income Tax for the amount on Line 6 (See Tax Rate Schedule in Section III)."
    )
    native_label = embedded(
        "SPOUSE USE ONLY when using filing Status 4 on Form760PY A_Row_8"
    )
    schedule_heading = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "IF YOUR VIRGINIA TAXABLE INCOME IS:",
    )
    schedule_tax = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "your tax\nis...",
    )
    schedule_excess = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "of excess",
    )
    line_6_d = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_21",
        type="whole_number",
    )
    line_6_c = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_22",
        type="whole_number",
    )
    if line_6_d is None and line_6_c is None:
        return no_value(evidence=[col_a_spouse, col_a_only, col_a_status])
    if line_6_d is None:
        line_6_d = whole_number(0)
    if line_6_c is None:
        line_6_c = whole_number(0)
    taxable_income = max(dollars(0), dollars(line_6_d) + cents(line_6_c))
    base_tax = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(
            evidence=[
                col_a_spouse,
                col_a_only,
                col_a_status,
                line_7_text,
                native_label,
                schedule_heading,
                schedule_tax,
                schedule_excess,
            ]
        )
    raw_tax = max(dollars(0), base_tax + rate * (taxable_income - excess_over))
    floored = truncate_cents(raw_tax)
    frac = raw_tax - floored
    if frac + frac >= cents(1):
        tax = floored + cents(1)
    else:
        tax = floored
    rounded = round_dollars(tax)
    if rounded > tax:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((tax - whole) / cents(1)),
        evidence=[
            col_a_spouse,
            col_a_only,
            col_a_status,
            line_7_text,
            native_label,
            schedule_heading,
            schedule_tax,
            schedule_excess,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_27",
    type="money",
    mode="calculated",
    provides="taxpayer_va_income_tax_dollars",
)
def taxpayer_va_income_tax_dollars(context):
    col_b_header = embedded("YOURSELF")
    col_b_all = embedded("B Use for all")
    col_b_other = embedded("other filers")
    line_7_text = embedded(
        "7. Virginia Income Tax for the amount on Line 6 (See Tax Rate Schedule in Section III)."
    )
    native_label = embedded(
        "Yourself - Virginia Income Tax for the amount on Line 6"
    )
    schedule_heading = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "IF YOUR VIRGINIA TAXABLE INCOME IS:",
    )
    schedule_tax = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "your tax\nis...",
    )
    schedule_excess = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "of excess",
    )
    line_6_d = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_23",
        type="whole_number",
    )
    line_6_c = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_24",
        type="whole_number",
    )
    if line_6_d is None and line_6_c is None:
        return no_value(
            evidence=[col_b_header, col_b_all, col_b_other, line_7_text, native_label]
        )
    if line_6_d is None:
        line_6_d = whole_number(0)
    if line_6_c is None:
        line_6_c = whole_number(0)
    taxable_income = max(dollars(0), dollars(line_6_d) + cents(line_6_c))
    base_tax = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(
            evidence=[
                col_b_header,
                col_b_all,
                col_b_other,
                line_7_text,
                native_label,
                schedule_heading,
                schedule_tax,
                schedule_excess,
            ]
        )
    raw_tax = max(dollars(0), base_tax + rate * (taxable_income - excess_over))
    floored = truncate_cents(raw_tax)
    frac = raw_tax - floored
    if frac + frac >= cents(1):
        tax = floored + cents(1)
    else:
        tax = floored
    rounded = round_dollars(tax)
    if rounded > tax:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole,
        evidence=[
            col_b_header,
            col_b_all,
            col_b_other,
            line_7_text,
            native_label,
            schedule_heading,
            schedule_tax,
            schedule_excess,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_28",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_va_income_tax_cents",
)
def taxpayer_va_income_tax_cents(context):
    col_b_header = embedded("YOURSELF")
    col_b_all = embedded("B Use for all")
    col_b_other = embedded("other filers")
    line_7_text = embedded(
        "7. Virginia Income Tax for the amount on Line 6 (See Tax Rate Schedule in Section III)."
    )
    native_label = embedded(
        "Yourself - Virginia Income Tax for the amount on Line 6"
    )
    schedule_heading = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "IF YOUR VIRGINIA TAXABLE INCOME IS:",
    )
    schedule_tax = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "your tax\nis...",
    )
    schedule_excess = instruction(
        "va.source_documents.2025_form_760es.section_0006",
        "of excess",
    )
    line_6_d = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_23",
        type="whole_number",
    )
    line_6_c = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_24",
        type="whole_number",
    )
    if line_6_d is None and line_6_c is None:
        return no_value(
            evidence=[col_b_header, col_b_all, col_b_other, line_7_text, native_label]
        )
    if line_6_d is None:
        line_6_d = whole_number(0)
    if line_6_c is None:
        line_6_c = whole_number(0)
    taxable_income = max(dollars(0), dollars(line_6_d) + cents(line_6_c))
    base_tax = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(
            evidence=[
                col_b_header,
                col_b_all,
                col_b_other,
                line_7_text,
                native_label,
                schedule_heading,
                schedule_tax,
                schedule_excess,
            ]
        )
    raw_tax = max(dollars(0), base_tax + rate * (taxable_income - excess_over))
    floored = truncate_cents(raw_tax)
    frac = raw_tax - floored
    if frac + frac >= cents(1):
        tax = floored + cents(1)
    else:
        tax = floored
    rounded = round_dollars(tax)
    if rounded > tax:
        whole = rounded - dollars(1)
    else:
        whole = rounded
    return value(
        whole_number((tax - whole) / cents(1)),
        evidence=[
            col_b_header,
            col_b_all,
            col_b_other,
            line_7_text,
            native_label,
            schedule_heading,
            schedule_tax,
            schedule_excess,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_29",
    type="money",
    mode="user_entry",
)
def spouse_tax_adjustments_dollars(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_8 = embedded(
        "8. Tax Adjustments (See Tax Credits and Adjustments in Section III)"
    )
    credits_instr = instruction(
        "va.source_documents.2025_form_760es.section_0007",
        "You may claim an expected tax credit or adjustment on the\nworksheet if:",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[
                spouse_col,
                status_4_only,
                status_4_form,
                line_8,
                credits_instr,
            ]
        )
    amount = fact(
        context,
        "spouse_tax_adjustments_dollars",
        type="money",
        label="Spouse's expected 2025 tax adjustments and credits (dollars)",
        description="Whole dollar portion of spouse's expected 2025 Virginia tax credits and adjustments, such as credit for tax paid to another state or other individual income tax credits (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        amount,
        evidence=[
            spouse_col,
            status_4_only,
            status_4_form,
            line_8,
            credits_instr,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_30",
    type="whole_number",
    mode="user_entry",
)
def spouse_tax_adjustments_cents(context):
    spouse_col = embedded("SPOUSE USE")
    status_4_only = embedded("A ONLY when using")
    status_4_form = embedded("filing Status 4 on")
    line_8 = embedded(
        "8. Tax Adjustments (See Tax Credits and Adjustments in Section III)"
    )
    credits_instr = instruction(
        "va.source_documents.2025_form_760es.section_0007",
        "You may claim an expected tax credit or adjustment on the\nworksheet if:",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[
                spouse_col,
                status_4_only,
                status_4_form,
                line_8,
                credits_instr,
            ]
        )
    cents_part = fact(
        context,
        "spouse_tax_adjustments_cents",
        type="whole_number",
        label="Spouse's expected 2025 tax adjustments and credits (cents)",
        description="Cents portion (0 to 99) of spouse's expected 2025 Virginia tax credits and adjustments (Column A, Form 760PY Filing Status 4 only).",
    )
    return value(
        cents_part,
        evidence=[
            spouse_col,
            status_4_only,
            status_4_form,
            line_8,
            credits_instr,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_31",
    type="money",
    mode="user_entry",
)
def taxpayer_tax_adjustments_dollars(context):
    amount = fact(
        context,
        "taxpayer_tax_adjustments_dollars",
        type="money",
        label="Expected 2025 tax adjustments and credits (dollars)",
        description="Whole dollar portion of your expected 2025 Virginia tax credits and adjustments, such as credit for tax paid to another state, other individual income tax credits, or the Spouse Tax Adjustment on Form 760 (includes combined adjustments if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        amount,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "8. Tax Adjustments (See Tax Credits and Adjustments in Section III)"
            ),
            instruction(
                "va.source_documents.2025_form_760es.section_0007",
                "You may claim an expected tax credit or adjustment on the\nworksheet if:",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_32",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_tax_adjustments_cents(context):
    cents_part = fact(
        context,
        "taxpayer_tax_adjustments_cents",
        type="whole_number",
        label="Expected 2025 tax adjustments and credits (cents)",
        description="Cents portion (0 to 99) of your expected 2025 Virginia tax credits and adjustments (includes combined adjustments if filing jointly; use Column B for yourself and all filers other than Form 760PY Filing Status 4 spouse).",
    )
    return value(
        cents_part,
        evidence=[
            embedded("YOURSELF"),
            embedded("B Use for all"),
            embedded("other filers"),
            embedded(
                "8. Tax Adjustments (See Tax Credits and Adjustments in Section III)"
            ),
            instruction(
                "va.source_documents.2025_form_760es.section_0007",
                "You may claim an expected tax credit or adjustment on the\nworksheet if:",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_33",
    type="money",
    mode="calculated",
    provides="spouse_estimated_va_income_tax_dollars",
)
def spouse_line_9_estimated_va_income_tax_dollars(context):
    line_text = embedded("9. Your Estimated 2025 Virginia Income Tax (Line 7 less Line 8)")
    spouse_column = embedded("SPOUSE USE")
    line_7_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_25", type="money")
    if line_7_dollars is None:
        return no_value(evidence=[line_text, spouse_column])
    line_7_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_26", type="whole_number", blank="zero")
    line_8_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_29", type="money", blank="zero")
    line_8_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_30", type="whole_number", blank="zero")
    line_7 = line_7_dollars + cents(line_7_cents)
    line_8 = line_8_dollars + cents(line_8_cents)
    diff = truncate_cents(max(line_7 - line_8, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole, evidence=[line_text, spouse_column])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_34",
    type="whole_number",
    mode="calculated",
    provides="spouse_estimated_va_income_tax_cents",
)
def spouse_line_9_estimated_va_income_tax_cents(context):
    line_text = embedded("9. Your Estimated 2025 Virginia Income Tax (Line 7 less Line 8)")
    spouse_column = embedded("SPOUSE USE")
    line_7_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_25", type="money")
    if line_7_dollars is None:
        return no_value(evidence=[line_text, spouse_column])
    line_7_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_26", type="whole_number", blank="zero")
    line_8_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_29", type="money", blank="zero")
    line_8_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_30", type="whole_number", blank="zero")
    line_7 = line_7_dollars + cents(line_7_cents)
    line_8 = line_8_dollars + cents(line_8_cents)
    diff = truncate_cents(max(line_7 - line_8, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole_number((diff - whole) / cents(1)), evidence=[line_text, spouse_column])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_35",
    type="money",
    mode="calculated",
    provides="taxpayer_estimated_va_income_tax_dollars",
)
def taxpayer_line_9_estimated_va_income_tax_dollars(context):
    line_text = embedded("9. Your Estimated 2025 Virginia Income Tax (Line 7 less Line 8)")
    yourself_column = embedded("YOURSELF")
    line_7_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_27", type="money")
    if line_7_dollars is None:
        return no_value(evidence=[line_text, yourself_column])
    line_7_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_28", type="whole_number", blank="zero")
    line_8_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_31", type="money", blank="zero")
    line_8_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_32", type="whole_number", blank="zero")
    line_7 = line_7_dollars + cents(line_7_cents)
    line_8 = line_8_dollars + cents(line_8_cents)
    diff = truncate_cents(max(line_7 - line_8, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole, evidence=[line_text, yourself_column])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_36",
    type="whole_number",
    mode="calculated",
    provides="taxpayer_estimated_va_income_tax_cents",
)
def taxpayer_line_9_estimated_va_income_tax_cents(context):
    line_text = embedded("9. Your Estimated 2025 Virginia Income Tax (Line 7 less Line 8)")
    yourself_column = embedded("YOURSELF")
    line_7_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_27", type="money")
    if line_7_dollars is None:
        return no_value(evidence=[line_text, yourself_column])
    line_7_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_28", type="whole_number", blank="zero")
    line_8_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_31", type="money", blank="zero")
    line_8_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_32", type="whole_number", blank="zero")
    line_7 = line_7_dollars + cents(line_7_cents)
    line_8 = line_8_dollars + cents(line_8_cents)
    diff = truncate_cents(max(line_7 - line_8, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole_number((diff - whole) / cents(1)), evidence=[line_text, yourself_column])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_37",
    type="money",
    mode="calculated",
    provides="total_estimated_va_income_tax_dollars",
)
def line_10_total_estimated_va_income_tax_dollars(context):
    line_text = embedded("10. Total Estimated 2025 Virginia Income Tax (Line 9, Column A plus Column B).")
    spouse_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_33", type="money", blank="zero")
    spouse_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_34", type="whole_number", blank="zero")
    taxpayer_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_35", type="money", blank="zero")
    taxpayer_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_36", type="whole_number", blank="zero")
    col_a = spouse_dollars + cents(spouse_cents)
    col_b = taxpayer_dollars + cents(taxpayer_cents)
    total = truncate_cents(col_a + col_b)
    ceiling = round_up_dollars(total)
    if ceiling == total:
        whole = total
    else:
        whole = ceiling - dollars(1)
    return value(whole, evidence=[line_text])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_38",
    type="whole_number",
    mode="calculated",
    provides="total_estimated_va_income_tax_cents",
)
def line_10_total_estimated_va_income_tax_cents(context):
    line_text = embedded("10. Total Estimated 2025 Virginia Income Tax (Line 9, Column A plus Column B).")
    spouse_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_33", type="money", blank="zero")
    spouse_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_34", type="whole_number", blank="zero")
    taxpayer_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_35", type="money", blank="zero")
    taxpayer_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_36", type="whole_number", blank="zero")
    col_a = spouse_dollars + cents(spouse_cents)
    col_b = taxpayer_dollars + cents(taxpayer_cents)
    total = truncate_cents(col_a + col_b)
    ceiling = round_up_dollars(total)
    if ceiling == total:
        whole = total
    else:
        whole = ceiling - dollars(1)
    return value(whole_number((total - whole) / cents(1)), evidence=[line_text])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_39",
    type="money",
    mode="copied",
)
def line_11_estimated_va_income_tax_dollars(context):
    line_text = embedded("11. Estimated 2025 Virginia income tax (Enter the amount from Line 10 above)")
    amount = field(context, "va.source_documents.2025_form_760es.page_3.field_37", type="money")
    if amount is None:
        return no_value(evidence=[line_text])
    return value(amount, evidence=[line_text])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_40",
    type="whole_number",
    mode="copied",
)
def line_11_estimated_va_income_tax_cents(context):
    line_text = embedded("11. Estimated 2025 Virginia income tax (Enter the amount from Line 10 above)")
    amount = field(context, "va.source_documents.2025_form_760es.page_3.field_38", type="whole_number")
    if amount is None:
        return no_value(evidence=[line_text])
    return value(amount, evidence=[line_text])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_41",
    type="money",
    mode="user_entry",
)
def line_12_estimated_va_withholding_dollars(context):
    amount = fact(
        context,
        "estimated_va_withholding_dollars",
        type="money",
        label="Estimated 2025 Virginia income tax withheld from wages (dollars)",
        description="The whole-dollar amount of Virginia income tax you estimate will be withheld from your wages for 2025 (combined for you and your spouse if filing jointly).",
    )
    return value(
        amount,
        evidence=[embedded("12. Amount you estimate will be withheld from your wages for the year")],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_42",
    type="whole_number",
    mode="user_entry",
)
def line_12_estimated_va_withholding_cents(context):
    amount = fact(
        context,
        "estimated_va_withholding_cents",
        type="whole_number",
        label="Estimated 2025 Virginia income tax withheld from wages (cents)",
        description="The cents portion (0 to 99) of the Virginia income tax you estimate will be withheld from your wages for 2025.",
    )
    return value(
        amount,
        evidence=[embedded("12. Amount you estimate will be withheld from your wages for the year")],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_43",
    type="money",
    mode="calculated",
    provides="estimated_income_tax_due_dollars",
)
def line_13_estimated_income_tax_due_dollars(context):
    line_text = embedded("13. Estimated income tax due (Line 11 less Line 12)")
    line_11_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_39", type="money")
    line_11_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_40", type="whole_number")
    line_12_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_41", type="money")
    line_12_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_42", type="whole_number")
    if (
        line_11_dollars is None
        and line_11_cents is None
        and line_12_dollars is None
        and line_12_cents is None
    ):
        return no_value(evidence=[line_text])
    line_11 = (line_11_dollars if line_11_dollars is not None else dollars(0)) + cents(
        line_11_cents if line_11_cents is not None else 0
    )
    line_12 = (line_12_dollars if line_12_dollars is not None else dollars(0)) + cents(
        line_12_cents if line_12_cents is not None else 0
    )
    diff = truncate_cents(max(line_11 - line_12, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole, evidence=[line_text])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_44",
    type="whole_number",
    mode="calculated",
    provides="estimated_income_tax_due_cents",
)
def line_13_estimated_income_tax_due_cents(context):
    line_text = embedded("13. Estimated income tax due (Line 11 less Line 12)")
    line_11_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_39", type="money")
    line_11_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_40", type="whole_number")
    line_12_dollars = field(context, "va.source_documents.2025_form_760es.page_3.field_41", type="money")
    line_12_cents = field(context, "va.source_documents.2025_form_760es.page_3.field_42", type="whole_number")
    if (
        line_11_dollars is None
        and line_11_cents is None
        and line_12_dollars is None
        and line_12_cents is None
    ):
        return no_value(evidence=[line_text])
    line_11 = (line_11_dollars if line_11_dollars is not None else dollars(0)) + cents(
        line_11_cents if line_11_cents is not None else 0
    )
    line_12 = (line_12_dollars if line_12_dollars is not None else dollars(0)) + cents(
        line_12_cents if line_12_cents is not None else 0
    )
    diff = truncate_cents(max(line_11 - line_12, dollars(0)))
    ceiling = round_up_dollars(diff)
    if ceiling == diff:
        whole = diff
    else:
        whole = ceiling - dollars(1)
    return value(whole_number((diff - whole) / cents(1)), evidence=[line_text])

@field_rule(target="va.source_documents.2025_form_760es.page_3.field_45", type="whole_number", mode="calculated", provides="number_of_payments_required")
def number_of_installment_payments_required(context):
    line_cite = embedded("14. Enter the number of payments required (See Section II or the Payment Schedule below)")
    schedule_cite = embedded("Use the table below to determine the number and amount")
    when_cite = instruction("va.source_documents.2025_form_760es.section_0003", "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.")
    farmer = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
        description="Whether at least two-thirds of your estimated Virginia gross income is from self-employed farming, fishing, or being a merchant seaman (Section II).",
    )
    if farmer:
        return value(whole_number(1), evidence=[line_cite, schedule_cite, when_cite])
    first_met = fact(
        context,
        "estimated_tax_requirements_first_met_date",
        type="date",
        label="Date you first met the requirements to file estimated tax in 2025",
        description="The date in 2025 when you first met the requirements to make Virginia estimated tax payments. This date is used with the Form 760ES Payment Schedule.",
    )
    if first_met is None:
        return no_value(evidence=[line_cite, schedule_cite, when_cite])
    payments = lookup(
        context,
        "va.form760es.payment_schedule",
        keys=[first_met],
        type="whole_number",
        column="number_of_payments_required",
    )
    if payments is None:
        return no_value(evidence=[line_cite, schedule_cite, when_cite])
    return value(payments, evidence=[line_cite, schedule_cite, when_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_46",
    type="money",
    mode="calculated",
    provides="installment_payment_amount_dollars",
)
def line_15_installment_payment_amount_dollars(context):
    line_15_part_1 = embedded(
        "15. INSTALLMENT PAYMENT AMOUNT. Divide the amount on Line 13 by the number of payments on Line 14."
    )
    line_15_part_2 = embedded(
        "(If you had a 2024 overpayment credit, subtract the amount of the overpayment credit that you are applying to"
    )
    line_15_part_3 = embedded(
        "this installment.)  Enter the amount here and on Form 760ES. Enclose your check or money order for this amount*"
    )
    overpayment_inst = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "If you overpaid your\n2024 income tax and chose to apply the overpayment to\nyour 2025 estimated income tax, that overpayment may be\npartially or fully applied to any installment.",
    )
    line_13_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_43",
        type="money",
    )
    line_13_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_44",
        type="whole_number",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if (
        (line_13_dollars is None and line_13_cents is None)
        or line_14 is None
        or line_14 <= 0
    ):
        return no_value(
            evidence=[line_15_part_1, line_15_part_2, line_15_part_3, overpayment_inst]
        )
    line_13 = (line_13_dollars if line_13_dollars is not None else dollars(0)) + cents(
        line_13_cents if line_13_cents is not None else 0
    )
    quotient = line_13 / line_14
    credit = fact(
        context,
        "prior_year_overpayment_credit_applied_to_installment",
        type="money",
        label="2024 overpayment credit applied to this installment",
        description="Amount of your 2024 Virginia income tax overpayment credit that you are applying to this 2025 estimated tax installment.",
    )
    if credit is None:
        credit = dollars(0)
    raw_installment = max(dollars(0), quotient - credit)
    floored = truncate_cents(raw_installment)
    frac = raw_installment - floored
    if frac + frac >= cents(1):
        installment = floored + cents(1)
    else:
        installment = floored
    ceiling = round_up_dollars(installment)
    if ceiling == installment:
        whole = installment
    else:
        whole = ceiling - dollars(1)
    return value(
        whole,
        evidence=[line_15_part_1, line_15_part_2, line_15_part_3, overpayment_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_47",
    type="whole_number",
    mode="calculated",
    provides="installment_payment_amount_cents",
)
def line_15_installment_payment_amount_cents(context):
    line_15_part_1 = embedded(
        "15. INSTALLMENT PAYMENT AMOUNT. Divide the amount on Line 13 by the number of payments on Line 14."
    )
    line_15_part_2 = embedded(
        "(If you had a 2024 overpayment credit, subtract the amount of the overpayment credit that you are applying to"
    )
    line_15_part_3 = embedded(
        "this installment.)  Enter the amount here and on Form 760ES. Enclose your check or money order for this amount*"
    )
    overpayment_inst = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "If you overpaid your\n2024 income tax and chose to apply the overpayment to\nyour 2025 estimated income tax, that overpayment may be\npartially or fully applied to any installment.",
    )
    line_13_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_43",
        type="money",
    )
    line_13_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_44",
        type="whole_number",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if (
        (line_13_dollars is None and line_13_cents is None)
        or line_14 is None
        or line_14 <= 0
    ):
        return no_value(
            evidence=[line_15_part_1, line_15_part_2, line_15_part_3, overpayment_inst]
        )
    line_13 = (line_13_dollars if line_13_dollars is not None else dollars(0)) + cents(
        line_13_cents if line_13_cents is not None else 0
    )
    quotient = line_13 / line_14
    credit = fact(
        context,
        "prior_year_overpayment_credit_applied_to_installment",
        type="money",
        label="2024 overpayment credit applied to this installment",
        description="Amount of your 2024 Virginia income tax overpayment credit that you are applying to this 2025 estimated tax installment.",
    )
    if credit is None:
        credit = dollars(0)
    raw_installment = max(dollars(0), quotient - credit)
    floored = truncate_cents(raw_installment)
    frac = raw_installment - floored
    if frac + frac >= cents(1):
        installment = floored + cents(1)
    else:
        installment = floored
    ceiling = round_up_dollars(installment)
    if ceiling == installment:
        whole = installment
    else:
        whole = ceiling - dollars(1)
    return value(
        whole_number((installment - whole) / cents(1)),
        evidence=[line_15_part_1, line_15_part_2, line_15_part_3, overpayment_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_48",
    type="boolean",
    mode="user_entry",
)
def voucher_1_is_new_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Check if this is a new address.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    is_new_address = fact(
        context,
        "is_new_address.voucher_1",
        type="boolean",
        label="New address (Voucher 1)",
        description="Check if this is a new address for Form 760ES Voucher 1.",
    )
    if is_new_address is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(is_new_address, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_49",
    type="boolean",
    mode="user_entry",
)
def voucher_1_is_first_payment_for_taxable_year(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite_1 = embedded("Check here if this is your first payment for")
    field_cite_2 = embedded("this taxable year.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    is_first_payment = fact(
        context,
        "is_first_payment_for_taxable_year.voucher_1",
        type="boolean",
        label="First payment for this taxable year (Voucher 1)",
        description="Check here if this Voucher 1 payment is your first estimated tax payment for the 2025 taxable year.",
    )
    if is_first_payment is None:
        return no_value(
            evidence=[voucher_cite, schedule_cite, field_cite_1, field_cite_2]
        )
    return value(
        is_first_payment,
        evidence=[voucher_cite, schedule_cite, field_cite_1, field_cite_2],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_50",
    type="text",
    mode="user_entry",
)
def voucher_1_locality_code(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("LOCALITY NO.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit Virginia city or county locality code where you intend to file.",
    )
    if code is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(code, evidence=[voucher_cite, schedule_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_51",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Your Social Security Number (SSN)")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number (SSN).",
    )
    if ssn is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(ssn, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_52",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Spouse's SSN (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_ssn_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    spouse_ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number (SSN) when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_ssn is None:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    return value(
        spouse_ssn,
        evidence=[
            voucher_cite,
            schedule_cite,
            field_cite,
            joint_decl_cite,
            joint_ssn_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_53",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("First Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
        description="Primary taxpayer's first name.",
    )
    if first_name is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(first_name, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_54",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("MI")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
        description="Primary taxpayer's middle initial.",
    )
    if middle_initial is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(middle_initial, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_55",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Last Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
        description="Primary taxpayer's last name.",
    )
    if last_name is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(last_name, evidence=[voucher_cite, schedule_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_56",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Spouse's First Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's first name",
        description="Spouse's first name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_first_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_first_name,
        evidence=[
            voucher_cite,
            schedule_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_57",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded(
        "Spouse's First Name (if filing a joint return)\tMI\tSpouse's Last Name (if filing a joint return)"
    )
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
        description="Spouse's middle initial when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_middle_initial is None:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_middle_initial,
        evidence=[
            voucher_cite,
            schedule_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_58",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Spouse's Last Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's last name",
        description="Spouse's last name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_last_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_last_name,
        evidence=[
            voucher_cite,
            schedule_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_59",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_street_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Address (Number and Street) of Taxpayer")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address (number and street).",
    )
    if street_address is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(street_address, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_60",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_city_state_zip(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("City, State, and ZIP Code")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    city_state_zip = fact(
        context,
        "taxpayer_city_state_zip",
        type="text",
        label="City, state, and ZIP code",
        description="Taxpayer's city, state, and ZIP code.",
    )
    if city_state_zip is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(city_state_zip, evidence=[voucher_cite, schedule_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_61",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_daytime_phone(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Daytime Phone Number")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    phone = fact(
        context,
        "taxpayer.daytime_phone",
        type="text",
        label="Daytime phone number",
        description="Daytime telephone number of taxpayer.",
    )
    if phone is None:
        return no_value(evidence=[voucher_cite, schedule_cite, field_cite])
    return value(phone, evidence=[voucher_cite, schedule_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_3.field_62",
    type="money",
    mode="calculated",
    provides="installment_payment_amount_voucher_1_dollars",
)
def voucher_1_installment_payment_amount_dollars(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 1")
    schedule_cite = embedded(
        "on or before April 15th\t4\tMay 1, 2025\t1\t25%\t25%\t25%\t25%"
    )
    field_cite = embedded("Amount of payment")
    whole_dollar_cite = embedded(". 00")
    inst_cite = instruction(
        "va.source_documents.2025_form_760es.section_0005",
        "If you are required to make estimated payments and file\nForm 760ES, complete the form using the payment amount\nfrom Line 15 of the Estimated Income Tax Worksheet For\nIndividuals.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 != 4:
        return no_value(evidence=[voucher_cite, schedule_cite])
    line_15_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_46",
        type="money",
    )
    if line_15_dollars is None:
        return no_value(
            evidence=[
                voucher_cite,
                schedule_cite,
                field_cite,
                whole_dollar_cite,
                inst_cite,
            ]
        )
    line_15_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_47",
        type="whole_number",
        blank="zero",
    )
    line_15_total = line_15_dollars + cents(line_15_cents)
    payment = round_dollars(max(line_15_total, dollars(0)))
    return value(
        payment,
        evidence=[
            voucher_cite,
            schedule_cite,
            field_cite,
            whole_dollar_cite,
            inst_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_1",
    type="boolean",
    mode="user_entry",
)
def voucher_2_is_new_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Check if this is a new address.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    is_new_address = fact(
        context,
        "is_new_address.voucher_2",
        type="boolean",
        label="New address (Voucher 2)",
        description="Check if this is a new address for Form 760ES Voucher 2.",
    )
    if is_new_address is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        is_new_address, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_2",
    type="boolean",
    mode="user_entry",
)
def voucher_2_is_first_payment_for_taxable_year(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite_1 = embedded("Check here if this is your first payment for")
    field_cite_2 = embedded("this taxable year.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    is_first_payment = fact(
        context,
        "is_first_payment_for_taxable_year.voucher_2",
        type="boolean",
        label="First payment for this taxable year (Voucher 2)",
        description="Check here if this Voucher 2 payment is your first estimated tax payment for the 2025 taxable year.",
    )
    if is_first_payment is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite_1,
                field_cite_2,
            ]
        )
    return value(
        is_first_payment,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite_1,
            field_cite_2,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_3",
    type="text",
    mode="user_entry",
)
def voucher_2_locality_code(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("LOCALITY NO.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit Virginia city or county locality code where you intend to file.",
    )
    if code is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(code, evidence=[voucher_cite, due_cite, when_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_4",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Your Social Security Number (SSN)")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number (SSN).",
    )
    if ssn is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(ssn, evidence=[voucher_cite, due_cite, when_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_5",
    type="text",
    mode="user_entry",
)
def voucher_2_spouse_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's SSN (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_ssn_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    spouse_ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number (SSN) when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_ssn is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    return value(
        spouse_ssn,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_ssn_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_6",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("First Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
        description="Primary taxpayer's first name.",
    )
    if first_name is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(first_name, evidence=[voucher_cite, due_cite, when_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_7",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("MI")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
        description="Primary taxpayer's middle initial.",
    )
    if middle_initial is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        middle_initial, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_8",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Last Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
        description="Primary taxpayer's last name.",
    )
    if last_name is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(last_name, evidence=[voucher_cite, due_cite, when_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_9",
    type="text",
    mode="user_entry",
)
def voucher_2_spouse_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's First Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's first name",
        description="Spouse's first name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_first_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_first_name,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_10",
    type="text",
    mode="user_entry",
)
def voucher_2_spouse_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded(
        "Spouse's First Name (if filing a joint return)\tMI Spouse's Last Name (if filing a joint return)"
    )
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
        description="Spouse's middle initial when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_middle_initial is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_middle_initial,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_11",
    type="text",
    mode="user_entry",
)
def voucher_2_spouse_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's Last Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's last name",
        description="Spouse's last name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_last_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_last_name,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_12",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_street_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Address (Number and Street) of Taxpayer")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address (number and street).",
    )
    if street_address is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        street_address, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_13",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_city_state_zip(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("City, State, and ZIP Code")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    city_state_zip = fact(
        context,
        "taxpayer_city_state_zip",
        type="text",
        label="City, state, and ZIP code",
        description="Taxpayer's city, state, and ZIP code.",
    )
    if city_state_zip is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        city_state_zip, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_14",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_daytime_phone(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Daytime Phone Number")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    phone = fact(
        context,
        "taxpayer.daytime_phone",
        type="text",
        label="Daytime phone number",
        description="Daytime telephone number of taxpayer.",
    )
    if phone is None:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, field_cite]
        )
    return value(
        phone, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_15",
    type="money",
    mode="calculated",
    provides="installment_payment_amount_voucher_2_dollars",
)
def voucher_2_installment_payment_amount_dollars(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 2")
    due_cite = embedded("DUE JUNE 15, 2025")
    field_cite = embedded("Amount of payment")
    whole_dollar_cite = embedded(". 00")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    overpayment_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "If you overpaid your\n2024 income tax and chose to apply the overpayment to\nyour 2025 estimated income tax, that overpayment may be\npartially or fully applied to any installment.",
    )
    how_cite = instruction(
        "va.source_documents.2025_form_760es.section_0005",
        "If you are required to make estimated payments and file\nForm 760ES, complete the form using the payment amount\nfrom Line 15 of the Estimated Income Tax Worksheet For\nIndividuals.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    voucher_number = 2
    min_payments_for_voucher_2 = voucher_number + 1
    if line_14 is None or line_14 < min_payments_for_voucher_2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    if line_14 == min_payments_for_voucher_2:
        line_15_dollars = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_46",
            type="money",
        )
        if line_15_dollars is None:
            return no_value(
                evidence=[
                    voucher_cite,
                    due_cite,
                    field_cite,
                    whole_dollar_cite,
                    when_cite,
                    how_cite,
                ]
            )
        line_15_cents = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_47",
            type="whole_number",
            blank="zero",
        )
        line_15_total = line_15_dollars + cents(line_15_cents)
        payment = round_dollars(max(line_15_total, dollars(0)))
        return value(
            payment,
            evidence=[
                voucher_cite,
                due_cite,
                field_cite,
                whole_dollar_cite,
                when_cite,
                how_cite,
            ],
        )
    line_13_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_43",
        type="money",
    )
    line_13_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_44",
        type="whole_number",
    )
    if line_13_dollars is None and line_13_cents is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                field_cite,
                whole_dollar_cite,
                when_cite,
                overpayment_cite,
                how_cite,
            ]
        )
    line_13 = (
        line_13_dollars if line_13_dollars is not None else dollars(0)
    ) + cents(line_13_cents if line_13_cents is not None else 0)
    quotient = line_13 / line_14
    credit = fact(
        context,
        "prior_year_overpayment_credit_applied.voucher_2",
        type="money",
        label="2024 overpayment credit applied to Voucher 2",
        description="Amount of your 2024 Virginia income tax overpayment credit that you are applying to the Voucher 2 (June 15, 2025) estimated tax installment.",
    )
    if credit is None:
        credit = dollars(0)
    raw_payment = max(dollars(0), quotient - credit)
    payment = round_dollars(raw_payment)
    return value(
        payment,
        evidence=[
            voucher_cite,
            due_cite,
            field_cite,
            whole_dollar_cite,
            when_cite,
            overpayment_cite,
            how_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_16",
    type="boolean",
    mode="user_entry",
)
def voucher_3_is_new_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Check if this is a new address.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    is_new_address = fact(
        context,
        "is_new_address.voucher_3",
        type="boolean",
        label="New address (Voucher 3)",
        description="Check if this is a new address for Form 760ES Voucher 3.",
    )
    if is_new_address is None:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, field_cite]
        )
    return value(
        is_new_address,
        evidence=[voucher_cite, due_cite, when_cite, field_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_17",
    type="boolean",
    mode="user_entry",
)
def voucher_3_is_first_payment_for_taxable_year(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite_1 = embedded("Check here if this is your first payment for")
    field_cite_2 = embedded("this taxable year.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    is_first_payment = fact(
        context,
        "is_first_payment_for_taxable_year.voucher_3",
        type="boolean",
        label="First payment for this taxable year (Voucher 3)",
        description="Check here if this Voucher 3 payment is your first estimated tax payment for the 2025 taxable year.",
    )
    if is_first_payment is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite_1,
                field_cite_2,
            ]
        )
    return value(
        is_first_payment,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite_1,
            field_cite_2,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_18",
    type="text",
    mode="user_entry",
)
def voucher_3_locality_code(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("LOCALITY NO.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit Virginia city or county locality code where you intend to file.",
    )
    if code is None:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, field_cite]
        )
    return value(
        code, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_19",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Your Social Security Number (SSN)")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number (SSN).",
    )
    if ssn is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(ssn, evidence=[voucher_cite, due_cite, when_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_20",
    type="text",
    mode="user_entry",
)
def voucher_3_spouse_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's SSN (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_ssn_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    spouse_ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number (SSN) when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_ssn is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    return value(
        spouse_ssn,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_ssn_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_21",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("First Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
        description="Primary taxpayer's first name.",
    )
    if first_name is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(first_name, evidence=[voucher_cite, due_cite, when_cite, field_cite])


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_22",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("MI")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
        description="Primary taxpayer's middle initial.",
    )
    if middle_initial is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        middle_initial, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_23",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Last Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
        description="Primary taxpayer's last name.",
    )
    if last_name is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(last_name, evidence=[voucher_cite, due_cite, when_cite, field_cite])

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_24",
    type="text",
    mode="user_entry",
)
def voucher_3_spouse_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's First Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's first name",
        description="Spouse's first name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_first_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_first_name,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_25",
    type="text",
    mode="user_entry",
)
def voucher_3_spouse_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded(
        "Spouse's First Name (if filing a joint return)\tMI\tSpouse's Last Name (if filing a joint return)"
    )
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
        description="Spouse's middle initial when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_middle_initial is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_middle_initial,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_26",
    type="text",
    mode="user_entry",
)
def voucher_3_spouse_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Spouse's Last Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's last name",
        description="Spouse's last name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_last_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_last_name,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_27",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_street_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Address (Number and Street) of Taxpayer")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address (number and street).",
    )
    if street_address is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        street_address, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_28",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_city_state_zip(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("City, State, and ZIP Code")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    city_state_zip = fact(
        context,
        "taxpayer_city_state_zip",
        type="text",
        label="City, state, and ZIP code",
        description="Taxpayer's city, state, and ZIP code.",
    )
    if city_state_zip is None:
        return no_value(evidence=[voucher_cite, due_cite, when_cite, field_cite])
    return value(
        city_state_zip, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_29",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_daytime_phone(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    field_cite = embedded("Daytime Phone Number")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 2:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    phone = fact(
        context,
        "taxpayer.daytime_phone",
        type="text",
        label="Daytime phone number",
        description="Daytime telephone number of taxpayer.",
    )
    if phone is None:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, field_cite]
        )
    return value(
        phone, evidence=[voucher_cite, due_cite, when_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_30",
    type="money",
    mode="calculated",
    provides="installment_payment_amount_voucher_3_dollars",
)
def voucher_3_installment_payment_amount_dollars(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 3")
    due_cite = embedded("DUE SEPTEMBER 15, 2025")
    field_cite = embedded("Amount of payment")
    whole_dollar_cite = embedded("00")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    overpayment_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "If you overpaid your\n2024 income tax and chose to apply the overpayment to\nyour 2025 estimated income tax, that overpayment may be\npartially or fully applied to any installment.",
    )
    how_cite = instruction(
        "va.source_documents.2025_form_760es.section_0005",
        "If you are required to make estimated payments and file\nForm 760ES, complete the form using the payment amount\nfrom Line 15 of the Estimated Income Tax Worksheet For\nIndividuals.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    min_payments_for_voucher_3 = 1 + 1
    if line_14 is None or line_14 < min_payments_for_voucher_3:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    if line_14 == min_payments_for_voucher_3:
        line_15_dollars = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_46",
            type="money",
        )
        if line_15_dollars is None:
            return no_value(
                evidence=[
                    voucher_cite,
                    due_cite,
                    field_cite,
                    whole_dollar_cite,
                    when_cite,
                    how_cite,
                ]
            )
        line_15_cents = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_47",
            type="whole_number",
            blank="zero",
        )
        line_15_total = line_15_dollars + cents(line_15_cents)
        payment = round_dollars(max(line_15_total, dollars(0)))
        return value(
            payment,
            evidence=[
                voucher_cite,
                due_cite,
                field_cite,
                whole_dollar_cite,
                when_cite,
                how_cite,
            ],
        )
    line_13_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_43",
        type="money",
    )
    line_13_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_44",
        type="whole_number",
    )
    if line_13_dollars is None and line_13_cents is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                field_cite,
                whole_dollar_cite,
                when_cite,
                overpayment_cite,
                how_cite,
            ]
        )
    line_13 = (
        line_13_dollars if line_13_dollars is not None else dollars(0)
    ) + cents(line_13_cents if line_13_cents is not None else 0)
    quotient = line_13 / line_14
    credit = fact(
        context,
        "prior_year_overpayment_credit_applied.voucher_3",
        type="money",
        label="2024 overpayment credit applied to Voucher 3",
        description="Amount of your 2024 Virginia income tax overpayment credit that you are applying to the Voucher 3 (September 15, 2025) estimated tax installment.",
    )
    if credit is None:
        credit = dollars(0)
    raw_payment = max(dollars(0), quotient - credit)
    payment = round_dollars(raw_payment)
    return value(
        payment,
        evidence=[
            voucher_cite,
            due_cite,
            field_cite,
            whole_dollar_cite,
            when_cite,
            overpayment_cite,
            how_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_31",
    type="boolean",
    mode="user_entry",
)
def voucher_4_is_new_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Check if this is a new address.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, march_1_cite]
        )
    is_new_address = fact(
        context,
        "is_new_address.voucher_4",
        type="boolean",
        label="New address (Voucher 4)",
        description="Check if this is a new address for Form 760ES Voucher 4.",
    )
    if is_new_address is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                march_1_cite,
                field_cite,
            ]
        )
    return value(
        is_new_address,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            march_1_cite,
            field_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_32",
    type="boolean",
    mode="user_entry",
)
def voucher_4_is_first_payment_for_taxable_year(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite_1 = embedded("Check here if this is your first payment for")
    field_cite_2 = embedded("this taxable year.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, march_1_cite]
        )
    is_first_payment = fact(
        context,
        "is_first_payment_for_taxable_year.voucher_4",
        type="boolean",
        label="First payment for this taxable year (Voucher 4)",
        description="Check here if this Voucher 4 payment is your first estimated tax payment for the 2025 taxable year.",
    )
    if is_first_payment is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                march_1_cite,
                field_cite_1,
                field_cite_2,
            ]
        )
    return value(
        is_first_payment,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            march_1_cite,
            field_cite_1,
            field_cite_2,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_33",
    type="text",
    mode="user_entry",
)
def voucher_4_locality_code(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    when_cite = instruction(
        "va.source_documents.2025_form_760es.section_0003",
        "Estimated income tax\npayments must be made in full on or before May 1, 2025,\nor in equal installments on or before May 1, 2025, June 15,\n2025, September 15, 2025, and January 15, 2026.",
    )
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("LOCALITY NO.")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite, when_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(
            evidence=[voucher_cite, due_cite, when_cite, march_1_cite]
        )
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit Virginia city or county locality code where you intend to file.",
    )
    if code is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                when_cite,
                march_1_cite,
                field_cite,
            ]
        )
    return value(
        code,
        evidence=[
            voucher_cite,
            due_cite,
            when_cite,
            march_1_cite,
            field_cite,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_34",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Your Social Security Number (SSN)")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number (SSN).",
    )
    if ssn is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        ssn, evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_35",
    type="text",
    mode="user_entry",
)
def voucher_4_spouse_ssn(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Spouse's SSN (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_ssn_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    spouse_ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number (SSN) when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_ssn is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_ssn_cite,
            ]
        )
    return value(
        spouse_ssn,
        evidence=[
            voucher_cite,
            due_cite,
            march_1_cite,
            field_cite,
            joint_decl_cite,
            joint_ssn_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_36",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("First Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
        description="Primary taxpayer's first name.",
    )
    if first_name is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        first_name,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_37",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("MI")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
        description="Primary taxpayer's middle initial.",
    )
    if middle_initial is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        middle_initial,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_38",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Last Name")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
        description="Primary taxpayer's last name.",
    )
    if last_name is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        last_name,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_39",
    type="text",
    mode="user_entry",
)
def voucher_4_spouse_first_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Spouse's First Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's first name",
        description="Spouse's first name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_first_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_first_name,
        evidence=[
            voucher_cite,
            due_cite,
            march_1_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_40",
    type="text",
    mode="user_entry",
)
def voucher_4_spouse_middle_initial(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded(
        "Spouse's First Name (if filing a joint return)\tMI Spouse's Last Name (if filing a joint return)"
    )
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
        description="Spouse's middle initial when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_middle_initial is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_middle_initial,
        evidence=[
            voucher_cite,
            due_cite,
            march_1_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_41",
    type="text",
    mode="user_entry",
)
def voucher_4_spouse_last_name(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Spouse's Last Name (if filing a joint return)")
    joint_decl_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "Spouses may file a joint declaration unless (a) they are legally\nseparated or divorced, (b) they have different taxable years,\nor (c) one spouse is a nonresident of Virginia (unless both\nare required to file a Virginia return).",
    )
    joint_return_cite = instruction(
        "va.source_documents.2025_form_760es.section_0009",
        "If you file a joint Form 760ES, but do not file a joint income tax\nreturn, the estimated tax may be treated as the estimated tax\nof either spouse, or may be divided between both spouses\nas mutually agreed. Be sure to include the social security\nnumber for both spouses.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Expected Virginia income tax filing status for 2025.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing a joint return",
            "married_filing_separately": "Married, filing a separate return",
            "married_filing_combined": "Married, filing separately on a combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income",
        },
    )
    if status in ("married_filing_jointly", "married_filing_combined"):
        include_spouse = True
    elif status in ("married_filing_separately", "married_spouse_no_income"):
        include_spouse = election(
            context,
            "file_joint_form_760es_declaration",
            label="File a joint Form 760ES declaration?",
            description="Whether you and your spouse elect to file a joint Form 760ES estimated tax declaration under Section V.",
        )
    else:
        include_spouse = False
    if not include_spouse:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    spouse_last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's last name",
        description="Spouse's last name when filing a joint return or a joint Form 760ES declaration.",
    )
    if spouse_last_name is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                joint_decl_cite,
                joint_return_cite,
            ]
        )
    return value(
        spouse_last_name,
        evidence=[
            voucher_cite,
            due_cite,
            march_1_cite,
            field_cite,
            joint_decl_cite,
            joint_return_cite,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_42",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_street_address(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Address (Number and Street) of Taxpayer")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address (number and street).",
    )
    if street_address is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        street_address,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_43",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_city_state_zip(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("City, State and ZIP Code")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    city_state_zip = fact(
        context,
        "taxpayer_city_state_zip",
        type="text",
        label="City, state, and ZIP code",
        description="Taxpayer's city, state, and ZIP code.",
    )
    if city_state_zip is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        city_state_zip,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )

@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_44",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_daytime_phone(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    field_cite = embedded("Daytime Phone Number")
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    phone = fact(
        context,
        "taxpayer.daytime_phone",
        type="text",
        label="Daytime phone number",
        description="Daytime telephone number of taxpayer.",
    )
    if phone is None:
        return no_value(
            evidence=[voucher_cite, due_cite, march_1_cite, field_cite]
        )
    return value(
        phone,
        evidence=[voucher_cite, due_cite, march_1_cite, field_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760es.page_5.field_45",
    type="money",
    mode="calculated",
    provides="installment_payment_amount_voucher_4_dollars",
)
def voucher_4_installment_payment_amount_dollars(context):
    voucher_cite = embedded("2025 FORM 760ES - Voucher 4")
    due_cite = embedded("DUE JANUARY 15, 2026")
    field_cite = embedded("Amount of payment")
    whole_dollar_cite = embedded(". 00")
    march_1_cite = instruction(
        "va.source_documents.2025_form_760es.section_0008",
        "If you file your 2025 income tax return and pay the balance\nof tax due in full by March 1, 2026, you are not required to\nmake the estimated tax payment that would normally be due\non January 15, 2026.",
    )
    how_cite = instruction(
        "va.source_documents.2025_form_760es.section_0005",
        "If you are required to make estimated payments and file\nForm 760ES, complete the form using the payment amount\nfrom Line 15 of the Estimated Income Tax Worksheet For\nIndividuals.",
    )
    quarter_cite = instruction(
        "va.source_documents.2025_form_760es.section_0005",
        "When filing each voucher, include your check\nor money order for the amount computed for the quarter.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_45",
        type="whole_number",
    )
    if line_14 is None or line_14 < 1:
        return no_value(evidence=[voucher_cite, due_cite])
    file_and_pay_by_march_1 = election(
        context,
        "will_file_and_pay_full_tax_by_march_1_2026",
        label="File 2025 return and pay full tax due by March 1, 2026?",
        description="Whether you elect to file your 2025 Virginia income tax return and pay the full balance of tax due by March 1, 2026, which eliminates the January 15, 2026 Voucher 4 payment.",
    )
    if file_and_pay_by_march_1 is True:
        return no_value(evidence=[voucher_cite, due_cite, march_1_cite])
    if line_14 == 1:
        line_15_dollars = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_46",
            type="money",
        )
        if line_15_dollars is None:
            return no_value(
                evidence=[
                    voucher_cite,
                    due_cite,
                    march_1_cite,
                    field_cite,
                    whole_dollar_cite,
                    how_cite,
                ]
            )
        line_15_cents = field(
            context,
            "va.source_documents.2025_form_760es.page_3.field_47",
            type="whole_number",
            blank="zero",
        )
        line_15_total = line_15_dollars + cents(line_15_cents)
        payment = round_dollars(max(line_15_total, dollars(0)))
        return value(
            payment,
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                whole_dollar_cite,
                how_cite,
            ],
        )
    line_13_dollars = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_43",
        type="money",
    )
    line_13_cents = field(
        context,
        "va.source_documents.2025_form_760es.page_3.field_44",
        type="whole_number",
    )
    if line_13_dollars is None and line_13_cents is None:
        return no_value(
            evidence=[
                voucher_cite,
                due_cite,
                march_1_cite,
                field_cite,
                whole_dollar_cite,
                how_cite,
                quarter_cite,
            ]
        )
    line_13 = (
        line_13_dollars if line_13_dollars is not None else dollars(0)
    ) + cents(line_13_cents if line_13_cents is not None else 0)
    quotient = line_13 / line_14
    credit = fact(
        context,
        "prior_year_overpayment_credit_applied.voucher_4",
        type="money",
        label="2024 overpayment credit applied to Voucher 4",
        description="Amount of your 2024 Virginia income tax overpayment credit that you are applying to the Voucher 4 (January 15, 2026) estimated tax installment.",
    )
    if credit is None:
        credit = dollars(0)
    raw_payment = max(dollars(0), quotient - credit)
    payment = round_dollars(raw_payment)
    return value(
        payment,
        evidence=[
            voucher_cite,
            due_cite,
            march_1_cite,
            field_cite,
            whole_dollar_cite,
            how_cite,
            quarter_cite,
        ],
    )
