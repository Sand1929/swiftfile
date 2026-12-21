@decision_rule(target="ca.scheduled1", kind="schedule")
def scheduled1_requirement(context):
    ca_business_property_gains_or_losses_differ = fact(
        context,
        "ca_business_property_gains_or_losses_differ",
        type="boolean",
        label="Are your California gains or losses from the sale or exchange of assets used in a trade or business different from your federal gains or losses?",
    )
    if ca_business_property_gains_or_losses_differ:
        return outcome(
            "required",
            reason="California gains or losses from the sale or exchange of assets used in a trade or business are different from federal gains or losses.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_d_1_instructions.section_0004",
                    "Complete and attach this form to your tax return only if your California gains or losses from the sale or exchange of assets used in a trade or business are diﬀerent from your federal gains or losses.",
                )
            ],
        )

    has_recapture = fact(
        context,
        "has_section_179_or_280f_recapture",
        type="boolean",
        label="Do you have recapture amounts under IRC Section 179 or 280F(b)(2) when business use dropped to 50% or less?",
    )
    if has_recapture:
        return outcome(
            "required",
            reason="Recapture amounts under IRC Section 179 or 280F(b)(2) must be computed on Schedule D-1.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_d_1_instructions.section_0004",
                    "The computation of recapture amounts under IRC Sections 179 and 280F(b)(2) when the business use of IRC Section 179 or 280F(b)(2) property drops to 50% or less.",
                )
            ],
        )

    # Also attach Schedule D-1 whenever any Schedule D-1 property-sale, casualty, like-kind,
    # or recapture transaction inputs are populated (unless explicitly negated above).
    if ca_business_property_gains_or_losses_differ is not False:
        d1_activity = (
            fact(context, "trade_or_business_property_gross_sales_price.property_1", type="money", label="Trade or business property 1 gross sales price") is not None
            or fact(context, "trade_or_business_property_cost_or_other_basis.property_1", type="money", label="Trade or business property 1 cost or other basis") is not None
            or fact(context, "trade_or_business_property_gross_sales_price.property_2", type="money", label="Trade or business property 2 gross sales price") is not None
            or fact(context, "trade_or_business_property_cost_or_other_basis.property_2", type="money", label="Trade or business property 2 cost or other basis") is not None
            or fact(context, "trade_or_business_property_gross_sales_price.property_3", type="money", label="Trade or business property 3 gross sales price") is not None
            or fact(context, "trade_or_business_property_cost_or_other_basis.property_3", type="money", label="Trade or business property 3 cost or other basis") is not None
            or fact(context, "ordinary_property_gross_sales_price.property_1", type="money", label="Ordinary property 1 gross sales price") is not None
            or fact(context, "ordinary_property_cost_or_other_basis.property_1", type="money", label="Ordinary property 1 cost or other basis") is not None
            or fact(context, "ordinary_property_gross_sales_price.property_2", type="money", label="Ordinary property 2 gross sales price") is not None
            or fact(context, "ordinary_property_cost_or_other_basis.property_2", type="money", label="Ordinary property 2 cost or other basis") is not None
            or fact(context, "ordinary_property_gross_sales_price.property_3", type="money", label="Ordinary property 3 gross sales price") is not None
            or fact(context, "ordinary_property_cost_or_other_basis.property_3", type="money", label="Ordinary property 3 cost or other basis") is not None
            or fact(context, "gain_from_federal_form_4684_line_39", type="money", label="Gain from federal Form 4684, line 39") is not None
            or fact(context, "irc_section_1231_gain_or_loss_like_kind_exchanges", type="money", label="IRC Section 1231 gain or loss from like-kind exchanges") is not None
            or fact(context, "ordinary_gain_or_loss_like_kind_exchanges", type="money", label="Ordinary gain or loss from like-kind exchanges") is not None
            or fact(context, "nonrecaptured_net_irc_section_1231_losses_prior_years", type="money", label="Nonrecaptured net IRC Section 1231 losses from prior years") is not None
            or fact(context, "macrs_partial_dispositions_gain", type="money", label="MACRS partial dispositions gain") is not None
            or fact(context, "macrs_partial_dispositions_loss", type="money", label="MACRS partial dispositions loss") is not None
        )
        if d1_activity:
            return outcome(
                "required",
                reason="Schedule D-1 business property sale, casualty, like-kind, or recapture transactions are populated.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_540_d_1_instructions.section_0004",
                        "Complete and attach this form to your tax return only if your California gains or losses from the sale or exchange of assets used in a trade or business are diﬀerent from your federal gains or losses.",
                    )
                ],
            )

    return outcome(
        "not_applicable",
        reason="California gains or losses from the sale or exchange of business assets do not differ from federal amounts and no recapture is required.",
        evidence=[
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0004",
                "Complete and attach this form to your tax return only if your California gains or losses from the sale or exchange of assets used in a trade or business are diﬀerent from your federal gains or losses.",
            )
        ],
    )
