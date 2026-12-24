@decision_rule(target="ny.formit201v", kind="schedule")
def formit201v(context):
    amount_owed = semantic_value(context, "amount_you_owe", type="money")
    if amount_owed is None or amount_owed <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Taxpayer does not owe an amount on Form IT-201.",
            evidence=[
                instruction(
                    "ny.source_documents.it201v_2025_fill_in.section_0001",
                    "IT-201-V (12/25) (back)",
                )
            ],
        )

    pay_efw = fact(
        context,
        "pay_by_electronic_funds_withdrawal",
        type="boolean",
        label="To pay by electronic funds withdrawal, mark an X in the box and fill in lines 83 and 84",
    )
    if pay_efw:
        return outcome(
            "not_applicable",
            reason="Taxpayer is paying the balance due by electronic funds withdrawal; Form IT-201-V is not needed.",
            evidence=[
                instruction(
                    "ny.source_documents.it201v_2025_fill_in.section_0001",
                    "IT-201-V (12/25) (back)",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer owes tax on Form IT-201 and is not paying by electronic funds withdrawal; payment voucher Form IT-201-V is required.",
        evidence=[
            instruction(
                "ny.source_documents.it201v_2025_fill_in.section_0001",
                "IT-201-V (12/25) (back)",
            )
        ],
    )
