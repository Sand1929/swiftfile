@decision_rule(target="va.schedulevac", kind="schedule")
def schedulevac(context):
    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended Return",
    )
    if is_amended:
        return outcome(
            "not_applicable",
            reason="Schedule VAC cannot be submitted with an amended return.",
            evidence=[
                instruction(
                    "va.source_documents.2025_schedule_vac.section_0001",
                    "Do not\nsubmit this form if you are filing an amended return.",
                )
            ],
        )

    overpayment_760 = semantic_value(context, "tax_overpayment", type="money")
    overpayment_760py = semantic_value(context, "overpayment_amount", type="money")
    overpayment_763 = semantic_value(context, "form_763_overpayment_amount", type="money")
    if overpayment_760 is not None:
        credited = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        if credited is None:
            credited = dollars(0)
        overpayment_balance_available = max(dollars(0), overpayment_760 - credited)
    elif overpayment_760py is not None:
        credited = fact(
            context,
            "overpayment_credited_to_estimated_tax",
            type="money",
            label="Amount of overpayment on Line 28 to be CREDITED TO 2026 ESTIMATED INCOME TAX",
        )
        if credited is None:
            credited = dollars(0)
        overpayment_balance_available = max(dollars(0), overpayment_760py - credited)
    elif overpayment_763 is not None:
        credited = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        if credited is None:
            credited = dollars(0)
        overpayment_balance_available = max(dollars(0), overpayment_763 - credited)
    else:
        overpayment_balance_available = dollars(0)
    commonwealth_savers_limit = instruction(
        "va.source_documents.2025_schedule_vac.section_0002",
        "Enter the overpayment amount computed on your return less the amount credited\nto estimated tax for next year. The total contribution amount in Section B below may\nnot exceed this amount.",
    )
    commonwealth_savers_general = instruction(
        "va.source_documents.2025_schedule_vac.section_0001",
        "Complete Section I below to contribute all or part of your refund to one or more Commonwealth Savers (formerly Virginia529) accounts.",
    )
    voluntary_general = instruction(
        "va.source_documents.2025_schedule_vac.section_0001",
        "To contribute to other voluntary contribution organizations listed in the income tax instructions, complete Section II on Page 2.",
    )
    voluntary_refund_or_payment = instruction(
        "va.source_documents.2025_schedule_vac.section_0003",
        "C Voluntary Contributions to be made from your refund or\n\ntax payment. See instructions for details.",
    )

    if overpayment_balance_available > dollars(0):
        elect_commonwealth_savers = election(
            context,
            "contribute_to_commonwealth_savers",
            label="Elect to contribute all or part of your refund to one or more Commonwealth Savers (formerly Virginia529) accounts",
        )
        if elect_commonwealth_savers:
            return outcome(
                "required",
                reason="Taxpayer has an available overpayment balance and elected to contribute all or part of their refund to Commonwealth Savers accounts.",
                evidence=[
                    commonwealth_savers_general,
                    commonwealth_savers_limit,
                ],
            )

    elect_voluntary_contributions = election(
        context,
        "contribute_to_voluntary_organizations",
        label="Elect to contribute to other voluntary contribution organizations listed in the income tax instructions",
    )
    if elect_voluntary_contributions:
        return outcome(
            "required",
            reason="Taxpayer elected to contribute to other voluntary contribution organizations.",
            evidence=[
                voluntary_general,
                voluntary_refund_or_payment,
            ],
        )

    if overpayment_balance_available <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Taxpayer has no overpayment balance available for Commonwealth Savers contributions and is not contributing to other voluntary contribution organizations.",
            evidence=[
                commonwealth_savers_limit,
                voluntary_general,
                voluntary_refund_or_payment,
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer is not contributing to Commonwealth Savers accounts or other voluntary contribution organizations.",
        evidence=[
            commonwealth_savers_general,
            voluntary_general,
        ],
    )
