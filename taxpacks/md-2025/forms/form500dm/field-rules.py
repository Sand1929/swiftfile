@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_1",
    type="text",
    mode="user_entry",
)
def fiscal_year_beginning(context):
    fy_begin = fact(
        context,
        "fiscal_year_begin_date",
        type="text",
        label="OR FISCAL YEAR BEGINNING",
    )
    if fy_begin is None:
        return no_value(evidence=[embedded("OR FISCAL YEAR BEGINNING")])
    return value(fy_begin, evidence=[embedded("OR FISCAL YEAR BEGINNING")])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_2",
    type="date",
    mode="user_entry",
)
def fiscal_year_ending(context):
    fy_end = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="2025, ENDING",
    )
    if fy_end is None:
        return no_value(evidence=[embedded("2025, ENDING")])
    return value(fy_end, evidence=[embedded("2025, ENDING")])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_name_entry(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    if name is None:
        return no_value(evidence=[embedded("Name of taxpayer(s)")])
    return value(name, evidence=[embedded("Name of taxpayer(s)")])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_identification_number_entry(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Identification Number",
    )
    if tin is None:
        return no_value(evidence=[embedded("Taxpayer Identification Number")])
    return value(tin, evidence=[embedded("Taxpayer Identification Number")])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_5",
    type="money",
    mode="user_entry",
)
def depreciation_deductions_fed_as_filed_entry(context):
    amount = fact(
        context,
        "depreciation_deductions_fed_as_filed",
        type="money",
        label="1. Depreciation Deductions - Column 1 Federal Return as Filed",
    )
    ev = embedded("1. Depreciation Deductions")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_6",
    type="money",
    mode="user_entry",
)
def depreciation_deductions_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "depreciation_deductions_fed_without_decoupled",
        type="money",
        label="1. Depreciation Deductions - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("1. Depreciation Deductions")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_7",
    type="money",
    mode="calculated",
    provides="depreciation_deductions_difference",
)
def depreciation_deductions_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 1, 2, 5, 6, and 7 – Subtract the amount in Column 2 from\nthe amount in Column 1. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_5",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_6",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_5",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_6",
        type="money",
        blank="zero",
    )
    diff = c1 - c2

    ret = choice(
        context,
        "md.form500dm.return_filed",
        label="Maryland return filed",
        options={
            "500": "500",
            "502": "502",
            "502X": "502X",
            "504 Sch A": "504 Sch A",
            "505": "505",
            "505X": "505X",
        },
    )
    return_type = ret if ret is not None else "502"

    if diff >= dollars(0):
        code = lookup(
            context,
            "md.form500dm.part_a_codes",
            keys=[return_type],
            type="text",
            column="positive_line_1_code",
        )
    else:
        code = lookup(
            context,
            "md.form500dm.part_a_codes",
            keys=[return_type],
            type="text",
            column="negative_line_1_code",
        )

    if code is not None:
        return value(diff, evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_8",
    type="money",
    mode="user_entry",
)
def nol_deductions_fed_as_filed_entry(context):
    amount = fact(
        context,
        "nol_deductions_fed_as_filed",
        type="money",
        label="2. NOL Deductions - Column 1 Federal Return as Filed",
    )
    ev = embedded("2. NOL Deductions")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_9",
    type="money",
    mode="user_entry",
)
def nol_deductions_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "nol_deductions_fed_without_decoupled",
        type="money",
        label="2. NOL Deductions - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("2. NOL Deductions")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_10",
    type="money",
    mode="calculated",
    provides="nol_deductions_difference",
)
def nol_deductions_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 1, 2, 5, 6, and 7 – Subtract the amount in Column 2 from\nthe amount in Column 1. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_8",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_9",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_8",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_9",
        type="money",
        blank="zero",
    )
    diff = c1 - c2
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_11",
    type="money",
    mode="user_entry",
)
def original_issue_discounts_fed_as_filed_entry(context):
    amount = fact(
        context,
        "original_issue_discounts_fed_as_filed",
        type="money",
        label="3. Original Issue Discounts - Column 1 Federal Return as Filed",
    )
    ev = embedded("3. Original Issue Discounts")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_12",
    type="money",
    mode="user_entry",
)
def original_issue_discounts_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "original_issue_discounts_fed_without_decoupled",
        type="money",
        label="3. Original Issue Discounts - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("3. Original Issue Discounts")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_13",
    type="money",
    mode="calculated",
    provides="original_issue_discounts_difference",
)
def original_issue_discounts_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 3 and 4 – Subtract the amount in Column 1 from the\n\namount in Column 2. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_11",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_12",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_11",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_12",
        type="money",
        blank="zero",
    )
    diff = c2 - c1
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_14",
    type="money",
    mode="user_entry",
)
def discharge_of_business_indebtedness_fed_as_filed_entry(context):
    amount = fact(
        context,
        "discharge_of_business_indebtedness_fed_as_filed",
        type="money",
        label="4. Discharge of Business Indebtedness - Column 1 Federal Return as Filed",
    )
    ev = embedded("4. Discharge of Business Indebtedness")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_15",
    type="money",
    mode="user_entry",
)
def discharge_of_business_indebtedness_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "discharge_of_business_indebtedness_fed_without_decoupled",
        type="money",
        label="4. Discharge of Business Indebtedness - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("4. Discharge of Business Indebtedness")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_16",
    type="money",
    mode="calculated",
    provides="discharge_of_business_indebtedness_difference",
)
def discharge_of_business_indebtedness_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 3 and 4 – Subtract the amount in Column 1 from the\n\namount in Column 2. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_14",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_15",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_14",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_15",
        type="money",
        blank="zero",
    )
    diff = c2 - c1
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_17",
    type="money",
    mode="user_entry",
)
def expensing_domestic_re_fed_as_filed_entry(context):
    amount = fact(
        context,
        "expensing_domestic_re_fed_as_filed",
        type="money",
        label="5. Expensing Domestic R&E - Column 1 Federal Return as Filed",
    )
    ev = embedded("5. Expensing Domestic R&E")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_18",
    type="money",
    mode="user_entry",
)
def expensing_domestic_re_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "expensing_domestic_re_fed_without_decoupled",
        type="money",
        label="5. Expensing Domestic R&E - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("5. Expensing Domestic R&E")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_19",
    type="money",
    mode="calculated",
    provides="expensing_domestic_re_difference",
)
def expensing_domestic_re_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 1, 2, 5, 6, and 7 – Subtract the amount in Column 2 from\nthe amount in Column 1. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_17",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_18",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_17",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_18",
        type="money",
        blank="zero",
    )
    diff = c1 - c2

    ret = choice(
        context,
        "md.form500dm.return_filed",
        label="Maryland return filed",
        options={
            "500": "500",
            "502": "502",
            "502X": "502X",
            "504 Sch A": "504 Sch A",
            "505": "505",
            "505X": "505X",
        },
    )
    return_type = ret if ret is not None else "502"

    if diff >= dollars(0):
        code = lookup(
            context,
            "md.form500dm.part_b_codes",
            keys=[return_type],
            type="text",
            column="positive_code_line_5",
        )
    else:
        code = lookup(
            context,
            "md.form500dm.part_b_codes",
            keys=[return_type],
            type="text",
            column="negative_code_line_5",
        )

    if code is not None:
        return value(diff, evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_20",
    type="money",
    mode="user_entry",
)
def business_ati_calculation_fed_as_filed_entry(context):
    amount = fact(
        context,
        "business_ati_calculation_fed_as_filed",
        type="money",
        label="6. Business ATI Calculation - Column 1 Federal Return as Filed",
    )
    ev = embedded("6. Business ATI Calculation Subtract the amount in Column 2")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_21",
    type="money",
    mode="user_entry",
)
def business_ati_calculation_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "business_ati_calculation_fed_without_decoupled",
        type="money",
        label="6. Business ATI Calculation - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("6. Business ATI Calculation Subtract the amount in Column 2")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_22",
    type="money",
    mode="calculated",
    provides="business_ati_calculation_difference",
)
def business_ati_calculation_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 1, 2, 5, 6, and 7 – Subtract the amount in Column 2 from\nthe amount in Column 1. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_20",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_21",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_20",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_21",
        type="money",
        blank="zero",
    )
    diff = c1 - c2
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_23",
    type="money",
    mode="user_entry",
)
def irc_168n_depreciation_fed_as_filed_entry(context):
    amount = fact(
        context,
        "irc_168n_depreciation_fed_as_filed",
        type="money",
        label="7. IRC 168(n) Depreciation - Column 1 Federal Return as Filed",
    )
    ev = embedded("7. IRC 168(n) Depreciation Subtract the amount in Column 2")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_24",
    type="money",
    mode="user_entry",
)
def irc_168n_depreciation_fed_without_decoupled_entry(context):
    amount = fact(
        context,
        "irc_168n_depreciation_fed_without_decoupled",
        type="money",
        label="7. IRC 168(n) Depreciation - Column 2 Federal Return without Decoupled Provisions",
    )
    ev = embedded("7. IRC 168(n) Depreciation Subtract the amount in Column 2")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_25",
    type="money",
    mode="calculated",
    provides="irc_168n_depreciation_difference",
)
def irc_168n_depreciation_difference_calc(context):
    ev = instruction(
        "md.source_documents.2025_form_500dm.section_0004",
        "Lines 1, 2, 5, 6, and 7 – Subtract the amount in Column 2 from\nthe amount in Column 1. Enter in Column 3.",
    )
    c1_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_23",
        type="money",
    )
    c2_raw = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_24",
        type="money",
    )
    if c1_raw is None and c2_raw is None:
        return no_value(evidence=[ev])

    c1 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_23",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "md.source_documents.2025_form_500dm.page_1.field_24",
        type="money",
        blank="zero",
    )
    diff = c1 - c2
    return value(diff, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_26",
    type="money",
    mode="user_entry",
)
def other_changes_difference_entry(context):
    amount = fact(
        context,
        "other_changes_difference",
        type="money",
        label="8. Other Changes (See instructions.)",
    )
    ev = embedded("8. Other Changes (See instructions.)")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_500dm.page_1.field_27",
    type="money",
    mode="user_entry",
)
def decoupling_from_pte_entry(context):
    amount = fact(
        context,
        "decoupling_from_pte",
        type="money",
        label="9. Decoupling from PTE. (See instructions.).",
    )
    ev = embedded("9. Decoupling from PTE. (See instructions.).")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])
