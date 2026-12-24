@decision_rule(target="ny.formit203a", kind="schedule")
def formit203a(context):
    carries_on_business = fact(
        context,
        "carries_on_business_both_in_and_out",
        type="boolean",
        label="Do you carry on business both in and out of New York State (nonresidents only) or either Zone 1 or Zone 2 of the MCTD?",
    )
    if not carries_on_business:
        return outcome(
            "not_applicable",
            reason="Form IT-203-A is only used if you carry on business both in and out of New York State (nonresidents only) or either Zone 1 or Zone 2 of the MCTD.",
            evidence=[
                instruction(
                    "ny.source_documents.it203ai_2025.section_0002",
                    "If you carry on business both in and out of New York State (nonresidents only) or either Zone 1 or Zone 2 of the MCTD, then use this form.",
                )
            ],
        )

    has_no_regular_place_of_business = fact(
        context,
        "has_no_regular_place_of_business_out_of_state",
        type="boolean",
        label="Do you have no regular place of business out of the state (even though you or your representatives travel out of state to perform duties or make sales)?",
    )
    if has_no_regular_place_of_business:
        return outcome(
            "not_applicable",
            reason="You may not allocate any income for business carried on out of the state if you have no regular place of business out of the state.",
            evidence=[
                instruction(
                    "ny.source_documents.it203ai_2025.section_0002",
                    "In addition, if you have no regular place of business out of the state, you may not allocate any income for business carried on out of the state even though you or your representatives may travel out of the state to perform duties connected with the trade or business and may make sales or perform services for out-of-state individuals or corporations.",
                )
            ],
        )

    business_income_solely_from_real_property = fact(
        context,
        "business_income_solely_from_real_property",
        type="boolean",
        label="Are your income and deductions solely from the rental of real property or gain or loss from the sale, exchange, or other disposition of real property?",
    )
    if business_income_solely_from_real_property:
        return outcome(
            "not_applicable",
            reason="Income and deductions from the rental of real property and gain or loss from the sale, exchange, or other disposition of real property are not subject to allocation.",
            evidence=[
                instruction(
                    "ny.source_documents.it203ai_2025.section_0002",
                    "Income and deductions from the rental of real property and gain or loss from the sale, exchange, or other disposition of real property are not subject to allocation.",
                )
            ],
        )

    return outcome(
        "required",
        reason="You carry on business both in and out of New York State (nonresidents only) or either Zone 1 or Zone 2 of the MCTD.",
        evidence=[
            instruction(
                "ny.source_documents.it203ai_2025.section_0002",
                "If you carry on business both in and out of New York State (nonresidents only) or either Zone 1 or Zone 2 of the MCTD, then use this form.",
            )
        ],
    )
