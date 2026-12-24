@decision_rule(target="ny.formit270", kind="schedule")
def nyc_income_tax_elimination_credit(context):
    claiming_at_least_one_dependent = choice(
        context,
        "claiming_at_least_one_dependent",
        label="A Are you claiming at least one dependent on Form IT-201, item H or Form IT-203, item I?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if claiming_at_least_one_dependent != "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer did not claim at least one dependent on Form IT-201 or Form IT-203",
            evidence=[
                instruction(
                    "ny.source_documents.it270i_2025.section_0002",
                    "• you claimed one or more dependents on Form IT-201, item H\nor Form IT-203, item I,",
                ),
            ],
        )

    tax_amount_is_zero = choice(
        context,
        "tax_amount_is_zero",
        label="B Is the amount on your Form IT-201, line 54 or Form IT-203, line 52(a) zero?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if tax_amount_is_zero == "yes":
        return outcome(
            "not_applicable",
            reason="Tax amount on Form IT-201, line 54 or Form IT-203, line 52(a) is zero",
            evidence=[
                instruction(
                    "ny.source_documents.it270i_2025.section_0006",
                    "Line 10: If the amount is 0 or less, you are not eligible to claim\nNew York City income tax elimination credit. Do not complete\nthis form or submit it with your return.",
                ),
            ],
        )

    federal_agi_exceeds_threshold_by_more_than_5000 = choice(
        context,
        "federal_agi_exceeds_threshold_by_more_than_5000",
        label="C Does your federal adjusted gross income (Form IT-201, line 19 or Form IT-203, line 19, Federal amount column) exceed your applicable income threshold by more than $5,000? (see instructions for part 2, line 2)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if federal_agi_exceeds_threshold_by_more_than_5000 == "yes":
        return outcome(
            "not_applicable",
            reason="Federal adjusted gross income exceeds the applicable income threshold by more than $5,000",
            evidence=[
                instruction(
                    "ny.source_documents.it270i_2025.section_0003",
                    "• more than $5,000 above your income threshold, you do not\nqualify for this credit.",
                ),
            ],
        )

    investment_income_greater_than_10000 = choice(
        context,
        "investment_income_greater_than_10000",
        label="D Is your investment income greater than $10,000? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if investment_income_greater_than_10000 == "yes":
        return outcome(
            "not_applicable",
            reason="Investment income exceeds $10,000",
            evidence=[
                instruction(
                    "ny.source_documents.it270i_2025.section_0005",
                    "Line D: You cannot claim this credit if your investment income is\nmore than $10,000.",
                ),
            ],
        )

    claiming_ptet_credit = choice(
        context,
        "claiming_ptet_credit",
        label="E Are you claiming New York City or New York State pass-through entity tax credit (NYC or NYS PTET)?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if claiming_ptet_credit == "yes":
        return outcome(
            "not_applicable",
            reason="Taxpayer is claiming New York City or New York State PTET credit",
            evidence=[
                instruction(
                    "ny.source_documents.it270i_2025.section_0002",
                    "• you did not claim NYC or New York State pass-through entity\ntax (PTET) credit,",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer is eligible for the New York City Income Tax Elimination credit and must submit Form IT-270 with their return to claim it",
        evidence=[
            instruction(
                "ny.source_documents.it270i_2025.section_0004",
                "You must submit Form IT-270 with your Form IT-201, Resident\nIncome Tax Return or Form IT-203, Nonresident and Part-Year\nResident Income Tax Return.",
            ),
        ],
    )
