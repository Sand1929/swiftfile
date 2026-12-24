@decision_rule(target="ny.formit203b", kind="schedule")
def form_it203b_requirement(context):
    allocate_wage_income = fact(
        context,
        "allocate_wage_income",
        type="boolean",
        label="Does any amount included on line 1 of Form IT-203 in the Federal amount column represent wage and salary income earned from work within New York State and outside of New York State while a nonresident, and that income does not depend directly on the volume of the business transacted?",
    )
    if allocate_wage_income:
        return outcome(
            "required",
            reason="Form IT-203-B, Schedule A is required to calculate the amount of wage and salary income earned in New York State.",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0007",
                    "If any amount included on line 1 of Form IT-203 in the Federal amount column represents wage and salary income earned from work within New York State and outside of New York State while a nonresident, and that income does not depend directly on the volume of the business transacted (for example, hourly wages), you must complete Schedule A to calculate the amount earned in New York State.",
                ),
            ],
        )

    nys_maintain_living_quarters = choice(
        context,
        "nys_maintain_living_quarters",
        label="Did you or your spouse maintain living quarters in NYS in 2025? Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if nys_maintain_living_quarters == "yes":
        return outcome(
            "required",
            reason="Form IT-203-B, Schedule B is required because you marked Yes at item H on Form IT-203 indicating living quarters were maintained in New York State.",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0008",
                    "Complete this schedule if you marked the Yes box at item H on Form IT-203.",
                ),
            ],
        )

    claim_college_tuition_itemized_deduction = election(
        context,
        "claim_college_tuition_itemized_deduction",
        label="Do you elect to claim the college tuition itemized deduction on Form IT-203-B?",
    )
    if claim_college_tuition_itemized_deduction:
        return outcome(
            "required",
            reason="Form IT-203-B, Schedule C is required because you are claiming the college tuition itemized deduction.",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0009",
                    "You must complete Schedule C and submit Form IT-203-B with your return if you are claiming the college tuition itemized deduction.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-203-B is not applicable because you do not have wage and salary income to allocate, did not maintain living quarters in New York State, and are not claiming the college tuition itemized deduction.",
        evidence=[
            instruction(
                "ny.source_documents.it203i_2025.section_0007",
                "If any amount included on line 1 of Form IT-203 in the Federal amount column represents wage and salary income earned from work within New York State and outside of New York State while a nonresident, and that income does not depend directly on the volume of the business transacted (for example, hourly wages), you must complete Schedule A to calculate the amount earned in New York State.",
            ),
            instruction(
                "ny.source_documents.it203i_2025.section_0008",
                "Complete this schedule if you marked the Yes box at item H on Form IT-203.",
            ),
            instruction(
                "ny.source_documents.it203i_2025.section_0009",
                "You must complete Schedule C and submit Form IT-203-B with your return if you are claiming the college tuition itemized deduction.",
            ),
        ],
    )
