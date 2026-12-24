@decision_rule(target="md.form502inj", kind="schedule")
def form502inj(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )

    if filing_status != "married_filing_jointly":
        return outcome(
            "not_applicable",
            reason="An injured spouse claim may only be filed when filing a joint return with the spouse owing the debt.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502inj.section_0001",
                    "Filed a joint return with the spouse owing the debt;",
                ),
            ],
        )

    claim_injured_spouse = election(
        context,
        "claim_injured_spouse_relief",
        label="Do you elect to file an injured spouse claim?",
    )

    if not claim_injured_spouse:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not claim to be an injured spouse.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502inj.section_0006",
                    "An Injured Spouse Claim Form must be submitted for each\nyear that you claim to be an injured spouse. An injured\nspouse form must be submitted with your Maryland tax\nreturn.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer filed a joint return and elected to claim injured spouse relief.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502inj.section_0001",
                "Filed a joint return with the spouse owing the debt;",
            ),
            instruction(
                "md.source_documents.2025_form_502inj.section_0006",
                "An Injured Spouse Claim Form must be submitted for each\nyear that you claim to be an injured spouse. An injured\nspouse form must be submitted with your Maryland tax\nreturn.",
            ),
        ],
    )
