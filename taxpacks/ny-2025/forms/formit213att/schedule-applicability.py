@decision_rule(target="ny.formit213att", kind="schedule")
def form_it_213_att(context):
    credit = semantic_value(context, "empire_state_child_credit", type="money")
    if credit is not None and credit <= dollars(0):
        return outcome(
            "not_applicable",
            reason="The Empire State child credit is zero or less.",
            evidence=[
                instruction(
                    "ny.source_documents.it213i_2025.section_0006",
                    "If the amount is zero or less, you are not eligible to claim\nthe Empire State child credit. Do not complete this form or\nsubmit it with your return.",
                ),
            ],
        )

    under_4 = fact(
        context,
        "child_credit_qualifying_children_under_age_4_count",
        type="whole_number",
        label="Number of qualifying children under age 4",
    )
    age_4_to_16 = fact(
        context,
        "child_credit_qualifying_children_age_4_to_16_count",
        type="whole_number",
        label="Number of qualifying children at least 4 years old but under age 17",
    )
    child_1_first = fact(
        context,
        "qualifying_child_first_name.child_1",
        type="text",
        label="First name",
    )

    total_children = 0
    if under_4 is not None:
        total_children = total_children + under_4
    if age_4_to_16 is not None:
        total_children = total_children + age_4_to_16

    has_any_child = total_children > 0 or child_1_first is not None
    if not has_any_child:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have at least one qualifying child.",
            evidence=[
                instruction(
                    "ny.source_documents.it213i_2025.section_0003",
                    "The Empire State child credit is available to full year residents\nwho have at least one qualifying child.",
                ),
            ],
        )

    child_7_first = fact(
        context,
        "qualifying_child_first_name.child_7",
        type="text",
        label="First name",
    )
    child_7_last = fact(
        context,
        "qualifying_child_last_name.child_7",
        type="text",
        label="Last name",
    )
    child_7_ssn = fact(
        context,
        "qualifying_child_ssn.child_7",
        type="text",
        label="SSN or ITIN",
    )

    has_child_7 = child_7_first is not None or child_7_last is not None or child_7_ssn is not None
    more_than_six = total_children > (1 + 1 + 1 + 1 + 1 + 1)

    if has_child_7 or more_than_six:
        return outcome(
            "required",
            reason="Form IT-213-ATT is required to report additional qualifying children beyond the six that can be listed on Form IT-213.",
            evidence=[
                instruction(
                    "ny.source_documents.it213i_2025.section_0003",
                    "The Empire State child credit is available to full year residents\nwho have at least one qualifying child.",
                ),
                instruction(
                    "ny.source_documents.it213i_2025.section_0005",
                    "Submit Form IT-213 with your New York State income tax return.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-213-ATT is not required because all qualifying children can be listed on Form IT-213.",
        evidence=[
            instruction(
                "ny.source_documents.it213i_2025.section_0005",
                "Submit Form IT-213 with your New York State income tax return.",
            ),
        ],
    )
