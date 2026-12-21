@decision_rule(target="ca.scheduled540nr", kind="schedule")
def scheduled540nr_requirement(context):
    purpose = instruction(
        "ca.source_documents.2025_540nr_d_instructions.section_0004",
        "Full-year nonresidents or part-year residents report gains and losses as if they were full-year residents for the entire year using California amounts. Therefore, all gains and losses must be reported.",
    )
    complete = instruction(
        "ca.source_documents.2025_540nr_d_instructions.section_0004",
        "Full-year nonresidents or part-year residents complete Schedule D (540NR), California Capital Gain or Loss Adjustment",
    )

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="1 My California (CA) Residency (Check one) a Myself: Nonresident",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    if residency is None:
        return outcome(
            "not_applicable",
            reason="California residency status is not provided, so Schedule D (540NR) does not apply.",
            evidence=[complete],
        )

    if residency == "resident":
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        if filing_status != "married_filing_jointly":
            return outcome(
                "not_applicable",
                reason="Full-year residents file Form 540 and use Schedule D (540), not Schedule D (540NR).",
                evidence=[complete],
            )
        spouse_residency = choice(
            context,
            "spouse_ca_residency_status",
            label="1 My California (CA) Residency (Check one) b Spouse: Nonresident",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "resident": "Resident",
            },
        )
        if spouse_residency != "nonresident" and spouse_residency != "part_year_resident":
            return outcome(
                "not_applicable",
                reason="Full-year residents filing jointly with a full-year resident spouse/RDP file Form 540 and use Schedule D (540), not Schedule D (540NR).",
                evidence=[complete],
            )

    federal_gain_loss = fact(
        context,
        "capital_gain_or_loss_federal_amount",
        type="money",
        label="Enter the gain or (loss) from federal Form 1040 or 1040-SR, line 7a",
    )
    if federal_gain_loss is not None and federal_gain_loss != dollars(0):
        return outcome(
            "required",
            reason="Form 540NR filer has a federal capital gain or loss to report on Schedule D (540NR).",
            evidence=[purpose, complete],
        )

    had_capital_activity = fact(
        context,
        "has_ca_540nr_capital_transactions_or_carryover",
        type="boolean",
        label="During 2025, did you have any capital asset sales or exchanges, capital gain distributions, capital gains or losses from California Schedule(s) K-1, or a California capital loss carryover from 2024?",
    )
    if had_capital_activity is True:
        return outcome(
            "required",
            reason="Form 540NR filer with capital gains, losses, distributions, K-1 amounts, or a carryover must report them on Schedule D (540NR).",
            evidence=[purpose, complete],
        )
    if had_capital_activity is False:
        return outcome(
            "not_applicable",
            reason="Form 540NR filer has no capital gains, losses, or carryover to report.",
            evidence=[purpose],
        )

    cap_gain_dist = fact(
        context,
        "capital_gain_distributions",
        type="money",
        label="Capital gain distributions",
    )
    k1_cap = fact(
        context,
        "ca_k1_net_capital_gain_or_loss",
        type="money",
        label="Net capital gain or (loss) from California Schedule(s) K-1",
    )
    loss_carryover = fact(
        context,
        "ca_capital_loss_carryover_prior_year",
        type="money",
        label="California capital loss carryover from 2024",
    )
    if (
        (cap_gain_dist is not None and cap_gain_dist != dollars(0))
        or (k1_cap is not None and k1_cap != dollars(0))
        or (loss_carryover is not None and loss_carryover != dollars(0))
        or fact(context, "capital_gain_loss.property_a.sales_price", type="money", label="Capital gain loss.property a.sales price") is not None
        or fact(context, "capital_gain_loss_property_a_cost_or_basis", type="money", label="Capital gain loss property a cost or basis") is not None
        or fact(context, "capital_gain_loss.property_b.sales_price", type="money", label="Capital gain loss.property b.sales price") is not None
        or fact(context, "capital_gain_loss_property_b_cost_or_basis", type="money", label="Capital gain loss property b cost or basis") is not None
        or fact(context, "capital_gain_loss.property_c.sales_price", type="money", label="Capital gain loss.property c.sales price") is not None
        or fact(context, "capital_gain_loss_property_c_cost_or_basis", type="money", label="Capital gain loss property c cost or basis") is not None
        or fact(context, "capital_gain_loss.property_d.sales_price", type="money", label="Capital gain loss.property d.sales price") is not None
        or fact(context, "capital_gain_loss_property_d_cost_or_basis", type="money", label="Capital gain loss property d cost or basis") is not None
        or fact(context, "capital_gain_loss.property_e.sales_price", type="money", label="Capital gain loss.property e.sales price") is not None
        or fact(context, "capital_gain_loss_property_e_cost_or_basis", type="money", label="Capital gain loss property e cost or basis") is not None
        or fact(context, "capital_gain_loss.property_f.sales_price", type="money", label="Capital gain loss.property f.sales price") is not None
        or fact(context, "capital_gain_loss_property_f_cost_or_basis", type="money", label="Capital gain loss property f cost or basis") is not None
        or fact(context, "capital_gain_loss.property_g.sales_price", type="money", label="Capital gain loss.property g.sales price") is not None
        or fact(context, "capital_gain_loss_property_g_cost_or_basis", type="money", label="Capital gain loss property g cost or basis") is not None
        or fact(context, "capital_gain_loss.property_h.sales_price", type="money", label="Capital gain loss.property h.sales price") is not None
        or fact(context, "capital_gain_loss_property_h_cost_or_basis", type="money", label="Capital gain loss property h cost or basis") is not None
        or fact(context, "capital_gain_loss.property_i.sales_price", type="money", label="Capital gain loss.property i.sales price") is not None
        or fact(context, "capital_gain_loss_property_i_cost_or_basis", type="money", label="Capital gain loss property i cost or basis") is not None
        or fact(context, "capital_gain_loss.property_j.sales_price", type="money", label="Capital gain loss.property j.sales price") is not None
        or fact(context, "capital_gain_loss_property_j_cost_or_basis", type="money", label="Capital gain loss property j cost or basis") is not None
        or fact(context, "capital_gain_loss.property_k.sales_price", type="money", label="Capital gain loss.property k.sales price") is not None
        or fact(context, "capital_gain_loss_property_k_cost_or_basis", type="money", label="Capital gain loss property k cost or basis") is not None
        or fact(context, "capital_gain_loss.property_l.sales_price", type="money", label="Capital gain loss.property l.sales price") is not None
        or fact(context, "capital_gain_loss_property_l_cost_or_basis", type="money", label="Capital gain loss property l cost or basis") is not None
        or fact(context, "capital_gain_loss.property_m.sales_price", type="money", label="Capital gain loss.property m.sales price") is not None
        or fact(context, "capital_gain_loss_property_m_cost_or_basis", type="money", label="Capital gain loss property m cost or basis") is not None
        or fact(context, "capital_gain_loss.property_n.sales_price", type="money", label="Capital gain loss.property n.sales price") is not None
        or fact(context, "capital_gain_loss_property_n_cost_or_basis", type="money", label="Capital gain loss property n cost or basis") is not None
        or fact(context, "capital_gain_loss.property_o.sales_price", type="money", label="Capital gain loss.property o.sales price") is not None
        or fact(context, "capital_gain_loss_property_o_cost_or_basis", type="money", label="Capital gain loss property o cost or basis") is not None
        or fact(context, "capital_gain_loss.property_p.sales_price", type="money", label="Capital gain loss.property p.sales price") is not None
        or fact(context, "capital_gain_loss_property_p_cost_or_basis", type="money", label="Capital gain loss property p cost or basis") is not None
        or fact(context, "capital_gain_loss.property_q.sales_price", type="money", label="Capital gain loss.property q.sales price") is not None
        or fact(context, "capital_gain_loss_property_q_cost_or_basis", type="money", label="Capital gain loss property q cost or basis") is not None
        or fact(context, "capital_gain_loss.property_r.sales_price", type="money", label="Capital gain loss.property r.sales price") is not None
        or fact(context, "capital_gain_loss_property_r_cost_or_basis", type="money", label="Capital gain loss property r cost or basis") is not None
        or fact(context, "capital_gain_loss.property_s.sales_price", type="money", label="Capital gain loss.property s.sales price") is not None
        or fact(context, "capital_gain_loss_property_s_cost_or_basis", type="money", label="Capital gain loss property s cost or basis") is not None
        or fact(context, "capital_gain_loss.property_t.sales_price", type="money", label="Capital gain loss.property t.sales price") is not None
        or fact(context, "capital_gain_loss_property_t_cost_or_basis", type="money", label="Capital gain loss property t cost or basis") is not None
        or fact(context, "capital_gain_loss.property_u.sales_price", type="money", label="Capital gain loss.property u.sales price") is not None
        or fact(context, "capital_gain_loss_property_u_cost_or_basis", type="money", label="Capital gain loss property u cost or basis") is not None
        or fact(context, "capital_gain_loss.property_v.sales_price", type="money", label="Capital gain loss.property v.sales price") is not None
        or fact(context, "capital_gain_loss_property_v_cost_or_basis", type="money", label="Capital gain loss property v cost or basis") is not None
    ):
        return outcome(
            "required",
            reason="Form 540NR filer has a capital gain or loss to report.",
            evidence=[purpose, complete],
        )

    return outcome(
        "not_applicable",
        reason="Form 540NR filer has no capital gains, losses, or carryover to report.",
        evidence=[purpose],
    )
