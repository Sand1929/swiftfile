@decision_rule(target="ny.formit653", kind="schedule")
def pass_through_entity_tax_credit(context):
    claim_ptet_credit = election(
        context,
        "claim_ptet_credit",
        label="Do you elect to claim the pass-through entity tax (PTET) credit or New York City PTET credit?",
    )
    if not claim_ptet_credit:
        return outcome(
            "not_applicable",
            reason="You are not electing to claim the PTET credit or NYC PTET credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it653i_2025.section_0002",
                    "To claim one or both credits, complete this form and submit it\nwith your New York State personal income tax return.",
                )
            ],
        )

    entity_did_not_pay_or_identify = fact(
        context,
        "entity_did_not_pay_or_identify",
        type="boolean",
        label="Did your electing entity fail to pay the PTET or NYC PTET, or fail to provide sufficient information to identify you on its annual PTET return?",
    )
    if entity_did_not_pay_or_identify:
        return outcome(
            "not_applicable",
            reason="You cannot claim a credit if your electing entity does not pay the PTET or NYC PTET and provide sufficient information to identify you on its annual PTET return.",
            evidence=[
                instruction(
                    "ny.source_documents.it653i_2025.section_0003",
                    "You cannot claim a credit if your electing entity does not:\n• pay the PTET imposed under Article 24-A or the NYC PTET\nimposed under Article 24-B, and\n• provide sufficient information to identify you on its annual\nPTET return.",
                )
            ],
        )

    received_ptet_statement = fact(
        context,
        "received_ptet_statement",
        type="boolean",
        label="Did you receive a copy of Form IT-204-IP or an S corporation shareholder statement providing your specific PTET or NYC PTET credit amount?",
    )
    if not received_ptet_statement:
        return outcome(
            "not_applicable",
            reason="You did not receive the required Form IT-204-IP or S corporation shareholder statement providing your specific PTET or NYC PTET credit amount.",
            evidence=[
                instruction(
                    "ny.source_documents.it653i_2025.section_0002",
                    "If you are eligible for a pass-through entity tax (PTET) credit,\nNew York City pass-through entity tax (NYC PTET) credit, or\nboth, your electing entity must provide you with:\n• a copy of Form IT-204-IP, New York Partner’s Schedule K-1;\nor\n• an S corporation shareholder statement indicating your share\nof the PTET entity’s income, deductions, and credits, including\nthe PTET and NYC PTET credits.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-653 is required to claim the pass-through entity tax credit or New York City PTET credit.",
        evidence=[
            instruction(
                "ny.source_documents.it653i_2025.section_0002",
                "To claim one or both credits, complete this form and submit it\nwith your New York State personal income tax return.",
            )
        ],
    )
