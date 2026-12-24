@decision_rule(target="ny.formit225", kind="schedule")
def formit225(context):
    general_cite = instruction(
        "ny.source_documents.it225i_2025.section_0002",
        "To report any New York additions and subtractions to federal adjusted gross income that do not have their own line on your return, complete Form IT-225 and submit it with your return.",
    )
    other_line_cite = instruction(
        "ny.source_documents.it225i_2025.section_0009",
        "If you make an entry on the Other line of Form IT-201, Form IT-203, Form IT-205, or the Total subtraction modifications line of Form IT-204, you must submit a properly completed Form IT-225.",
    )

    has_modifications = False

    # Upstream other-form modifications that transfer to Form IT-225
    if semantic_value(context, "allowable_disability_income_exclusion", type="money", blank="zero") > dollars(0):
        has_modifications = True
    if semantic_value(context, "ny_depreciation_deduction_total", type="money", blank="zero") > dollars(0):
        has_modifications = True
    if semantic_value(context, "federal_depreciation_deduction_total", type="money", blank="zero") > dollars(0):
        has_modifications = True
    if semantic_value(context, "disposition_adjustment_amount", type="money", blank="zero") != dollars(0):
        has_modifications = True
    if semantic_value(context, "total_ny_depreciation", type="money", blank="zero") > dollars(0):
        has_modifications = True
    if semantic_value(context, "total_federal_acrs_deduction", type="money", blank="zero") > dollars(0):
        has_modifications = True
    if semantic_value(context, "disposition_adjustment_net_amount", type="money", blank="zero") != dollars(0):
        has_modifications = True

    # Upstream return facts for Other additions/subtractions
    other_additions = fact(
        context,
        "other_additions",
        type="money",
        label="Other New York State additions (Form IT-225, lines 1 and 5, column B)",
    )
    if other_additions is not None and other_additions > dollars(0):
        has_modifications = True

    other_additions_nys = fact(
        context,
        "other_additions_nys_amount",
        type="money",
        label="Other (Form IT-225, line 9) - New York State amount",
    )
    if other_additions_nys is not None and other_additions_nys > dollars(0):
        has_modifications = True

    other_subtractions_nys = fact(
        context,
        "other_subtractions_nys_amount",
        type="money",
        label="Other (Form IT-225, line 18) - New York State amount",
    )
    if other_subtractions_nys is not None and other_subtractions_nys > dollars(0):
        has_modifications = True

    # Schedule A, Part 1 (lines 1a-1g and line 3)
    a1a_code = fact(context, "addition_code_1a", type="text", label="Schedule A, Part 1, line 1a Number A -")
    if a1a_code is not None and a1a_code != "":
        has_modifications = True
    a1b_code = fact(context, "addition_code_1b", type="text", label="Schedule A, Part 1, line 1b Number A -")
    if a1b_code is not None and a1b_code != "":
        has_modifications = True
    a1c_code = fact(context, "addition_code_1c", type="text", label="Schedule A, Part 1, line 1c Number A -")
    if a1c_code is not None and a1c_code != "":
        has_modifications = True
    a1d_code = fact(context, "addition_code_1d", type="text", label="Schedule A, Part 1, line 1d Number A -")
    if a1d_code is not None and a1d_code != "":
        has_modifications = True
    a1e_code = fact(context, "addition_code_1e", type="text", label="Schedule A, Part 1, line 1e Number A -")
    if a1e_code is not None and a1e_code != "":
        has_modifications = True
    a1f_code = fact(context, "addition_code_1f", type="text", label="Schedule A, Part 1, line 1f Number A -")
    if a1f_code is not None and a1f_code != "":
        has_modifications = True
    a1g_code = fact(context, "addition_code_1g", type="text", label="Schedule A, Part 1, line 1g Number A -")
    if a1g_code is not None and a1g_code != "":
        has_modifications = True

    a1a_tot = fact(context, "addition_total_amount_1a", type="money", label="Schedule A, Part 1, line 1a Column A - Total amount")
    if a1a_tot is not None and a1a_tot > dollars(0):
        has_modifications = True
    a1b_tot = fact(context, "addition_total_amount_1b", type="money", label="Schedule A, Part 1, line 1b Column A - Total amount")
    if a1b_tot is not None and a1b_tot > dollars(0):
        has_modifications = True
    a1c_tot = fact(context, "addition_total_amount_1c", type="money", label="Schedule A, Part 1, line 1c Column A - Total amount")
    if a1c_tot is not None and a1c_tot > dollars(0):
        has_modifications = True
    a1d_tot = fact(context, "addition_total_amount_1d", type="money", label="Schedule A, Part 1, line 1d Column A - Total amount")
    if a1d_tot is not None and a1d_tot > dollars(0):
        has_modifications = True
    a1e_tot = fact(context, "addition_total_amount_1e", type="money", label="Schedule A, Part 1, line 1e Column A - Total amount")
    if a1e_tot is not None and a1e_tot > dollars(0):
        has_modifications = True
    a1f_tot = fact(context, "addition_total_amount_1f", type="money", label="Schedule A, Part 1, line 1f Column A - Total amount")
    if a1f_tot is not None and a1f_tot > dollars(0):
        has_modifications = True
    a1g_tot = fact(context, "addition_total_amount_1g", type="money", label="Schedule A, Part 1, line 1g Column A - Total amount")
    if a1g_tot is not None and a1g_tot > dollars(0):
        has_modifications = True

    a1a_nys = fact(context, "addition_nys_allocated_amount_1a", type="money", label="Schedule A, Part 1, line 1a Column B - NYS allocated amount")
    if a1a_nys is not None and a1a_nys > dollars(0):
        has_modifications = True
    a1b_nys = fact(context, "addition_nys_allocated_amount_1b", type="money", label="Schedule A, Part 1, line 1b Column B - NYS allocated amount")
    if a1b_nys is not None and a1b_nys > dollars(0):
        has_modifications = True
    a1c_nys = fact(context, "addition_nys_allocated_amount_1c", type="money", label="Schedule A, Part 1, line 1c Column B - NYS allocated amount")
    if a1c_nys is not None and a1c_nys > dollars(0):
        has_modifications = True
    a1d_nys = fact(context, "addition_nys_allocated_amount_1d", type="money", label="Schedule A, Part 1, line 1d Column B - NYS allocated amount")
    if a1d_nys is not None and a1d_nys > dollars(0):
        has_modifications = True
    a1e_nys = fact(context, "addition_nys_allocated_amount_1e", type="money", label="Schedule A, Part 1, line 1e Column B - NYS allocated amount")
    if a1e_nys is not None and a1e_nys > dollars(0):
        has_modifications = True
    a1f_nys = fact(context, "addition_nys_allocated_amount_1f", type="money", label="Schedule A, Part 1, line 1f Column B - NYS allocated amount")
    if a1f_nys is not None and a1f_nys > dollars(0):
        has_modifications = True
    a1g_nys = fact(context, "addition_nys_allocated_amount_1g", type="money", label="Schedule A, Part 1, line 1g Column B - NYS allocated amount")
    if a1g_nys is not None and a1g_nys > dollars(0):
        has_modifications = True

    add_p1_extra = fact(
        context,
        "addition_part_1_additional_forms_total",
        type="money",
        label="Total of Schedule A, Part 1, column A amounts from additional Form(s) IT-225, if any",
    )
    if add_p1_extra is not None and add_p1_extra > dollars(0):
        has_modifications = True

    # Schedule A, Part 2 (lines 5a-5g and line 7)
    a5a_code = fact(context, "addition_code_5a", type="text", label="Schedule A, Part 2, line 5a Number EA -")
    if a5a_code is not None and a5a_code != "":
        has_modifications = True
    a5b_code = fact(context, "addition_code_5b", type="text", label="Schedule A, Part 2, line 5b Number EA -")
    if a5b_code is not None and a5b_code != "":
        has_modifications = True
    a5c_code = fact(context, "addition_code_5c", type="text", label="Schedule A, Part 2, line 5c Number EA -")
    if a5c_code is not None and a5c_code != "":
        has_modifications = True
    a5d_code = fact(context, "addition_code_5d", type="text", label="Schedule A, Part 2, line 5d Number EA -")
    if a5d_code is not None and a5d_code != "":
        has_modifications = True
    a5e_code = fact(context, "addition_code_5e", type="text", label="Schedule A, Part 2, line 5e Number EA -")
    if a5e_code is not None and a5e_code != "":
        has_modifications = True
    a5f_code = fact(context, "addition_code_5f", type="text", label="Schedule A, Part 2, line 5f Number EA -")
    if a5f_code is not None and a5f_code != "":
        has_modifications = True
    a5g_code = fact(context, "addition_code_5g", type="text", label="Schedule A, Part 2, line 5g Number EA -")
    if a5g_code is not None and a5g_code != "":
        has_modifications = True

    a5a_tot = fact(context, "addition_total_amount_5a", type="money", label="Schedule A, Part 2, line 5a Column A - Total amount")
    if a5a_tot is not None and a5a_tot > dollars(0):
        has_modifications = True
    a5b_tot = fact(context, "addition_total_amount_5b", type="money", label="Schedule A, Part 2, line 5b Column A - Total amount")
    if a5b_tot is not None and a5b_tot > dollars(0):
        has_modifications = True
    a5c_tot = fact(context, "addition_total_amount_5c", type="money", label="Schedule A, Part 2, line 5c Column A - Total amount")
    if a5c_tot is not None and a5c_tot > dollars(0):
        has_modifications = True
    a5d_tot = fact(context, "addition_total_amount_5d", type="money", label="Schedule A, Part 2, line 5d Column A - Total amount")
    if a5d_tot is not None and a5d_tot > dollars(0):
        has_modifications = True
    a5e_tot = fact(context, "addition_total_amount_5e", type="money", label="Schedule A, Part 2, line 5e Column A - Total amount")
    if a5e_tot is not None and a5e_tot > dollars(0):
        has_modifications = True
    a5f_tot = fact(context, "addition_total_amount_5f", type="money", label="Schedule A, Part 2, line 5f Column A - Total amount")
    if a5f_tot is not None and a5f_tot > dollars(0):
        has_modifications = True
    a5g_tot = fact(context, "addition_total_amount_5g", type="money", label="Schedule A, Part 2, line 5g Column A - Total amount")
    if a5g_tot is not None and a5g_tot > dollars(0):
        has_modifications = True

    a5a_nys = fact(context, "addition_nys_allocated_amount_5a", type="money", label="Schedule A, Part 2, line 5a Column B - NYS allocated amount")
    if a5a_nys is not None and a5a_nys > dollars(0):
        has_modifications = True
    a5b_nys = fact(context, "addition_nys_allocated_amount_5b", type="money", label="Schedule A, Part 2, line 5b Column B - NYS allocated amount")
    if a5b_nys is not None and a5b_nys > dollars(0):
        has_modifications = True
    a5c_nys = fact(context, "addition_nys_allocated_amount_5c", type="money", label="Schedule A, Part 2, line 5c Column B - NYS allocated amount")
    if a5c_nys is not None and a5c_nys > dollars(0):
        has_modifications = True
    a5d_nys = fact(context, "addition_nys_allocated_amount_5d", type="money", label="Schedule A, Part 2, line 5d Column B - NYS allocated amount")
    if a5d_nys is not None and a5d_nys > dollars(0):
        has_modifications = True
    a5e_nys = fact(context, "addition_nys_allocated_amount_5e", type="money", label="Schedule A, Part 2, line 5e Column B - NYS allocated amount")
    if a5e_nys is not None and a5e_nys > dollars(0):
        has_modifications = True
    a5f_nys = fact(context, "addition_nys_allocated_amount_5f", type="money", label="Schedule A, Part 2, line 5f Column B - NYS allocated amount")
    if a5f_nys is not None and a5f_nys > dollars(0):
        has_modifications = True
    a5g_nys = fact(context, "addition_nys_allocated_amount_5g", type="money", label="Schedule A, Part 2, line 5g Column B - NYS allocated amount")
    if a5g_nys is not None and a5g_nys > dollars(0):
        has_modifications = True

    add_p2_extra = fact(
        context,
        "addition_part_2_additional_forms_total",
        type="money",
        label="Total of Schedule A, Part 2, column A amounts from additional Form(s) IT-225, if any",
    )
    if add_p2_extra is not None and add_p2_extra > dollars(0):
        has_modifications = True

    # Schedule B, Part 1 (lines 10a-10g and line 12)
    s10a_code = fact(context, "subtraction_code_10a", type="text", label="Schedule B, Part 1, line 10a Number S -")
    if s10a_code is not None and s10a_code != "":
        has_modifications = True
    s10b_code = fact(context, "subtraction_code_10b", type="text", label="Schedule B, Part 1, line 10b Number S -")
    if s10b_code is not None and s10b_code != "":
        has_modifications = True
    s10c_code = fact(context, "subtraction_code_10c", type="text", label="Schedule B, Part 1, line 10c Number S -")
    if s10c_code is not None and s10c_code != "":
        has_modifications = True
    s10d_code = fact(context, "subtraction_code_10d", type="text", label="Schedule B, Part 1, line 10d Number S -")
    if s10d_code is not None and s10d_code != "":
        has_modifications = True
    s10e_code = fact(context, "subtraction_code_10e", type="text", label="Schedule B, Part 1, line 10e Number S -")
    if s10e_code is not None and s10e_code != "":
        has_modifications = True
    s10f_code = fact(context, "subtraction_code_10f", type="text", label="Schedule B, Part 1, line 10f Number S -")
    if s10f_code is not None and s10f_code != "":
        has_modifications = True
    s10g_code = fact(context, "subtraction_code_10g", type="text", label="Schedule B, Part 1, line 10g Number S -")
    if s10g_code is not None and s10g_code != "":
        has_modifications = True

    s10a_tot = fact(context, "subtraction_total_amount_10a", type="money", label="Schedule B, Part 1, line 10a Column A - Total amount")
    if s10a_tot is not None and s10a_tot > dollars(0):
        has_modifications = True
    s10b_tot = fact(context, "subtraction_total_amount_10b", type="money", label="Schedule B, Part 1, line 10b Column A - Total amount")
    if s10b_tot is not None and s10b_tot > dollars(0):
        has_modifications = True
    s10c_tot = fact(context, "subtraction_total_amount_10c", type="money", label="Schedule B, Part 1, line 10c Column A - Total amount")
    if s10c_tot is not None and s10c_tot > dollars(0):
        has_modifications = True
    s10d_tot = fact(context, "subtraction_total_amount_10d", type="money", label="Schedule B, Part 1, line 10d Column A - Total amount")
    if s10d_tot is not None and s10d_tot > dollars(0):
        has_modifications = True
    s10e_tot = fact(context, "subtraction_total_amount_10e", type="money", label="Schedule B, Part 1, line 10e Column A - Total amount")
    if s10e_tot is not None and s10e_tot > dollars(0):
        has_modifications = True
    s10f_tot = fact(context, "subtraction_total_amount_10f", type="money", label="Schedule B, Part 1, line 10f Column A - Total amount")
    if s10f_tot is not None and s10f_tot > dollars(0):
        has_modifications = True
    s10g_tot = fact(context, "subtraction_total_amount_10g", type="money", label="Schedule B, Part 1, line 10g Column A - Total amount")
    if s10g_tot is not None and s10g_tot > dollars(0):
        has_modifications = True

    s10a_nys = fact(context, "subtraction_nys_allocated_amount_10a", type="money", label="Schedule B, Part 1, line 10a Column B - NYS allocated amount")
    if s10a_nys is not None and s10a_nys > dollars(0):
        has_modifications = True
    s10b_nys = fact(context, "subtraction_nys_allocated_amount_10b", type="money", label="Schedule B, Part 1, line 10b Column B - NYS allocated amount")
    if s10b_nys is not None and s10b_nys > dollars(0):
        has_modifications = True
    s10c_nys = fact(context, "subtraction_nys_allocated_amount_10c", type="money", label="Schedule B, Part 1, line 10c Column B - NYS allocated amount")
    if s10c_nys is not None and s10c_nys > dollars(0):
        has_modifications = True
    s10d_nys = fact(context, "subtraction_nys_allocated_amount_10d", type="money", label="Schedule B, Part 1, line 10d Column B - NYS allocated amount")
    if s10d_nys is not None and s10d_nys > dollars(0):
        has_modifications = True
    s10e_nys = fact(context, "subtraction_nys_allocated_amount_10e", type="money", label="Schedule B, Part 1, line 10e Column B - NYS allocated amount")
    if s10e_nys is not None and s10e_nys > dollars(0):
        has_modifications = True
    s10f_nys = fact(context, "subtraction_nys_allocated_amount_10f", type="money", label="Schedule B, Part 1, line 10f Column B - NYS allocated amount")
    if s10f_nys is not None and s10f_nys > dollars(0):
        has_modifications = True
    s10g_nys = fact(context, "subtraction_nys_allocated_amount_10g", type="money", label="Schedule B, Part 1, line 10g Column B - NYS allocated amount")
    if s10g_nys is not None and s10g_nys > dollars(0):
        has_modifications = True

    sub_p1_extra = fact(
        context,
        "subtraction_part_1_additional_forms_total",
        type="money",
        label="Total of Schedule B, Part 1, column A amounts from additional Form(s) IT-225, if any",
    )
    if sub_p1_extra is not None and sub_p1_extra > dollars(0):
        has_modifications = True

    # Schedule B, Part 2 (lines 14a-14g and line 16)
    s14a_code = fact(context, "subtraction_code_14a", type="text", label="Schedule B, Part 2, line 14a Number ES -")
    if s14a_code is not None and s14a_code != "":
        has_modifications = True
    s14b_code = fact(context, "subtraction_code_14b", type="text", label="Schedule B, Part 2, line 14b Number ES -")
    if s14b_code is not None and s14b_code != "":
        has_modifications = True
    s14c_code = fact(context, "subtraction_code_14c", type="text", label="Schedule B, Part 2, line 14c Number ES -")
    if s14c_code is not None and s14c_code != "":
        has_modifications = True
    s14d_code = fact(context, "subtraction_code_14d", type="text", label="Schedule B, Part 2, line 14d Number ES -")
    if s14d_code is not None and s14d_code != "":
        has_modifications = True
    s14e_code = fact(context, "subtraction_code_14e", type="text", label="Schedule B, Part 2, line 14e Number ES -")
    if s14e_code is not None and s14e_code != "":
        has_modifications = True
    s14f_code = fact(context, "subtraction_code_14f", type="text", label="Schedule B, Part 2, line 14f Number ES -")
    if s14f_code is not None and s14f_code != "":
        has_modifications = True
    s14g_code = fact(context, "subtraction_code_14g", type="text", label="Schedule B, Part 2, line 14g Number ES -")
    if s14g_code is not None and s14g_code != "":
        has_modifications = True

    s14a_tot = fact(context, "subtraction_total_amount_14a", type="money", label="Schedule B, Part 2, line 14a Column A - Total amount")
    if s14a_tot is not None and s14a_tot > dollars(0):
        has_modifications = True
    s14b_tot = fact(context, "subtraction_total_amount_14b", type="money", label="Schedule B, Part 2, line 14b Column A - Total amount")
    if s14b_tot is not None and s14b_tot > dollars(0):
        has_modifications = True
    s14c_tot = fact(context, "subtraction_total_amount_14c", type="money", label="Schedule B, Part 2, line 14c Column A - Total amount")
    if s14c_tot is not None and s14c_tot > dollars(0):
        has_modifications = True
    s14d_tot = fact(context, "subtraction_total_amount_14d", type="money", label="Schedule B, Part 2, line 14d Column A - Total amount")
    if s14d_tot is not None and s14d_tot > dollars(0):
        has_modifications = True
    s14e_tot = fact(context, "subtraction_total_amount_14e", type="money", label="Schedule B, Part 2, line 14e Column A - Total amount")
    if s14e_tot is not None and s14e_tot > dollars(0):
        has_modifications = True
    s14f_tot = fact(context, "subtraction_total_amount_14f", type="money", label="Schedule B, Part 2, line 14f Column A - Total amount")
    if s14f_tot is not None and s14f_tot > dollars(0):
        has_modifications = True
    s14g_tot = fact(context, "subtraction_total_amount_14g", type="money", label="Schedule B, Part 2, line 14g Column A - Total amount")
    if s14g_tot is not None and s14g_tot > dollars(0):
        has_modifications = True

    s14a_nys = fact(context, "subtraction_nys_allocated_amount_14a", type="money", label="Schedule B, Part 2, line 14a Column B - NYS allocated amount")
    if s14a_nys is not None and s14a_nys > dollars(0):
        has_modifications = True
    s14b_nys = fact(context, "subtraction_nys_allocated_amount_14b", type="money", label="Schedule B, Part 2, line 14b Column B - NYS allocated amount")
    if s14b_nys is not None and s14b_nys > dollars(0):
        has_modifications = True
    s14c_nys = fact(context, "subtraction_nys_allocated_amount_14c", type="money", label="Schedule B, Part 2, line 14c Column B - NYS allocated amount")
    if s14c_nys is not None and s14c_nys > dollars(0):
        has_modifications = True
    s14d_nys = fact(context, "subtraction_nys_allocated_amount_14d", type="money", label="Schedule B, Part 2, line 14d Column B - NYS allocated amount")
    if s14d_nys is not None and s14d_nys > dollars(0):
        has_modifications = True
    s14e_nys = fact(context, "subtraction_nys_allocated_amount_14e", type="money", label="Schedule B, Part 2, line 14e Column B - NYS allocated amount")
    if s14e_nys is not None and s14e_nys > dollars(0):
        has_modifications = True
    s14f_nys = fact(context, "subtraction_nys_allocated_amount_14f", type="money", label="Schedule B, Part 2, line 14f Column B - NYS allocated amount")
    if s14f_nys is not None and s14f_nys > dollars(0):
        has_modifications = True
    s14g_nys = fact(context, "subtraction_nys_allocated_amount_14g", type="money", label="Schedule B, Part 2, line 14g Column B - NYS allocated amount")
    if s14g_nys is not None and s14g_nys > dollars(0):
        has_modifications = True

    sub_p2_extra = fact(
        context,
        "subtraction_part_2_additional_forms_total",
        type="money",
        label="Total of Schedule B, Part 2, column A amounts from additional Form(s) IT-225, if any",
    )
    if sub_p2_extra is not None and sub_p2_extra > dollars(0):
        has_modifications = True

    if has_modifications:
        return outcome(
            "required",
            reason="Form IT-225 is required to report New York State addition and subtraction modifications that do not have their own line on your return.",
            evidence=[general_cite, other_line_cite],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-225 is not applicable because you have no New York State addition or subtraction modifications to report.",
        evidence=[general_cite],
    )
