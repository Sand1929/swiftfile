@decision_rule(target="md.form502cg", kind="schedule")
def form_502cg_requirement(context):
    fagi = semantic_value(context, "adjusted_gross_income_federal", type="money")
    if fagi is None:
        fagi = semantic_value(context, "adjusted_gross_income_federal_form_515", type="money")
    if fagi is None:
        fagi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Adjusted gross income from your federal return.",
        )

    fagi_threshold = dollars(350000)
    if fagi is None or fagi <= fagi_threshold:
        fagi_cite = instruction(
            "md.source_documents.2025_form_502cg.section_0001",
            "If your federal adjusted gross income is $350,000 or less or\nyou have no net capital gain income included in your Maryland\nadjusted gross income, you do not need to complete this form.",
        )
        return outcome(
            "not_applicable",
            reason="Federal adjusted gross income is $350,000 or less.",
            evidence=[fagi_cite],
        )

    net_capital_gain = fact(
        context,
        "net_capital_gain_income_in_maryland_agi",
        type="money",
        label="Net capital gain income included in Maryland adjusted gross income (Line 1c of Form 502 or Line 7 Column 2 of Form 505. If less than or equal to 0 enter 0 and go to Line 9.).",
    )
    if net_capital_gain is None:
        net_capital_gain = fact(
            context,
            "capital_gain_or_loss_federal",
            type="money",
            label="Capital gain or (loss)",
        )

    if net_capital_gain is None or net_capital_gain <= dollars(0):
        no_gain_cite = instruction(
            "md.source_documents.2025_form_502cg.section_0001",
            "If your federal adjusted gross income is $350,000 or less or\nyou have no net capital gain income included in your Maryland\nadjusted gross income, you do not need to complete this form.",
        )
        return outcome(
            "not_applicable",
            reason="No net capital gain income is included in Maryland adjusted gross income.",
            evidence=[no_gain_cite],
        )

    required_cite = instruction(
        "md.source_documents.2025_form_502cg.section_0001",
        "Complete Form 502CG if you or your spouse were required to\nfile a 2025 Maryland individual tax return AND:\n\n1. Reported a federal adjusted gross income of more than\n$350,000 on Line 1 of Form 502 or Line 17, Column 1, of\nForm 505; and\n\n2. Reported net capital gain income on federal Form 1040\nLine 7.",
    )
    return outcome(
        "required",
        reason="Federal adjusted gross income is greater than $350,000 and net capital gain income is reported in Maryland adjusted gross income.",
        evidence=[required_cite],
    )
