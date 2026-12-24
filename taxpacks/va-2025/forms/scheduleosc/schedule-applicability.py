@decision_rule(target="va.scheduleosc", kind="schedule")
def schedule_osc_requirement(context):
    claim_credit = election(
        context,
        "claim_credit_taxes_paid_to_another_state",
        label="Elect to claim a credit for taxes paid to another state",
    )
    if claim_credit:
        return outcome(
            "required",
            reason="Schedule OSC must be submitted to claim a credit for taxes paid to another state.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0004",
                    "A separate computation and related documentation must\nbe submitted for each state for which a credit is claimed\nusing Schedule OSC.",
                )
            ],
        )
    if not claim_credit:
        qual_tax_1 = fact(
            context,
            "qualifying_tax_liability.credit_computation_1",
            type="money",
            label="Qualifying tax liability paid to other state (Credit Computation 1)",
        )
        if qual_tax_1 is not None and qual_tax_1 > dollars(0):
            return outcome(
                "required",
                reason="Schedule OSC reports qualifying tax liability paid to another state, so Schedule OSC is required.",
                evidence=[
                    instruction(
                        "va.source_documents.2025_form_760_instructions.section_0004",
                        "A separate computation and related documentation must\nbe submitted for each state for which a credit is claimed\nusing Schedule OSC.",
                    )
                ],
            )
    return outcome(
        "not_applicable",
        reason="Taxpayer is not claiming a credit for taxes paid to another state.",
        evidence=[
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0001",
                "This credit applies only to income taxes paid to other states.",
            )
        ],
    )
