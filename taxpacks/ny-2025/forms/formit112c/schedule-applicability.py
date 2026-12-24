@decision_rule(target="ny.formit112c", kind="schedule")
def formit112c(context):
    has_canadian_province_addback = fact(
        context,
        "has_canadian_province_addback",
        type="boolean",
        label="Did you claim a prior-year resident credit for taxes paid to a province of Canada and in the current year claim a federal credit for provincial taxes carried over?",
    )
    if has_canadian_province_addback:
        return outcome(
            "required",
            reason="Form IT-112-C must be completed for the purpose of the addback of resident credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0003",
                    "calculation you used the provincial tax carried over (federal\nForm 1116, line 10), you must complete Form IT-112-C for the\npurpose of the addback, even though no current-year New York\nState credit is claimed.",
                )
            ],
        )

    claim_canadian_resident_credit = election(
        context,
        "claim_canadian_resident_credit",
        label="Do you elect to claim the New York State resident credit for taxes paid to a province of Canada?",
    )
    if not claim_canadian_resident_credit:
        return outcome(
            "not_applicable",
            reason="You did not elect to claim the resident credit for taxes paid to a province of Canada.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "You may claim a resident credit against your New York State tax\nusing Form IT-112-C if you had income sourced to and taxed by\na Canadian province, and you were:\n• a full-year or part-year resident of New York State,\n• a New York State resident estate or trust, or\n• a part-year resident trust.",
                )
            ],
        )

    is_qualifying_resident = fact(
        context,
        "is_qualifying_resident_for_it112c",
        type="boolean",
        label="Were you a full-year or part-year resident of New York State, a New York State resident estate or trust, or a part-year resident trust?",
    )
    if is_qualifying_resident is None and semantic_value(context, "new_york_adjusted_gross_income", type="money") is not None:
        is_qualifying_resident = True
    if not is_qualifying_resident:
        return outcome(
            "not_applicable",
            reason="The resident credit for taxes paid to a Canadian province is only available to NYS full-year or part-year residents, resident estates or trusts, or part-year resident trusts.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "You may claim a resident credit against your New York State tax\nusing Form IT-112-C if you had income sourced to and taxed by\na Canadian province, and you were:\n• a full-year or part-year resident of New York State,\n• a New York State resident estate or trust, or\n• a part-year resident trust.",
                )
            ],
        )

    tax_paid_to_other_state_not_canada = fact(
        context,
        "tax_paid_to_other_state_not_canada",
        type="boolean",
        label="Are you claiming credit for taxes paid to another state, local government, or the District of Columbia rather than a Canadian province?",
    )
    if tax_paid_to_other_state_not_canada:
        return outcome(
            "not_applicable",
            reason="Do not use Form IT-112-C to claim the resident credit for taxes paid to another state, local government, or DC; claim it on Form IT-112-R instead.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "Do not use Form IT-112-C to claim the resident credit for\ntaxes paid to another state, local government, or the District\nof Columbia. Instead, you must claim the resident credit for\ntaxes paid to another state, local government, or the District of\nColumbia on Form IT-112-R, New York State Resident Credit.",
                )
            ],
        )

    had_canadian_source_income_and_tax = fact(
        context,
        "had_canadian_source_income_and_tax",
        type="boolean",
        label="Did you have income sourced to and taxed by a Canadian province while you were a New York State resident?",
    )
    if not had_canadian_source_income_and_tax:
        return outcome(
            "not_applicable",
            reason="Credit is allowable only for the portion of the tax that applies to income sourced to and taxed by the Canadian province while you were a New York State resident.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "This credit is allowable only for the portion of the tax that applies\nto income sourced to and taxed by the Canadian province while\nyou were a New York State resident.",
                )
            ],
        )

    tax_paid_by_s_corp_or_partnership = fact(
        context,
        "tax_paid_by_s_corp_or_partnership",
        type="boolean",
        label="Is the credit being claimed for tax imposed upon or payable by an S corporation or partnership to a province of Canada?",
    )
    if tax_paid_by_s_corp_or_partnership:
        return outcome(
            "not_applicable",
            reason="Shareholders of an S corporation or partners in a partnership are not allowed a credit for taxes imposed upon or payable by the entity to a Canadian province.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "A shareholder of a subchapter S corporation or a partner in a\npartnership is not allowed a resident credit for any income tax\nimposed upon or payable by the S corporation or partnership to\na province of Canada.",
                )
            ],
        )

    only_nonbusiness_intangibles = fact(
        context,
        "only_nonbusiness_intangibles",
        type="boolean",
        label="Was the Canadian tax paid solely on interest or dividends from intangible assets not connected with a trade or business in the province?",
    )
    if only_nonbusiness_intangibles:
        return outcome(
            "not_applicable",
            reason="Credit is not allowed for tax paid to a Canadian province on interest or dividends from intangible assets unless received from an asset connected with a trade or business conducted there.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "You may not claim a credit for any amount of tax paid to the\nCanadian province on any amount of income, gain, loss, or\ndeduction arising from interest or dividends from intangible\nassets unless it is received from an asset connected with a trade\nor business conducted in the Canadian province.",
                )
            ],
        )

    dual_residency_province_credit_allowed = fact(
        context,
        "dual_residency_province_credit_allowed",
        type="boolean",
        label="If you are deemed a resident of both NYS and a Canadian province, does the Canadian province allow a credit for total resident tax paid to New York State?",
    )
    if dual_residency_province_credit_allowed:
        return outcome(
            "not_applicable",
            reason="No credit is allowed if the Canadian province allows a credit against its tax for the total resident tax paid to New York State.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0003",
                    "If you are a resident of New York State for personal income tax\npurposes and also deemed a resident of a province of Canada\nfor income tax purposes under its law, no credit is allowed if the\nCanadian province allows a credit against its tax for the total\nresident tax paid to New York State.",
                )
            ],
        )

    mfs_no_canadian_tax_payable = fact(
        context,
        "mfs_no_canadian_tax_payable",
        type="boolean",
        label="Are you filing Married Filing Separately and did not personally have tax payable to the Canadian province?",
    )
    if mfs_no_canadian_tax_payable:
        return outcome(
            "not_applicable",
            reason="A spouse filing separately who did not have tax payable to the Canadian province cannot claim any part of the credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it112ci_2025.section_0002",
                    "If you marked filing status 3, Married filing separate return, on\nForm IT-201, Resident Income Tax Return, or Form IT-203,\nNonresident and Part-Year Resident Income Tax Return, and\nif only one spouse paid tax to a Canadian province, the credit\nmust be calculated and claimed on that spouse’s separate\nreturn. The spouse who did not have tax payable to the\nCanadian province, cannot claim any part of the credit.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-112-C is required to calculate and claim the New York State resident credit for taxes paid to a province of Canada.",
        evidence=[
            instruction(
                "ny.source_documents.it112ci_2025.section_0002",
                "You may claim a resident credit against your New York State tax\nusing Form IT-112-C if you had income sourced to and taxed by\na Canadian province, and you were:\n• a full-year or part-year resident of New York State,\n• a New York State resident estate or trust, or\n• a part-year resident trust.",
            )
        ],
    )
