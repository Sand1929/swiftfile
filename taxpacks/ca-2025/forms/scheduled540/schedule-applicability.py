@decision_rule(target="ca.scheduled540", kind="schedule")
def scheduled540(context):
    # Exclude Form 540NR / nonresident / part-year resident returns (use Schedule D (540NR) instead)
    return_form_d = choice(context, "california_return_form_type", label="Which California individual income tax return are you filing?", options={"form_540": "Form 540", "form_540_2ez": "Form 540 2EZ", "form_540nr": "Form 540NR"})
    if return_form_d == "form_540nr" or return_form_d == "form_540_2ez":
        return outcome(
            "not_applicable",
            reason="Schedule D (540) applies only to Form 540 full-year resident returns, not Form 540NR or Form 540 2EZ.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_d_instructions.section_0004",
                    "Use California Schedule D (540), California Capital Gain or Loss Adjustment, only if there is a diﬀerence between your California and federal capital gains and losses.",
                )
            ],
        )
    tp_res_d = choice(context, "taxpayer_ca_residency_status", label="1 My California (CA) Residency (Check one) a Myself", options={"nonresident": "Nonresident", "part_year_resident": "Part-year resident", "resident": "Resident"})
    if tp_res_d == "nonresident" or tp_res_d == "part_year_resident":
        return outcome(
            "not_applicable",
            reason="Nonresidents and part-year residents must use Schedule D (540NR), not Schedule D (540).",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_d_instructions.section_0004",
                    "Use California Schedule D (540), California Capital Gain or Loss Adjustment, only if there is a diﬀerence between your California and federal capital gains and losses.",
                )
            ],
        )
    has_ca_capital_gain_loss_difference = fact(
        context,
        "has_ca_capital_gain_loss_difference",
        type="boolean",
        label="Is there a difference between your California and federal capital gains and losses?",
    )
    if has_ca_capital_gain_loss_difference:
        return outcome(
            "required",
            reason="Schedule D (540) is required because there is a difference between California and federal capital gains and losses.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_540_d_instructions.section_0004",
                    "Use California Schedule D (540), California Capital Gain or Loss Adjustment, only if there is a diﬀerence between your California and federal capital gains and losses.",
                )
            ],
        )
    if has_ca_capital_gain_loss_difference is not False:
        cap_dist = fact(context, "capital_gain_loss.capital_gain_distributions", type="money", label="Capital gain distributions")
        k1_gain = fact(context, "capital_gain_loss.schedule_k1.gain", type="money", label="Schedule K-1 capital gain")
        k1_loss = fact(context, "capital_gain_loss.schedule_k1.loss", type="money", label="Schedule K-1 capital loss")
        carryover = fact(context, "capital_gain_loss.prior_year_loss_carryover", type="money", label="Prior year California capital loss carryover")
        has_row = (
            (cap_dist is not None and cap_dist != dollars(0))
            or (k1_gain is not None and k1_gain != dollars(0))
            or (k1_loss is not None and k1_loss != dollars(0))
            or (carryover is not None and carryover != dollars(0))
        )
        if not has_row:
            has_row = (
                fact(context, "capital_gain_loss.property_a.sales_price", type="money", label="Property a sales price") is not None
                or fact(context, "capital_gain_loss.property_a.cost_basis", type="money", label="Property a cost basis") is not None
                or fact(context, "capital_gain_loss.property_b.sales_price", type="money", label="Property b sales price") is not None
                or fact(context, "capital_gain_loss.property_b.cost_basis", type="money", label="Property b cost basis") is not None
                or fact(context, "capital_gain_loss.property_c.sales_price", type="money", label="Property c sales price") is not None
                or fact(context, "capital_gain_loss.property_c.cost_basis", type="money", label="Property c cost basis") is not None
                or fact(context, "capital_gain_loss.property_d.sales_price", type="money", label="Property d sales price") is not None
                or fact(context, "capital_gain_loss.property_d.cost_basis", type="money", label="Property d cost basis") is not None
                or fact(context, "capital_gain_loss.property_e.sales_price", type="money", label="Property e sales price") is not None
                or fact(context, "capital_gain_loss.property_e.cost_basis", type="money", label="Property e cost basis") is not None
                or fact(context, "capital_gain_loss.property_f.sales_price", type="money", label="Property f sales price") is not None
                or fact(context, "capital_gain_loss.property_f.cost_basis", type="money", label="Property f cost basis") is not None
                or fact(context, "capital_gain_loss.property_g.sales_price", type="money", label="Property g sales price") is not None
                or fact(context, "capital_gain_loss.property_g.cost_basis", type="money", label="Property g cost basis") is not None
                or fact(context, "capital_gain_loss.property_h.sales_price", type="money", label="Property h sales price") is not None
                or fact(context, "capital_gain_loss.property_h.cost_basis", type="money", label="Property h cost basis") is not None
                or fact(context, "capital_gain_loss.property_i.sales_price", type="money", label="Property i sales price") is not None
                or fact(context, "capital_gain_loss.property_i.cost_basis", type="money", label="Property i cost basis") is not None
                or fact(context, "capital_gain_loss.property_j.sales_price", type="money", label="Property j sales price") is not None
                or fact(context, "capital_gain_loss.property_j.cost_basis", type="money", label="Property j cost basis") is not None
                or fact(context, "capital_gain_loss.property_k.sales_price", type="money", label="Property k sales price") is not None
                or fact(context, "capital_gain_loss.property_k.cost_basis", type="money", label="Property k cost basis") is not None
                or fact(context, "capital_gain_loss.property_l.sales_price", type="money", label="Property l sales price") is not None
                or fact(context, "capital_gain_loss.property_l.cost_basis", type="money", label="Property l cost basis") is not None
                or fact(context, "capital_gain_loss.property_m.sales_price", type="money", label="Property m sales price") is not None
                or fact(context, "capital_gain_loss.property_m.cost_basis", type="money", label="Property m cost basis") is not None
                or fact(context, "capital_gain_loss.property_n.sales_price", type="money", label="Property n sales price") is not None
                or fact(context, "capital_gain_loss.property_n.cost_basis", type="money", label="Property n cost basis") is not None
                or fact(context, "capital_gain_loss.property_o.sales_price", type="money", label="Property o sales price") is not None
                or fact(context, "capital_gain_loss.property_o.cost_basis", type="money", label="Property o cost basis") is not None
                or fact(context, "capital_gain_loss.property_p.sales_price", type="money", label="Property p sales price") is not None
                or fact(context, "capital_gain_loss.property_p.cost_basis", type="money", label="Property p cost basis") is not None
                or fact(context, "capital_gain_loss.property_q.sales_price", type="money", label="Property q sales price") is not None
                or fact(context, "capital_gain_loss.property_q.cost_basis", type="money", label="Property q cost basis") is not None
                or fact(context, "capital_gain_loss.property_r.sales_price", type="money", label="Property r sales price") is not None
                or fact(context, "capital_gain_loss.property_r.cost_basis", type="money", label="Property r cost basis") is not None
                or fact(context, "capital_gain_loss.property_s.sales_price", type="money", label="Property s sales price") is not None
                or fact(context, "capital_gain_loss.property_s.cost_basis", type="money", label="Property s cost basis") is not None
                or fact(context, "capital_gain_loss.property_t.sales_price", type="money", label="Property t sales price") is not None
                or fact(context, "capital_gain_loss.property_t.cost_basis", type="money", label="Property t cost basis") is not None
                or fact(context, "capital_gain_loss.property_u.sales_price", type="money", label="Property u sales price") is not None
                or fact(context, "capital_gain_loss.property_u.cost_basis", type="money", label="Property u cost basis") is not None
                or fact(context, "capital_gain_loss.property_v.sales_price", type="money", label="Property v sales price") is not None
                or fact(context, "capital_gain_loss.property_v.cost_basis", type="money", label="Property v cost basis") is not None
            )
        if has_row:
            return outcome(
                "required",
                reason="Schedule D (540) is required because California capital gain or loss transactions, distributions, K-1 amounts, or prior-year carryovers are populated.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_540_d_instructions.section_0004",
                        "Use California Schedule D (540), California Capital Gain or Loss Adjustment, only if there is a diﬀerence between your California and federal capital gains and losses.",
                    )
                ],
            )
    return outcome(
        "not_applicable",
        reason="Schedule D (540) is not applicable because there is no difference between California and federal capital gains and losses.",
        evidence=[
            instruction(
                "ca.source_documents.2025_540_d_instructions.section_0004",
                "Use California Schedule D (540), California Capital Gain or Loss Adjustment, only if there is a diﬀerence between your California and federal capital gains and losses.",
            )
        ],
    )
