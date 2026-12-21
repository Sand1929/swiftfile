@decision_rule(target="ca.form3536", kind="schedule")
def form3536_estimated_llc_fee_payment(context):
    fee_amount = fact(context, "llc_estimated_fee_payment", type="money", label="Amount of payment")
    no_fee = instruction("ca.source_documents.2025_3536.section_0001", "If the LLC does not owe a fee, do not complete or mail form FTB 3536.")
    amount_cite = instruction("ca.source_documents.2025_3536.section_0007", "This is the amount you expect to enter on the LLC’s 2025 Form 568,")
    if fee_amount is None or fee_amount <= dollars(0):
        return outcome(
            "not_applicable",
            reason="No estimated LLC fee payment is due, so form FTB 3536 is not completed or mailed.",
            evidence=[no_fee, amount_cite, instruction("ca.source_documents.2025_3536.section_0009", "IF NO PAYMENT IS DUE, DO NOT MAIL THIS FORM")],
        )
    method = choice(
        context,
        "llc_estimated_fee_payment_method",
        label="How will the LLC pay the estimated LLC fee shown on form FTB 3536?",
        options={
            "check_or_money_order": "Check or money order",
            "web_pay": "Web Pay",
            "efw": "Electronic Funds Withdrawal (EFW)",
            "credit_card": "Credit card",
        },
    )
    if method == "check_or_money_order":
        return outcome(
            "required",
            reason="The LLC owes an estimated fee and is paying it by check or money order with form FTB 3536.",
            evidence=[
                instruction("ca.source_documents.2025_3536.section_0001", "If the LLC owes an estimated fee, complete the form below."),
                instruction("ca.source_documents.2025_3536.section_0001", "Mail the form along with the check or money order payable to the Franchise"),
                amount_cite,
            ],
        )
    return outcome(
        "not_applicable",
        reason="The estimated LLC fee is paid electronically, so form FTB 3536 is not filed or mailed.",
        evidence=[
            instruction("ca.source_documents.2025_3536.section_0008", "If no payment is due or paid electronically, do not mail this form."),
            instruction("ca.source_documents.2025_3536.section_0003", "If paying by Web Pay, do not file form"),
            instruction("ca.source_documents.2025_3536.section_0004", "by credit card, do not file form FTB 3536."),
        ],
    )
