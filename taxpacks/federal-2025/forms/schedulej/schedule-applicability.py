@decision_rule(target="federal.schedulej", kind="schedule")
def schedule_j_filing_requirement(context):
    taxable_income = semantic_value(context, "taxable_income", type="money", blank="zero")
    if taxable_income <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Elected farm income cannot exceed taxable income, which is zero or less.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sj.section_0009",
                    "Your elected farm income can’t exceed your taxable income.",
                ),
            ],
        )

    elected_farm_income = fact(
        context,
        "schedulej.elected_farm_income",
        type="money",
        label="Enter your elected farm income. See instructions. Do not enter more than the amount on line 1",
    ) or dollars(0)

    if elected_farm_income <= dollars(0):
        return outcome(
            "not_applicable",
            reason="No elected farm income was elected for income averaging.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sj.section_0005",
                    "Use Schedule J (Form 1040) to elect to figure your 2025 income tax by averaging, over the previous 3 years (base years), all or part of your 2025 taxable income from your trade or business of farming or fishing.",
                ),
            ],
        )

    if elected_farm_income > taxable_income:
        return outcome(
            "not_applicable",
            reason="Elected farm income exceeds taxable income.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sj.section_0009",
                    "Your elected farm income can’t exceed your taxable income.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer elected to figure 2025 tax using income averaging for farming or fishing income.",
        evidence=[
            instruction(
                "federal.source_documents.i1040sj.section_0005",
                "Use Schedule J (Form 1040) to elect to figure your 2025 income tax by averaging, over the previous 3 years (base years), all or part of your 2025 taxable income from your trade or business of farming or fishing.",
            ),
        ],
    )
