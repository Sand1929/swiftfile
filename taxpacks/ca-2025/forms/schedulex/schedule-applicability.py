@decision_rule(target="ca.schedulex", kind="schedule")
def schedule_x_requirement(context):
    form540nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540nr_personal_exemptions = semantic_value(
        context,
        "ca.form540nr.personal_exemption_count",
        type="whole_number",
    )
    form540nr_taxpayer_name = semantic_value(
        context,
        "ca.form540nr.taxpayer.name",
        type="text",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form540_2ez_total_income = semantic_value(
        context,
        "total_income",
        type="money",
    )

    is_form540nr_active = (
        (
            form540nr_agi is not None
            or form540nr_personal_exemptions is not None
            or form540nr_taxpayer_name is not None
        )
        and form540_agi is None
        and form540_2ez_total_income is None
    )

    if is_form540nr_active:
        is_amended = fact(
            context,
            "ca.form540nr.is_amended_return",
            type="boolean",
            label="Check here if this is an AMENDED return.",
        )
    else:
        is_amended = fact(
            context,
            "is_amended_return",
            type="boolean",
            label="Check here if this is an AMENDED return.",
        )

    attach_evidence = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0004",
        "Attach Schedule X to your completed amended tax returns:",
    )

    if is_amended:
        return outcome(
            "required",
            reason="Schedule X is required when filing an amended California personal income tax return.",
            evidence=[attach_evidence],
        )

    return outcome(
        "not_applicable",
        reason="Schedule X is only applicable when filing an amended tax return.",
        evidence=[attach_evidence],
    )
