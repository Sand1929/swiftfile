@decision_rule(target="ca.form3832", kind="schedule")
def form_3832_filing_requirement(context):
    is_disregarded = choice(
        context,
        "llc_is_disregarded_entity",
        label="U (1) Is this LLC a business entity disregarded for tax purposes? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    num_members = fact(
        context,
        "maximum_number_of_members",
        type="whole_number",
        label="K Enter the maximum number of members in the LLC at any time during the year. For multiple member LLCs, attach a California Schedule K-1 (568) for each of these members",
    )

    if is_disregarded == "yes" or (num_members is not None and num_members <= 1):
        return outcome(
            "not_applicable",
            reason="Disregarded or single member LLCs sign the Single Member LLC Information and Consent on Form 568, Side 3 and do not complete form FTB 3832.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3832_instructions.section_0003",
                    "Single member LLCs do not complete form FTB 3832.",
                )
            ],
        )

    has_foreign = choice(
        context,
        "llc_has_foreign_nonresident_members",
        label="P (1) Does the LLC have any foreign (non-U.S.) nonresident members? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    has_domestic = choice(
        context,
        "llc_has_domestic_nonresident_members",
        label="P (2) Does the LLC have any domestic (non-foreign) nonresident members? - Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if has_foreign == "no" and has_domestic == "no":
        return outcome(
            "not_applicable",
            reason="The LLC does not have any nonresident members.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3832_instructions.section_0003",
                    "When a multiple member LLC has one or more members who are nonresidents of California, use form FTB 3832,",
                )
            ],
        )

    is_first_year = fact(
        context,
        "is_first_taxable_period_with_nonresident_members",
        type="boolean",
        label="Is this the first taxable period for which the LLC became subject to tax with nonresident members?",
    )

    if is_first_year:
        return outcome(
            "required",
            reason="Form FTB 3832 is required for the first taxable period for which the LLC became subject to tax with nonresident members.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3832_instructions.section_0004",
                    "The ﬁrst taxable period for which the LLC became subject to tax with nonresident members.",
                )
            ],
        )

    has_unsigned = fact(
        context,
        "has_nonresident_member_who_has_not_signed_consent",
        type="boolean",
        label="Did the LLC have a nonresident member who has not signed form FTB 3832?",
    )

    if has_unsigned:
        return outcome(
            "required",
            reason="Form FTB 3832 is required for any taxable period during which the LLC had a nonresident member who has not signed form FTB 3832.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3832_instructions.section_0004",
                    "Any taxable period during which the LLC had a nonresident member who has not signed form FTB 3832.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form FTB 3832 is not required because all nonresident members have previously signed consent.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3832_instructions.section_0004",
                "File form FTB 3832 for either of the following:",
            )
        ],
    )
