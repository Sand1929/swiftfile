@decision_rule(target="md.form502s", kind="schedule")
def historic_revitalization_tax_credit(context):
    recapture_year = choice(
        context,
        "md.form502s.recapture_year",
        label="Recapture year (if applicable)",
        options={
            "none": "None",
            "first": "First year",
            "second": "Second year",
            "third": "Third year",
            "fourth": "Fourth year",
            "fifth": "Fifth year",
        },
    )
    recapture_credit = fact(
        context,
        "historic_revitalization_credit_subject_to_recapture",
        type="money",
        label="Historic revitalization credit subject to recapture",
    )

    if (
        recapture_year != "none"
        and recapture_credit is not None
        and recapture_credit > dollars(0)
    ):
        return outcome(
            "required",
            reason="A recapture of the Maryland historic revitalization tax credit must be reported on Form 502S.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502s.section_0007",
                    "A recapture must be made on the tax return for the tax year in which the disqualifying work or the disposal of a certified rehabilitation is done.",
                )
            ],
        )

    certified_expenditures = fact(
        context,
        "certified_rehabilitation_expenditures",
        type="money",
        label="Certified rehabilitation expenditures",
    )
    credit_derived = fact(
        context,
        "credit_derived_from_other_entity",
        type="boolean",
        label="Check here if this credit is derived from an entity other than that shown above.",
    )

    if (
        certified_expenditures is not None
        and certified_expenditures > dollars(0)
    ) or (credit_derived is True):
        return outcome(
            "optional",
            reason="Form 502S may be filed to calculate and claim the Maryland historic revitalization tax credit.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502s.section_0002",
                    "Form 502S is used to calculate allowable tax credits for the rehabilitation of certified historic structures located in Maryland and completed in the tax year which begins January 1, 2025 through December 31, 2025.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer has no certified rehabilitation expenditures, no credit derived from another entity, and no credit subject to recapture.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502s.section_0002",
                "Form 502S is used to calculate allowable tax credits for the rehabilitation of certified historic structures located in Maryland and completed in the tax year which begins January 1, 2025 through December 31, 2025.",
            )
        ],
    )
