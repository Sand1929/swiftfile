@decision_rule(target="ny.formit203", kind="filing")
def formit203_filing_requirement(context):
    if not fact(
        context,
        "is_nonresident_or_part_year_resident",
        type="boolean",
        label="Are you a nonresident or part-year resident individual, estate, or trust?",
    ):
        return outcome(
            "not_applicable",
            reason="Taxpayer is not a New York State nonresident or part-year resident",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0023",
                    "If you meet the definition of a resident of New York State, New York City, or Yonkers, you may not file Form IT-203. You must file Form IT-201, Resident Income Tax Return.",
                )
            ],
        )

    if election(
        context,
        "elect_joint_resident_return",
        label="If one spouse was a New York State resident and the other was a nonresident or part-year resident, do you both choose to file a joint New York State return?",
    ):
        return outcome(
            "not_applicable",
            reason="Spouses elect to file a joint New York State resident return on Form IT-201",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0019",
                    "However, if you both choose to file a joint New York State return, use Form IT-201 and both spouses’ income will be taxed as full-year residents of New York State.",
                )
            ],
        )

    if election(
        context,
        "claim_withholding_refund",
        label="Do you want to claim a refund of any New York State, New York City, or Yonkers income taxes withheld from your pay or from your unemployment insurance benefit payments?",
    ):
        return outcome(
            "must_file",
            reason="Taxpayer wants to claim a refund of New York State, New York City, or Yonkers income taxes withheld",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0015",
                    "You want to claim a refund of any New York State, New York City, or Yonkers income taxes withheld from your pay or from your unemployment insurance benefit payments.",
                )
            ],
        )

    if election(
        context,
        "claim_refundable_or_carryover_credits",
        label="Do you want to claim any refundable or carryover credits?",
    ):
        return outcome(
            "must_file",
            reason="Taxpayer wants to claim New York State, New York City, or Yonkers refundable or carryover credits",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0015",
                    "You want to claim any of the New York State, New York City, or Yonkers refundable or carryover credits.",
                )
            ],
        )

    ny_source_income = semantic_value(
        context,
        "new_york_adjusted_gross_income_nys",
        type="money",
        blank="zero",
    )
    total_inc_nys = semantic_value(
        context,
        "total_income.nys",
        type="money",
        blank="zero",
    )
    has_ny_source = (ny_source_income > dollars(0)) or (total_inc_nys > dollars(0))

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
    lookup_status = status

    dep_choice = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return? Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    is_dependent = dep_choice == "yes"

    std_deduction = lookup(
        context,
        "ny.formit203.standard_deduction",
        keys=[lookup_status, is_dependent],
        type="money",
        column="standard_deduction",
    )

    fagi_federal = semantic_value(
        context,
        "new_york_adjusted_gross_income_federal",
        type="money",
        blank="zero",
    )

    if has_ny_source and std_deduction is not None and (fagi_federal > std_deduction):
        return outcome(
            "must_file",
            reason="Taxpayer has income from a New York State source and New York adjusted gross income exceeds the standard deduction",
            evidence=[
                instruction(
                    "ny.source_documents.it203i_2025.section_0015",
                    "You have income from a New York State source (see Nonresidents: New York source income) and your New York adjusted gross income (Federal amount column) is more than your New York State standard deduction.",
                )
            ],
        )

    return outcome(
        "not_required",
        reason="Taxpayer does not meet any of the conditions requiring Form IT-203 to be filed",
        evidence=[
            instruction(
                "ny.source_documents.it203i_2025.section_0015",
                "You must file Form IT-203 if you meet any of the following conditions:",
            )
        ],
    )
