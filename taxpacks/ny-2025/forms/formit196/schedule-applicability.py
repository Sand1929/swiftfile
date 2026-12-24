@decision_rule(target="ny.formit196", kind="schedule")
def formit196(context):
    deduction = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Standard",
        options={
            "standard": "Standard",
            "itemized": "Itemized",
        },
    )

    if deduction == "itemized":
        return outcome(
            "required",
            reason="You chose the itemized deduction, so you must submit Form IT-196 with your return.",
            evidence=[
                instruction(
                    "ny.source_documents.it196i_2025.section_0033",
                    "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
                ),
            ],
        )

    # When deduction_type is omitted, Form IT-201/IT-203 auto-selects itemized if Form IT-196 exceeds standard
    if deduction is None:
        ny_itemized = semantic_value(context, "new_york_state_itemized_deduction", type="money")
        ny_ded_used = semantic_value(context, "standard_or_itemized_deduction", type="money")
        if ny_ded_used is None:
            ny_ded_used = semantic_value(context, "it203_standard_or_itemized_deduction", type="money")
        if ny_itemized is not None and ny_itemized > dollars(0) and ny_ded_used is not None and ny_itemized == ny_ded_used:
            return outcome(
                "required",
                reason="Your New York itemized deduction exceeds the standard deduction and is claimed on your return, so Form IT-196 is required.",
                evidence=[
                    instruction(
                        "ny.source_documents.it196i_2025.section_0033",
                        "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
                    ),
                ],
            )

    return outcome(
        "not_applicable",
        reason="You did not choose the itemized deduction.",
        evidence=[
            instruction(
                "ny.source_documents.it196i_2025.section_0033",
                "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
            ),
        ],
    )
