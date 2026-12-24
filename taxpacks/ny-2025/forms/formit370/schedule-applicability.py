@decision_rule(target="ny.formit370", kind="schedule")
def extension_of_time_to_file(context):
    if fact(
        context,
        "already_filed_original_return",
        type="boolean",
        label="Have you already filed your original 2025 New York State income tax return?",
    ):
        return outcome(
            "not_applicable",
            reason="You have already filed your original return, so an extension of time to file is not applicable.",
            evidence=[
                instruction(
                    "ny.source_documents.it370i_2025.section_0001",
                    "To get an automatic extension of time to file Form IT-201,\nResident Income Tax Return, or IT-203, Nonresident and\nPart-Year Resident Income Tax Return, file Form IT-370 on or\nbefore the due date of the return.",
                )
            ],
        )

    wants_extension = election(
        context,
        "request_extension",
        label="Do you need an automatic extension of time to file Form IT-201 or IT-203?",
    )

    if not wants_extension:
        return outcome(
            "not_applicable",
            reason="You are not requesting an extension of time to file Form IT-201 or IT-203.",
            evidence=[
                instruction(
                    "ny.source_documents.it370i_2025.section_0001",
                    "To get an automatic extension of time to file Form IT-201,\nResident Income Tax Return, or IT-203, Nonresident and\nPart-Year Resident Income Tax Return, file Form IT-370 on or\nbefore the due date of the return.",
                )
            ],
        )

    beyond_six_months = fact(
        context,
        "qualifies_extension_beyond_six_months",
        type="boolean",
        label="Do you qualify for and intend to claim an extension of time to file beyond six months?",
    )

    if beyond_six_months:
        return outcome(
            "required",
            reason="You qualify for an extension of time to file beyond six months and must file Form IT-370 on or before the filing deadline.",
            evidence=[
                instruction(
                    "ny.source_documents.it370i_2025.section_0003",
                    "If you qualify for an extension of time to file beyond six\nmonths, you must file Form IT-370 on or before the filing\ndeadline for your return.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-370 is required to obtain an automatic extension of time to file Form IT-201 or IT-203.",
        evidence=[
            instruction(
                "ny.source_documents.it370i_2025.section_0001",
                "To get an automatic extension of time to file Form IT-201,\nResident Income Tax Return, or IT-203, Nonresident and\nPart-Year Resident Income Tax Return, file Form IT-370 on or\nbefore the due date of the return.",
            )
        ],
    )
