@decision_rule(target="ma.scheduleojc", kind="schedule")
def schedule_ojc_requirement(context):
    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year:
        no_tax_status_form1 = semantic_value(
            context,
            "return.qualifies_for_no_tax_status",
            type="boolean",
        )
        if no_tax_status_form1 is not None and no_tax_status_form1:
            return outcome(
                "not_applicable",
                reason="Schedule OJC is not applicable because qualifying for No Tax Status on Form 1 omits lines 29 through 31, including the credit for taxes paid to another jurisdiction.",
                evidence=[
                    instruction(
                        "ma.source_documents.2025_form_1_instructions.section_0001",
                        "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                    )
                ],
            )
        else:
            credit_form1 = semantic_value(
                context,
                "return.taxes_paid_to_other_jurisdictions_credit",
                type="money",
                blank="zero",
            )
            if credit_form1 > dollars(0):
                return outcome(
                    "required",
                    reason="Schedule OJC is required when taking a credit for income taxes paid to another jurisdiction on Form 1.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_form_1_instructions.section_0001",
                            "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                        )
                    ],
                )
            else:
                return outcome(
                    "not_applicable",
                    reason="Schedule OJC is not applicable because no credit is being taken for taxes paid to another jurisdiction on Form 1.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_form_1_instructions.section_0001",
                            "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                        )
                    ],
                )
    else:
        residency = choice(
            context,
            "residency_status",
            label="Fill in one only. See instructions: Nonresident",
            options={
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident": "Nonresident",
                "nonresident_composite_return": "Nonresident composite return",
                "part_year_resident": "Part-year resident",
            },
        )
        if residency == "nonresident" or residency == "nonresident_composite_return":
            return outcome(
                "not_applicable",
                reason="Schedule OJC is not applicable because nonresidents cannot claim the credit for taxes paid to another jurisdiction.",
                evidence=[
                    instruction(
                        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                        "The credit is not available for taxes paid to another state or jurisdiction on Massachusetts source income earned while a nonresident.",
                    )
                ],
            )
        else:
            no_tax_status_nrpy = semantic_value(
                context,
                "is_qualifying_no_tax_status",
                type="boolean",
            )
            if no_tax_status_nrpy is not None and no_tax_status_nrpy:
                total_tax_nrpy = semantic_value(
                    context,
                    "total_tax",
                    type="money",
                    blank="zero",
                )
                if total_tax_nrpy <= dollars(0):
                    return outcome(
                        "not_applicable",
                        reason="Schedule OJC is not applicable because qualifying for No Tax Status on Form 1-NR/PY with no remaining total tax omits lines 33 through 35, including the credit for taxes due to another jurisdiction.",
                        evidence=[
                            instruction(
                                "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                                "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                            )
                        ],
                    )
            credit_nrpy = fact(
                context,
                "taxes_paid_to_other_jurisdictions_credit",
                type="money",
                label="Income tax due to another state or jurisdiction",
            )
            if credit_nrpy is not None and credit_nrpy > dollars(0):
                return outcome(
                    "required",
                    reason="Schedule OJC is required when taking a credit for taxes due to another jurisdiction on Form 1-NR/PY.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                            "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                        )
                    ],
                )
            else:
                return outcome(
                    "not_applicable",
                    reason="Schedule OJC is not applicable because no credit is being taken for taxes due to another jurisdiction on Form 1-NR/PY.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                            "Be sure to complete and enclose Schedule OJC, Income Tax Due to Other Jurisdictions, and enter the two-letter state or jurisdictional postal code for each state or jurisdiction for which you are taking the credit.",
                        )
                    ],
                )
