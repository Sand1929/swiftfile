@decision_rule(target="va.schedulecr", kind="schedule")
def schedule_cr_decision(context):
    zero = dollars(0)
    combined = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "The combined total of nonrefundable and refundable credits is entered on Form 760, Line 25; Form 760PY, Line 25; or Form 763, Line 25.",
    )
    carryover_quote = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "Finally, report any unused credits as carryovers for succeeding taxable years to the extent allowed by law.",
    )

    # Refundable credits (Section 3 / Section 4)
    motion_picture = fact(context, "motion_picture_production_credit_authorized_amount", type="money", label="Authorized Motion Picture Production Tax Credit") or zero
    ag_bmp = fact(context, "agricultural_best_management_practices_credit_allowable", type="money", label="Authorized Agricultural Best Management Practices Tax Credit") or zero
    conservation_precision = fact(context, "conservation_tillage_and_precision_agriculture_equipment_credit_allowable", type="money", label="Conservation tillage and precision agriculture equipment credit authorized") or zero
    ptet = fact(context, "pass_through_entity_elective_tax_payment_credit_allowable", type="money", label="Pass-through entity elective tax payment credit") or zero

    if motion_picture > zero or ag_bmp > zero or conservation_precision > zero or ptet > zero:
        return outcome(
            "required",
            reason="Schedule CR refundable credits are claimed, and their combined total goes to Form 760, 760PY, or 763, Line 25.",
            evidence=[combined],
        )

    # Carryover-eligible nonrefundable credits (current-year authorized/tentative amounts or prior-year carryovers)
    neighborhood_auth = fact(context, "neighborhood_assistance_credit_authorized_amount", type="money", label="Authorized amount of Neighborhood Assistance Act Credit") or zero
    neighborhood_carry = fact(context, "neighborhood_assistance_credit_carryover_prior_years", type="money", label="Neighborhood Assistance Act Credit carryover from prior year(s)") or zero
    recyclable_tent = fact(context, "recyclable_materials_processing_equipment_credit_tentative", type="money", label="20% of qualifying recyclable equipment cost") or zero
    recyclable_carry = fact(context, "recyclable_materials_processing_equipment_credit_carryover_prior_years", type="money", label="Recyclable Materials Processing Equipment Credit carryover from prior year(s)") or zero
    conservation_carry = fact(context, "conservation_tillage_equipment_credit_carryover_prior_years", type="money", label="Conservation Tillage Equipment Credit carryover from prior year(s)") or zero
    precision_carry = fact(context, "precision_fertilizer_and_pesticide_application_equipment_credit_carryover_prior_years", type="money", label="Precision Fertilizer and Pesticide Application Equipment Credit carryover from prior year(s)") or zero
    vehicle_tent = fact(context, "vehicle_emissions_testing_equipment_credit_tentative", type="money", label="20% of qualified vehicle emissions testing equipment cost") or zero
    vehicle_carry = fact(context, "vehicle_emissions_testing_equipment_credit_carryover_prior_years", type="money", label="Vehicle Emissions Testing Equipment Credit carryover from prior year(s)") or zero
    major_biz_auth = fact(context, "major_business_facility_job_tax_credit_authorized_amount", type="money", label="Current Major Business Facility Job Tax Credit authorized amount") or zero
    major_biz_carry = fact(context, "major_business_facility_job_tax_credit_carryover_prior_years", type="money", label="Major Business Facility Job Tax Credit carryover from prior years") or zero
    historic_exp = fact(context, "historic_rehabilitation_credit_eligible_expenses", type="money", label="Eligible historic rehabilitation expenses") or zero
    historic_carry = fact(context, "historic_rehabilitation_credit_carryover_prior_years", type="money", label="Historic Rehabilitation Credit carryover from prior year(s)") or zero
    qesd_auth_tp = fact(context, "qualified_equity_subordinated_debt_investments_credit_authorized_amount_taxpayer", type="money", label="Your authorized Qualified Equity and Subordinated Debt Investments Credit") or zero
    qesd_auth_sp = fact(context, "qualified_equity_subordinated_debt_investments_credit_authorized_amount_spouse", type="money", label="Spouse's authorized Qualified Equity and Subordinated Debt Investments Credit") or zero
    qesd_carry_tp = fact(context, "qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_taxpayer", type="money", label="Your Qualified Equity and Subordinated Debt Investments Credit carryover from prior year(s)") or zero
    qesd_carry_sp = fact(context, "qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_spouse", type="money", label="Spouse's Qualified Equity and Subordinated Debt Investments Credit carryover from prior year(s)") or zero
    biodiesel_auth = fact(context, "biodiesel_and_green_diesel_fuels_credit_authorized_or_transferred_amount", type="money", label="Authorized or transferred Biodiesel and Green Diesel Fuels Tax Credit") or zero
    biodiesel_carry = fact(context, "biodiesel_and_green_diesel_fuels_credit_carryover_prior_years", type="money", label="Biodiesel and Green Diesel Fuels Tax Credit carryover from prior year(s)") or zero
    biodiesel_xfer = fact(context, "biodiesel_and_green_diesel_fuels_credit_transferred_to_others", type="money", label="Biodiesel and Green Diesel Fuels Tax Credit transferred to others") or zero
    biodiesel_net = biodiesel_auth + biodiesel_carry - biodiesel_xfer
    livable_auth = fact(context, "livable_home_credit_authorized_amount", type="money", label="Authorized Livable Home Tax Credit") or zero
    livable_carry = fact(context, "livable_home_credit_carryover_prior_years", type="money", label="Livable Home Tax Credit carryover from prior year(s)") or zero
    riparian_auth = fact(context, "riparian_waterway_buffer_credit_authorized_amount", type="money", label="Authorized Riparian Waterway Buffer Tax Credit") or zero
    riparian_carry = fact(context, "riparian_waterway_buffer_credit_carryover_prior_years", type="money", label="Riparian Waterway Buffer Tax Credit carryover from prior year(s)") or zero
    land_auth_tp = fact(context, "land_preservation_credit_authorized_or_transferred_amount_taxpayer", type="money", label="Your authorized or transferred Land Preservation Tax Credit") or zero
    land_carry_tp = fact(context, "land_preservation_credit_carryover_prior_years_taxpayer", type="money", label="Your Land Preservation Tax Credit carryover from prior year(s)") or zero
    land_xfer_tp = fact(context, "land_preservation_credit_transferred_to_others_taxpayer", type="money", label="Your Land Preservation Tax Credit transferred to others") or zero
    land_net_tp = land_auth_tp + land_carry_tp - land_xfer_tp
    land_auth_sp = fact(context, "land_preservation_credit_authorized_or_transferred_amount_spouse", type="money", label="Spouse's authorized or transferred Land Preservation Tax Credit") or zero
    land_carry_sp = fact(context, "land_preservation_credit_carryover_prior_years_spouse", type="money", label="Spouse's Land Preservation Tax Credit carryover from prior year(s)") or zero
    land_xfer_sp = fact(context, "land_preservation_credit_transferred_to_others_spouse", type="money", label="Spouse's Land Preservation Tax Credit transferred to others") or zero
    land_net_sp = land_auth_sp + land_carry_sp - land_xfer_sp
    comm_opp_auth = fact(context, "communities_of_opportunity_credit_authorized_amount", type="money", label="Authorized Communities of Opportunity Tax Credit") or zero
    comm_opp_carry = fact(context, "communities_of_opportunity_credit_carryover_prior_years", type="money", label="Communities of Opportunity Tax Credit carryover from prior year(s)") or zero
    green_energy_carry = fact(context, "green_and_alternative_energy_job_creation_credit_carryover_prior_years", type="money", label="Green and Alternative Energy Job Creation Tax Credit carryover from prior year(s)") or zero
    farm_wineries_auth = fact(context, "farm_wineries_and_vineyards_credit_authorized_amount", type="money", label="Authorized Farm Wineries and Vineyards Tax Credit") or zero
    farm_wineries_carry = fact(context, "farm_wineries_and_vineyards_credit_carryover_prior_years", type="money", label="Farm Wineries and Vineyards Tax Credit carryover from prior year(s)") or zero
    intl_trade_carry = fact(context, "international_trade_facility_credit_carryover_prior_years", type="money", label="International Trade Facility Tax Credit carryover from prior year(s)") or zero
    port_vol_carry = fact(context, "port_volume_increase_credit_carryover_prior_years", type="money", label="Port Volume Increase Tax Credit carryover from prior year(s)") or zero
    barge_rail_carry = fact(context, "barge_and_rail_usage_credit_carryover_prior_years", type="money", label="Barge and Rail Usage Tax Credit carryover from prior year(s)") or zero
    edu_imp_auth = fact(context, "education_improvement_scholarships_credit_authorized_amount", type="money", label="Authorized Education Improvement Scholarships Tax Credit") or zero
    edu_imp_carry = fact(context, "education_improvement_scholarships_credit_carryover_prior_years", type="money", label="Education Improvement Scholarships Tax Credit carryover from prior year(s)") or zero
    major_rd_carry = fact(context, "major_research_and_development_expenses_credit_carryover_prior_years", type="money", label="Major Research and Development Expenses Tax Credit carryover from prior year(s)") or zero
    food_don_auth = fact(context, "food_donation_credit_authorized_amount", type="money", label="Authorized Food Donation Tax Credit") or zero
    food_don_carry = fact(context, "food_donation_credit_carryover_prior_years", type="money", label="Food Donation Tax Credit carryover from prior year(s)") or zero
    worker_auth = fact(context, "worker_training_credit_authorized_amount", type="money", label="Authorized Worker Training Tax Credit") or zero
    worker_carry = fact(context, "worker_training_credit_carryover_prior_years", type="money", label="Worker Training Tax Credit carryover from prior year(s)") or zero
    housing_auth = fact(context, "virginia_housing_opportunity_credit_authorized_amount", type="money", label="Authorized Virginia Housing Opportunity Tax Credit") or zero
    housing_carry = fact(context, "virginia_housing_opportunity_credit_carryover_prior_years", type="money", label="Virginia Housing Opportunity Tax Credit carryover from prior year(s)") or zero
    hardwood_carry = fact(context, "hardwood_initiative_credit_carryover_prior_years", type="money", label="Hardwood Initiative Tax Credit carryover from prior year(s)") or zero
    firearm_auth_tp = fact(context, "firearm_safety_device_credit_authorized_amount_taxpayer", type="money", label="Your authorized Firearm Safety Device Tax Credit") or zero
    firearm_auth_sp = fact(context, "firearm_safety_device_credit_authorized_amount_spouse", type="money", label="Spouse's authorized Firearm Safety Device Tax Credit") or zero
    firearm_carry_tp = fact(context, "firearm_safety_device_credit_carryover_prior_years_taxpayer", type="money", label="Your Firearm Safety Device Tax Credit carryover from prior year(s)") or zero
    firearm_carry_sp = fact(context, "firearm_safety_device_credit_carryover_prior_years_spouse", type="money", label="Spouse's Firearm Safety Device Tax Credit carryover from prior year(s)") or zero

    has_carryover_eligible_credit = (
        neighborhood_auth > zero
        or neighborhood_carry > zero
        or recyclable_tent > zero
        or recyclable_carry > zero
        or conservation_carry > zero
        or precision_carry > zero
        or vehicle_tent > zero
        or vehicle_carry > zero
        or major_biz_auth > zero
        or major_biz_carry > zero
        or historic_exp > zero
        or historic_carry > zero
        or qesd_auth_tp > zero
        or qesd_auth_sp > zero
        or qesd_carry_tp > zero
        or qesd_carry_sp > zero
        or biodiesel_net > zero
        or livable_auth > zero
        or livable_carry > zero
        or riparian_auth > zero
        or riparian_carry > zero
        or land_net_tp > zero
        or land_net_sp > zero
        or comm_opp_auth > zero
        or comm_opp_carry > zero
        or green_energy_carry > zero
        or farm_wineries_auth > zero
        or farm_wineries_carry > zero
        or intl_trade_carry > zero
        or port_vol_carry > zero
        or barge_rail_carry > zero
        or edu_imp_auth > zero
        or edu_imp_carry > zero
        or major_rd_carry > zero
        or food_don_auth > zero
        or food_don_carry > zero
        or worker_auth > zero
        or worker_carry > zero
        or housing_auth > zero
        or housing_carry > zero
        or hardwood_carry > zero
        or firearm_auth_tp > zero
        or firearm_auth_sp > zero
        or firearm_carry_tp > zero
        or firearm_carry_sp > zero
    )
    if has_carryover_eligible_credit:
        return outcome(
            "required",
            reason="Schedule CR is required to claim available credits or report unused tax credits carried over to succeeding taxable years.",
            evidence=[combined, carryover_quote],
        )

    # Non-carryover nonrefundable credits
    trust_credit = fact(context, "trust_beneficiary_accumulation_distribution_credit_amount", type="money", label="Trust Beneficiary Accumulation Distribution Tax Credit") or zero
    enterprise_zone = fact(context, "enterprise_zone_act_credit_carryover_prior_years", type="money", label="Enterprise Zone Real Property Investment Tax Credit carryover from prior years") or zero
    foreign_tax_paid = fact(context, "foreign_source_retirement_income_credit_foreign_tax_paid", type="money", label="Qualifying tax paid to the foreign country") or zero
    foreign_income = fact(context, "foreign_source_retirement_income_credit_foreign_qualifying_taxable_income", type="money", label="Qualifying foreign retirement taxable income") or zero
    waste_oil = fact(context, "waste_motor_oil_burning_equipment_credit_tentative", type="money", label="50% of waste motor oil burning equipment purchase price") or zero

    has_noncarryover_credit = (
        trust_credit > zero
        or enterprise_zone > zero
        or (foreign_tax_paid > zero and foreign_income > zero)
        or waste_oil > zero
    )
    if has_noncarryover_credit:
        tax_760 = semantic_value(context, "tax_amount", type="money")
        tax_760py = semantic_value(context, "total_tax", type="money")
        tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
        osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
        max_nonrefundable = None
        if tax_760 is not None:
            sta = semantic_value(context, "spouse_tax_adjustment", type="money", blank="zero")
            low_income_760_total = semantic_value(context, "credit_for_low_income_individuals_or_earned_income_credit", type="money", blank="zero")
            refundable_eic_760 = semantic_value(context, "refundable_earned_income_credit", type="money", blank="zero")
            low_income = low_income_760_total if low_income_760_total > refundable_eic_760 else zero
            max_nonrefundable = max(zero, tax_760 - sta - low_income - osc_credit)
        elif tax_760py is not None:
            low_income = semantic_value(context, "credit_amount_low_income_or_eic", type="money", blank="zero")
            max_nonrefundable = max(zero, tax_760py - low_income - osc_credit)
        elif tax_763 is not None:
            low_income = semantic_value(context, "low_income_credit.credit_amount", type="money", blank="zero")
            max_nonrefundable = max(zero, tax_763 - low_income - osc_credit)
        if max_nonrefundable is None or max_nonrefundable > zero:
            return outcome(
                "required",
                reason="Schedule CR credits are claimed, and their combined total goes to Form 760, 760PY, or 763, Line 25.",
                evidence=[combined],
            )

    return outcome(
        "not_applicable",
        reason="No nonrefundable or refundable Schedule CR credits are claimed and no unused credits are carried over to next year.",
        evidence=[combined, carryover_quote],
    )
