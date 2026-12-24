@decision_rule(target="ny.formit195", kind="schedule")
def it195_requirement(context):
    deposit_account_1 = (fact(
        context,
        "nys_529_deposit_amount.account_1",
        type="money",
        label="Amount to be deposited in first account (see instructions)",
    ) or dollars(0))
    deposit_account_2 = (fact(
        context,
        "nys_529_deposit_amount.account_2",
        type="money",
        label="Amount to be deposited in second account",
    ) or dollars(0))
    deposit_account_3 = (fact(
        context,
        "nys_529_deposit_amount.account_3",
        type="money",
        label="Amount to be deposited in third account",
    ) or dollars(0))

    if (
        deposit_account_1 > dollars(0)
        or deposit_account_2 > dollars(0)
        or deposit_account_3 > dollars(0)
    ):
        return outcome(
            "required",
            reason="Taxpayer elected to directly deposit all or a portion of their refund into a NYS 529 college savings account.",
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0001",
                    "You must complete Form IT-195 and submit it with your return if\nyou want to directly deposit all or a portion of your refund in up to\nthree NYS 529 college savings accounts.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer is not allocating any refund to NYS 529 college savings accounts.",
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0001",
                "You must complete Form IT-195 and submit it with your return if\nyou want to directly deposit all or a portion of your refund in up to\nthree NYS 529 college savings accounts.",
            )
        ],
    )
