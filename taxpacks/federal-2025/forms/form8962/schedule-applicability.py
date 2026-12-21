@decision_rule(target="federal.form8962", kind="schedule")
def form8962_schedule(context):
    marketplace_enrolled = fact(
        context,
        "enrolled_in_marketplace_qhp_form_1095a",
        type="boolean",
        label="Was anyone in your tax family (or an individual you told the Marketplace would be in your tax family whom nobody else included in a tax family) enrolled in a Marketplace qualified health plan (Form 1095-A) in 2025?",
    )
    if not marketplace_enrolled:
        return outcome(
            "not_applicable",
            reason="Form 8962 is not applicable because no one in the tax family was enrolled in a Marketplace qualified health plan (Form 1095-A).",
            evidence=[
                instruction(
                    "federal.source_documents.i8962.section_0005",
                    "As a result, you should complete Form 8962 only for health insurance coverage in a qualified health plan purchased through a Marketplace.",
                )
            ],
        )

    aptc_paid = fact(
        context,
        "aptc_paid_for_marketplace_coverage",
        type="boolean",
        label="Was Advance Payment of the Premium Tax Credit (APTC) paid for any such individual's coverage in 2025 (even if 100% is allocated to another taxpayer in Part IV)?",
    )
    if aptc_paid:
        return outcome(
            "required",
            reason="Advance Payment of Premium Tax Credit (APTC) was paid for Marketplace coverage, so Form 8962 must be filed.",
            evidence=[
                instruction(
                    "federal.source_documents.i8962.section_0007",
                    "APTC was paid for you or another individual in your tax family.",
                )
            ],
        )

    claim_ptc = election(
        context,
        "claim_premium_tax_credit",
        label="Do you want to claim the Premium Tax Credit?",
    )
    if claim_ptc:
        return outcome(
            "required",
            reason="You are taking the Premium Tax Credit, so Form 8962 is required.",
            evidence=[
                instruction(
                    "federal.source_documents.i8962.section_0007",
                    "You are taking the PTC.",
                )
            ],
        )
    return outcome(
        "optional",
        reason="You were enrolled in Marketplace health coverage without APTC and are not claiming the Premium Tax Credit, so Form 8962 is optional.",
        evidence=[
            instruction(
                "federal.source_documents.i8962.section_0005",
                "As a result, you should complete Form 8962 only for health insurance coverage in a qualified health plan purchased through a Marketplace.",
            )
        ],
    )
