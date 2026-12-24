@field_rule(
    target="federal.source_documents.f8880.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_f8880(context):
    val = fact(context, "taxpayer_name", type="text", label="Name(s) shown on return")
    return value(val, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f8880.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_f8880(context):
    val = fact(
        context, "taxpayer_ssn", type="text", label="Your social security number"
    )
    return value(val, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f8880.page_1.field_3",
    type="money",
    mode="user_entry",
)
def ira_and_able_contributions_you(context):
    val = fact(
        context,
        "ira_and_able_contributions.you",
        type="money",
        label="Traditional and Roth IRA contributions, and ABLE account contributions by the designated beneficiary for 2025. Do not include rollover contributions",
    )
    return value(
        val,
        evidence=[
            embedded(
                "designated beneficiary for 2025. Do not include rollover contributions"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8880.page_1.field_4",
    type="money",
    mode="user_entry",
)
def ira_and_able_contributions_spouse(context):
    ev = [
        embedded(
            "designated beneficiary for 2025. Do not include rollover contributions"
        )
    ]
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
    if status != "married_filing_jointly":
        return no_value(evidence=ev)
    val = fact(
        context,
        "ira_and_able_contributions.spouse",
        type="money",
        label="Traditional and Roth IRA contributions, and ABLE account contributions by the designated beneficiary for 2025. Do not include rollover contributions",
    )
    return value(val, evidence=ev)

@field_rule(
    target="federal.source_documents.f8880.page_1.field_5",
    type="money",
    mode="user_entry",
)
def elective_deferrals_you(context):
    val = fact(
        context,
        "elective_deferrals_and_employer_plan_contributions.you",
        type="money",
        label="Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee contributions, and 501(c)(18)(D) plan contributions for 2025 (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8880.page_1.field_6",
    type="money",
    mode="user_entry",
)
def elective_deferrals_spouse(context):
    ev = [
        embedded(
            "Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee"
        )
    ]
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
    if status != "married_filing_jointly":
        return no_value(evidence=ev)
    val = fact(
        context,
        "elective_deferrals_and_employer_plan_contributions.spouse",
        type="money",
        label="Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee contributions, and 501(c)(18)(D) plan contributions for 2025 (see instructions)",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f8880.page_1.field_7",
    type="money",
    mode="calculated",
    provides="total_retirement_contributions",
)
def total_retirement_contributions_you(context):
    line_1 = field(
        context,
        "federal.source_documents.f8880.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "federal.source_documents.f8880.page_1.field_5",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_2, evidence=[embedded("Add lines 1 and 2")])


@field_rule(
    target="federal.source_documents.f8880.page_1.field_8",
    type="money",
    mode="calculated",
    provides="total_retirement_contributions_spouse",
)
def total_retirement_contributions_spouse(context):
    ev = [embedded("Add lines 1 and 2")]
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
    if status != "married_filing_jointly":
        return no_value(evidence=ev)
    line_1 = field(
        context,
        "federal.source_documents.f8880.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "federal.source_documents.f8880.page_1.field_6",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_2, evidence=ev)

@field_rule(
    target="federal.source_documents.f8880.page_1.field_9",
    type="money",
    mode="user_entry",
)
def recent_distributions_received_you(context):
    val = fact(
        context,
        "recent_distributions_received.you",
        type="money",
        label="Certain distributions received after 2022 and before the due date (including extensions) of your 2025 tax return (see instructions). If married filing jointly, include both spouses’ amounts in both columns. See instructions for an exception",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Certain distributions received after 2022 and before the due date (including"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8880.page_1.field_10",
    type="money",
    mode="user_entry",
)
def recent_distributions_received_spouse(context):
    ev = [
        embedded(
            "Certain distributions received after 2022 and before the due date (including"
        )
    ]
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
    if status != "married_filing_jointly":
        return no_value(evidence=ev)
    val = fact(
        context,
        "recent_distributions_received.spouse",
        type="money",
        label="Certain distributions received after 2022 and before the due date (including extensions) of your 2025 tax return (see instructions). If married filing jointly, include both spouses’ amounts in both columns. See instructions for an exception",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f8880.page_1.field_11",
    type="money",
    mode="calculated",
    provides="contributions_minus_distributions",
)
def contributions_minus_distributions_you(context):
    line_3 = field(
        context,
        "federal.source_documents.f8880.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f8880.page_1.field_9",
        type="money",
        blank="zero",
    )
    diff = line_3 - line_4
    res = max(dollars(0), diff)
    return value(
        res,
        evidence=[
            embedded("Subtract line 4 from line 3. If zero or less, enter -0-")
        ],
    )


@field_rule(
    target="federal.source_documents.f8880.page_1.field_12",
    type="money",
    mode="calculated",
    provides="contributions_minus_distributions_spouse",
)
def contributions_minus_distributions_spouse(context):
    ev = [embedded("Subtract line 4 from line 3. If zero or less, enter -0-")]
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
    if status != "married_filing_jointly":
        return no_value(evidence=ev)
    line_3 = field(
        context,
        "federal.source_documents.f8880.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f8880.page_1.field_10",
        type="money",
        blank="zero",
    )
    diff = line_3 - line_4
    res = max(dollars(0), diff)
    return value(res, evidence=ev)

@field_rule(
    target="federal.source_documents.f8880.page_1.field_13",
    type="money",
    mode="calculated",
    provides="qualifying_contributions_limit",
)
def qualifying_contributions_limit_you(context):
    source = embedded("In each column, enter the smaller of line 5 or $2,000")
    born_after = fact(
        context,
        "taxpayer_born_after_january_1_2008",
        type="boolean",
        label="Were you born after January 1, 2008?",
    )
    claimed_dependent = fact(
        context,
        "taxpayer_actually_claimed_as_dependent_by_another",
        type="boolean",
        label="Are you actually claimed as a dependent on another person's 2025 tax return (for example, your parent's return)?",
    )
    student = fact(
        context,
        "taxpayer_was_student_for_savers_credit",
        type="boolean",
        label="Were you a full-time student during 2025 (for the saver's credit)?",
    )
    if born_after or claimed_dependent or student:
        return value(dollars(0), evidence=[source])
    line_5 = field(
        context,
        "federal.source_documents.f8880.page_1.field_11",
        type="money",
        blank="zero",
    )
    return value(min(line_5, dollars(2000)), evidence=[source])


@field_rule(
    target="federal.source_documents.f8880.page_1.field_14",
    type="money",
    mode="calculated",
    provides="qualifying_contributions_limit_spouse",
)
def qualifying_contributions_limit_spouse(context):
    source = embedded("In each column, enter the smaller of line 5 or $2,000")
    joint_only = instruction(
        "federal.source_documents.f8880.section_0005",
        "Complete column (b) only if you’re filing a joint return.",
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
    if status != "married_filing_jointly":
        return no_value(evidence=[joint_only])
    born_after = fact(
        context,
        "spouse_born_after_january_1_2008",
        type="boolean",
        label="Was your spouse born after January 1, 2008?",
    )
    claimed_dependent = fact(
        context,
        "spouse_actually_claimed_as_dependent_by_another",
        type="boolean",
        label="Is your spouse actually claimed as a dependent on another person's 2025 tax return?",
    )
    student = fact(
        context,
        "spouse_was_student_for_savers_credit",
        type="boolean",
        label="Was your spouse a full-time student during 2025 (for the saver's credit)?",
    )
    if born_after or claimed_dependent or student:
        return value(dollars(0), evidence=[source, joint_only])
    line_5 = field(
        context,
        "federal.source_documents.f8880.page_1.field_12",
        type="money",
        blank="zero",
    )
    return value(min(line_5, dollars(2000)), evidence=[source, joint_only])


@field_rule(
    target="federal.source_documents.f8880.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_qualifying_contributions",
)
def total_qualifying_contributions(context):
    line_6a = field(
        context,
        "federal.source_documents.f8880.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "federal.source_documents.f8880.page_1.field_14",
        type="money",
        blank="zero",
    )
    return value(
        line_6a + line_6b,
        evidence=[
            embedded("Add the amounts on line 6. If zero, stop; you can’t take this credit"),
            instruction(
                "federal.source_documents.f8880.section_0008",
                "Add the amounts from line 6, columns (a) and (b), and enter the total.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f8880.page_1.field_16",
    type="money",
    mode="calculated",
    provides="form8880_modified_agi",
)
def adjusted_gross_income_f8880(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    src = embedded("Enter the amount from Form 1040, 1040-SR, or 1040-NR, line 11a*")
    if agi is None:
        return no_value(evidence=[src])
    has_excluded = fact(
        context,
        "form8880_has_excluded_foreign_or_territory_income",
        type="boolean",
        label="Did you claim any exclusion or deduction for foreign earned income, foreign housing, income from Puerto Rico, or income from American Samoa?",
    )
    if has_excluded:
        addback = fact(
            context,
            "form8880_excluded_foreign_or_territory_income_amount",
            type="money",
            label="Total excluded or deducted foreign earned income, foreign housing, Puerto Rico, or American Samoa income (per Pub. 590-A)",
        ) or dollars(0)
        return value(agi + addback, evidence=[src])
    return value(agi, evidence=[src])

@field_rule(
    target="federal.source_documents.f8880.page_1.field_17",
    type="rate",
    mode="calculated",
    provides="applicable_decimal_rate",
)
def applicable_decimal_rate_f8880(context):
    src = embedded("Enter the applicable decimal amount from the table below.")
    line_8 = field(
        context,
        "federal.source_documents.f8880.page_1.field_16",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[src])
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
    if status == "married_filing_jointly":
        status_key = "married_filing_jointly"
    elif status == "head_of_household":
        status_key = "head_of_household"
    else:
        status_key = "single_mfs_qss"
    rate = lookup(
        context,
        "federal.form8880.table_line9",
        keys=[line_8, status_key],
        type="rate",
        column="decimal_amount",
    )
    if rate is None:
        return no_value(evidence=[src])
    return value(rate, evidence=[src])

@field_rule(
    target="federal.source_documents.f8880.page_1.field_18",
    type="money",
    mode="calculated",
    provides="tentative_credit",
)
def tentative_credit(context):
    line_7 = field(
        context,
        "federal.source_documents.f8880.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "federal.source_documents.f8880.page_1.field_17",
        type="rate",
    )
    quote = embedded("Multiply line 7 by line 9")
    if line_9 is None:
        return no_value(evidence=[quote])
    return value(round_cents(line_7 * line_9), evidence=[quote])

@field_rule(
    target="federal.source_documents.f8880.page_1.field_19",
    type="money",
    mode="calculated",
    provides="credit_limit_tax_liability",
)
def credit_limit_tax_liability_f8880(context):
    line_1 = semantic_value(context, "tax_before_credits", type="money", blank="zero")
    foreign = semantic_value(
        context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero"
    )
    dependent_care = semantic_value(
        context, "child_and_dependent_care_credit", type="money", blank="zero"
    )
    education = semantic_value(
        context, "nonrefundable_education_credits", type="money", blank="zero"
    )
    elderly = semantic_value(
        context, "credit_for_elderly_or_disabled", type="money", blank="zero"
    )
    form_8978 = semantic_value(
        context, "negative_form_8978_adjustment_credit", type="money", blank="zero"
    )
    q1 = instruction(
        "federal.source_documents.f8880.section_0010",
        "Enter the amount from Form 1040, 1040-SR, or\n1040-NR, line 18",
    )
    q2 = instruction(
        "federal.source_documents.f8880.section_0010",
        "Enter the total of your credits from Schedule 3,\nlines 1 through 3, 6d, and 6l",
    )
    q3 = instruction(
        "federal.source_documents.f8880.section_0010",
        "Subtract line 2 from line 1. Also enter this amount\non Form 8880, line 11.",
    )
    line_2 = foreign + dependent_care + education + elderly + form_8978
    line_3 = max(dollars(0), line_1 - line_2)
    return value(
        line_3,
        evidence=[
            q1,
            q2,
            q3,
            embedded(
                "Limitation based on tax liability. Enter the amount from the Credit Limit Worksheet in the instructions"
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f8880.page_1.field_20",
    type="money",
    mode="calculated",
    provides="saver_credit",
)
def saver_credit(context):
    line_10 = field(
        context,
        "federal.source_documents.f8880.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "federal.source_documents.f8880.page_1.field_19",
        type="money",
        blank="zero",
    )
    quote = embedded(
        "Credit for qualified retirement savings contributions. Enter the smaller of line 10 or line 11 here"
    )
    return value(min(line_10, line_11), evidence=[quote])
