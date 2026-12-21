@field_rule(target="federal.source_documents.f8959.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on return")
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(target="federal.source_documents.f8959.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(target="federal.source_documents.f8959.page_1.field_3", type="money", mode="user_entry")
def medicare_wages_and_tips_w2(context):
    wages = fact(
        context,
        "medicare_wages_and_tips_w2",
        type="money",
        label="Medicare wages and tips from Form W-2, box 5. If you have more than one Form W-2, enter the total of the amounts from box 5"
    )
    return value(wages, evidence=[embedded("Medicare wages and tips from Form W-2, box 5. If you have more than one")])


@field_rule(target="federal.source_documents.f8959.page_1.field_4", type="money", mode="user_entry")
def unreported_tips_form_4137(context):
    tips = fact(
        context,
        "unreported_tips_form_4137",
        type="money",
        label="Unreported tips from Form 4137, line 6"
    )
    return value(tips, evidence=[embedded("Unreported tips from Form 4137, line 6 .")])


@field_rule(target="federal.source_documents.f8959.page_1.field_5", type="money", mode="user_entry")
def wages_form_8919(context):
    wages = fact(
        context,
        "wages_from_form_8919_line_6",
        type="money",
        label="Wages from Form 8919, line 6"
    )
    return value(wages, evidence=[embedded("Wages from Form 8919, line 6 .")])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_6",
    type="money",
    mode="calculated",
    provides="total_medicare_wages_and_tips"
)
def total_medicare_wages_and_tips(context):
    line_1 = field(context, "federal.source_documents.f8959.page_1.field_3", type="money", blank="zero")
    line_2 = field(context, "federal.source_documents.f8959.page_1.field_4", type="money", blank="zero")
    line_3 = field(context, "federal.source_documents.f8959.page_1.field_5", type="money", blank="zero")
    total = line_1 + line_2 + line_3
    return value(total, evidence=[embedded("Add lines 1 through 3 .")])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_7",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_threshold_wages",
)
def additional_medicare_tax_threshold_wages(context):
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
    source = embedded("Enter the following amount for your filing status:")
    if status is None:
        return no_value(evidence=[source])

    if status == "married_filing_jointly":
        key = "Married filing jointly"
    elif status == "married_filing_separately":
        key = "Married filing separately"
    elif status == "single":
        key = "Single"
    elif status == "head_of_household":
        key = "Head of household"
    elif status == "qualifying_surviving_spouse":
        key = "Qualifying surviving spouse"
    else:
        return no_value(evidence=[source])

    threshold = lookup(
        context,
        "federal.form8959.threshold_amounts",
        keys=[key],
        type="money",
        column="threshold_amount",
    )
    if threshold is None:
        return no_value(evidence=[source])
    return value(threshold, evidence=[source])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_8",
    type="money",
    mode="calculated",
    provides="medicare_wages_exceeding_threshold",
)
def medicare_wages_exceeding_threshold(context):
    line_4 = field(context, "federal.source_documents.f8959.page_1.field_6", type="money")
    line_5 = field(context, "federal.source_documents.f8959.page_1.field_7", type="money")
    source = embedded("Subtract line 5 from line 4. If zero or less, enter -0- .")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[source])
    if line_4 <= line_5:
        return value(dollars(0), evidence=[source])
    return value(line_4 - line_5, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_9",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_on_wages",
)
def additional_medicare_tax_on_wages(context):
    line_6 = field(context, "federal.source_documents.f8959.page_1.field_8", type="money", blank="zero")
    source = instruction(
        "federal.source_documents.i8959.section_0012",
        "Multiply line 6 by 0.9% (0.009). This is your Additional Medicare Tax on your wages. Enter the result on this line and go to Part II.",
    )
    if line_6 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_6 * 0.009), evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_10",
    type="money",
    mode="copied",
)
def self_employment_income_form_8959(context):
    se_income = semantic_value(context, "total_self_employment_and_church_earnings", type="money")
    source = embedded("Self-employment income from Schedule SE (Form 1040), Part I, line 6. If you")
    loss_quote = embedded("had a loss, enter -0-")
    if se_income is None:
        return no_value(evidence=[source])
    if se_income < dollars(0):
        return value(dollars(0), evidence=[source, loss_quote])
    return value(se_income, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_11",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_threshold_se_income",
)
def additional_medicare_tax_threshold_se_income(context):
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
    source = embedded("Enter the following amount for your filing status:")
    if status is None:
        return no_value(evidence=[source])

    if status == "married_filing_jointly":
        quote = embedded("Married filing jointly . . . . . . . . . . . . . . . $250,000")
        return value(dollars(250000), evidence=[source, quote])
    elif status == "married_filing_separately":
        quote = embedded("Married filing separately . . . . . . . . . . . . . $125,000")
        return value(dollars(125000), evidence=[source, quote])
    elif status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        quote = embedded("Single, Head of household, or Qualifying surviving spouse . . . $200,000")
        return value(dollars(200000), evidence=[source, quote])

    return no_value(evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_12",
    type="money",
    mode="copied",
)
def line_4_medicare_wages_copy(context):
    line_4 = field(context, "federal.source_documents.f8959.page_1.field_6", type="money")
    source = embedded("Enter the amount from line 4")
    if line_4 is None:
        return no_value(evidence=[source])
    return value(line_4, evidence=[source])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_13",
    type="money",
    mode="calculated",
    provides="remaining_se_medicare_tax_threshold",
)
def remaining_se_medicare_tax_threshold(context):
    line_9 = field(context, "federal.source_documents.f8959.page_1.field_11", type="money")
    line_10 = field(context, "federal.source_documents.f8959.page_1.field_12", type="money", blank="zero")
    source = embedded("Subtract line 10 from line 9. If zero or less, enter -0- .")
    if line_9 is None:
        return no_value(evidence=[source])
    if line_9 <= line_10:
        return value(dollars(0), evidence=[source])
    return value(line_9 - line_10, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_14",
    type="money",
    mode="calculated",
    provides="se_income_subject_to_additional_medicare_tax",
)
def se_income_subject_to_additional_medicare_tax(context):
    line_8 = field(context, "federal.source_documents.f8959.page_1.field_10", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f8959.page_1.field_13", type="money")
    source = embedded("Subtract line 11 from line 8. If zero or less, enter -0- .")
    if line_11 is None:
        return no_value(evidence=[source])
    if line_8 <= line_11:
        return value(dollars(0), evidence=[source])
    return value(line_8 - line_11, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_15",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_on_se_income",
)
def additional_medicare_tax_on_se_income(context):
    line_12 = field(context, "federal.source_documents.f8959.page_1.field_14", type="money", blank="zero")
    source = instruction(
        "federal.source_documents.i8959.section_0013",
        "Multiply line 12 by 0.9% (0.009). This is your Additional Medicare Tax on self-employment income. Enter the result on this line and go to Part III.",
    )
    if line_12 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_12 * 0.009), evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_16",
    type="money",
    mode="user_entry",
)
def rrta_compensation_and_tips(context):
    rrta = fact(
        context,
        "rrta_compensation_and_tips",
        type="money",
        label="Railroad retirement (RRTA) compensation and tips from Form(s) W-2, box 14 (see instructions)",
    )
    return value(
        rrta,
        evidence=[
            embedded("Railroad retirement (RRTA) compensation and tips from Form(s) W-2, box 14")
        ],
    )


