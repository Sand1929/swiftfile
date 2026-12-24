@decision_rule(target="ny.formit2105", kind="schedule")
def formit2105(context):
    pay_electronically = fact(
        context,
        "pay_estimated_tax_electronically",
        type="boolean",
        label="Are you paying your estimated tax electronically (online by ACH debit or credit card)?",
    )
    if pay_electronically:
        return outcome(
            "not_applicable",
            reason="Do not send Form IT-2105 if you are paying your estimated tax electronically by ACH debit or credit card.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105i_2025.section_0002",
                    "Visit us on the Web at www.tax.ny.gov to pay your estimated tax electronically instead of using Form IT-2105.",
                ),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0015",
                    "Do not send a voucher if you are making your payment by ACH debit.",
                ),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0015",
                    "If you pay by credit card, do not mail in this payment voucher.",
                ),
            ],
        )

    including_payment = fact(
        context,
        "including_payment_with_voucher",
        type="boolean",
        label="Are you including a payment (check or money order) with Form IT-2105?",
    )
    if not including_payment:
        return outcome(
            "not_applicable",
            reason="Do not send Form IT-2105 unless you are including a payment.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105i_2025.section_0015",
                    "Do not send the voucher unless you are including a payment.",
                ),
            ],
        )

    prior_year_no_tax_liability = fact(
        context,
        "prior_year_no_tax_liability",
        type="boolean",
        label="Did you have no New York State, New York City, Yonkers, or MCTMT tax liability for the full 12-month preceding tax year?",
    )
    if prior_year_no_tax_liability:
        return outcome(
            "optional",
            reason="You had no tax liability for the preceding tax year and are not required to make estimated tax payments, but you may voluntarily submit Form IT-2105 with your payment.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105i_2025.section_0012",
                    "The penalty will not apply if you are a New York State resident (or a nonresident or part-year resident with New York source income) and you had no tax liability for the full 12-month preceding tax year.",
                ),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0015",
                    "Do not send the voucher unless you are including a payment.",
                ),
            ],
        )

    expects_to_owe_income_tax = fact(
        context,
        "expects_to_owe_at_least_300",
        type="boolean",
        label="Do you expect to owe, after subtracting withholding, other estimated tax payments, and credits, at least $300 of either New York State, New York City, or Yonkers tax for 2025?",
    )
    expects_to_owe_mctmt = fact(
        context,
        "expects_to_owe_mctmt",
        type="boolean",
        label="Do you expect to owe any MCTMT for the tax year after subtracting any estimated MCTMT paid on your behalf by a partnership?",
    )

    if expects_to_owe_income_tax:
        return outcome(
            "required",
            reason="You expect to owe at least $300 of New York State, New York City, or Yonkers tax and must make estimated tax payments using Form IT-2105.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105i_2025.section_0004",
                    "Generally you must pay estimated income tax if you expect to owe, after subtracting your withholding, estimated tax paid with Form IT-2663 and/or IT-2664, estimated income tax paid on your behalf by a partnership or S corporation, and credits, at least $300 of either New York State, New York City, or Yonkers tax for 2025.",
                ),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0041",
                    "If any amount on this line, columns A, B, or C, is $300 or more, or if any amount is shown in column D, fill out and file the payment voucher along with your payment.",
                ),
            ],
        )

    if expects_to_owe_mctmt:
        return outcome(
            "required",
            reason="You expect to owe MCTMT and must make estimated tax payments using Form IT-2105.",
            evidence=[
                instruction(
                    "ny.source_documents.it2105i_2025.section_0005",
                    "Generally, if you are a self-employed individual (including partners or members in partnerships, limited liability partnerships (LLPs) that are treated as partnerships, and limited liability companies (LLCs) that are treated as partnerships), you must make estimated MCTMT payments if you expect to owe any MCTMT for the tax year after subtracting any estimated MCTMT paid on your behalf by a partnership.",
                ),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0041",
                    "If any amount on this line, columns A, B, or C, is $300 or more, or if any amount is shown in column D, fill out and file the payment voucher along with your payment.",
                ),
            ],
        )

    return outcome(
        "optional",
        reason="You are not required to make estimated tax payments because you expect to owe less than $300 and no MCTMT, but you may choose to submit Form IT-2105 with your payment.",
        evidence=[
            instruction(
                "ny.source_documents.it2105i_2025.section_0041",
                "If each amount on this line (columns A, B, and C only) is less than $300, no payment is required at this time.",
            ),
            instruction(
                "ny.source_documents.it2105i_2025.section_0015",
                "Do not send the voucher unless you are including a payment.",
            ),
        ],
    )
