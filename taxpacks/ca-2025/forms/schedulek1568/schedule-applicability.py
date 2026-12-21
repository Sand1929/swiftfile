@decision_rule(target="ca.schedulek1568", kind="schedule")
def schedulek1568_filing_decision(context):
    is_disregarded = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes (Form 568, Question U(1))?",
        options={"yes": "Yes", "no": "No"},
    )

    if is_disregarded == "yes":
        return outcome(
            "not_applicable",
            reason="A single-member LLC disregarded for tax purposes (Form 568, Question U(1) is Yes) does not complete Schedule K-1 (568).",
            evidence=[
                instruction(
                    "ca.source_documents.2025_568_k_1_instructions.section_0002",
                    "An LLC that has elected to be treated as a partnership for tax purposes uses Schedule K\u20111 (568), Member\u2019s Share of Income, Deductions, Credits, etc., to report your distributive share of the LLC\u2019s income, deductions, credits, etc.",
                ),
                instruction(
                    "ca.source_documents.2025_568_k_1_instructions.section_0003",
                    "If the spouses elect to be a single owner, the LLC could be disregarded as a separate entity but may not be classi\ufb01ed as a partnership.",
                ),
            ],
        )

    apportioning_schedule_r = choice(
        context,
        "llc_apportioning_allocating_income_schedule_r",
        label="Is this LLC apportioning or allocating income to California using Schedule R (Form 568, Question M(1))?",
        options={"yes": "Yes", "no": "No"},
    )

    if apportioning_schedule_r == "no":
        sb_1106_reduced_filing = choice(
            context,
            "llc_registered_ca_without_earning_income_sourced_in_state",
            label="Was this LLC registered in California without earning any income sourced in this state during the taxable year (Form 568, Question M(2))?",
            options={"yes": "Yes", "no": "No"},
        )

        if sb_1106_reduced_filing == "yes":
            actively_doing_business = fact(
                context,
                "llc_actively_doing_business_in_california",
                type="boolean",
                label="Was the LLC actively doing business in California during the taxable year?",
            )

            if not actively_doing_business:
                has_ca_address_members = fact(
                    context,
                    "llc_has_members_with_california_addresses",
                    type="boolean",
                    label="Does the LLC have any members with California addresses?",
                )
                if has_ca_address_members:
                    return outcome(
                        "required",
                        reason="A multiple-member LLC qualifying for the SB 1106 reduced filing program (Form 568, Question M(1) is No, Question M(2) is Yes, and not actively doing business in California) must complete Schedule K-1 (568) for its members with California addresses.",
                        evidence=[
                            instruction(
                                "ca.source_documents.2025_568_k_1_instructions.section_0002",
                                "An LLC that has elected to be treated as a partnership for tax purposes uses Schedule K\u20111 (568), Member\u2019s Share of Income, Deductions, Credits, etc., to report your distributive share of the LLC\u2019s income, deductions, credits, etc.",
                            ),
                            instruction(
                                "ca.source_documents.2025_568_k_1_instructions.section_0008",
                                "The LLC completes the questions and items on each Schedule K-1 (568) for all its members.",
                            ),
                            instruction(
                                "ca.source_documents.2025_568_k_1_instructions.section_0024",
                                "R&TC Section 23101 provides that a taxpayer is doing business if it actively engages in any transaction for the purpose of \ufb01nancial or pecuniary gain or pro\ufb01t in California or if any of the following conditions are satis\ufb01ed:",
                            ),
                        ],
                    )
                return outcome(
                    "not_applicable",
                    reason="A multiple-member LLC qualifying for the SB 1106 reduced filing program (Form 568, Question M(1) is No, Question M(2) is Yes, and not actively doing business in California) with no members having California addresses does not need to complete Schedule K-1 (568).",
                    evidence=[
                        instruction(
                            "ca.source_documents.2025_568_k_1_instructions.section_0002",
                            "An LLC that has elected to be treated as a partnership for tax purposes uses Schedule K\u20111 (568), Member\u2019s Share of Income, Deductions, Credits, etc., to report your distributive share of the LLC\u2019s income, deductions, credits, etc.",
                        ),
                        instruction(
                            "ca.source_documents.2025_568_k_1_instructions.section_0024",
                            "R&TC Section 23101 provides that a taxpayer is doing business if it actively engages in any transaction for the purpose of \ufb01nancial or pecuniary gain or pro\ufb01t in California or if any of the following conditions are satis\ufb01ed:",
                        ),
                    ],
                )

    member_count = fact(
        context,
        "maximum_number_of_members",
        type="whole_number",
        label="Maximum number of members in the LLC at any time during the year (Form 568, Question K)",
    )

    if member_count is not None and member_count > 0:
        return outcome(
            "required",
            reason="A multiple-member LLC filing Form 568 must complete and attach a California Schedule K-1 (568) for each member.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_568_k_1_instructions.section_0002",
                    "An LLC that has elected to be treated as a partnership for tax purposes uses Schedule K\u20111 (568), Member\u2019s Share of Income, Deductions, Credits, etc., to report your distributive share of the LLC\u2019s income, deductions, credits, etc.",
                ),
                instruction(
                    "ca.source_documents.2025_568_k_1_instructions.section_0008",
                    "The LLC completes the questions and items on each Schedule K-1 (568) for all its members.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule K-1 (568) is not required when the LLC had no members during the taxable year.",
        evidence=[
            instruction(
                "ca.source_documents.2025_568_k_1_instructions.section_0008",
                "The LLC completes the questions and items on each Schedule K-1 (568) for all its members.",
            )
        ],
    )
