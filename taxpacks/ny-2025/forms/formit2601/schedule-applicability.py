@decision_rule(target="ny.formit2601", kind="schedule")
def form_it2601(context):
    has_accruals = fact(
        context,
        "has_special_accruals_on_change_of_residence",
        type="boolean",
        label="Did your status change from a New York State (or New York City) resident to a nonresident, and do you have items of income, gain, loss, or deduction subject to special accruals?",
    )
    if not has_accruals:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not change resident status to nonresident with items subject to special accruals.",
            evidence=[
                instruction(
                    "ny.source_documents.it260i_2025.section_0001",
                    """If your status changes from a New York State resident to a
nonresident, you must accrue on your New York State part‑year
or full‑year resident return any items of income, gain, loss, or
deduction that under an accrual method of accounting would
be reportable at the time of the change of residence.""",
                )
            ],
        )

    elect_collateral = election(
        context,
        "elect_collateral_security",
        label="Do you elect to file acceptable collateral security with Form IT-260.1 in place of Form IT-260 or making special accruals on your return?",
    )
    if elect_collateral:
        return outcome(
            "required",
            reason="Taxpayer changed resident status to nonresident with special accruals and elected to file collateral security on Form IT-260.1.",
            evidence=[
                instruction(
                    "ny.source_documents.it260i_2025.section_0002",
                    """In place of Form IT-260, you may file collateral security
acceptable to the department. If you decide to file collateral
security, you must submit it in triplicate with a properly
executed collateral agreement on Form IT‑260.1, Change of
Resident Status – Special Accruals, also in triplicate.""",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer did not elect to file collateral security on Form IT-260.1.",
        evidence=[
            instruction(
                "ny.source_documents.it260i_2025.section_0002",
                """In place of Form IT-260, you may file collateral security
acceptable to the department. If you decide to file collateral
security, you must submit it in triplicate with a properly
executed collateral agreement on Form IT‑260.1, Change of
Resident Status – Special Accruals, also in triplicate.""",
            )
        ],
    )
