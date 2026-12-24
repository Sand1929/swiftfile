@decision_rule(target="ny.formit203c", kind="schedule")
def formit203c(context):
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
    if status != "married_filing_jointly":
        return outcome(
            "not_applicable",
            reason="Form IT-203-C is only completed when filing a joint Form IT-203.",
            evidence=[
                instruction(
                    "ny.source_documents.it203c_2025_fill_in.section_0001",
                    "If you are required to file a joint Form IT-203 and only one of you had New York source income, the spouse with New York source income must complete this form.",
                ),
            ],
        )

    only_one_spouse_ny_income = fact(
        context,
        "only_one_spouse_has_ny_source_income",
        type="boolean",
        label="Did only one spouse have New York source income?",
    )
    if not only_one_spouse_ny_income:
        return outcome(
            "not_applicable",
            reason="Both spouses or neither spouse had New York source income.",
            evidence=[
                instruction(
                    "ny.source_documents.it203c_2025_fill_in.section_0001",
                    "If you are required to file a joint Form IT-203 and only one of you had New York source income, the spouse with New York source income must complete this form.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="You are required to file a joint Form IT-203 and only one spouse had New York source income.",
        evidence=[
            instruction(
                "ny.source_documents.it203c_2025_fill_in.section_0001",
                "If you are required to file a joint Form IT-203 and only one of you had New York source income, the spouse with New York source income must complete this form.",
            ),
        ],
    )
