@decision_rule(target="ca.schedules", kind="schedule")
def schedule_s_requirement(context):
    claim_other_state_tax_credit = election(
        context,
        "claim_other_state_tax_credit",
        label="Do you want to claim the California Other State Tax Credit?",
    )
    if claim_other_state_tax_credit:
        return outcome(
            "required",
            reason="Schedule S is required to claim the other state tax credit.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_s_instructions.section_0001",
                    "You must attach Schedule S, Other State Tax Credit, and a copy of your tax return(s) ﬁled with the other state(s) to your California tax return.",
                )
            ],
        )
    return outcome(
        "not_applicable",
        reason="Schedule S is not applicable because the taxpayer is not claiming the other state tax credit.",
        evidence=[
            instruction(
                "ca.source_documents.2025_540_s_instructions.section_0002",
                "If you are an individual ﬁling a California personal income tax return or an estate or trust ﬁling a California ﬁduciary income tax return, use Schedule S to claim a credit against California tax for net income taxes imposed by and paid to another state or U.S. possession.",
            )
        ],
    )
