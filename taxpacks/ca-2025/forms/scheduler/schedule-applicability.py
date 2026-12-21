@decision_rule(target="ca.scheduler", kind="schedule")
def scheduler_requirement(context):
    llc_is_disregarded_entity = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes?",
        options={"no": "No", "yes": "Yes"},
    )

    if llc_is_disregarded_entity == "yes":
        return outcome(
            "not_applicable",
            reason="Disregarded single-member LLCs are not classified as partnerships for tax purposes and do not attach Schedule R to Form 568.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_100r_instructions.section_0005",
                    "Partnerships and LLCs that are classiﬁed as partnerships for tax purposes, with income or loss from a trade or business conducted within and outside California, must apportion business income in accordance with the provisions of R&TC Sections 25120 through 25141 (see Cal. Code Regs., tit. 18 section 17951-4).",
                )
            ],
        )

    llc_apportioning_allocating_income_schedule_r = choice(
        context,
        "llc_apportioning_allocating_income_schedule_r",
        label="Is this LLC apportioning or allocating income to California using Schedule R?",
        options={"no": "No", "yes": "Yes"},
    )

    if llc_apportioning_allocating_income_schedule_r != "yes":
        return outcome(
            "not_applicable",
            reason="The LLC is not apportioning or allocating income to California using Schedule R.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_100r_instructions.section_0002",
                    "This schedule is used by all taxpayers who are required to apportion business income.",
                )
            ],
        )

    all_members_unitary_with_llc = fact(
        context,
        "all_members_unitary_with_llc",
        type="boolean",
        label="Are all members unitary with the LLC's apportioning trade or business?",
    )

    if all_members_unitary_with_llc:
        return outcome(
            "not_applicable",
            reason="All members are unitary with the LLC, so each member apportions the combined income on its own tax return rather than the LLC attaching Schedule R.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_100r_instructions.section_0005",
                    "If an apportioning trade or business conducted by a partner or member is unitary with the apportioning trade or business of the partnership or LLC, the partner’s or member’s distributable share of business income of the partnership is generally treated as business income of the partner. If using the single-sales factor formula, the partner or member must add its share of the partnership’s or LLC’s sales from business activities conducted within and outside of California to the partner or member’s own sales to apportion the combined income. This will be reﬂected on the partner’s or member’s own tax return.",
                )
            ],
        )

    return outcome(
        "required",
        reason="The LLC is classified as a partnership, is apportioning or allocating income to California using Schedule R, and has at least one member that is not unitary with the LLC.",
        evidence=[
            instruction(
                "ca.source_documents.2025_100r_instructions.section_0005",
                "If the apportioning trade or business conducted by a partner or member is not unitary with the apportioning trade or business of the partnership or LLC, the partnership or LLC apportions its business income separately, using Schedules R, R-1, R-2, R-3, and R-4 only.",
            )
        ],
    )
