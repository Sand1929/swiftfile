@decision_rule(target="ny.formit216", kind="schedule")
def form_it216(context):
    total_qualifying_persons = fact(
        context,
        "total_qualifying_persons",
        type="whole_number",
        label="3 Total number of qualifying persons you are claiming.",
    )
    if total_qualifying_persons is None or total_qualifying_persons <= 0:
        return outcome(
            "not_applicable",
            reason="Taxpayer has no qualifying persons for the child and dependent care credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it216i_2025.section_0003",
                    "Your child (or other qualifying person(s) for whom the care was provided) lived in the same home with you for more than half the year.",
                )
            ],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Single",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint",
            "married_filing_separately": "Married filing separate",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if filing_status == "married_filing_separately":
        mfs_checked_box_a = choice(
            context,
            "mfs_checked_box_a_federal_form_2441",
            label="1 Is your New York State filing status Married filing separate return, and did you check box A on your federal Form 2441, Child and Dependent Care Expenses? (If yes, see instructions) Yes",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        if mfs_checked_box_a != "yes":
            return outcome(
                "not_applicable",
                reason="Married persons filing separate returns cannot claim the credit unless meeting the requirements to be treated as unmarried and checking box A on federal Form 2441.",
                evidence=[
                    instruction(
                        "ny.source_documents.it216i_2025.section_0003",
                        "If you do not meet all the requirements to be treated as unmarried, you generally cannot claim the credit.",
                    )
                ],
            )

    taxpayer_earned_income = fact(
        context,
        "taxpayer_earned_income",
        type="money",
        label="6 Enter your earned income (see instructions)",
    )
    if taxpayer_earned_income is None or taxpayer_earned_income <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Taxpayer earned income is zero or less.",
            evidence=[
                instruction(
                    "ny.source_documents.it216i_2025.section_0009",
                    "If either the line 6 or line 7 amount is zero or less, stop. You cannot claim the New York State or New York City child and dependent care credit.",
                )
            ],
        )

    if filing_status == "married_filing_jointly":
        spouse_earned_income = fact(
            context,
            "spouse_earned_income",
            type="money",
            label="7 If your filing status is Married filing joint return, enter your spouse’s earned income; all others, enter the amount from line 6 (see instructions)",
        )
        if spouse_earned_income is None or spouse_earned_income <= dollars(0):
            return outcome(
                "not_applicable",
                reason="Spouse earned income is zero or less.",
                evidence=[
                    instruction(
                        "ny.source_documents.it216i_2025.section_0009",
                        "If either the line 6 or line 7 amount is zero or less, stop. You cannot claim the New York State or New York City child and dependent care credit.",
                    )
                ],
            )

    return outcome(
        "required",
        reason="Taxpayer qualifies for the child and dependent care credit and must complete Form IT-216 to claim it.",
        evidence=[
            instruction(
                "ny.source_documents.it216i_2025.section_0004",
                "– complete Form IT-216.",
            )
        ],
    )
