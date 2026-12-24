@decision_rule(target="ny.formit203x", kind="filing")
def formit203x_filing(context):
    if not fact(
        context,
        "already_filed_original_return",
        type="boolean",
        label="Have you already filed your original 2025 New York State income tax return?",
    ):
        return outcome(
            "not_required",
            reason="An amended return cannot be filed before filing the original return.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "Unless you have already filed your original return, do not file\nForm IT-203-X.",
                )
            ],
        )

    if fact(
        context,
        "filing_strictly_to_protest_assessment",
        type="boolean",
        label="Are you filing an amended return strictly to protest an assessment from the Tax Department?",
    ):
        return outcome(
            "not_required",
            reason="Form IT-203-X cannot be used strictly to protest an assessment.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "If you receive an assessment from the Tax\nDepartment, do not file an amended return strictly to protest\nthe assessment.",
                )
            ],
        )

    if fact(
        context,
        "is_nys_resident_amended_return",
        type="boolean",
        label="Are you filing an amended return as a New York State resident?",
    ):
        return outcome(
            "not_required",
            reason="Full-year New York State residents file Form IT-201-X rather than Form IT-203-X.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "To determine which amended return to file (Form IT-203-X or\nForm IT-201-X), see the instructions for 2025 Form IT-203.",
                )
            ],
        )

    if fact(
        context,
        "made_error_on_original_return",
        type="boolean",
        label="Did you make an error when you filed your original 2025 New York State income tax return?",
    ):
        return outcome(
            "must_file",
            reason="You must file an amended return because you made an error on your original New York State return.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "You must file an amended 2025 New York State return if:\n• You made an error when you filed your original 2025\nNew York State income tax return.",
                )
            ],
        )

    if fact(
        context,
        "irs_changes_to_federal_return",
        type="boolean",
        label="Did the Internal Revenue Service (IRS) make changes to your 2025 federal return?",
    ):
        return outcome(
            "must_file",
            reason="You must file an amended return because the IRS made changes to your federal return.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "• The Internal Revenue Service (IRS) made changes to your\n2025 federal return.",
                )
            ],
        )

    if fact(
        context,
        "need_to_file_protective_claim",
        type="boolean",
        label="Do you need to file a protective claim for 2025?",
    ):
        return outcome(
            "must_file",
            reason="You must file an amended return to file a protective claim for 2025.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "• You need to file a protective claim for 2025.",
                )
            ],
        )

    if fact(
        context,
        "need_to_report_nol_carryback",
        type="boolean",
        label="Do you need to report a net operating loss (NOL) carryback for 2025?",
    ):
        return outcome(
            "must_file",
            reason="You must file an amended return to report a net operating loss carryback for 2025.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "• You need to report a net operating loss (NOL) carryback\nfor 2025.",
                )
            ],
        )

    if fact(
        context,
        "federal_amendment_affects_ny_return",
        type="boolean",
        label="Did you file an amended federal return to change federal income, taxable amount, lump-sum distributions, credits, or Canadian foreign tax credit?",
    ):
        return outcome(
            "must_file",
            reason="You must file an amended return because you filed an amended federal return affecting New York State tax items.",
            evidence=[
                instruction(
                    "ny.source_documents.it203xi_2025.section_0003",
                    "If you file an amended federal return to make changes to any of\nthe following, you must file an amended New York State return\nwithin 90 days of the date you amend your federal return:",
                )
            ],
        )

    return outcome(
        "not_required",
        reason="You are not required to file an amended return because none of the conditions requiring an amendment apply.",
        evidence=[
            instruction(
                "ny.source_documents.it203xi_2025.section_0003",
                "You must file an amended 2025 New York State return if:\n• You made an error when you filed your original 2025\nNew York State income tax return.\n• The Internal Revenue Service (IRS) made changes to your\n2025 federal return.\n• You need to file a protective claim for 2025.\n• You need to report a net operating loss (NOL) carryback\nfor 2025.",
            )
        ],
    )
