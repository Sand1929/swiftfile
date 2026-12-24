@decision_rule(target="ny.formit112r", kind="schedule")
def resident_credit_form_it112r(context):
    is_qualifying_resident = fact(
        context,
        "is_qualifying_resident_for_it112r",
        type="boolean",
        label="Were you a full-year or part-year resident of New York State, a New York State resident estate or trust, or a part-year resident trust?",
    )
    if is_qualifying_resident is None and semantic_value(context, "new_york_adjusted_gross_income", type="money") is not None:
        is_qualifying_resident = True
    if not is_qualifying_resident:
        return outcome(
            "not_applicable",
            reason="You must be a full-year or part-year resident of New York State, a resident estate or trust, or a part-year resident trust to claim the resident credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "You may claim the resident credit against your New York State\n"
                    "tax using Form IT-112-R if you had income sourced to and taxed\n"
                    "by another state, a local government within another state, or the\n"
                    "District of Columbia, and you were:\n"
                    "• a full-year or part-year resident of New York State,\n"
                    "• a New York State resident estate or trust, or\n"
                    "• a part-year resident trust.",
                ),
            ],
        )

    tax_paid_to_canadian_province = fact(
        context,
        "tax_paid_to_canadian_province_not_other_state",
        type="boolean",
        label="Are you claiming credit for taxes paid to a Canadian province rather than another state, local government, or the District of Columbia?",
    )
    if tax_paid_to_canadian_province:
        return outcome(
            "not_applicable",
            reason="Form IT-112-R cannot be used to claim the resident credit for taxes paid to a Canadian province. Use Form IT-112-C instead.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "Do not use Form IT-112-R to claim the resident credit for\n"
                    "taxes paid to a Canadian province. Instead, you must claim\n"
                    "the resident credit (and addback) for taxes paid to a Canadian\n"
                    "province on Form IT-112-C, New York State Resident Credit\n"
                    "for Taxes Paid to a Province of Canada.",
                ),
            ],
        )

    had_other_state_source_income_and_tax = fact(
        context,
        "had_other_state_source_income_and_tax",
        type="boolean",
        label="Did you have income sourced to and taxed by another state, a local government within another state, or the District of Columbia while you were a New York State resident?",
    )
    if had_other_state_source_income_and_tax is None:
        for _rc_amt in (
            fact(context, "resident_credit_additional_forms_total", type="money", label="Total resident credit from additional Forms IT-112-R"),
            fact(context, "resident_credit_tax_paid_by_taxpayer", type="money", label="Income tax payable to other state"),
            fact(context, "resident_credit_tax_paid_by_entity_ptet", type="money", label="Pass-through entity tax paid to other state"),
            fact(context, "resident_credit_wages_salaries_tips_taxed_other", type="money", label="Wages taxed by other state"),
            fact(context, "resident_credit_alimony_received_taxed_other", type="money", label="Alimony taxed by other state"),
            fact(context, "resident_credit_business_income_loss_taxed_other", type="money", label="Business income taxed by other state"),
            fact(context, "resident_credit_capital_gain_loss_taxed_other", type="money", label="Capital gain taxed by other state"),
            fact(context, "resident_credit_rental_royalties_partnerships_etc_taxed_other", type="money", label="Rental/partnership income taxed by other state"),
            fact(context, "resident_credit_other_income_taxed_other", type="money", label="Other income taxed by other state"),
        ):
            if _rc_amt is not None and _rc_amt > dollars(0):
                had_other_state_source_income_and_tax = True
                break
    if not had_other_state_source_income_and_tax:
        return outcome(
            "not_applicable",
            reason="The resident credit is allowable only for the portion of tax that applies to income sourced to and taxed by the other taxing authority while you were a New York State resident.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "This credit is allowable only for the portion of the tax that applies\n"
                    "to income sourced to and taxed by the other taxing authority\n"
                    "while you were a New York State resident.",
                ),
            ],
        )

    only_nonbusiness_intangibles = fact(
        context,
        "only_nonbusiness_intangibles_other_state",
        type="boolean",
        label="Was the tax paid to the other taxing authority solely on interest or dividends from intangible assets not connected with a trade or business conducted in the other taxing authority?",
    )
    if only_nonbusiness_intangibles:
        return outcome(
            "not_applicable",
            reason="You may not claim a credit for tax paid to another taxing authority on interest or dividends from intangible assets unless received from an asset connected with a trade or business.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "You may not claim a credit for tax paid to the other taxing\n"
                    "authority on any amount of income, gain, loss, or deduction\n"
                    "arising from interest or dividends from intangible assets unless\n"
                    "it is received from an asset connected with a trade or business\n"
                    "conducted in the other taxing authority.",
                ),
            ],
        )

    mfs_no_tax_payable = fact(
        context,
        "mfs_no_other_state_tax_payable",
        type="boolean",
        label="Are you filing Married Filing Separately and did not personally have tax payable to the other taxing authority?",
    )
    if mfs_no_tax_payable:
        return outcome(
            "not_applicable",
            reason="For Married Filing Separately, a spouse who did not have tax payable to the other taxing authority cannot claim any part of the credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "The spouse who did not have tax payable to the other\n"
                    "taxing authority cannot claim any part of the credit.",
                ),
            ],
        )

    dual_residency_other_state_credit_allowed = fact(
        context,
        "dual_residency_other_state_credit_allowed",
        type="boolean",
        label="If you are deemed a resident of both NYS and another state, does the other state allow a credit against its tax for the total resident tax paid to New York State?",
    )
    if dual_residency_other_state_credit_allowed:
        return outcome(
            "not_applicable",
            reason="Dual residents cannot claim the credit if the other state allows a credit against its tax for total resident tax paid to New York State.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0003",
                    "You cannot claim this credit if:\n"
                    "• you are a resident of New York State for personal income tax\n"
                    "purposes, and\n"
                    "• a resident of another state for income tax purposes under its\n"
                    "law, and\n"
                    "• the other state allows a credit against its tax for the total\n"
                    "resident tax paid to New York State.",
                ),
            ],
        )

    claim_resident_credit = election(
        context,
        "claim_resident_credit",
        label="Do you elect to claim the New York State resident credit for taxes paid to another state, local government, or the District of Columbia?",
    )
    if not claim_resident_credit:
        return outcome(
            "optional",
            reason="You qualify for the resident credit but have chosen not to claim it.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ri_2025.section_0002",
                    "You may claim the resident credit against your New York State\n"
                    "tax using Form IT-112-R if you had income sourced to and taxed\n"
                    "by another state, a local government within another state, or the\n"
                    "District of Columbia",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Form IT-112-R is required to claim the resident credit against New York State tax.",
        evidence=[
            instruction(
                "ny.source_documents.it112ri_2025.section_0002",
                "You may claim the resident credit against your New York State\n"
                "tax using Form IT-112-R if you had income sourced to and taxed\n"
                "by another state, a local government within another state, or the\n"
                "District of Columbia",
            ),
            instruction(
                "ny.source_documents.it112ri_2025.section_0008",
                "Line 34: Enter the line 34 amount on Form IT-201, line 41, or\n"
                "Form IT-203-ATT, line 1, or include it on Form IT-205, line 10.",
            ),
        ],
    )
