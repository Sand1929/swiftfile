@decision_rule(target="ny.formit245", kind="schedule")
def volunteer_firefighters_credit(context):
    resident = choice(
        context,
        "nys_resident_full_year",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if resident != "yes":
        return outcome(
            "not_applicable",
            reason="You must be a full-year New York State resident to claim the volunteer firefighters' and ambulance workers' credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it245i_2025.section_0002",
                    "• a full-year New York State resident for the tax year, and",
                ),
            ],
        )

    taxpayer_qualifying = choice(
        context,
        "taxpayer_qualifying_volunteer",
        label="Were you an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services (see instructions)?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint",
            "married_filing_separately": "Married filing separate",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    qualifies = False
    if taxpayer_qualifying == "yes":
        qualifies = True

    if status == "married_filing_jointly":
        spouse_qualifying = choice(
            context,
            "spouse_qualifying_volunteer",
            label="If your filing status is Married filing joint return, was your spouse an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services (see instructions)?",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        if spouse_qualifying == "yes":
            qualifies = True

    if qualifies:
        return outcome(
            "required",
            reason="Form IT-245 must be filed with Form IT-201 to claim the volunteer firefighters' and ambulance workers' credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it245i_2025.section_0004",
                    "File Form IT-245 with your Form IT-201, Resident Income Tax\nReturn.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Neither taxpayer nor spouse is an active volunteer firefighter or ambulance worker without a real property tax exemption.",
        evidence=[
            instruction(
                "ny.source_documents.it245i_2025.section_0002",
                "• an active volunteer firefighter or volunteer ambulance worker\nfor the entire tax year.",
            ),
            instruction(
                "ny.source_documents.it245i_2025.section_0002",
                "If you receive a real property tax exemption that relates to your\nvolunteer service, you cannot claim the volunteer firefighters’\nand ambulance workers’ credit.",
            ),
        ],
    )
