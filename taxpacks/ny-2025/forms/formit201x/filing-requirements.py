@decision_rule(target="ny.formit201x", kind="filing")
def form_it201x_filing_requirement(context):
    already_filed = fact(
        context,
        "already_filed_original_return",
        type="boolean",
        label="Have you already filed your original 2025 New York State income tax return?",
    )
    if not already_filed:
        return outcome(
            "not_required",
            reason="Form IT-201-X cannot be filed unless your original return has already been filed.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "Unless you have already filed your original return, do not file Form IT-201-X.",
                )
            ],
        )

    strictly_protesting = fact(
        context,
        "filing_strictly_to_protest_assessment",
        type="boolean",
        label="Are you filing an amended return strictly to protest an assessment from the Tax Department?",
    )
    if strictly_protesting:
        return outcome(
            "not_required",
            reason="Do not file Form IT-201-X strictly to protest an assessment from the Tax Department.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "Do not file an amended return on Form IT-201-X to protest a paid assessment that was based on a statement of audit changes. If you receive an assessment from the Tax Department, do not file an amended return strictly to protest the assessment. Follow the instructions you receive with the assessment.",
                )
            ],
        )

    is_resident = fact(
        context,
        "is_nys_resident_amended_return",
        type="boolean",
        label="Are you filing an amended return as a New York State resident?",
    )
    if not is_resident:
        return outcome(
            "not_required",
            reason="Form IT-201-X is for New York State residents. Nonresidents and part-year residents file Form IT-203-X.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "To determine which amended return to file (Form IT-201-X or IT-203-X), see the instructions for 2025 Form IT-201.",
                )
            ],
        )

    made_error = fact(
        context,
        "made_error_on_original_return",
        type="boolean",
        label="Did you make an error when you filed your original 2025 New York State income tax return?",
    )
    if made_error:
        return outcome(
            "must_file",
            reason="You must file an amended return because you made an error on your original 2025 New York State return.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "• You made an error when you filed your original 2025 New York State income tax return.",
                )
            ],
        )

    irs_changes = fact(
        context,
        "irs_changes_to_federal_return",
        type="boolean",
        label="Did the Internal Revenue Service (IRS) make changes to your 2025 federal return?",
    )
    if irs_changes:
        return outcome(
            "must_file",
            reason="You must file an amended return because the IRS made changes to your 2025 federal return.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "• The Internal Revenue Service (IRS) made changes to your 2025 federal return.",
                )
            ],
        )

    protective_claim = fact(
        context,
        "need_to_file_protective_claim",
        type="boolean",
        label="Do you need to file a protective claim for 2025?",
    )
    if protective_claim:
        return outcome(
            "must_file",
            reason="You must file an amended return because you need to file a protective claim for 2025.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "• You need to file a protective claim for 2025.",
                )
            ],
        )

    nol_carryback = fact(
        context,
        "need_to_report_nol_carryback",
        type="boolean",
        label="Do you need to report a net operating loss (NOL) carryback for 2025?",
    )
    if nol_carryback:
        return outcome(
            "must_file",
            reason="You must file an amended return because you need to report an NOL carryback for 2025.",
            evidence=[
                instruction(
                    "ny.source_documents.it201xi_2025.section_0003",
                    "• You need to report a net operating loss (NOL) carryback for 2025.",
                )
            ],
        )

    amended_federal = choice(
        context,
        "filed_amended_federal_return",
        label="Did you file an amended federal return? (see instructions) Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if amended_federal == "yes":
        federal_amendment_affects_ny = fact(
            context,
            "federal_amendment_affects_ny_return",
            type="boolean",
            label="Did you file an amended federal return to change federal income, taxable amount, lump-sum distributions, credits, or Canadian foreign tax credit?",
        )
        if federal_amendment_affects_ny:
            return outcome(
                "must_file",
                reason="You must file an amended New York State return because you filed an amended federal return changing items affecting your New York State return.",
                evidence=[
                    instruction(
                        "ny.source_documents.it201xi_2025.section_0003",
                        "If you file an amended federal return to make changes to any of the following, you must file an amended New York State return within 90 days of the date you amend your federal return:",
                    )
                ],
            )

    return outcome(
        "not_required",
        reason="You are not required to file Form IT-201-X.",
        evidence=[
            instruction(
                "ny.source_documents.it201xi_2025.section_0003",
                "You must file an amended 2025 New York State return if:",
            )
        ],
    )
