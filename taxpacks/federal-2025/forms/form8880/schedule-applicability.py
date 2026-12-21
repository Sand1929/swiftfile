@decision_rule(target="federal.form8880", kind="schedule")
def form8880_savers_credit(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    joint = status == "married_filing_jointly"

    person_cite = instruction(
        "federal.source_documents.f8880.section_0004",
        "The person(s) who made the qualified contribution or elective deferral (a) was born after January 1, 2008; (b) is claimed as a dependent on someone else’s 2025 tax return; or (c) was a student.",
    )
    column_b_cite = instruction(
        "federal.source_documents.f8880.section_0005",
        "Complete column (b) only if you’re filing a joint return.",
    )
    line7_cite = instruction(
        "federal.source_documents.f8880.section_0008",
        "Add the amounts from line 6, columns (a) and (b), and enter the total.",
    )
    agi_cite = instruction(
        "federal.source_documents.f8880.section_0004",
        "The amount on Form 1040, 1040-SR, or 1040-NR, line 11a, is more than $39,500 ($59,250 if head of household; $79,000 if married filing jointly).",
    )
    limit_cite = instruction(
        "federal.source_documents.f8880.section_0010",
        "But if zero or less, stop;",
    )
    who_cite = instruction(
        "federal.source_documents.f8880.section_0004",
        "You may be able to take this credit if you, or your spouse if filing jointly,",
    )

    you_born_late = fact(
        context,
        "taxpayer_born_after_january_1_2008",
        type="boolean",
        label="Were you born after January 1, 2008?",
    )
    you_dependent = fact(
        context,
        "taxpayer_actually_claimed_as_dependent_by_another",
        type="boolean",
        label="Are you actually claimed as a dependent on another person's 2025 tax return (for example, your parent's return)?",
    )
    you_student = fact(
        context,
        "taxpayer_was_student_for_savers_credit",
        type="boolean",
        label="Were you a student in 2025 (enrolled full-time at a school, or in a full-time on-farm training course, during any part of 5 calendar months)?",
    )
    you_eligible = not (you_born_late or you_dependent or you_student)

    spouse_eligible = False
    if joint:
        spouse_born_late = fact(
            context,
            "spouse_born_after_january_1_2008",
            type="boolean",
            label="Was your spouse born after January 1, 2008?",
        )
        spouse_dependent = fact(
            context,
            "spouse_actually_claimed_as_dependent_by_another",
            type="boolean",
            label="Is your spouse actually claimed as a dependent on another person's 2025 tax return?",
        )
        spouse_student = fact(
            context,
            "spouse_was_student_for_savers_credit",
            type="boolean",
            label="Was your spouse a student in 2025 (enrolled full-time at a school, or in a full-time on-farm training course, during any part of 5 calendar months)?",
        )
        spouse_eligible = not (spouse_born_late or spouse_dependent or spouse_student)

    if not you_eligible and not spouse_eligible:
        return outcome(
            "not_applicable",
            reason="No contributor meets the age, dependency, and student requirements.",
            evidence=[person_cite, column_b_cite],
        )

    qual_you = dollars(0)
    if you_eligible:
        ira_you = (fact(
            context,
            "ira_and_able_contributions.you",
            type="money",
            label="Traditional and Roth IRA contributions, and ABLE account contributions by the designated beneficiary for 2025. Do not include rollover contributions",
        ) or dollars(0))
        def_you = (fact(
            context,
            "elective_deferrals_and_employer_plan_contributions.you",
            type="money",
            label="Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee contributions, and 501(c)(18)(D) plan contributions for 2025 (see instructions)",
        ) or dollars(0))
        dist_you = (fact(
            context,
            "recent_distributions_received.you",
            type="money",
            label="Certain distributions received after 2022 and before the due date (including extensions) of your 2025 tax return (see instructions). If married filing jointly, include both spouses’ amounts in both columns. See instructions for an exception",
        ) or dollars(0))
        net_you = max(dollars(0), ira_you + def_you - dist_you)
        qual_you = min(net_you, dollars(2000))

    qual_spouse = dollars(0)
    if spouse_eligible:
        ira_spouse = (fact(
            context,
            "ira_and_able_contributions.spouse",
            type="money",
            label="Traditional and Roth IRA contributions, and ABLE account contributions by the designated beneficiary for 2025. Do not include rollover contributions",
        ) or dollars(0))
        def_spouse = (fact(
            context,
            "elective_deferrals_and_employer_plan_contributions.spouse",
            type="money",
            label="Elective deferrals to a 401(k) or other qualified employer plan, voluntary employee contributions, and 501(c)(18)(D) plan contributions for 2025 (see instructions)",
        ) or dollars(0))
        dist_spouse = (fact(
            context,
            "recent_distributions_received.spouse",
            type="money",
            label="Certain distributions received after 2022 and before the due date (including extensions) of your 2025 tax return (see instructions). If married filing jointly, include both spouses’ amounts in both columns. See instructions for an exception",
        ) or dollars(0))
        net_spouse = max(dollars(0), ira_spouse + def_spouse - dist_spouse)
        qual_spouse = min(net_spouse, dollars(2000))

    eligible_line7 = qual_you + qual_spouse
    if eligible_line7 <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Line 7 qualifying contributions from eligible contributors are zero.",
            evidence=[line7_cite, person_cite],
        )

    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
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
        agi = agi + addback
    if status == "married_filing_jointly":
        agi_limit = dollars(79000)
    elif status == "head_of_household":
        agi_limit = dollars(59250)
    else:
        agi_limit = dollars(39500)
    if agi > agi_limit:
        return outcome(
            "not_applicable",
            reason="Adjusted gross income exceeds the limit for the filing status.",
            evidence=[agi_cite],
        )

    tax_before_credits = semantic_value(context, "tax_before_credits", type="money", blank="zero")
    foreign = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    dependent_care = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    education = semantic_value(context, "nonrefundable_education_credits", type="money", blank="zero")
    elderly = semantic_value(context, "credit_for_elderly_or_disabled", type="money", blank="zero")
    form_8978 = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    prior_credits = foreign + dependent_care + education + elderly + form_8978
    tax_limit = max(dollars(0), tax_before_credits - prior_credits)
    if tax_limit <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Credit Limit Worksheet line 3 is zero or less, so the credit can't be taken.",
            evidence=[limit_cite],
        )

    return outcome(
        "required",
        reason="An eligible contributor has qualifying contributions, AGI is within the limit, and there is tax liability to offset.",
        evidence=[who_cite, person_cite, line7_cite, agi_cite, limit_cite],
    )
