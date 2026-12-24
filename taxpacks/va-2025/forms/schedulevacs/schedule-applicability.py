@decision_rule(target="va.schedulevacs", kind="schedule")
def schedule_vacs_required(context):
    vacs_rule = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Use this Schedule if you are contributing all or part of your refund to more than five Commonwealth Savers (formerly Virginia529) accounts.",
    )
    vac_link = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Enter the total contribution amount for all Commonwealth Savers (formerly Virginia529) accounts on Schedule VAC, Line 6.",
    )
    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended Return",
    )
    if is_amended:
        return outcome(
            "not_applicable",
            reason="Supplemental Schedule VACS is part of Schedule VAC and cannot be submitted with an amended return.",
            evidence=[vacs_rule, vac_link],
        )
    form_760_tax_owed = semantic_value(context, "tax_you_owe", type="money")
    form_760py_tax_owed = semantic_value(context, "income_tax_owed", type="money")
    form_763_tax_owed = semantic_value(context, "income_tax_you_owe", type="money")
    if (
        (form_760_tax_owed is not None and form_760_tax_owed > dollars(0))
        or (form_760py_tax_owed is not None and form_760py_tax_owed > dollars(0))
        or (form_763_tax_owed is not None and form_763_tax_owed > dollars(0))
    ):
        return outcome(
            "not_applicable",
            reason="Schedule VACS contributions must come from a refund, and the return shows income tax owed.",
            evidence=[vacs_rule],
        )
    form_760_overpayment = semantic_value(context, "tax_overpayment", type="money")
    form_760py_overpayment = semantic_value(context, "overpayment_amount", type="money")
    form_763_overpayment = semantic_value(
        context, "form_763_overpayment_amount", type="money"
    )
    if form_760_overpayment is not None and form_760_overpayment > dollars(0):
        credited_to_estimated = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        if credited_to_estimated is None:
            credited_to_estimated = dollars(0)
        available_overpayment = form_760_overpayment - credited_to_estimated
    elif form_760py_overpayment is not None and form_760py_overpayment > dollars(0):
        credited_to_estimated = fact(
            context,
            "overpayment_credited_to_estimated_tax",
            type="money",
            label="Amount of overpayment on Line 28 to be CREDITED TO 2026 ESTIMATED INCOME TAX",
        )
        if credited_to_estimated is None:
            credited_to_estimated = dollars(0)
        available_overpayment = form_760py_overpayment - credited_to_estimated
    elif form_763_overpayment is not None and form_763_overpayment > dollars(0):
        credited_to_estimated = fact(
            context,
            "overpayment_credited_to_next_year_estimated_tax",
            type="money",
            label="Amount of overpayment you want credited to next year’s estimated tax",
        )
        if credited_to_estimated is None:
            credited_to_estimated = dollars(0)
        available_overpayment = form_763_overpayment - credited_to_estimated
    else:
        available_overpayment = dollars(0)
    if available_overpayment <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Schedule VACS contributions must come from a refund, and there is no available overpayment balance after amounts credited to estimated tax.",
            evidence=[vacs_rule],
        )
    contribute_savers = election(
        context,
        "contribute_to_commonwealth_savers",
        label="Elect to contribute all or part of your refund to one or more Commonwealth Savers (formerly Virginia529) accounts",
    )
    if not contribute_savers:
        return outcome(
            "not_applicable",
            reason="The taxpayer did not elect to contribute any portion of their refund to Commonwealth Savers accounts.",
            evidence=[vacs_rule],
        )
    more_than_five_accounts = fact(
        context,
        "commonwealth_savers.contributing_to_more_than_five_accounts",
        type="boolean",
        label="Are you contributing all or part of your refund to more than five Commonwealth Savers (formerly Virginia529) accounts?",
    )
    if more_than_five_accounts:
        return outcome(
            "required",
            reason="The taxpayer is contributing all or part of their refund to more than five Commonwealth Savers accounts, so supplemental Schedule VACS is required.",
            evidence=[vacs_rule, vac_link],
        )
    return outcome(
        "not_applicable",
        reason="The taxpayer is contributing to five or fewer Commonwealth Savers accounts, which can be reported directly on Schedule VAC.",
        evidence=[vacs_rule],
    )
