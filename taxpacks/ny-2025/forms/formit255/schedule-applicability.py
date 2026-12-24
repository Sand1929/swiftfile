@decision_rule(target="ny.formit255", kind="schedule")
def solar_energy_system_equipment_credit(context):
    has_solar_expenditures = fact(
        context,
        "has_solar_expenditures",
        type="boolean",
        label="Did you incur qualified solar energy system equipment expenditures for your principal residence in New York State?",
    )
    has_solar_carryover = fact(
        context,
        "has_solar_carryover",
        type="boolean",
        label="Do you have a carryover of solar energy system equipment credit from a preceding year?",
    )

    if not (has_solar_expenditures or has_solar_carryover):
        if has_solar_expenditures is None and has_solar_carryover is None:
            purch_exp = fact(
                context,
                "solar_equipment_purchase_qualified_expenditures",
                type="money",
                label="Qualified solar energy system equipment purchase expenditures",
            )
            prior_cf = fact(
                context,
                "solar_equipment_prior_year_carryover_credit",
                type="money",
                label="Carryover of solar energy system equipment credit from preceding year",
            )
            if (purch_exp is not None and purch_exp > dollars(0)) or (prior_cf is not None and prior_cf > dollars(0)):
                return outcome(
                    "required",
                    reason="Taxpayer reported qualified solar energy system equipment expenditures or prior-year carryover credit.",
                    evidence=[
                        instruction(
                            "ny.source_documents.it255i_2025.section_0002",
                            "Tax Law § 606(g-1) provides for the solar energy system\nequipment credit. The credit is allowed for certain solar energy\nsystem equipment expenditures. To qualify for the credit, the\nsolar energy system must use solar radiation to produce energy\nfor heating, cooling, hot water, or electricity for residential use.\nThe equipment must be installed and used at your principal\nresidence in New York State.",
                        )
                    ],
                )
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have qualified solar energy system equipment expenditures or a carryover credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it255i_2025.section_0002",
                    "Tax Law § 606(g-1) provides for the solar energy system\nequipment credit. The credit is allowed for certain solar energy\nsystem equipment expenditures. To qualify for the credit, the\nsolar energy system must use solar radiation to produce energy\nfor heating, cooling, hot water, or electricity for residential use.\nThe equipment must be installed and used at your principal\nresidence in New York State.",
                )
            ],
        )

    claim_solar_credit = election(
        context,
        "claim_solar_credit",
        label="Do you elect to claim the solar energy system equipment credit?",
    )

    if claim_solar_credit:
        return outcome(
            "required",
            reason="Taxpayer qualifies for and elects to claim the solar energy system equipment credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it255i_2025.section_0008",
                    "Enter the amount from line 7 on Form IT-201-ATT, line 5, or\nForm IT-203-ATT, line 6.",
                )
            ],
        )

    return outcome(
        "optional",
        reason="Taxpayer is eligible for the solar energy system equipment credit but did not elect to claim it.",
        evidence=[
            instruction(
                "ny.source_documents.it255i_2025.section_0003",
                "You cannot request a refund for any unused portion of this\ncredit; however, you may carry it forward for up to five years.",
            )
        ],
    )
