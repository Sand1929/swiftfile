@decision_rule(target="ny.formit201att", kind="schedule")
def formit201att(context):
    att_requirement = instruction(
        "ny.source_documents.it201i_2025.section_0001",
        "You must complete Form IT-201-ATT and submit it with your\n"
        "Form IT-201 if:\n"
        "• you are claiming other New York State, New York City,\n"
        "Yonkers, or metropolitan commuter transportation mobility tax\n"
        "credits that are not entered directly on Form IT-201; or\n"
        "• you are subject to other New York State or New York City\n"
        "taxes.",
    )

    has_other_credits = False
    has_other_taxes = False

    # Upstream other-form credits that flow onto Form IT-201-ATT
    if semantic_value(context, "credit_used_current_year", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "solar_equipment_credit_applied_current_year", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "nyc_ubt_credit_allowed", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "part_year_nyc_resident_nonrefundable_credit_it201", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "farmers_school_tax_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "nys_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "nyc_resident_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "yonkers_resident_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "mctmt_claim_of_right_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "clean_heating_fuel_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "geothermal_credit_applied_current_year", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "rehabilitation_credit_applied", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "volunteer_firefighters_ambulance_workers_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "central_business_district_toll_credit", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "ptet_credit_total", type="money", blank="zero") > dollars(0):
        has_other_credits = True
    if semantic_value(context, "nyc_ptet_credit_total", type="money", blank="zero") > dollars(0):
        has_other_credits = True

    # Direct Section A, B, C, D credit facts on Form IT-201-ATT
    adc = fact(context, "accumulation_distribution_credit", type="money", label="Accumulation distribution credit")
    if adc is not None and adc > dollars(0):
        has_other_credits = True

    ltc = fact(context, "long_term_care_insurance_credit", type="money", label="Long-term care insurance credit")
    if ltc is not None and ltc > dollars(0):
        has_other_credits = True

    ic = fact(context, "investment_credit", type="money", label="Investment credit")
    if ic is not None and ic > dollars(0):
        has_other_credits = True

    solar = fact(context, "solar_energy_system_equipment_credit", type="money", label="Solar energy system equipment credit")
    if solar is not None and solar > dollars(0):
        has_other_credits = True

    nyc_ubt = fact(context, "nyc_resident_ubt_credit", type="money", label="New York City resident UBT credit")
    if nyc_ubt is not None and nyc_ubt > dollars(0):
        has_other_credits = True

    nyc_adc = fact(
        context,
        "nyc_accumulation_distribution_credit",
        type="money",
        label="New York City accumulation distribution credit (submit computation)",
    )
    if nyc_adc is not None and nyc_adc > dollars(0):
        has_other_credits = True

    py_nyc_cc = fact(
        context,
        "part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit",
        type="money",
        label="Part-year resident nonrefundable NYC child and dependent care credit",
    )
    if py_nyc_cc is not None and py_nyc_cc > dollars(0):
        has_other_credits = True

    farmers = fact(context, "farmers_school_tax_credit", type="money", label="Farmers’ school tax credit")
    if farmers is not None and farmers > dollars(0):
        has_other_credits = True

    nys_cor = fact(context, "nys_claim_of_right_credit", type="money", label="New York State claim of right credit")
    if nys_cor is not None and nys_cor > dollars(0):
        has_other_credits = True

    nyc_cor = fact(context, "nyc_claim_of_right_credit", type="money", label="New York City claim of right credit")
    if nyc_cor is not None and nyc_cor > dollars(0):
        has_other_credits = True

    yonkers_cor = fact(context, "yonkers_claim_of_right_credit", type="money", label="Yonkers claim of right credit")
    if yonkers_cor is not None and yonkers_cor > dollars(0):
        has_other_credits = True

    mctmt_cor = fact(
        context,
        "mctmt_claim_of_right_credit",
        type="money",
        label="MCTMT (metropolitan commuter transportation mobility tax) claim of right credit",
    )
    if mctmt_cor is not None and mctmt_cor > dollars(0):
        has_other_credits = True

    c2a_code = fact(context, "other_nonrefundable_noncarryover_credit_code.credit_2a", type="text", label="Other nonrefundable, non-carryover credits Code")
    if c2a_code is not None and c2a_code != "":
        has_other_credits = True
    c2b_code = fact(context, "other_nonrefundable_noncarryover_credit_code.credit_2b", type="text", label="Other nonrefundable, non-carryover credits Code")
    if c2b_code is not None and c2b_code != "":
        has_other_credits = True

    c2a_amt = fact(context, "other_nonrefundable_noncarryover_credit_amount.credit_2a", type="money", label="Other nonrefundable, non-carryover credits Amount")
    if c2a_amt is not None and c2a_amt > dollars(0):
        has_other_credits = True
    c2b_amt = fact(context, "other_nonrefundable_noncarryover_credit_amount.credit_2b", type="money", label="Other nonrefundable, non-carryover credits Amount")
    if c2b_amt is not None and c2b_amt > dollars(0):
        has_other_credits = True

    c6a_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6a", type="text", label="Other nonrefundable, carryover credits Code")
    if c6a_code is not None and c6a_code != "":
        has_other_credits = True
    c6b_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6b", type="text", label="Other nonrefundable, carryover credits Code")
    if c6b_code is not None and c6b_code != "":
        has_other_credits = True
    c6c_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6c", type="text", label="Other nonrefundable, carryover credits Code")
    if c6c_code is not None and c6c_code != "":
        has_other_credits = True
    c6d_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6d", type="text", label="Other nonrefundable, carryover credits Code")
    if c6d_code is not None and c6d_code != "":
        has_other_credits = True
    c6e_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6e", type="text", label="Other nonrefundable, carryover credits Code")
    if c6e_code is not None and c6e_code != "":
        has_other_credits = True
    c6f_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6f", type="text", label="Other nonrefundable, carryover credits Code")
    if c6f_code is not None and c6f_code != "":
        has_other_credits = True
    c6g_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6g", type="text", label="Other nonrefundable, carryover credits Code")
    if c6g_code is not None and c6g_code != "":
        has_other_credits = True
    c6h_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6h", type="text", label="Other nonrefundable, carryover credits Code")
    if c6h_code is not None and c6h_code != "":
        has_other_credits = True
    c6i_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6i", type="text", label="Other nonrefundable, carryover credits Code")
    if c6i_code is not None and c6i_code != "":
        has_other_credits = True
    c6j_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6j", type="text", label="Other nonrefundable, carryover credits Code")
    if c6j_code is not None and c6j_code != "":
        has_other_credits = True
    c6k_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6k", type="text", label="Other nonrefundable, carryover credits Code")
    if c6k_code is not None and c6k_code != "":
        has_other_credits = True
    c6l_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6l", type="text", label="Other nonrefundable, carryover credits Code")
    if c6l_code is not None and c6l_code != "":
        has_other_credits = True
    c6m_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6m", type="text", label="Other nonrefundable, carryover credits Code")
    if c6m_code is not None and c6m_code != "":
        has_other_credits = True
    c6n_code = fact(context, "other_nonrefundable_carryover_credit_code.credit_6n", type="text", label="Other nonrefundable, carryover credits Code")
    if c6n_code is not None and c6n_code != "":
        has_other_credits = True

    c6a_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6a", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6a_amt is not None and c6a_amt > dollars(0):
        has_other_credits = True
    c6b_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6b", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6b_amt is not None and c6b_amt > dollars(0):
        has_other_credits = True
    c6c_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6c", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6c_amt is not None and c6c_amt > dollars(0):
        has_other_credits = True
    c6d_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6d", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6d_amt is not None and c6d_amt > dollars(0):
        has_other_credits = True
    c6e_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6e", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6e_amt is not None and c6e_amt > dollars(0):
        has_other_credits = True
    c6f_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6f", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6f_amt is not None and c6f_amt > dollars(0):
        has_other_credits = True
    c6g_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6g", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6g_amt is not None and c6g_amt > dollars(0):
        has_other_credits = True
    c6h_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6h", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6h_amt is not None and c6h_amt > dollars(0):
        has_other_credits = True
    c6i_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6i", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6i_amt is not None and c6i_amt > dollars(0):
        has_other_credits = True
    c6j_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6j", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6j_amt is not None and c6j_amt > dollars(0):
        has_other_credits = True
    c6k_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6k", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6k_amt is not None and c6k_amt > dollars(0):
        has_other_credits = True
    c6l_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6l", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6l_amt is not None and c6l_amt > dollars(0):
        has_other_credits = True
    c6m_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6m", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6m_amt is not None and c6m_amt > dollars(0):
        has_other_credits = True
    c6n_amt = fact(context, "other_nonrefundable_carryover_credit_amount.credit_6n", type="money", label="Other nonrefundable, carryover credits Amount")
    if c6n_amt is not None and c6n_amt > dollars(0):
        has_other_credits = True

    c12a_code = fact(context, "other_refundable_credit_code.credit_12a", type="text", label="Other refundable credits Code")
    if c12a_code is not None and c12a_code != "":
        has_other_credits = True
    c12b_code = fact(context, "other_refundable_credit_code.credit_12b", type="text", label="Other refundable credits Code")
    if c12b_code is not None and c12b_code != "":
        has_other_credits = True
    c12c_code = fact(context, "other_refundable_credit_code.credit_12c", type="text", label="Other refundable credits Code")
    if c12c_code is not None and c12c_code != "":
        has_other_credits = True
    c12d_code = fact(context, "other_refundable_credit_code.credit_12d", type="text", label="Other refundable credits Code")
    if c12d_code is not None and c12d_code != "":
        has_other_credits = True
    c12e_code = fact(context, "other_refundable_credit_code.credit_12e", type="text", label="Other refundable credits Code")
    if c12e_code is not None and c12e_code != "":
        has_other_credits = True
    c12f_code = fact(context, "other_refundable_credit_code.credit_12f", type="text", label="Other refundable credits Code")
    if c12f_code is not None and c12f_code != "":
        has_other_credits = True
    c12g_code = fact(context, "other_refundable_credit_code.credit_12g", type="text", label="Other refundable credits Code")
    if c12g_code is not None and c12g_code != "":
        has_other_credits = True
    c12h_code = fact(context, "other_refundable_credit_code.credit_12h", type="text", label="Other refundable credits Code")
    if c12h_code is not None and c12h_code != "":
        has_other_credits = True
    c12i_code = fact(context, "other_refundable_credit_code.credit_12i", type="text", label="Other refundable credits Code")
    if c12i_code is not None and c12i_code != "":
        has_other_credits = True
    c12j_code = fact(context, "other_refundable_credit_code.credit_12j", type="text", label="Other refundable credits Code")
    if c12j_code is not None and c12j_code != "":
        has_other_credits = True
    c12k_code = fact(context, "other_refundable_credit_code.credit_12k", type="text", label="Other refundable credits Code")
    if c12k_code is not None and c12k_code != "":
        has_other_credits = True
    c12l_code = fact(context, "other_refundable_credit_code.credit_12l", type="text", label="Other refundable credits Code")
    if c12l_code is not None and c12l_code != "":
        has_other_credits = True

    c12a_amt = fact(context, "other_refundable_credit_amount.credit_12a", type="money", label="Other refundable credits Amount")
    if c12a_amt is not None and c12a_amt > dollars(0):
        has_other_credits = True
    c12b_amt = fact(context, "other_refundable_credit_amount.credit_12b", type="money", label="Other refundable credits Amount")
    if c12b_amt is not None and c12b_amt > dollars(0):
        has_other_credits = True
    c12c_amt = fact(context, "other_refundable_credit_amount.credit_12c", type="money", label="Other refundable credits Amount")
    if c12c_amt is not None and c12c_amt > dollars(0):
        has_other_credits = True
    c12d_amt = fact(context, "other_refundable_credit_amount.credit_12d", type="money", label="Other refundable credits Amount")
    if c12d_amt is not None and c12d_amt > dollars(0):
        has_other_credits = True
    c12e_amt = fact(context, "other_refundable_credit_amount.credit_12e", type="money", label="Other refundable credits Amount")
    if c12e_amt is not None and c12e_amt > dollars(0):
        has_other_credits = True
    c12f_amt = fact(context, "other_refundable_credit_amount.credit_12f", type="money", label="Other refundable credits Amount")
    if c12f_amt is not None and c12f_amt > dollars(0):
        has_other_credits = True
    c12g_amt = fact(context, "other_refundable_credit_amount.credit_12g", type="money", label="Other refundable credits Amount")
    if c12g_amt is not None and c12g_amt > dollars(0):
        has_other_credits = True
    c12h_amt = fact(context, "other_refundable_credit_amount.credit_12h", type="money", label="Other refundable credits Amount")
    if c12h_amt is not None and c12h_amt > dollars(0):
        has_other_credits = True
    c12i_amt = fact(context, "other_refundable_credit_amount.credit_12i", type="money", label="Other refundable credits Amount")
    if c12i_amt is not None and c12i_amt > dollars(0):
        has_other_credits = True
    c12j_amt = fact(context, "other_refundable_credit_amount.credit_12j", type="money", label="Other refundable credits Amount")
    if c12j_amt is not None and c12j_amt > dollars(0):
        has_other_credits = True
    c12k_amt = fact(context, "other_refundable_credit_amount.credit_12k", type="money", label="Other refundable credits Amount")
    if c12k_amt is not None and c12k_amt > dollars(0):
        has_other_credits = True
    c12l_amt = fact(context, "other_refundable_credit_amount.credit_12l", type="money", label="Other refundable credits Amount")
    if c12l_amt is not None and c12l_amt > dollars(0):
        has_other_credits = True

    # Upstream other-form taxes that flow onto Form IT-201-ATT Parts 2 and 3
    if semantic_value(context, "capital_gain_tax_nys", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "tax_on_lump_sum_distribution_ten_year_option_nys", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "resident_credit_claimed", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "canadian_resident_credit_claimed", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "tax_on_lump_sum_distribution_ten_year_option_nyc", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "capital_gain_tax_nyc", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "farmers_school_tax_credit_recapture", type="money", blank="zero") > dollars(0):
        has_other_taxes = True
    if semantic_value(context, "rehabilitation_credit_net_recapture", type="money", blank="zero") > dollars(0):
        has_other_taxes = True

    # Direct Part 2 other-tax facts on Form IT-201-ATT
    rc_sep = fact(
        context,
        "resident_credit_against_separate_tax_on_lump_sum_distributions",
        type="money",
        label="Resident credit against separate tax on lump-sum distributions",
    )
    if rc_sep is not None and rc_sep > dollars(0):
        has_other_taxes = True

    t20a_code = fact(context, "other_nys_tax_code.tax_20a", type="text", label="Other New York State taxes Code")
    if t20a_code is not None and t20a_code != "":
        has_other_taxes = True
    t20b_code = fact(context, "other_nys_tax_code.tax_20b", type="text", label="Other New York State taxes Code")
    if t20b_code is not None and t20b_code != "":
        has_other_taxes = True
    t20c_code = fact(context, "other_nys_tax_code.tax_20c", type="text", label="Other New York State taxes Code")
    if t20c_code is not None and t20c_code != "":
        has_other_taxes = True
    t20d_code = fact(context, "other_nys_tax_code.tax_20d", type="text", label="Other New York State taxes Code")
    if t20d_code is not None and t20d_code != "":
        has_other_taxes = True
    t20e_code = fact(context, "other_nys_tax_code.tax_20e", type="text", label="Other New York State taxes Code")
    if t20e_code is not None and t20e_code != "":
        has_other_taxes = True
    t20f_code = fact(context, "other_nys_tax_code.tax_20f", type="text", label="Other New York State taxes Code")
    if t20f_code is not None and t20f_code != "":
        has_other_taxes = True
    t20g_code = fact(context, "other_nys_tax_code.tax_20g", type="text", label="Other New York State taxes Code")
    if t20g_code is not None and t20g_code != "":
        has_other_taxes = True
    t20h_code = fact(context, "other_nys_tax_code.tax_20h", type="text", label="Other New York State taxes Code")
    if t20h_code is not None and t20h_code != "":
        has_other_taxes = True
    t20i_code = fact(context, "other_nys_tax_code.tax_20i", type="text", label="Other New York State taxes Code")
    if t20i_code is not None and t20i_code != "":
        has_other_taxes = True
    t20j_code = fact(context, "other_nys_tax_code.tax_20j", type="text", label="Other New York State taxes Code")
    if t20j_code is not None and t20j_code != "":
        has_other_taxes = True
    t20k_code = fact(context, "other_nys_tax_code.tax_20k", type="text", label="Other New York State taxes Code")
    if t20k_code is not None and t20k_code != "":
        has_other_taxes = True
    t20l_code = fact(context, "other_nys_tax_code.tax_20l", type="text", label="Other New York State taxes Code")
    if t20l_code is not None and t20l_code != "":
        has_other_taxes = True

    t20a_amt = fact(context, "other_nys_tax_amount.tax_20a", type="money", label="Other New York State taxes Amount")
    if t20a_amt is not None and t20a_amt > dollars(0):
        has_other_taxes = True
    t20b_amt = fact(context, "other_nys_tax_amount.tax_20b", type="money", label="Other New York State taxes Amount")
    if t20b_amt is not None and t20b_amt > dollars(0):
        has_other_taxes = True
    t20c_amt = fact(context, "other_nys_tax_amount.tax_20c", type="money", label="Other New York State taxes Amount")
    if t20c_amt is not None and t20c_amt > dollars(0):
        has_other_taxes = True
    t20d_amt = fact(context, "other_nys_tax_amount.tax_20d", type="money", label="Other New York State taxes Amount")
    if t20d_amt is not None and t20d_amt > dollars(0):
        has_other_taxes = True
    t20e_amt = fact(context, "other_nys_tax_amount.tax_20e", type="money", label="Other New York State taxes Amount")
    if t20e_amt is not None and t20e_amt > dollars(0):
        has_other_taxes = True
    t20f_amt = fact(context, "other_nys_tax_amount.tax_20f", type="money", label="Other New York State taxes Amount")
    if t20f_amt is not None and t20f_amt > dollars(0):
        has_other_taxes = True
    t20g_amt = fact(context, "other_nys_tax_amount.tax_20g", type="money", label="Other New York State taxes Amount")
    if t20g_amt is not None and t20g_amt > dollars(0):
        has_other_taxes = True
    t20h_amt = fact(context, "other_nys_tax_amount.tax_20h", type="money", label="Other New York State taxes Amount")
    if t20h_amt is not None and t20h_amt > dollars(0):
        has_other_taxes = True
    t20i_amt = fact(context, "other_nys_tax_amount.tax_20i", type="money", label="Other New York State taxes Amount")
    if t20i_amt is not None and t20i_amt > dollars(0):
        has_other_taxes = True
    t20j_amt = fact(context, "other_nys_tax_amount.tax_20j", type="money", label="Other New York State taxes Amount")
    if t20j_amt is not None and t20j_amt > dollars(0):
        has_other_taxes = True
    t20k_amt = fact(context, "other_nys_tax_amount.tax_20k", type="money", label="Other New York State taxes Amount")
    if t20k_amt is not None and t20k_amt > dollars(0):
        has_other_taxes = True
    t20l_amt = fact(context, "other_nys_tax_amount.tax_20l", type="money", label="Other New York State taxes Amount")
    if t20l_amt is not None and t20l_amt > dollars(0):
        has_other_taxes = True

    if has_other_credits:
        return outcome(
            "required",
            reason="Form IT-201-ATT is required because you are claiming other tax credits not entered directly on Form IT-201.",
            evidence=[att_requirement],
        )

    if has_other_taxes:
        return outcome(
            "required",
            reason="Form IT-201-ATT is required because you are subject to other New York State or New York City taxes.",
            evidence=[att_requirement],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-201-ATT is not applicable because you are not claiming other tax credits and are not subject to other taxes.",
        evidence=[att_requirement],
    )
