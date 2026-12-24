@decision_rule(target="md.form502v", kind="schedule")
def form_502v(context):
    mileage = fact(
        context,
        "charitable_mileage_incurred",
        type="whole_number",
        label="Total mileage incurred in providing qualifying services from 01/01/25 to 12/31/25",
    )
    if mileage is None or mileage <= 0:
        return outcome(
            "not_applicable",
            reason="No qualifying charitable mileage was incurred.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502v.section_0001",
                    "Total mileage incurred in providing qualifying services from 01/01/25 to 12/31/25",
                )
            ],
        )

    gross_allowance = round_dollars(cents(70) * mileage)
    reimb = fact(
        context,
        "reimbursements_received_for_charitable_travel",
        type="money",
        label="Reimbursements received for charitable travel",
    )
    itemized = fact(
        context,
        "charitable_vehicle_expenses_claimed_as_itemized_deduction",
        type="money",
        label="Charitable vehicle expenses claimed as an itemized deduction on Maryland return",
    )
    deductions = (dollars(0) if reimb is None else reimb) + (dollars(0) if itemized is None else itemized)
    if gross_allowance > deductions:
        return outcome(
            "required",
            reason="Form 502V is required to claim the charitable vehicle expense subtraction.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502v.section_0001",
                    "Attach to your tax return.",
                ),
                instruction(
                    "md.source_documents.2025_form_502v.section_0001",
                    "Enter on Line q of Form 502SU or Line q of Form 505SU",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Reimbursements and itemized deductions equal or exceed the mileage allowance, resulting in no subtraction modification.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502v.section_0002",
                "The amount must be reduced by any reimbursement received\nfor the charitable travel. The amount must also be reduced by\nany portion which is claimed as an itemized deduction on your\nMaryland income tax return for charitable vehicle expenses.",
            )
        ],
    )
