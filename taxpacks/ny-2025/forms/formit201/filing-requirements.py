@decision_rule(target="ny.formit201", kind="filing")
def should_file_form_it_201(context):
    is_nonresident_or_part_year = fact(
        context,
        "is_nonresident_or_part_year_resident",
        type="boolean",
        label="Are you a nonresident or part-year resident individual, estate, or trust?",
    )
    if is_nonresident_or_part_year:
        elect_joint_resident = election(
            context,
            "elect_joint_resident_return",
            label="If one spouse was a New York State resident and the other was a nonresident or part-year resident, do you both choose to file a joint New York State return?",
        )
        if not elect_joint_resident:
            return outcome(
                "not_applicable",
                reason="Part-year residents and nonresidents do not file Form IT-201.",
                evidence=[
                    instruction(
                        "ny.source_documents.it201i_2025.section_0014",
                        "If you were a New York State resident for only part of the year, do not file Form IT-201.",
                    )
                ],
            )

    must_file_fed = fact(
        context,
        "must_file_federal_return",
        type="boolean",
        label="Are you required to file a federal income tax return?",
    )
    if must_file_fed:
        return outcome(
            "must_file",
            reason="You must file a federal return.",
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0014",
                    "You must file a federal return.",
                )
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )

    claimed_as_dep = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if status == "single" and claimed_as_dep == "yes":
        limit_cite = instruction(
            "ny.source_documents.it201i_2025.section_0014",
            "($3,100 if you are single and can be claimed as a dependent on another taxpayer’s federal return)",
        )
        threshold = dollars(3100)
    else:
        limit_cite = instruction(
            "ny.source_documents.it201i_2025.section_0014",
            "You did not have to file a federal return but your federal adjusted gross income for 2025 plus New York additions was more than $4,000 ($3,100 if you are single and can be claimed as a dependent on another taxpayer’s federal return).",
        )
        threshold = dollars(4000)

    fagi_plus_additions = fact(
        context,
        "fagi_plus_additions",
        type="money",
        label="Federal adjusted gross income for 2025 plus New York additions",
    )
    if fagi_plus_additions is None:
        fagi_plus_additions = semantic_value(context, "federal_agi_plus_nys_additions", type="money")
    if fagi_plus_additions is None:
        fagi_plus_additions = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi_plus_additions is None:
        fagi_plus_additions = dollars(0)

    if fagi_plus_additions > threshold:
        return outcome(
            "must_file",
            reason="Federal adjusted gross income plus New York additions exceeds threshold.",
            evidence=[limit_cite],
        )

    claim_withholding_refund = election(
        context,
        "claim_withholding_refund",
        label="Do you want to claim a refund of any New York State, New York City, or Yonkers income taxes withheld from your pay or from your unemployment insurance benefit payments?",
    )
    if claim_withholding_refund:
        return outcome(
            "must_file",
            reason="You want to claim a refund of New York State, New York City, or Yonkers income taxes withheld.",
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0014",
                    "You want to claim a refund of any New York State, New York City, or Yonkers income taxes withheld from your pay or from your unemployment insurance benefit payments.",
                )
            ],
        )

    claim_credits = election(
        context,
        "claim_refundable_or_carryover_credits",
        label="Do you want to claim any refundable or carryover credits?",
    )
    if claim_credits:
        return outcome(
            "must_file",
            reason="You want to claim refundable or carryover credits.",
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0014",
                    "You want to claim any refundable or carryover credits.",
                )
            ],
        )

    return outcome(
        "not_required",
        reason="Not required to file a federal return, income does not exceed threshold, and not claiming refund of withholding or credits.",
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0014",
                "You must file a New York State resident return if you meet any of the following conditions:",
            ),
            limit_cite,
        ],
    )
