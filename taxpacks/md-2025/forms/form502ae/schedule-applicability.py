@decision_rule(target="md.form502ae", kind="schedule")
def form_502ae(context):
    subtraction_amount = fact(
        context,
        "form_502ae.subtraction_amount",
        type="money",
        label="7. Amount of subtraction claimed for income derived within arts and entertainment district(s) (Include this amount on line dd of Form 502SU or line dd of Form 505SU.)",
    )

    if subtraction_amount is not None and subtraction_amount > dollars(0):
        return outcome(
            "required",
            reason="Form 502AE is required because a subtraction is claimed for income derived within an arts and entertainment district.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502ae.section_0003",
                    "You must attach to your Maryland return a completed Form 502AE.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form 502AE is not applicable because no subtraction is claimed for income derived within an arts and entertainment district.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502ae.section_0002",
                "A qualifying residing artist may claim a subtraction for income\n"
                "derived from the sale, publication, production or performance of an\n"
                "artistic work within an arts and entertainment district, if the artist\n"
                "created that artistic work within any arts and entertainment district.",
            ),
        ],
    )
