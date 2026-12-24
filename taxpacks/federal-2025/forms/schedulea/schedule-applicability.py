@decision_rule(target="federal.schedulea", kind="schedule")
def schedule_a_filing_decision(context):
    if election(
        context,
        "elect_to_itemize",
        label="Do you elect to itemize deductions on Schedule A?",
    ) or election(
        context,
        "elect_to_itemize_deductions",
        label="Do you elect to itemize deductions?",
    ):
        return outcome(
            "required",
            reason="Schedule A is required because you elect to itemize deductions.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sca.section_0004",
                    "Use Schedule A (Form 1040) to figure your itemized deductions.",
                )
            ],
        )

    if fact(
        context,
        "elect_to_itemize_less_than_standard_deduction",
        type="boolean",
        label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
    ):
        return outcome(
            "required",
            reason="Schedule A is required because you elect to itemize deductions even though they are less than your standard deduction.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sca.section_0017",
                    "If you elect to itemize for state tax or other purposes even though your itemized deductions are less than your standard deduction, check the box on line 18.",
                )
            ],
        )

    if election(
        context,
        "claim_disaster_loss_standard_deduction",
        label="Do you have a net qualified disaster loss and elect to claim an increased standard deduction using Schedule A?",
    ):
        return outcome(
            "required",
            reason="Schedule A is required to claim an increased standard deduction for a net qualified disaster loss.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sca.section_0016",
                    "If you have a net qualified disaster loss on Form 4684, line 15, and you aren’t itemizing your deductions, you can claim an increased standard deduction using Schedule A by doing the following.",
                )
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_separately":
        if fact(
            context,
            "spouse_itemizes_on_separate_return_indicator",
            type="boolean",
            label="Your spouse itemizes on a separate return",
        ):
            return outcome(
                "required",
                reason="Schedule A is required because your spouse itemizes on a separate return, making your standard deduction zero.",
                evidence=[
                    instruction(
                        "federal.source_documents.i1040sca.section_0004",
                        "Use Schedule A (Form 1040) to figure your itemized deductions.",
                    )
                ],
            )
    if fact(
        context,
        "dual_status_alien_indicator",
        type="boolean",
        label="You are a dual-status alien",
    ):
        return outcome(
            "required",
            reason="Schedule A is required because you are a dual-status alien and cannot take the standard deduction.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sca.section_0004",
                    "Use Schedule A (Form 1040) to figure your itemized deductions.",
                )
            ],
        )

    # Auto-attach Schedule A whenever estimated itemized deductions (with OBBBA SALT cap)
    # exceed the statutory standard deduction.
    fagi_a = semantic_value(context, "adjusted_gross_income", type="money")
    if fagi_a is None:
        fagi_a = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
    salt_re = fact(context, "state_and_local_real_estate_taxes", type="money", label="State and local real estate taxes") or dollars(0)
    salt_inc = fact(context, "state_and_local_income_taxes_paid", type="money", label="State and local income taxes paid") or dollars(0)
    salt_sales = fact(context, "actual_general_sales_taxes_paid", type="money", label="State and local general sales taxes") or dollars(0)
    salt_pers = fact(context, "state_and_local_personal_property_taxes", type="money", label="State and local personal property taxes") or dollars(0)
    salt_raw = max(dollars(0), salt_re) + max(max(dollars(0), salt_inc), max(dollars(0), salt_sales)) + max(dollars(0), salt_pers)
    if status == "married_filing_separately":
        salt_base, salt_phase, salt_floor = dollars(20000), dollars(250000), dollars(5000)
    else:
        salt_base, salt_phase, salt_floor = dollars(40000), dollars(500000), dollars(10000)
    if fagi_a is not None and fagi_a > salt_phase:
        salt_cap = max(salt_floor, salt_base - round_dollars((fagi_a - salt_phase) * 0.30))
    else:
        salt_cap = salt_base
    item_sum = min(salt_raw, salt_cap)
    for item_amt in (
        fact(context, "home_mortgage_interest_and_points_form_1098", type="money", label="Home mortgage interest and points (Form 1098)"),
        fact(context, "charitable_cash_contributions", type="money", label="Gifts by cash or check"),
        fact(context, "charitable_noncash_contributions", type="money", label="Gifts other than by cash or check"),
        fact(context, "casualty_and_theft_losses", type="money", label="Casualty and theft losses"),
        fact(context, "investment_interest", type="money", label="Investment interest"),
        fact(context, "other_itemized_deductions_amount", type="money", label="Other itemized deductions"),
    ):
        if item_amt is not None and item_amt > dollars(0):
            item_sum = item_sum + item_amt
    if status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
        std_ded = dollars(31500)
    elif status == "head_of_household":
        std_ded = dollars(23625)
    else:
        std_ded = dollars(15750)
    if item_sum > std_ded:
        return outcome(
            "required",
            reason="Schedule A is required because itemized deductions exceed the standard deduction.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sca.section_0004",
                    "In most cases, your federal income tax will be less if you take the larger of your itemized deductions or your standard deduction.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule A is not applicable because you are taking the standard deduction and not itemizing deductions.",
        evidence=[
            instruction(
                "federal.source_documents.i1040sca.section_0004",
                "In most cases, your federal income tax will be less if you take the larger of your itemized deductions or your standard deduction.",
            )
        ],
    )
