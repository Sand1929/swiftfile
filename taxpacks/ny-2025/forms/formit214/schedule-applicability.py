@decision_rule(target="ny.formit214", kind="schedule")
def real_property_tax_credit_schedule(context):
    resident_all_year = choice(
        context,
        "nys_resident_all_year",
        label="1 Were you a New York State resident for all of 2025 Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if resident_all_year != "yes":
        return outcome(
            "not_applicable",
            reason="You were not a New York State resident for all of 2025.",
            evidence=[
                instruction(
                    "ny.source_documents.it214i_2025.section_0004",
                    "You were a New York State resident for all of 2025.",
                )
            ],
        )

    occupied_six_months = choice(
        context,
        "occupied_same_residence_six_months",
        label="2 Did you occupy the same residence for at least six months during 2025? Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if occupied_six_months != "yes":
        return outcome(
            "not_applicable",
            reason="You did not occupy the same New York residence for six months or more.",
            evidence=[
                instruction(
                    "ny.source_documents.it214i_2025.section_0004",
                    "You occupied the same New York residence for six months or more.",
                )
            ],
        )

    property_value_over_85k = choice(
        context,
        "owned_property_value_over_85000",
        label="3 Did you own real property with a current market value of more than $85,000 during 2025? Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if property_value_over_85k == "yes":
        return outcome(
            "not_applicable",
            reason="The current market value of all real property owned was more than $85,000.",
            evidence=[
                instruction(
                    "ny.source_documents.it214i_2025.section_0004",
                    "The current market value of all real property you owned, such as\nhouses, garages, and land, was $85,000 or less.",
                )
            ],
        )

    claimed_as_dependent = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return? Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if claimed_as_dependent == "yes":
        return outcome(
            "not_applicable",
            reason="You could be claimed as a dependent on another taxpayer’s federal return.",
            evidence=[
                instruction(
                    "ny.source_documents.it214i_2025.section_0004",
                    "You could not be claimed as a dependent on another taxpayer’s\nfederal income tax return.",
                )
            ],
        )

    public_housing = choice(
        context,
        "resided_in_public_housing",
        label="5 Did you reside in public housing, or other residence completely exempted from real property taxes in 2025? (see instr.) Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if public_housing == "yes":
        return outcome(
            "not_applicable",
            reason="Your residence was completely exempted from real property taxes.",
            evidence=[
                instruction(
                    "ny.source_documents.it214i_2025.section_0004",
                    "Your residence was not completely exempted from real property taxes.",
                )
            ],
        )

    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="8 Federal adjusted gross income (FAGI) (see instructions)",
    )
    fagi_citation = instruction(
        "ny.source_documents.it214i_2025.section_0004",
        "Your federal adjusted gross income was $18,000 or less.",
    )
    if fagi is not None and fagi > dollars(18000):
        return outcome(
            "not_applicable",
            reason="Federal adjusted gross income exceeds $18,000.",
            evidence=[fagi_citation],
        )

    return outcome(
        "required",
        reason="You meet all the eligibility requirements to claim the real property tax credit.",
        evidence=[
            instruction(
                "ny.source_documents.it214i_2025.section_0004",
                "To qualify for the real property tax credit, you must meet all of these\nconditions for tax year 2025:",
            ),
            fagi_citation,
            instruction(
                "ny.source_documents.it214i_2025.section_0005",
                "Complete Form IT-214, Claim for Real Property Tax Credit for\nHomeowners and Renters, and submit it with your New York State\npersonal income tax return, Form IT-201.",
            ),
        ],
    )
