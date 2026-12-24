@decision_rule(target="ma.schedulecrs", kind="schedule")
def schedule_crs(context):
    has_recapture_calculation = fact(
        context,
        "taxpayer.has_credit_recapture_calculation",
        type="boolean",
        label="Do you have a Massachusetts tax credit recapture calculation?",
    )
    if has_recapture_calculation is None:
        has_recapture_calculation = (
            fact(context, "original_credit_amount.recapture_1", type="money", label="Original credit amount (recapture 1)") is not None
            or fact(context, "revised_credit_amount.recapture_1", type="money", label="Revised credit amount (recapture 1)") is not None
            or fact(context, "credit_never_used_amount.recapture_1", type="money", label="Credit never used amount (recapture 1)") is not None
            or fact(context, "original_credit_amount.recapture_2", type="money", label="Original credit amount (recapture 2)") is not None
            or fact(context, "revised_credit_amount.recapture_2", type="money", label="Revised credit amount (recapture 2)") is not None
            or fact(context, "credit_never_used_amount.recapture_2", type="money", label="Credit never used amount (recapture 2)") is not None
            or fact(context, "original_credit_amount.recapture_3", type="money", label="Original credit amount (recapture 3)") is not None
            or fact(context, "credit_never_used_amount.recapture_3", type="money", label="Credit never used amount (recapture 3)") is not None
        )
    if has_recapture_calculation:
        return outcome(
            "required",
            reason="Schedule CRS is required because you have a credit recapture calculation.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_crs.section_0002",
                    "Taxpayers who have a recapture calculation must complete this schedule whether or not a recapture tax is determined to be due.",
                )
            ],
        )
    return outcome(
        "not_applicable",
        reason="Schedule CRS is not applicable because you do not have a credit recapture calculation.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_crs.section_0002",
                "Taxpayers who have a recapture calculation must complete this schedule whether or not a recapture tax is determined to be due.",
            )
        ],
    )
