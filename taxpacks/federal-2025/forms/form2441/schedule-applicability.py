@decision_rule(target="federal.form2441", kind="schedule")
def form2441_necessity(context):
    benefits_received = (fact(
        context,
        "dependent_care_benefits_received",
        type="money",
        label="12 Enter the total amount of dependent care benefits you received in 2025. Amounts you received as an employee should be shown in box 10 of your Form(s) W-2. Don’t include amounts reported as wages in box 1 of Form(s) W-2. If you were self-employed or a partner, include amounts you received under a dependent care assistance program from your sole proprietorship or partnership",
    ) or dollars(0))
    benefits_carried_over = (fact(
        context,
        "dependent_care_benefits_carried_over_from_prior_year",
        type="money",
        label="13 Enter the amount, if any, you carried over from 2024 and used in 2025 during the grace period. See instructions",
    ) or dollars(0))

    if benefits_received > 0 or benefits_carried_over > 0:
        return outcome(
            "required",
            reason="Form 2441 is required because dependent care benefits were received or carried over.",
            evidence=[
                instruction(
                    "federal.source_documents.i2441.section_0004",
                    "In addition, if you (or your spouse if filing jointly) received any\ndependent care benefits for 2025, you must use Form 2441 to\nfigure the amount, if any, of the benefits you can exclude from\nyour income.",
                )
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        mfs_exception = fact(
            context,
            "married_filing_separately_exception_met",
            type="boolean",
            label="A You can’t claim a credit for child and dependent care expenses if your filing status is married filing separately unless you meet the requirements listed in the instructions under Married Persons Filing Separately. If you meet these requirements, check this box",
        )
        if not mfs_exception:
            return outcome(
                "not_applicable",
                reason="Form 2441 is not applicable because married persons filing separately generally cannot claim the child and dependent care credit unless special requirements are met.",
                evidence=[
                    instruction(
                        "federal.source_documents.i2441.section_0009",
                        "Generally, married persons must file a joint return to claim the\ncredit.",
                    )
                ],
            )

    provider_1 = (fact(
        context,
        "care_provider_amount_paid.provider_1",
        type="money",
        label="(e) Amount paid (see instructions)",
    ) or dollars(0))
    provider_2 = (fact(
        context,
        "care_provider_amount_paid.provider_2",
        type="money",
        label="(e) Amount paid (see instructions)",
    ) or dollars(0))
    provider_3 = (fact(
        context,
        "care_provider_amount_paid.provider_3",
        type="money",
        label="(e) Amount paid (see instructions)",
    ) or dollars(0))
    person_1 = (fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_1",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
    ) or dollars(0))
    person_2 = (fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_2",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
    ) or dollars(0))
    person_3 = (fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_3",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
    ) or dollars(0))
    paid_2024_in_2025 = fact(
        context,
        "paid_2024_child_care_expenses_in_2025",
        type="boolean",
        label="Did you pay 2024 child and dependent care expenses in 2025?",
    )

    has_expenses = (
        provider_1 > 0
        or provider_2 > 0
        or provider_3 > 0
        or person_1 > 0
        or person_2 > 0
        or person_3 > 0
        or paid_2024_in_2025
    )

    if has_expenses:
        return outcome(
            "optional",
            reason="Form 2441 is optional to claim the credit for child and dependent care expenses.",
            evidence=[
                instruction(
                    "federal.source_documents.i2441.section_0004",
                    "If you paid someone to care for your child or other qualifying\nperson so you (or your spouse if filing jointly) could work or look\nfor work in 2025, you may be able to take the credit for child and\ndependent care expenses.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form 2441 is not applicable because no dependent care benefits were received and no qualifying child or dependent care expenses were incurred or paid.",
        evidence=[
            instruction(
                "federal.source_documents.i2441.section_0004",
                "If you paid someone to care for your child or other qualifying\nperson so you (or your spouse if filing jointly) could work or look\nfor work in 2025, you may be able to take the credit for child and\ndependent care expenses.",
            )
        ],
    )
