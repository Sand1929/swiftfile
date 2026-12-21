@decision_rule(target="ca.form3804", kind="schedule")
def pass_through_entity_elective_tax_calculation(context):
    elects_pte_tax = election(
        context,
        "elects_pass_through_entity_elective_tax",
        label="Does the entity elect to pay the pass-through entity elective tax?",
    )
    if not elects_pte_tax:
        return outcome(
            "not_applicable",
            reason="The entity does not elect to pay the pass-through entity elective tax.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0003",
                    "The electing qualified PTE must use Form 3804 to report each qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI and elective tax amount to the Franchise Tax Board (FTB).",
                )
            ],
        )

    is_disregarded_entity = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes?",
        options={"no": "No", "yes": "Yes"},
    )
    if is_disregarded_entity == "yes":
        return outcome(
            "not_applicable",
            reason="A disregarded LLC is not taxed as a partnership or S corporation and cannot elect to pay the pass-through entity elective tax.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0005",
                    "Electing qualified PTE – is defined as an entity that is taxed as a partnership or S corporation that elects to pay the PTE elective tax.",
                )
            ],
        )

    is_publicly_traded = choice(
        context,
        "llc_is_publicly_traded_partnership",
        label="Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?",
        options={"no": "No", "yes": "Yes"},
    )
    if is_publicly_traded == "yes":
        return outcome(
            "not_applicable",
            reason="Publicly traded partnerships are not qualified pass-through entities.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0005",
                    "The qualifying partnership or S corporation is not a publicly traded partnership or permitted or required to be in a combined reporting group.",
                )
            ],
        )

    in_combined_reporting_group = fact(
        context,
        "in_combined_reporting_group",
        type="boolean",
        label="Is the entity permitted or required to be in a combined reporting group?",
    )
    if in_combined_reporting_group:
        return outcome(
            "not_applicable",
            reason="Entities permitted or required to be in a combined reporting group are not qualified pass-through entities.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0005",
                    "The qualifying partnership or S corporation is not a publicly traded partnership or permitted or required to be in a combined reporting group.",
                )
            ],
        )

    owners_qualify = fact(
        context,
        "pte_owners_qualify",
        type="boolean",
        label="Are the partners, shareholders, or members exclusively corporations or taxpayers as defined in R&TC Section 17004?",
    )
    if not owners_qualify:
        return outcome(
            "not_applicable",
            reason="Partners, shareholders, or members are not exclusively corporations or taxpayers as defined in R&TC Section 17004.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0005",
                    "For the tax year the PTE elective tax is paid, the partners, shareholders, or members of the electing qualified PTE are exclusively corporations as defined in R&TC Section 23038, or taxpayers as defined in R&TC Section 17004.",
                )
            ],
        )

    is_timely_filed_original_return = fact(
        context,
        "pte_election_on_timely_filed_original_return",
        type="boolean",
        label="Is the PTE elective tax election being made (or was it validly made) on a timely filed original tax return?",
    )
    if not is_timely_filed_original_return:
        return outcome(
            "not_applicable",
            reason="The PTE elective tax election can only be made on a timely filed original tax return.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3804_instructions.section_0003",
                    "The election made by the electing qualified PTE to pay the tax is irrevocable and can only be made on the electing qualified PTE’s timely filed original tax return.",
                )
            ],
        )

    tax_year_includes_june_15 = fact(
        context,
        "pte_tax_year_includes_june_15",
        type="boolean",
        label="Did the entity's 2025 taxable year include June 15?",
    )
    if tax_year_includes_june_15:
        made_required_june_15_prepayment = fact(
            context,
            "pte_made_required_june_15_prepayment",
            type="boolean",
            label="Did the entity timely make the required June 15 initial prepayment of at least $1,000 or 50% of the elective tax paid for the prior taxable year, whichever is greater?",
        )
        if not made_required_june_15_prepayment:
            return outcome(
                "not_applicable",
                reason="For the 2025 taxable year, the entity is ineligible to make the PTE elective tax election because it did not timely make the required June 15 initial prepayment of at least $1,000 or 50% of the prior year's elective tax, whichever is greater.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_3804_instructions.section_0002",
                        "For taxable years beginning on or after January 1, 2026, qualified PTEs that do not make the required June 15 prepayment or make a prepayment less than the amount due can still make the election, however, the amount of credit allowed to the qualified taxpayer is reduced by 12.5% of the qualified taxpayer’s pro rata share of the unpaid amount due.",
                    ),
                    instruction(
                        "ca.source_documents.2025_3804_instructions.section_0004",
                        "Do not use form FTB 3804 to remit the elective tax payment. Use form FTB 3893. For more information, get form FTB 3893.",
                    ),
                ],
            )

    return outcome(
        "required",
        reason="The electing qualified pass-through entity must file Form FTB 3804 to report qualified net income and elective tax.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3804_instructions.section_0003",
                "The electing qualified PTE must use Form 3804 to report each qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI and elective tax amount to the Franchise Tax Board (FTB).",
            ),
            instruction(
                "ca.source_documents.2025_3804_instructions.section_0003",
                "Attach the completed form FTB 3804 to the electing qualified PTE’s Form 100S, California S Corporation Franchise or Income Tax Return; Form 565, Partnership Return of Income; or Form 568, Limited Liability Company Return of Income.",
            ),
        ],
    )
