@decision_rule(target="federal.scheduled", kind="schedule")
def schedule_d_capital_gains_and_losses(context):
    form_8949_rule = instruction("federal.source_documents.i1040sd.section_0004", "To figure the overall gain or loss from transactions reported on Form 8949;")
    form_8949_order = instruction("federal.source_documents.i1040sd.section_0004", "Complete Form 8949 before you complete line 1b, 2, 3, 8b, 9, or 10 of Schedule D.")

    st_proceeds = semantic_value(context, "short_term_total_proceeds_sales_price", type="money", blank="zero")
    st_basis = semantic_value(context, "short_term_total_cost_or_other_basis", type="money", blank="zero")
    st_adj = semantic_value(context, "short_term_total_adjustment_amount", type="money", blank="zero")
    lt_proceeds = semantic_value(context, "long_term_total_proceeds_sales_price", type="money", blank="zero")
    lt_basis = semantic_value(context, "long_term_total_cost_or_other_basis", type="money", blank="zero")
    lt_adj = semantic_value(context, "long_term_total_adjustment_amount", type="money", blank="zero")

    if st_proceeds != dollars(0) or st_basis != dollars(0) or st_adj != dollars(0) or lt_proceeds != dollars(0) or lt_basis != dollars(0) or lt_adj != dollars(0):
        return outcome("required", reason="Form 8949 transactions must be totaled on Schedule D lines 1b, 2, 3, 8b, 9, or 10.", evidence=[form_8949_rule, form_8949_order])

    box_a_p = fact(context, "form8949_box_a_or_g_proceeds", type="money", label="Additional Form 8949 Part I (Box A or G) total proceeds")
    box_a_c = fact(context, "form8949_box_a_or_g_cost_basis", type="money", label="Additional Form 8949 Part I (Box A or G) total cost or other basis")
    box_a_a = fact(context, "form8949_box_a_or_g_adjustments", type="money", label="Additional Form 8949 Part I (Box A or G) total adjustments")
    box_b_p = fact(context, "form8949_box_b_or_h_proceeds", type="money", label="Additional Form 8949 Part I (Box B or H) total proceeds")
    box_b_c = fact(context, "form8949_box_b_or_h_cost_basis", type="money", label="Additional Form 8949 Part I (Box B or H) total cost or other basis")
    box_b_a = fact(context, "form8949_box_b_or_h_adjustments", type="money", label="Additional Form 8949 Part I (Box B or H) total adjustments")
    box_d_p = fact(context, "form8949_box_d_or_j_proceeds", type="money", label="Additional Form 8949 Part II (Box D or J) total proceeds")
    box_d_c = fact(context, "form8949_box_d_or_j_cost_basis", type="money", label="Additional Form 8949 Part II (Box D or J) total cost or other basis")
    box_d_a = fact(context, "form8949_box_d_or_j_adjustments", type="money", label="Additional Form 8949 Part II (Box D or J) total adjustments")
    box_e_p = fact(context, "form8949_box_e_or_k_proceeds", type="money", label="Additional Form 8949 Part II (Box E or K) total proceeds")
    box_e_c = fact(context, "form8949_box_e_or_k_cost_basis", type="money", label="Additional Form 8949 Part II (Box E or K) total cost or other basis")
    box_e_a = fact(context, "form8949_box_e_or_k_adjustments", type="money", label="Additional Form 8949 Part II (Box E or K) total adjustments")
    if (
        (box_a_p is not None and box_a_p != dollars(0))
        or (box_a_c is not None and box_a_c != dollars(0))
        or (box_a_a is not None and box_a_a != dollars(0))
        or (box_b_p is not None and box_b_p != dollars(0))
        or (box_b_c is not None and box_b_c != dollars(0))
        or (box_b_a is not None and box_b_a != dollars(0))
        or (box_d_p is not None and box_d_p != dollars(0))
        or (box_d_c is not None and box_d_c != dollars(0))
        or (box_d_a is not None and box_d_a != dollars(0))
        or (box_e_p is not None and box_e_p != dollars(0))
        or (box_e_c is not None and box_e_c != dollars(0))
        or (box_e_a is not None and box_e_a != dollars(0))
    ):
        return outcome("required", reason="Form 8949 transactions must be totaled on Schedule D lines 1b, 2, 3, 8b, 9, or 10.", evidence=[form_8949_rule, form_8949_order])

    line_1a_proceeds = fact(context, "short_term_totals_basis_reported_proceeds", type="money", label="Totals for all short-term transactions reported on Form 1099-B or Form 1099-DA for which basis was reported to the IRS and for which you have no adjustments (see instructions). (d) Proceeds (sales price)")
    line_1a_basis = fact(context, "short_term_totals_basis_reported_cost_basis", type="money", label="Totals for all short-term transactions reported on Form 1099-B or Form 1099-DA for which basis was reported to the IRS and for which you have no adjustments (see instructions). (e) Cost (or other basis)")
    line_8a_proceeds = fact(context, "long_term_totals_basis_reported_proceeds", type="money", label="Totals for all long-term transactions reported on Form 1099-B or Form 1099-DA for which basis was reported to the IRS and for which you have no adjustments (see instructions). (d) Proceeds (sales price)")
    line_8a_basis = fact(context, "long_term_totals_basis_reported_cost_basis", type="money", label="Totals for all long-term transactions reported on Form 1099-B or Form 1099-DA for which basis was reported to the IRS and for which you have no adjustments (see instructions). (e) Cost (or other basis)")

    if (
        (line_1a_proceeds is not None and line_1a_proceeds != dollars(0))
        or (line_1a_basis is not None and line_1a_basis != dollars(0))
        or (line_8a_proceeds is not None and line_8a_proceeds != dollars(0))
        or (line_8a_basis is not None and line_8a_basis != dollars(0))
    ):
        return outcome("required", reason="Basis-reported transactions not on Form 8949 are reported in aggregate on Schedule D line 1a or 8a.", evidence=[instruction("federal.source_documents.i1040sd.section_0054", "You can report on line 1a (for short-term"), instruction("federal.source_documents.i1040sd.section_0054", "transactions) or line 8a (for long-term")])

    line_4 = fact(context, "short_term_gain_or_loss_from_other_forms", type="money", label="Short-term gain from Form 6252 and short-term gain or (loss) from Forms 4684, 6781, and 8824")
    line_11 = fact(context, "long_term_gain_or_loss_from_other_forms", type="money", label="Gain from Form 4797, Part I; long-term gain from Forms 2439 and 6252; and long-term gain or (loss) from Forms 4684, 6781, and 8824")
    if (line_4 is not None and line_4 != dollars(0)) or (line_11 is not None and line_11 != dollars(0)):
        return outcome("required", reason="Gains or losses from Forms 2439, 4684, 4797, 6252, 6781, or 8824 are reported on Schedule D.", evidence=[instruction("federal.source_documents.i1040sd.section_0004", "To report a gain or loss from Form 4684,"), instruction("federal.source_documents.i1040sd.section_0004", "Use Schedule D:")])

    line_5 = fact(context, "net_short_term_gain_or_loss_from_schedule_k_1", type="money", label="Net short-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1")
    line_12 = fact(context, "net_long_term_gain_or_loss_from_schedule_k_1", type="money", label="Net long-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1")
    if (line_5 is not None and line_5 != dollars(0)) or (line_12 is not None and line_12 != dollars(0)):
        return outcome("required", reason="Pass-through entity capital gains or losses from Schedule K-1 are reported on Schedule D.", evidence=[instruction("federal.source_documents.i1040sd.section_0004", "partnership, S corporation, estate, or trust;")])

    line_6 = fact(context, "short_term_capital_loss_carryover", type="money", label="Short-term capital loss carryover. Enter the amount, if any, from line 8 of your Capital Loss Carryover Worksheet in the instructions (subtracted)")
    line_14 = fact(context, "long_term_capital_loss_carryover", type="money", label="Long-term capital loss carryover. Enter the amount, if any, from line 13 of your Capital Loss Carryover Worksheet in the instructions (subtracted)")
    if (line_6 is not None and line_6 != dollars(0)) or (line_14 is not None and line_14 != dollars(0)):
        return outcome("required", reason="A capital loss carryover from the prior year is reported on Schedule D.", evidence=[instruction("federal.source_documents.i1040sd.section_0004", "To report a capital loss carryover from")])

    disposed_qof = choice(context, "disposed_investment_in_qualified_opportunity_fund", label="Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?", options={"no": "No", "yes": "Yes"})
    if disposed_qof == "yes":
        return outcome("required", reason="Disposing of a QOF investment requires checking the box on Schedule D.", evidence=[instruction("federal.source_documents.i1040sd.section_0053", "QOF during the tax year, check the box on")])

    line_13 = fact(context, "capital_gain_distributions", type="money", label="Capital gain distributions. See the instructions")
    if line_13 is not None and line_13 != dollars(0):
        cgd_evidence = instruction("federal.source_documents.i1040sd.section_0009", "Enter on Schedule D, line 13, the total")
        special_boxes = fact(context, "form_1099_div_box_2b_2c_or_2d_amount", type="boolean", label="Does any Form 1099-DIV you received show an amount in box 2b, 2c, or 2d?")
        if special_boxes:
            return outcome("required", reason="Capital gain distributions with amounts in Form 1099-DIV box 2b, 2c, or 2d require Schedule D.", evidence=[cgd_evidence, instruction("federal.source_documents.i1040sd.section_0009", "If there is an amount in box 2b, include"), instruction("federal.source_documents.i1040sd.section_0009", "If there is an amount in box 2c, see"), instruction("federal.source_documents.i1040sd.section_0009", "If there is an amount in box 2d, include")])
        qof_deferral = election(context, "elect_defer_capital_gain_in_qof", label="Are you electing to defer capital gain by investing in a qualified opportunity fund (QOF) for 2025?")
        if qof_deferral:
            return outcome("required", reason="Deferring gain by investing in a QOF requires reporting the gain on Schedule D.", evidence=[cgd_evidence, instruction("federal.source_documents.i1040sd.section_0019", "If you are deferring eligible gain by")])
        return outcome("optional", reason="Only capital gain distributions with no box 2b/2c/2d amounts, no losses, and no QOF deferral; they may be reported directly on Form 1040, line 7a.", evidence=[cgd_evidence, instruction("federal.source_documents.i1040sd.section_0004", "To report capital gain distributions not"), instruction("federal.source_documents.i1040sd.section_0004", "reported directly on Form 1040 or")])

    return outcome("not_applicable", reason="No capital transactions, carryovers, pass-through capital items, or capital gain distributions to report.", evidence=[instruction("federal.source_documents.i1040sd.section_0004", "Use Schedule D:"), form_8949_rule])
