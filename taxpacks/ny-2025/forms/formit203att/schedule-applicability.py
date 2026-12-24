@decision_rule(target="ny.formit203att", kind="schedule")
def form_it203_att(context):
    evidence_inst = instruction(
        "ny.source_documents.it203i_2025.section_0001",
        "You must complete Form IT-203-ATT and submit it with your\n"
        "Form IT-203 if:\n"
        "• you are claiming other New York State, New York City,\n"
        "Yonkers, or metropolitan commuter transportation mobility tax\n"
        "credits that are not entered directly on Form IT-203; or\n"
        "• you are subject to other New York State taxes.",
    )

    has_credits = False
    has_other_taxes = False

    if election(
        context,
        "claim_refundable_or_carryover_credits",
        label="Do you want to claim any refundable or carryover credits?",
    ):
        has_credits = True

    if semantic_value(context, "resident_credit_allowable", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "allowable_resident_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "total_resident_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "credit_used_current_year", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "clean_heating_fuel_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nonresident_total_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "solar_equipment_credit_applied_current_year", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "geothermal_credit_applied_current_year", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "rehabilitation_credit_applied", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "volunteer_firefighters_ambulance_workers_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "central_business_district_toll_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nys_part_year_resident_refundable_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "part_year_nyc_resident_refundable_credit_it203", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "part_year_resident_allowable_eic", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "it215_nyc_eic", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "farmers_school_tax_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "ptet_credit_total", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nyc_ptet_credit_total", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nys_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nyc_resident_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "nyc_nonresident_earnings_tax_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "yonkers_resident_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "yonkers_nonresident_earnings_tax_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True
    if semantic_value(context, "mctmt_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_credits = True

    rc = fact(context, "resident_credit", type="money", label="Resident credit")
    if rc is not None and rc > dollars(0):
        has_credits = True

    adc = fact(context, "accumulation_distribution_credit", type="money", label="Accumulation distribution credit (submit computation)")
    if adc is not None and adc > dollars(0):
        has_credits = True

    ic = fact(context, "investment_credit", type="money", label="Investment credit")
    if ic is not None and ic > dollars(0):
        has_credits = True

    ycr = fact(context, "yonkers_claim_of_right_credit", type="money", label="Yonkers claim of right credit")
    if ycr is not None and ycr > dollars(0):
        has_credits = True

    pyn_eic = fact(
        context,
        "part_year_resident_refundable_nys_earned_income_credit_form_number",
        type="text",
        label="Part‑year resident refundable New York State earned income credit - form number",
    )
    if pyn_eic is not None and pyn_eic != "":
        has_credits = True

    pyc_eic = fact(
        context,
        "part_year_resident_refundable_nyc_earned_income_credit_form_number",
        type="text",
        label="Part-year resident refundable New York City earned income credit - form number",
    )
    if pyc_eic is not None and pyc_eic != "":
        has_credits = True

    c3a = fact(context, "other_nonrefundable_non_carryover_credit_amount_3a", type="money", label="Other nonrefundable, non-carryover credits - Amount")
    if c3a is not None and c3a > dollars(0):
        has_credits = True
    c3b = fact(context, "other_nonrefundable_non_carryover_credit_amount_3b", type="money", label="Other nonrefundable, non-carryover credits - Amount")
    if c3b is not None and c3b > dollars(0):
        has_credits = True
    c3a_code = fact(context, "other_nonrefundable_non_carryover_credit_code_3a", type="text", label="Other nonrefundable, non-carryover credits - Code")
    if c3a_code is not None and c3a_code != "":
        has_credits = True
    c3b_code = fact(context, "other_nonrefundable_non_carryover_credit_code_3b", type="text", label="Other nonrefundable, non-carryover credits - Code")
    if c3b_code is not None and c3b_code != "":
        has_credits = True

    c7a = fact(context, "other_nonrefundable_carryover_credit_amount_7a", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7a is not None and c7a > dollars(0):
        has_credits = True
    c7b = fact(context, "other_nonrefundable_carryover_credit_amount_7b", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7b is not None and c7b > dollars(0):
        has_credits = True
    c7c = fact(context, "other_nonrefundable_carryover_credit_amount_7c", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7c is not None and c7c > dollars(0):
        has_credits = True
    c7d = fact(context, "other_nonrefundable_carryover_credit_amount_7d", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7d is not None and c7d > dollars(0):
        has_credits = True
    c7e = fact(context, "other_nonrefundable_carryover_credit_amount_7e", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7e is not None and c7e > dollars(0):
        has_credits = True
    c7f = fact(context, "other_nonrefundable_carryover_credit_amount_7f", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7f is not None and c7f > dollars(0):
        has_credits = True
    c7g = fact(context, "other_nonrefundable_carryover_credit_amount_7g", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7g is not None and c7g > dollars(0):
        has_credits = True
    c7h = fact(context, "other_nonrefundable_carryover_credit_amount_7h", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7h is not None and c7h > dollars(0):
        has_credits = True
    c7i = fact(context, "other_nonrefundable_carryover_credit_amount_7i", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7i is not None and c7i > dollars(0):
        has_credits = True
    c7j = fact(context, "other_nonrefundable_carryover_credit_amount_7j", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7j is not None and c7j > dollars(0):
        has_credits = True
    c7k = fact(context, "other_nonrefundable_carryover_credit_amount_7k", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7k is not None and c7k > dollars(0):
        has_credits = True
    c7l = fact(context, "other_nonrefundable_carryover_credit_amount_7l", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7l is not None and c7l > dollars(0):
        has_credits = True
    c7m = fact(context, "other_nonrefundable_carryover_credit_amount_7m", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7m is not None and c7m > dollars(0):
        has_credits = True
    c7n = fact(context, "other_nonrefundable_carryover_credit_amount_7n", type="money", label="Other nonrefundable, carryover credits - Amount")
    if c7n is not None and c7n > dollars(0):
        has_credits = True

    c7a_code = fact(context, "other_nonrefundable_carryover_credit_code_7a", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7a_code is not None and c7a_code != "":
        has_credits = True
    c7b_code = fact(context, "other_nonrefundable_carryover_credit_code_7b", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7b_code is not None and c7b_code != "":
        has_credits = True
    c7c_code = fact(context, "other_nonrefundable_carryover_credit_code_7c", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7c_code is not None and c7c_code != "":
        has_credits = True
    c7d_code = fact(context, "other_nonrefundable_carryover_credit_code_7d", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7d_code is not None and c7d_code != "":
        has_credits = True
    c7e_code = fact(context, "other_nonrefundable_carryover_credit_code_7e", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7e_code is not None and c7e_code != "":
        has_credits = True
    c7f_code = fact(context, "other_nonrefundable_carryover_credit_code_7f", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7f_code is not None and c7f_code != "":
        has_credits = True
    c7g_code = fact(context, "other_nonrefundable_carryover_credit_code_7g", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7g_code is not None and c7g_code != "":
        has_credits = True
    c7h_code = fact(context, "other_nonrefundable_carryover_credit_code_7h", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7h_code is not None and c7h_code != "":
        has_credits = True
    c7i_code = fact(context, "other_nonrefundable_carryover_credit_code_7i", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7i_code is not None and c7i_code != "":
        has_credits = True
    c7j_code = fact(context, "other_nonrefundable_carryover_credit_code_7j", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7j_code is not None and c7j_code != "":
        has_credits = True
    c7k_code = fact(context, "other_nonrefundable_carryover_credit_code_7k", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7k_code is not None and c7k_code != "":
        has_credits = True
    c7l_code = fact(context, "other_nonrefundable_carryover_credit_code_7l", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7l_code is not None and c7l_code != "":
        has_credits = True
    c7m_code = fact(context, "other_nonrefundable_carryover_credit_code_7m", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7m_code is not None and c7m_code != "":
        has_credits = True
    c7n_code = fact(context, "other_nonrefundable_carryover_credit_code_7n", type="text", label="Other nonrefundable, carryover credits - Code")
    if c7n_code is not None and c7n_code != "":
        has_credits = True

    c12a = fact(context, "other_nys_refundable_credit_amount_12a", type="money", label="Other NY State refundable credits - Amount")
    if c12a is not None and c12a > dollars(0):
        has_credits = True
    c12b = fact(context, "other_nys_refundable_credit_amount_12b", type="money", label="Other NY State refundable credits - Amount")
    if c12b is not None and c12b > dollars(0):
        has_credits = True
    c12c = fact(context, "other_nys_refundable_credit_amount_12c", type="money", label="Other NY State refundable credits - Amount")
    if c12c is not None and c12c > dollars(0):
        has_credits = True
    c12d = fact(context, "other_nys_refundable_credit_amount_12d", type="money", label="Other NY State refundable credits - Amount")
    if c12d is not None and c12d > dollars(0):
        has_credits = True
    c12e = fact(context, "other_nys_refundable_credit_amount_12e", type="money", label="Other NY State refundable credits - Amount")
    if c12e is not None and c12e > dollars(0):
        has_credits = True
    c12f = fact(context, "other_nys_refundable_credit_amount_12f", type="money", label="Other NY State refundable credits - Amount")
    if c12f is not None and c12f > dollars(0):
        has_credits = True
    c12g = fact(context, "other_nys_refundable_credit_amount_12g", type="money", label="Other NY State refundable credits - Amount")
    if c12g is not None and c12g > dollars(0):
        has_credits = True
    c12h = fact(context, "other_nys_refundable_credit_amount_12h", type="money", label="Other NY State refundable credits - Amount")
    if c12h is not None and c12h > dollars(0):
        has_credits = True
    c12i = fact(context, "other_nys_refundable_credit_amount_12i", type="money", label="Other NY State refundable credits - Amount")
    if c12i is not None and c12i > dollars(0):
        has_credits = True
    c12j = fact(context, "other_nys_refundable_credit_amount_12j", type="money", label="Other NY State refundable credits - Amount")
    if c12j is not None and c12j > dollars(0):
        has_credits = True
    c12k = fact(context, "other_nys_refundable_credit_amount_12k", type="money", label="Other NY State refundable credits - Amount")
    if c12k is not None and c12k > dollars(0):
        has_credits = True
    c12l = fact(context, "other_nys_refundable_credit_amount_12l", type="money", label="Other NY State refundable credits - Amount")
    if c12l is not None and c12l > dollars(0):
        has_credits = True

    c12a_code = fact(context, "other_nys_refundable_credit_code_12a", type="text", label="Other NY State refundable credits - Code")
    if c12a_code is not None and c12a_code != "":
        has_credits = True
    c12b_code = fact(context, "other_nys_refundable_credit_code_12b", type="text", label="Other NY State refundable credits - Code")
    if c12b_code is not None and c12b_code != "":
        has_credits = True
    c12c_code = fact(context, "other_nys_refundable_credit_code_12c", type="text", label="Other NY State refundable credits - Code")
    if c12c_code is not None and c12c_code != "":
        has_credits = True
    c12d_code = fact(context, "other_nys_refundable_credit_code_12d", type="text", label="Other NY State refundable credits - Code")
    if c12d_code is not None and c12d_code != "":
        has_credits = True
    c12e_code = fact(context, "other_nys_refundable_credit_code_12e", type="text", label="Other NY State refundable credits - Code")
    if c12e_code is not None and c12e_code != "":
        has_credits = True
    c12f_code = fact(context, "other_nys_refundable_credit_code_12f", type="text", label="Other NY State refundable credits - Code")
    if c12f_code is not None and c12f_code != "":
        has_credits = True
    c12g_code = fact(context, "other_nys_refundable_credit_code_12g", type="text", label="Other NY State refundable credits - Code")
    if c12g_code is not None and c12g_code != "":
        has_credits = True
    c12h_code = fact(context, "other_nys_refundable_credit_code_12h", type="text", label="Other NY State refundable credits - Code")
    if c12h_code is not None and c12h_code != "":
        has_credits = True
    c12i_code = fact(context, "other_nys_refundable_credit_code_12i", type="text", label="Other NY State refundable credits - Code")
    if c12i_code is not None and c12i_code != "":
        has_credits = True
    c12j_code = fact(context, "other_nys_refundable_credit_code_12j", type="text", label="Other NY State refundable credits - Code")
    if c12j_code is not None and c12j_code != "":
        has_credits = True
    c12k_code = fact(context, "other_nys_refundable_credit_code_12k", type="text", label="Other NY State refundable credits - Code")
    if c12k_code is not None and c12k_code != "":
        has_credits = True
    c12l_code = fact(context, "other_nys_refundable_credit_code_12l", type="text", label="Other NY State refundable credits - Code")
    if c12l_code is not None and c12l_code != "":
        has_credits = True

    if semantic_value(context, "capital_gain_tax_nys", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "tax_on_lump_sum_distribution_ten_year_option_nys", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "resident_credit_claimed", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "canadian_resident_credit_claimed", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "farmers_school_tax_credit_recapture", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "rehabilitation_credit_net_recapture", type="money", blank="zero") > dollars(0):
        has_other_taxes = True

    cg_tax = fact(
        context,
        "nys_tax_on_capital_gain_portion_of_lump_sum_distributions",
        type="money",
        label="NY State tax on capital gain portion of lump‑sum distributions (Form IT-230-I, worksheet C, line 7)",
    )
    if cg_tax is not None and cg_tax > dollars(0):
        has_other_taxes = True

    sep_tax = fact(
        context,
        "nys_separate_tax_on_lump_sum_distributions",
        type="money",
        label="New York State separate tax on lump-sum distributions (Form IT-230)",
    )
    if sep_tax is not None and sep_tax > dollars(0):
        has_other_taxes = True

    rc_sep = fact(
        context,
        "resident_credit_against_separate_tax_on_lump_sum_distributions",
        type="money",
        label="Resident credit against separate tax on lump-sum distributions",
    )
    if rc_sep is not None and rc_sep > dollars(0):
        has_other_taxes = True

    t19a = fact(context, "other_nys_tax_amount_19a", type="money", label="Other New York State taxes - Amount")
    if t19a is not None and t19a > dollars(0):
        has_other_taxes = True
    t19b = fact(context, "other_nys_tax_amount_19b", type="money", label="Other New York State taxes - Amount")
    if t19b is not None and t19b > dollars(0):
        has_other_taxes = True
    t19c = fact(context, "other_nys_tax_amount_19c", type="money", label="Other New York State taxes - Amount")
    if t19c is not None and t19c > dollars(0):
        has_other_taxes = True
    t19d = fact(context, "other_nys_tax_amount_19d", type="money", label="Other New York State taxes - Amount")
    if t19d is not None and t19d > dollars(0):
        has_other_taxes = True
    t19e = fact(context, "other_nys_tax_amount_19e", type="money", label="Other New York State taxes - Amount")
    if t19e is not None and t19e > dollars(0):
        has_other_taxes = True
    t19f = fact(context, "other_nys_tax_amount_19f", type="money", label="Other New York State taxes - Amount")
    if t19f is not None and t19f > dollars(0):
        has_other_taxes = True
    t19g = fact(context, "other_nys_tax_amount_19g", type="money", label="Other New York State taxes - Amount")
    if t19g is not None and t19g > dollars(0):
        has_other_taxes = True
    t19h = fact(context, "other_nys_tax_amount_19h", type="money", label="Other New York State taxes - Amount")
    if t19h is not None and t19h > dollars(0):
        has_other_taxes = True
    t19i = fact(context, "other_nys_tax_amount_19i", type="money", label="Other New York State taxes - Amount")
    if t19i is not None and t19i > dollars(0):
        has_other_taxes = True
    t19j = fact(context, "other_nys_tax_amount_19j", type="money", label="Other New York State taxes - Amount")
    if t19j is not None and t19j > dollars(0):
        has_other_taxes = True
    t19k = fact(context, "other_nys_tax_amount_19k", type="money", label="Other New York State taxes - Amount")
    if t19k is not None and t19k > dollars(0):
        has_other_taxes = True
    t19l = fact(context, "other_nys_tax_amount_19l", type="money", label="Other New York State taxes - Amount")
    if t19l is not None and t19l > dollars(0):
        has_other_taxes = True

    t19a_code = fact(context, "other_nys_tax_code_19a", type="text", label="Other New York State taxes - Code")
    if t19a_code is not None and t19a_code != "":
        has_other_taxes = True
    t19b_code = fact(context, "other_nys_tax_code_19b", type="text", label="Other New York State taxes - Code")
    if t19b_code is not None and t19b_code != "":
        has_other_taxes = True
    t19c_code = fact(context, "other_nys_tax_code_19c", type="text", label="Other New York State taxes - Code")
    if t19c_code is not None and t19c_code != "":
        has_other_taxes = True
    t19d_code = fact(context, "other_nys_tax_code_19d", type="text", label="Other New York State taxes - Code")
    if t19d_code is not None and t19d_code != "":
        has_other_taxes = True
    t19e_code = fact(context, "other_nys_tax_code_19e", type="text", label="Other New York State taxes - Code")
    if t19e_code is not None and t19e_code != "":
        has_other_taxes = True
    t19f_code = fact(context, "other_nys_tax_code_19f", type="text", label="Other New York State taxes - Code")
    if t19f_code is not None and t19f_code != "":
        has_other_taxes = True
    t19g_code = fact(context, "other_nys_tax_code_19g", type="text", label="Other New York State taxes - Code")
    if t19g_code is not None and t19g_code != "":
        has_other_taxes = True
    t19h_code = fact(context, "other_nys_tax_code_19h", type="text", label="Other New York State taxes - Code")
    if t19h_code is not None and t19h_code != "":
        has_other_taxes = True
    t19i_code = fact(context, "other_nys_tax_code_19i", type="text", label="Other New York State taxes - Code")
    if t19i_code is not None and t19i_code != "":
        has_other_taxes = True
    t19j_code = fact(context, "other_nys_tax_code_19j", type="text", label="Other New York State taxes - Code")
    if t19j_code is not None and t19j_code != "":
        has_other_taxes = True
    t19k_code = fact(context, "other_nys_tax_code_19k", type="text", label="Other New York State taxes - Code")
    if t19k_code is not None and t19k_code != "":
        has_other_taxes = True
    t19l_code = fact(context, "other_nys_tax_code_19l", type="text", label="Other New York State taxes - Code")
    if t19l_code is not None and t19l_code != "":
        has_other_taxes = True

    if has_credits or has_other_taxes:
        return outcome(
            "required",
            reason="You must complete Form IT-203-ATT and submit it with your Form IT-203 because you are claiming other credits or are subject to other New York State taxes.",
            evidence=[evidence_inst],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-203-ATT is not required because you are not claiming other New York State, New York City, Yonkers, or MCTMT credits and are not subject to other New York State taxes.",
        evidence=[evidence_inst],
    )
