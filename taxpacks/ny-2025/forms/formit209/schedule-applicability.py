@decision_rule(target="ny.formit209", kind="schedule")
def formit209(context):
    full_year_resident = choice(
        context,
        "full_year_resident_ny",
        label="Were you a full-year resident of New York State?",
        options={"no": "No", "yes": "Yes"},
    )
    if full_year_resident != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer is not a full-year New York State resident",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    age_18_or_older = choice(
        context,
        "age_18_or_older_dec_31",
        label="Were you age 18 or older as of December 31?",
        options={"no": "No", "yes": "Yes"},
    )
    if age_18_or_older != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer was not age 18 or older as of December 31",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    parent_noncustodial = choice(
        context,
        "parent_of_noncustodial_child_under_18",
        label="Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?",
        options={"no": "No", "yes": "Yes"},
    )
    if parent_noncustodial != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer was not the parent of a noncustodial child under age 18",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    child_support_order = choice(
        context,
        "child_support_order_through_scu",
        label="Did you have a child support order payable through a New York State Support Collection Unit (SCU) for at least one-half of the tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if child_support_order != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer did not have a child support order payable through a New York State Support Collection Unit for at least one-half of the tax year",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    paid_child_support = choice(
        context,
        "paid_child_support_equal_or_more",
        label="For the tax year, have you paid an amount in child support equal to or more than the amount due for every order requiring you to make child support payments?",
        options={"no": "No", "yes": "Yes"},
    )
    if paid_child_support != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer did not pay the required amount of child support",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    agi_less_than_limit = choice(
        context,
        "federal_agi_less_than_limit",
        label="Is your federal AGI from Form IT-201, line 19, less than $50,434?",
        options={"no": "No", "yes": "Yes"},
    )
    if agi_less_than_limit != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer's federal AGI is not less than the limit",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    valid_ssn = choice(
        context,
        "ssn_valid_for_work_or_eitc",
        label="Do you (and your spouse if filing a joint return) have a Social Security number that allows you to work or is valid for federal earned income tax purposes?",
        options={"no": "No", "yes": "Yes"},
    )
    if valid_ssn != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have a Social Security number valid for work or federal EITC purposes",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint",
            "married_filing_separately": "Married filing separate",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        mfs_unmarried = choice(
            context,
            "mfs_considered_unmarried_for_eic",
            label="Is your federal filing status Married filing separately and do you meet the requirements to be considered unmarried for the purposes of the earned income credit?",
            options={"no": "No", "yes": "Yes"},
        )
        if mfs_unmarried != "yes":
            return outcome(
                "not_applicable",
                reason="Taxpayer is married filing separately and does not meet the requirements to be considered unmarried for EIC purposes",
                evidence=[
                    instruction(
                        "ny.source_documents.it209i_2025.section_0007",
                        "Line 8: You may qualify for the noncustodial EIC, if your federal\nfiling status is Married filing separately and you are considered\nunmarried for the purposes of the earned income credit because\nyou:",
                    )
                ],
            )

    filing_2555 = choice(
        context,
        "filing_federal_form_2555",
        label="Are you filing federal Form 2555 (relating to foreign earned income)?",
        options={"no": "No", "yes": "Yes"},
    )
    if filing_2555 == "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer is filing federal Form 2555",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    investment_income_excess = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950?",
        options={"no": "No", "yes": "Yes"},
    )
    if investment_income_excess == "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer's investment income is greater than the limit",
            evidence=[
                instruction(
                    "ny.source_documents.it209i_2025.section_0007",
                    "If you answer No to any question on lines 1 through 7, or Yes to any\nquestion on lines 9 or 10, stop; do not complete Form IT-209. You\ndo not qualify for this credit.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for the noncustodial parent New York State earned income credit",
        evidence=[
            instruction(
                "ny.source_documents.it209i_2025.section_0003",
                "To claim the noncustodial EIC for the tax year, you must:\n• be a full-year New York State resident,\n• be at least 18 years of age,\n• be a parent of a minor child (or children) with whom you do not\nreside,\n• have an order in effect for at least one-half of the tax year\nrequiring you to make child support payments payable through a\nNew York State Support Collection Unit (SCU) pursuant to Social\nServices Law section 111-h, and\n• have paid an amount in child support at least equal to the amount\nof current child support you were required to pay by all court\norders.",
            )
        ],
    )
