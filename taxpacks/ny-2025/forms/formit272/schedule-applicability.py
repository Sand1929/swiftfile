@decision_rule(target="ny.formit272", kind="schedule")
def formit272(context):
    claimed_as_dependent = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if claimed_as_dependent == "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayers claimed as a dependent on another person's New York State return do not qualify for Form IT-272",
            evidence=[
                instruction(
                    "ny.source_documents.it272i_2025.section_0001",
                    "Note: If you are claimed as a dependent on another person’s\nNew York State tax return or if you file New York State\nForm IT-203, Nonresident and Part-Year Resident Income Tax\nReturn, do not complete Form IT-272. You do not qualify for\nthe college tuition credit.",
                )
            ],
        )

    full_year_resident = choice(
        context,
        "full_year_nys_resident",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if full_year_resident != "yes":
        return outcome(
            "not_applicable",
            reason="Nonresidents and part-year residents do not complete Form IT-272",
            evidence=[
                instruction(
                    "ny.source_documents.it272i_2025.section_0005",
                    "If you are a New York State nonresident or part-year resident\nand you itemized your deductions on your New York State tax\nreturn, you may be eligible to claim the college tuition itemized\ndeduction on the New York State Form IT-203-B. See the\ninstructions for Form IT-203-B, Nonresident and Part-Year\nResident Income Allocation and College Tuition Itemized\nDeduction Worksheet. Do not complete Form IT-272.",
                )
            ],
        )

    paid_qualified_expenses = fact(
        context,
        "paid_qualified_tuition_expenses",
        type="boolean",
        label="Did you, your spouse, or your dependents pay qualified college tuition expenses during the tax year?",
    )
    if not paid_qualified_expenses:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not pay qualified undergraduate college tuition expenses for an eligible student",
            evidence=[
                instruction(
                    "ny.source_documents.it272i_2025.section_0006",
                    "To qualify for the college tuition credit or itemized deduction, you,\nyour spouse, or your dependents must be an undergraduate\nstudent enrolled at or attending an institution of higher education\nand have paid qualified college tuition expenses during the\ntax year. Only expenses for undergraduate enrollment or\nattendance qualify.",
                )
            ],
        )

    claim_credit = election(
        context,
        "claim_college_tuition_credit",
        label="Do you elect to claim the college tuition credit or itemized deduction?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the college tuition credit or itemized deduction",
            evidence=[
                instruction(
                    "ny.source_documents.it272i_2025.section_0002",
                    "You may claim\neither the credit or the deduction, but not both.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-272 is required to claim the college tuition credit or itemized deduction",
        evidence=[
            instruction(
                "ny.source_documents.it272i_2025.section_0009",
                "Important: Whether you claim the credit or the deduction, you\nmust submit Form IT-272 with your Form IT-201.",
            ),
            instruction(
                "ny.source_documents.it272i_2025.section_0007",
                "Submit your completed Form IT-272 with your return.",
            ),
        ],
    )
