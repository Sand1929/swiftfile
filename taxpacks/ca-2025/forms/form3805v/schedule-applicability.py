@decision_rule(target="ca.form3805v", kind="schedule")
def form3805v_nol_and_disaster_loss(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="My California (CA) Residency",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )

    is_540nr = (
        residency in ("part_year_resident", "nonresident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )
    if not is_540nr:
        branch_cite = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0012",
            "If you are a resident, this is the amount from your FTB 3805V, Part I, Section A, line 25.",
        )
        ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
        ca_ded = semantic_value(context, "deductions", type="money", blank="zero")
        line_3a = None
        if ca_agi is not None:
            line_3a = ca_agi - ca_ded
        else:
            estate_ti = fact(context, "estate_or_trust_taxable_income", type="money", label="Estate or trust taxable income")
            if estate_ti is not None:
                line_3a = estate_ti
        has_negative_taxable_income = False
        has_current_disaster = False
        if line_3a is not None and line_3a < dollars(0):
            declared_disaster = fact(context, "declared_disaster_loss_included", type="money", label="Declared disaster loss included in Part I, line 3a")
            dis_amt = abs(declared_disaster) if declared_disaster is not None else dollars(0)
            has_current_disaster = dis_amt > dollars(0)
            itemized_ca = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money")
            takes_std = ca_agi is not None and (itemized_ca is None or itemized_ca < ca_ded)
            # Under IRC § 172(d)(4) / R&TC § 17276, the standard deduction is a nonbusiness
            # deduction and cannot create a current-year NOL when CA AGI is nonnegative.
            if takes_std:
                has_negative_taxable_income = (ca_agi + dis_amt) < dollars(0)
            else:
                has_negative_taxable_income = (line_3a + dis_amt) < dollars(0)
    elif residency == "part_year_resident":
        branch_cite = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0008",
            "Complete Part I, Section B, column (a) through column (e).",
        )
        ca_agi_nr = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
        ca_ded_nr = semantic_value(context, "ca_itemized_or_standard_deductions", type="money", blank="zero")
        nr_ded_total = semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money", blank="zero")
        itemized_nr = semantic_value(context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money")
        takes_std_nr = itemized_nr is None or itemized_nr < nr_ded_total
        agi_c = fact(context, "section_b_adjusted_gross_income_col_c", type="money", label="Section B column (c) AGI")
        ded_c = fact(context, "section_b_itemized_or_standard_deduction_col_c", type="money", label="Section B column (c) deductions")
        agi_d = fact(context, "section_b_adjusted_gross_income_col_d", type="money", label="Section B column (d) AGI")
        ded_d = fact(context, "section_b_itemized_or_standard_deduction_col_d", type="money", label="Section B column (d) deductions")
        if agi_c is not None or agi_d is not None:
            agi_e = (agi_c if agi_c is not None else dollars(0)) + (agi_d if agi_d is not None else dollars(0))
            line_3a_e = agi_e - (ded_c if ded_c is not None else dollars(0)) - (ded_d if ded_d is not None else dollars(0))
        elif ca_agi_nr is not None:
            agi_e = ca_agi_nr
            line_3a_e = ca_agi_nr - ca_ded_nr
        else:
            agi_e = None
            line_3a_e = None
        has_negative_taxable_income = line_3a_e is not None and line_3a_e < dollars(0)
        has_current_disaster = False
        if has_negative_taxable_income:
            dis_c = fact(context, "section_b_declared_disaster_loss_included_col_c", type="money", label="Section B column (c) declared disaster loss")
            dis_d = fact(context, "section_b_declared_disaster_loss_included_col_d", type="money", label="Section B column (d) declared disaster loss")
            dis_tot = (abs(dis_c) if dis_c is not None else dollars(0)) + (abs(dis_d) if dis_d is not None else dollars(0))
            has_current_disaster = dis_tot > dollars(0)
            if takes_std_nr and agi_e is not None:
                has_negative_taxable_income = (agi_e + dis_tot) < dollars(0)
            else:
                has_negative_taxable_income = (line_3a_e + dis_tot) < dollars(0)
    else:
        branch_cite = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0008",
            "Complete Part I, Section B, column (a) and column (b).",
        )
        ca_agi_nr = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
        ca_ded_nr = semantic_value(context, "ca_itemized_or_standard_deductions", type="money", blank="zero")
        nr_ded_total = semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money", blank="zero")
        itemized_nr = semantic_value(context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money")
        takes_std_nr = itemized_nr is None or itemized_nr < nr_ded_total
        line_3a_b = (ca_agi_nr - ca_ded_nr) if ca_agi_nr is not None else None
        has_negative_taxable_income = line_3a_b is not None and line_3a_b < dollars(0)
        has_current_disaster = False
        if has_negative_taxable_income:
            dis_b = fact(context, "section_b_declared_disaster_loss_included_col_b", type="money", label="Section B column (b) declared disaster loss")
            dis_tot = abs(dis_b) if dis_b is not None else dollars(0)
            has_current_disaster = dis_tot > dollars(0)
            if takes_std_nr and ca_agi_nr is not None:
                has_negative_taxable_income = (ca_agi_nr + dis_tot) < dollars(0)
            else:
                has_negative_taxable_income = (line_3a_b + dis_tot) < dollars(0)

    if has_negative_taxable_income:
        return outcome(
            "required",
            reason="Part I indicates a current year NOL to figure and carry over.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0006",
                    "Use Part I to ﬁgure your current year NOL, if any, to carry over to future years.",
                ),
                branch_cite,
            ],
        )

    disaster_sub = semantic_value(context, "disaster_loss_deduction_subtractions", type="money", blank="zero")
    disaster_sub_nr = semantic_value(context, "ca540nr_disaster_loss_deduction_subtractions", type="money", blank="zero")
    disaster_ca = semantic_value(context, "disaster_loss_deduction_ca_amount", type="money", blank="zero")
    if has_current_disaster or abs(disaster_sub) > dollars(0) or abs(disaster_sub_nr) > dollars(0) or abs(disaster_ca) > dollars(0):
        return outcome(
            "required",
            reason="Part III line 3 reports an unused 2025 disaster loss or current-year disaster loss deduction.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0009",
                    "You have an unused 2025 disaster loss to carry over.",
                ),
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0013",
                    "If you deduct the current year disaster loss on the current year tax return (did not elect IRC Section 165(i)), use line 3 to claim your 2025 disaster loss in the current taxable year.",
                ),
                branch_cite,
            ],
        )

    prior_co_1 = fact(context, "prior_year_nol_carryover_from_prior_year_row_1", type="money", label="Prior year NOL carryover row 1")
    prior_co_2 = fact(context, "prior_year_nol_carryover_from_prior_year_row_2", type="money", label="Prior year NOL carryover row 2")
    prior_co_3 = fact(context, "prior_year_nol_carryover_from_prior_year_row_3", type="money", label="Prior year NOL carryover row 3")
    prior_co_4 = fact(context, "prior_year_nol_carryover_from_prior_year_row_4", type="money", label="Prior year NOL carryover row 4")
    nol_sub = semantic_value(context, "nol_deduction_ftb_3805v_subtractions", type="money", blank="zero")
    nol_sub_nr = semantic_value(context, "ca_540nr_nol_deduction_ftb_3805v_subtractions", type="money", blank="zero")

    has_prior_carryover = (
        (prior_co_1 is not None and prior_co_1 > dollars(0))
        or (prior_co_2 is not None and prior_co_2 > dollars(0))
        or (prior_co_3 is not None and prior_co_3 > dollars(0))
        or (prior_co_4 is not None and prior_co_4 > dollars(0))
        or abs(nol_sub) > dollars(0)
        or abs(nol_sub_nr) > dollars(0)
    )
    if not has_prior_carryover:
        if not is_540nr:
            prior_carryovers = fact(context, "prior_year_nol_and_disaster_loss_carryovers", type="money", label="Prior year NOL and disaster loss carryovers")
            if prior_carryovers is not None and prior_carryovers > dollars(0):
                has_prior_carryover = True
        else:
            sec_b_prior_a = fact(context, "section_b_prior_year_nol_and_disaster_loss_carryovers_col_a", type="money", label="Section B column (a) prior year NOL and disaster loss carryovers")
            sec_b_prior_b = fact(context, "section_b_prior_year_nol_and_disaster_loss_carryovers_col_b", type="money", label="Section B column (b) prior year NOL and disaster loss carryovers")
            sec_b_prior_c = fact(context, "section_b_prior_year_nol_and_disaster_loss_carryovers_col_c", type="money", label="Section B column (c) prior year NOL and disaster loss carryovers")
            sec_b_prior_d = fact(context, "section_b_prior_year_nol_and_disaster_loss_carryovers_col_d", type="money", label="Section B column (d) prior year NOL and disaster loss carryovers")
            nol_ca = fact(context, "nol_deduction_ftb_3805v_ca_amount", type="money", label="California NOL deduction from form FTB 3805V")
            if (
                (sec_b_prior_a is not None and sec_b_prior_a > dollars(0))
                or (sec_b_prior_b is not None and sec_b_prior_b > dollars(0))
                or (sec_b_prior_c is not None and sec_b_prior_c > dollars(0))
                or (sec_b_prior_d is not None and sec_b_prior_d > dollars(0))
                or (nol_ca is not None and abs(nol_ca) > dollars(0))
            ):
                has_prior_carryover = True
    if has_prior_carryover:
        return outcome(
            "required",
            reason="Part III reports a prior-year NOL or disaster loss carryover deduction or carryover to 2026.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0010",
                    "Figure the NOL and disaster loss deduction actually taken in 2025 and the total disaster losses and NOL to be carried over to future years.",
                ),
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0009",
                    "You are carrying over an NOL from years prior to 2025.",
                ),
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0009",
                    "You are carrying over a disaster loss from years prior to 2025.",
                ),
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0014",
                    "Line 5 – NOL carryover – Total the carryover amounts from column (h) that are NOT the result of a disaster loss.",
                ),
                branch_cite,
            ],
        )

    return outcome(
        "not_applicable",
        reason="No current year NOL, no 2025 disaster loss on Part III line 3, and no Part III prior-year deduction or carryover.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3805v_instructions.section_0002",
                "to ﬁgure the current year NOL and to limit the NOL carryover and disaster loss deductions.",
            ),
            branch_cite,
        ],
    )
