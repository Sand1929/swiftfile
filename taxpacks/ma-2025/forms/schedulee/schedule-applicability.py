@decision_rule(target="ma.schedulee", kind="schedule")
def schedulee_decision(context):
    has_schedule_e_income_or_loss = fact(
        context,
        "taxpayer.has_rental_royalty_or_pass_through_income",
        type="boolean",
        label="Do you have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss?",
    )
    if has_schedule_e_income_or_loss is None:
        has_schedule_e_income_or_loss = (
            fact(context, "rents_received", type="money", label="Rents received") is not None
            or fact(context, "royalties_received", type="money", label="Royalties received") is not None
            or fact(context, "advertising_expense", type="money", label="Advertising expense") is not None
            or fact(context, "auto_and_travel_expense", type="money", label="Auto and travel expense") is not None
            or fact(context, "cleaning_and_maintenance_expense", type="money", label="Cleaning and maintenance expense") is not None
            or fact(context, "mortgage_interest_expense", type="money", label="Mortgage interest expense") is not None
            or fact(context, "depreciation_or_depletion_expense", type="money", label="Depreciation or depletion expense") is not None
            or fact(context, "net_farm_rental_income_or_loss", type="money", label="Net farm rental income or loss") is not None
            or fact(context, "passive_income", type="money", label="Passive income") is not None
            or fact(context, "passive_loss_allowed", type="money", label="Passive loss allowed") is not None
            or fact(context, "nonpassive_income", type="money", label="Nonpassive income") is not None
            or fact(context, "nonpassive_loss", type="money", label="Nonpassive loss") is not None
            or fact(context, "remic_income", type="money", label="REMIC income") is not None
            or fact(context, "remic_taxable_income_or_loss", type="money", label="REMIC taxable income or loss") is not None
            or fact(context, "estate_trust_passive_income", type="money", label="Estate or trust passive income") is not None
            or fact(context, "estate_trust_other_income", type="money", label="Estate or trust other income") is not None
            or fact(context, "estate_trust_deduction_or_loss", type="money", label="Estate or trust deduction or loss") is not None
        )
    if has_schedule_e_income_or_loss:
        return outcome(
            "required",
            reason="Taxpayers who have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss are required to file Schedule E.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_e.section_0001",
                    """Personal income taxpayers who have rental, royalty and REMIC income
or loss and farm rental income and expenses; income or loss from part-
nerships and S corporations; and income or loss from grantortype trusts
and non-Massachusetts estates or trusts are required to report income
or loss from these sources on a Schedule E.""",
                )
            ],
        )
    return outcome(
        "not_applicable",
        reason="Taxpayers without rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss are not required to file Schedule E.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_e.section_0001",
                """Personal income taxpayers who have rental, royalty and REMIC income
or loss and farm rental income and expenses; income or loss from part-
nerships and S corporations; and income or loss from grantortype trusts
and non-Massachusetts estates or trusts are required to report income
or loss from these sources on a Schedule E.""",
            )
        ],
    )
