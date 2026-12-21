@decision_rule(target="ca.scheduleeo568", kind="schedule")
def scheduleeo568(context):
    is_disregarded_entity = choice(
        context,
        "llc_is_disregarded_entity",
        label="U (1) Is this LLC a business entity disregarded for tax purposes? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if is_disregarded_entity == "yes":
        return outcome(
            "not_applicable",
            reason="Schedule EO (568) is not applicable because this LLC is a disregarded entity, and Schedule EO (568) is completed only by partnerships and LLCs taxable as partnerships.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_568_eo_instructions.section_0003",
                    "This schedule is completed by partnerships and LLCs taxable as partnerships that hold partial ownership interest in\nother partnerships, LLCs taxable as partnerships, and/or own disregarded entities, including single member limited\nliability companies (SMLLCs) that are disregarded.",
                ),
            ],
        )

    holds_partial_interest = choice(
        context,
        "llc_member_or_partner_in_another_llc_or_partnership",
        label="S Is this LLC a member or partner in another multiple member LLC or partnership? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if holds_partial_interest == "yes":
        return outcome(
            "required",
            reason="Schedule EO (568) is required because the LLC holds a partial ownership interest in another partnership or LLC taxable as a partnership.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_568_eo_instructions.section_0003",
                    "This schedule is completed by partnerships and LLCs taxable as partnerships that hold partial ownership interest in\nother partnerships, LLCs taxable as partnerships, and/or own disregarded entities, including single member limited\nliability companies (SMLLCs) that are disregarded.",
                ),
                instruction(
                    "ca.source_documents.2025_568_eo_instructions.section_0004",
                    "List the entities in which the taxpayer holds partial (less than 100%) ownership interest.",
                ),
            ],
        )

    owns_disregarded_entity = choice(
        context,
        "llc_owns_interest_in_disregarded_entity",
        label="Z Does this LLC own an interest in a business entity disregarded for tax purposes? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if owns_disregarded_entity == "yes":
        return outcome(
            "required",
            reason="Schedule EO (568) is required because the LLC holds an interest in a disregarded entity.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_568_eo_instructions.section_0003",
                    "This schedule is completed by partnerships and LLCs taxable as partnerships that hold partial ownership interest in\nother partnerships, LLCs taxable as partnerships, and/or own disregarded entities, including single member limited\nliability companies (SMLLCs) that are disregarded.",
                ),
                instruction(
                    "ca.source_documents.2025_568_eo_instructions.section_0005",
                    "List the disregarded entities in which the taxpayer holds full ownership interest of 100%.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule EO (568) is not applicable because the LLC does not hold an interest in another partnership or LLC and does not own a disregarded entity.",
        evidence=[
            instruction(
                "ca.source_documents.2025_568_eo_instructions.section_0003",
                "This schedule is completed by partnerships and LLCs taxable as partnerships that hold partial ownership interest in\nother partnerships, LLCs taxable as partnerships, and/or own disregarded entities, including single member limited\nliability companies (SMLLCs) that are disregarded.",
            ),
        ],
    )
