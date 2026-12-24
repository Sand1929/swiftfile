@decision_rule(target="md.form505nr", kind="schedule")
def form_505nr_requirement(context):
    taxable_net_income_505 = semantic_value(context, "nonresident_taxable_net_income", type="money")
    taxable_net_income_515 = semantic_value(context, "local_nonresident_taxable_net_income", type="money")

    if (
        (taxable_net_income_505 is not None and taxable_net_income_505 > dollars(0))
        or (taxable_net_income_515 is not None and taxable_net_income_515 > dollars(0))
    ):
        return outcome(
            "required",
            reason="Form 505NR is required to figure Maryland tax for nonresidents filing Form 505 or Form 515.",
            evidence=[
                instruction("md.source_documents.2025_form_505nr.section_0004", "Enter the taxable net income from Form 505,\nLine 31 or Form 515, Line 32.")
            ]
        )

    return outcome(
        "not_applicable",
        reason="Form 505NR is not applicable because the taxpayer has no positive nonresident taxable net income on Form 505 or Form 515.",
        evidence=[
            instruction("md.source_documents.2025_form_505nr.section_0001", "Using Form 505NR, Nonresident Income Tax Calculation,\nfollow the line-by-line instructions below to figure your\nMaryland tax.")
        ]
    )
