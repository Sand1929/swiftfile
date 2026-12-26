@decision_rule(target="ny.formit213", kind="schedule")
def empire_state_child_credit(context):
    if fact(context, "is_nonresident_or_part_year_resident", type="boolean", label="Are you a nonresident or part-year resident individual, estate, or trust?") and not election(
        context,
        "elect_joint_resident_return",
        label="If one spouse was a New York State resident and the other was a nonresident or part-year resident, do you both choose to file a joint New York State return?",
    ):
        return outcome(
            "not_applicable",
            reason="The Empire State child credit requires a full-year resident return.",
            evidence=[
                instruction(
                    "ny.source_documents.it213i_2025.section_0003",
                    "The Empire State child credit is available to full year residents\nwho have at least one qualifying child.",
                )
            ],
        )
    children_under_4 = fact(
        context,
        "child_credit_qualifying_children_under_age_4_count",
        type="whole_number",
        label="Number of qualifying children under age 4",
    )
    children_age_4_to_16 = fact(
        context,
        "child_credit_qualifying_children_age_4_to_16_count",
        type="whole_number",
        label="Number of qualifying children at least 4 years old but under age 17",
    )
    u4 = children_under_4 if children_under_4 is not None else 0
    c4_16 = children_age_4_to_16 if children_age_4_to_16 is not None else 0
    total_qualifying_children = u4 + c4_16
    if total_qualifying_children <= 0:
        return outcome(
            "not_applicable",
            reason="You must have at least one qualifying child to claim the Empire State child credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it213i_2025.section_0003",
                    "The Empire State child credit is available to full year residents\nwho have at least one qualifying child.",
                )
            ],
        )

    # Check statutory N.Y. Tax Law § 606(c-1) phaseout directly from upstream IT-201 FAGI & filing status
    # (never reading Form IT-213's own output)
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    initial_credit = dollars(1000) * u4 + dollars(330) * c4_16
    if fagi is not None:
        if status == "married_filing_jointly":
            threshold = dollars(110000)
        elif status == "married_filing_separately":
            threshold = dollars(55000)
        else:
            threshold = dollars(75000)
        if fagi > threshold:
            # IT-213 lines 6-9: use completed thousands and round the reduction to dollars.
            excess_thousands = (fagi - threshold) // dollars(1000)
            phaseout = excess_thousands * cents(1650)
            if initial_credit <= phaseout + cents(50):
                return outcome(
                    "not_applicable",
                    reason="Empire State child credit is completely phased out based on federal AGI.",
                    evidence=[
                        instruction(
                            "ny.source_documents.it213i_2025.section_0006",
                            "Line 6: Round down the amount from Form IT-201, line 19 to\nthe nearest $1,000. If the amount is zero or less, enter 0.",
                        ),
                        instruction(
                            "ny.source_documents.it213i_2025.section_0006",
                            "Note: If the amount is zero or less, you are not eligible to claim\nthe Empire State child credit. Do not complete this form or\nsubmit it with your return.",
                        )
                    ],
                )

    return outcome(
        "required",
        reason="Form IT-213 must be submitted with your New York State income tax return to claim the Empire State child credit.",
        evidence=[
            instruction(
                "ny.source_documents.it213i_2025.section_0005",
                "Submit Form IT-213 with your New York State income tax return.",
            )
        ],
    )