@field_rule(
    target="federal.source_documents.f8959.page_1.field_17",
    type="money",
    mode="calculated",
    provides="rrta_medicare_tax_threshold",
)
def rrta_medicare_tax_threshold(context):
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
    source = embedded("Enter the following amount for your filing status:")
    if status is None:
        return no_value(evidence=[source])

    if status == "married_filing_jointly":
        quote = embedded("Married filing jointly . . . . . . . . . . . . . . . $250,000")
        return value(dollars(250000), evidence=[source, quote])
    elif status == "married_filing_separately":
        quote = embedded("Married filing separately . . . . . . . . . . . . . $125,000")
        return value(dollars(125000), evidence=[source, quote])
    elif status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        quote = embedded("Single, Head of household, or Qualifying surviving spouse . . . $200,000")
        return value(dollars(200000), evidence=[source, quote])

    return no_value(evidence=[source])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_18",
    type="money",
    mode="calculated",
    provides="rrta_compensation_exceeding_threshold",
)
def rrta_compensation_exceeding_threshold(context):
    line_14 = field(context, "federal.source_documents.f8959.page_1.field_16", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f8959.page_1.field_17", type="money")
    source = embedded("Subtract line 15 from line 14. If zero or less, enter -0-")
    if line_15 is None:
        return no_value(evidence=[source])
    if line_14 <= line_15:
        return value(dollars(0), evidence=[source])
    return value(line_14 - line_15, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_19",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_on_rrta_compensation",
)
def additional_medicare_tax_on_rrta_compensation(context):
    line_16 = field(context, "federal.source_documents.f8959.page_1.field_18", type="money", blank="zero")
    source = instruction(
        "federal.source_documents.i8959.section_0014",
        "Multiply line 16 by 0.9% (0.009). This is your Additional Medicare Tax on RRTA compensation.",
    )
    return value(round_cents(line_16 * 0.009), evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_20",
    type="money",
    mode="calculated",
    provides="total_additional_medicare_tax",
)
def total_additional_medicare_tax(context):
    line_7 = field(context, "federal.source_documents.f8959.page_1.field_9", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f8959.page_1.field_15", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f8959.page_1.field_19", type="money", blank="zero")
    source = embedded("Add lines 7, 13, and 17. Also include this amount on Schedule 2 (Form 1040), line 11 (Form 1040-SS")
    return value(line_7 + line_13 + line_17, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_21",
    type="money",
    mode="user_entry",
)
def medicare_tax_withheld_w2(context):
    withheld = fact(
        context,
        "medicare_tax_withheld_w2",
        type="money",
        label="Medicare tax withheld (W-2 box 6) plus uncollected Medicare tax (W-2 box 12, codes B and N)",
        description=(
            "Total of Medicare tax withheld from box 6 of all your Forms W-2 (including your spouse's if filing jointly), "
            "plus any uncollected Medicare tax on tips (box 12, code B) and on group-term life insurance (box 12, code N). "
            "Do not include box 12 code B or N amounts for uncollected RRTA Medicare tax."
        ),
    )
    return value(
        withheld,
        evidence=[
            embedded("Medicare tax withheld from Form W-2, box 6. If you have more than one Form"),
            instruction(
                "federal.source_documents.i8959.section_0016",
                "Also include any uncollected Medicare tax on tips from\nForm W-2, box 12, code B",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f8959.page_1.field_22",
    type="money",
    mode="copied",
)
def medicare_wages_from_line_1(context):
    line_1 = field(context, "federal.source_documents.f8959.page_1.field_3", type="money", blank="zero")
    return value(line_1, evidence=[embedded("Enter the amount from line 1")])

@field_rule(
    target="federal.source_documents.f8959.page_1.field_23",
    type="money",
    mode="calculated",
    provides="regular_medicare_tax_withholding_on_wages"
)
def regular_medicare_tax_withholding_on_wages(context):
    line_20 = field(context, "federal.source_documents.f8959.page_1.field_22", type="money", blank="zero")
    source = embedded("Multiply line 20 by 1.45% (0.0145). This is your regular Medicare tax")
    if line_20 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_20 * 0.0145), evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_24",
    type="money",
    mode="calculated",
    provides="additional_medicare_tax_withholding_on_wages"
)
def additional_medicare_tax_withholding_on_wages(context):
    line_19 = field(context, "federal.source_documents.f8959.page_1.field_21", type="money", blank="zero")
    line_21 = field(context, "federal.source_documents.f8959.page_1.field_23", type="money", blank="zero")
    source = embedded("Subtract line 21 from line 19. If zero or less, enter -0-. This is your Additional Medicare Tax")
    if line_19 is None or line_21 is None:
        return no_value(evidence=[source])
    if line_19 <= line_21:
        return value(dollars(0), evidence=[source])
    return value(line_19 - line_21, evidence=[source])


@field_rule(
    target="federal.source_documents.f8959.page_1.field_25",
    type="money",
    mode="user_entry"
)
def additional_medicare_tax_withholding_on_rrta(context):
    amount = fact(
        context,
        "additional_medicare_tax_withholding_on_rrta",
        type="money",
        label="Additional Medicare Tax withholding on railroad retirement (RRTA) compensation from Form W-2, box 14 (see instructions)"
    )
    return value(
        amount,
        evidence=[
            embedded("Additional Medicare Tax withholding on railroad retirement (RRTA) compensation from Form W-2, box")
        ]
    )


@field_rule(
    target="federal.source_documents.f8959.page_1.field_26",
    type="money",
    mode="calculated",
    provides="total_additional_medicare_tax_withholding"
)
def total_additional_medicare_tax_withholding(context):
    line_22 = field(context, "federal.source_documents.f8959.page_1.field_24", type="money", blank="zero")
    line_23 = field(context, "federal.source_documents.f8959.page_1.field_25", type="money", blank="zero")
    source = embedded("Total Additional Medicare Tax withholding. Add lines 22 and 23. Also include this amount with")
    total = line_22 + line_23
    return value(total, evidence=[source])
