@field_rule(
    target="federal.source_documents.f5695.page_1.field_1",
    type="text",
    mode="user_entry",
)
def name_shown_on_return(context):
    res = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(res, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    res = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(res, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_3",
    type="text",
    mode="user_entry",
)
def installed_property_street_address(context):
    res = fact(
        context,
        "installed_property_street_address",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_4",
    type="text",
    mode="user_entry",
)
def installed_property_unit_number(context):
    res = fact(
        context,
        "installed_property_unit_number",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_5",
    type="text",
    mode="user_entry",
)
def installed_property_city(context):
    res = fact(
        context,
        "installed_property_city",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])

@field_rule(
    target="federal.source_documents.f5695.page_1.field_6",
    type="text",
    mode="user_entry",
)
def installed_property_state(context):
    res = fact(
        context,
        "installed_property_state",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_7",
    type="text",
    mode="user_entry",
)
def installed_property_zip_code(context):
    res = fact(
        context,
        "installed_property_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_8",
    type="money",
    mode="user_entry",
)
def qualified_solar_electric_property_costs(context):
    res = fact(
        context,
        "qualified_solar_electric_property_costs",
        type="money",
        label="Qualified solar electric property costs",
    )
    return value(
        res, evidence=[embedded("Qualified solar electric property costs")]
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_9",
    type="money",
    mode="user_entry",
)
def qualified_solar_water_heating_property_costs(context):
    res = fact(
        context,
        "qualified_solar_water_heating_property_costs",
        type="money",
        label="Qualified solar water heating property costs",
    )
    return value(
        res, evidence=[embedded("Qualified solar water heating property costs")]
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_10",
    type="money",
    mode="user_entry",
)
def qualified_small_wind_energy_property_costs(context):
    res = fact(
        context,
        "qualified_small_wind_energy_property_costs",
        type="money",
        label="Qualified small wind energy property costs",
    )
    return value(
        res, evidence=[embedded("Qualified small wind energy property costs")]
    )

@field_rule(
    target="federal.source_documents.f5695.page_1.field_11",
    type="money",
    mode="user_entry",
)
def qualified_geothermal_heat_pump_property_costs(context):
    res = fact(
        context,
        "qualified_geothermal_heat_pump_property_costs",
        type="money",
        label="Qualified geothermal heat pump property costs",
    )
    return value(
        res,
        evidence=[
            embedded("Qualified geothermal heat pump property costs")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_12",
    type="boolean",
    mode="choice",
)
def qualified_battery_storage_capacity_at_least_3_kwh_yes(context):
    selected = choice(
        context,
        "qualified_battery_storage_capacity_at_least_3_kwh",
        label="Does the qualified battery storage technology have a capacity of at least 3 kilowatt hours?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(
        boolean(selected == "yes"),
        evidence=[embedded("Yes")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_13",
    type="boolean",
    mode="choice",
)
def qualified_battery_storage_capacity_at_least_3_kwh_no(context):
    selected = choice(
        context,
        "qualified_battery_storage_capacity_at_least_3_kwh",
        label="Does the qualified battery storage technology have a capacity of at least 3 kilowatt hours?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(
        boolean(selected == "no"),
        evidence=[embedded("No")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_14",
    type="money",
    mode="user_entry",
)
def qualified_battery_technology_costs(context):
    res = fact(
        context,
        "qualified_battery_technology_costs",
        type="money",
        label="If you checked the “Yes” box, enter the qualified battery technology costs",
    )
    return value(
        res,
        evidence=[
            embedded(
                "If you checked the “Yes” box, enter the qualified battery technology costs"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f5695.page_1.field_15",
    type="money",
    mode="calculated",
    provides="residential_clean_energy_credit_total_costs",
)
def residential_clean_energy_line_6a_total_costs(context):
    line_1 = field(context, "federal.source_documents.f5695.page_1.field_8", type="money", blank="zero")
    line_2 = field(context, "federal.source_documents.f5695.page_1.field_9", type="money", blank="zero")
    line_3 = field(context, "federal.source_documents.f5695.page_1.field_10", type="money", blank="zero")
    line_4 = field(context, "federal.source_documents.f5695.page_1.field_11", type="money", blank="zero")
    yes_box = field(context, "federal.source_documents.f5695.page_1.field_12", type="boolean")
    line_5b = field(context, "federal.source_documents.f5695.page_1.field_14", type="money", blank="zero")
    battery = dollars(0)
    if yes_box == True:
        battery = line_5b
    total = line_1 + line_2 + line_3 + line_4 + battery
    return value(
        total,
        evidence=[
            embedded("Add lines 1 through 5b"),
            instruction(
                "federal.source_documents.i5695.section_0018",
                "If you check the “No” box, you can't include any battery storage\ntechnology costs on line 5b.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_16",
    type="money",
    mode="calculated",
    provides="residential_clean_energy_credit_tentative_amount",
)
def residential_clean_energy_line_6b_tentative_credit(context):
    line_6a = field(context, "federal.source_documents.f5695.page_1.field_15", type="money", blank="zero")
    return value(
        round_cents(line_6a * 0.30),
        evidence=[embedded("Multiply line 6a by 30% (0.30)")],
    )

@field_rule(
    target="federal.source_documents.f5695.page_1.field_17",
    type="boolean",
    mode="choice",
)
def qualified_fuel_cell_property_main_home_in_us_yes(context):
    selected = choice(
        context,
        "qualified_fuel_cell_property_main_home_in_us",
        label="Was qualified fuel cell property installed on, or in connection with, your main home located in the United States?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(
        boolean(selected == "yes"),
        evidence=[embedded("Yes")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_18",
    type="boolean",
    mode="choice",
)
def qualified_fuel_cell_property_main_home_in_us_no(context):
    selected = choice(
        context,
        "qualified_fuel_cell_property_main_home_in_us",
        label="Was qualified fuel cell property installed on, or in connection with, your main home located in the United States?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(
        boolean(selected == "no"),
        evidence=[embedded("No")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_19",
    type="text",
    mode="user_entry",
)
def fuel_cell_property_street_address(context):
    res = fact(
        context,
        "fuel_cell_property_street_address",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_20",
    type="text",
    mode="user_entry",
)
def fuel_cell_property_unit_number(context):
    res = fact(
        context,
        "fuel_cell_property_unit_number",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_21",
    type="text",
    mode="user_entry",
)
def fuel_cell_property_city(context):
    res = fact(
        context,
        "fuel_cell_property_city",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_22",
    type="text",
    mode="user_entry",
)
def fuel_cell_property_state(context):
    res = fact(
        context,
        "fuel_cell_property_state",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_23",
    type="text",
    mode="user_entry",
)
def fuel_cell_property_zip_code(context):
    res = fact(
        context,
        "fuel_cell_property_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def fuel_cell_property_joint_occupants_rule_applies(context):
    res = fact(
        context,
        "fuel_cell_property_joint_occupants_rule_applies",
        type="boolean",
        label="If the special rule for joint occupants applies, check here",
    )
    return value(
        res,
        evidence=[
            embedded("If the special rule for joint occupants applies, check here")
        ],
    )

@field_rule(
    target="federal.source_documents.f5695.page_1.field_25",
    type="money",
    mode="user_entry",
)
def qualified_fuel_cell_property_costs(context):
    res = fact(
        context,
        "qualified_fuel_cell_property_costs",
        type="money",
        label="Qualified fuel cell property costs",
        description="Enter the amounts you paid for qualified fuel cell property.",
    )
    return value(
        res,
        evidence=[
            embedded("Qualified fuel cell property costs"),
            instruction(
                "federal.source_documents.i5695.section_0020",
                "Enter the amounts you paid for qualified fuel cell property.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_26",
    type="money",
    mode="calculated",
    provides="qualified_fuel_cell_property_credit_tentative_amount",
)
def fuel_cell_line_9_tentative_credit(context):
    line_8 = field(context, "federal.source_documents.f5695.page_1.field_25", type="money")
    src = embedded("Multiply line 8 by 30% (0.30)")
    if line_8 is None:
        return no_value(evidence=[src])
    return value(round_cents(line_8 * 0.30), evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_27",
    type="text",
    mode="user_entry",
)
def fuel_cell_kilowatt_capacity_integer(context):
    res = fact(
        context,
        "qualified_fuel_cell_property_kilowatt_capacity.integer",
        type="text",
        label="Fuel cell kilowatt capacity (whole kW part)",
        description="Whole-number part of the kilowatt capacity of the fuel cell property on line 8. If less than 0.5 kW, enter 0.",
    )
    return value(
        res,
        evidence=[
            embedded("Kilowatt capacity of property on line 8 above. If less than 0.5 kW, enter -0-."),
            instruction(
                "federal.source_documents.i5695.section_0021",
                "Enter the kilowatt (kW) capacity of the fuel cell property.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_28",
    type="text",
    mode="user_entry",
)
def fuel_cell_kilowatt_capacity_decimal(context):
    res = fact(
        context,
        "qualified_fuel_cell_property_kilowatt_capacity.decimal",
        type="text",
        label="Fuel cell kilowatt capacity (decimal part)",
        description="Digits after the decimal point of the kilowatt capacity of the fuel cell property on line 8.",
    )
    return value(
        res,
        evidence=[
            embedded("Kilowatt capacity of property on line 8 above. If less than 0.5 kW, enter -0-."),
            instruction(
                "federal.source_documents.i5695.section_0021",
                "Enter the kilowatt (kW) capacity of the fuel cell property.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_29",
    type="money",
    mode="calculated",
    provides="qualified_fuel_cell_property_kilowatt_capacity_limit",
)
def fuel_cell_line_10_capacity_limit(context):
    int_text = field(context, "federal.source_documents.f5695.page_1.field_27", type="text")
    dec_text = field(context, "federal.source_documents.f5695.page_1.field_28", type="text")
    mult = embedded("x $1,000")
    calc = instruction(
        "federal.source_documents.i5695.section_0021",
        "Multiply the kW\ncapacity by $1,000 and enter the result.",
    )
    half = instruction(
        "federal.source_documents.i5695.section_0021",
        "The\nnameplate capacity must be 0.5 kW or greater to claim the credit\nand may only be claimed in half kW increments.",
    )
    ten_src = instruction("federal.source_documents.i5695.section_0021", "Line 10")
    if int_text is None and dec_text is None:
        return no_value(evidence=[mult, calc, half, ten_src])
    ten = 10
    int_value = 0
    for h in range(10):
        for n in range(100):
            v = h * ten * ten + n
            three = digit(v, 1, 3) + digit(v, 2, 3) + digit(v, 3, 3)
            two = digit(v, 2, 3) + digit(v, 3, 3)
            one = digit(v, 3, 3)
            if int_text == three:
                int_value = v
            if v < ten * ten and int_text == two:
                int_value = v
            if v < ten and int_text == one:
                int_value = v
    has_half = False
    if dec_text is not None and len(dec_text) >= 1 and dec_text[0] in ("5", "6", "7", "8", "9"):
        has_half = True
    kw = int_value
    if has_half:
        kw = int_value + 0.5
    if kw < 0.5:
        kw = 0
    return value(dollars(1000) * kw, evidence=[mult, calc, half, ten_src])

@field_rule(
    target="federal.source_documents.f5695.page_1.field_30",
    type="money",
    mode="calculated",
    provides="qualified_fuel_cell_property_credit",
)
def fuel_cell_line_11_credit(context):
    yes_box = field(context, "federal.source_documents.f5695.page_1.field_17", type="boolean")
    line_9 = field(context, "federal.source_documents.f5695.page_1.field_26", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f5695.page_1.field_29", type="money", blank="zero")
    src = embedded("Enter the smaller of line 9 or line 10")
    q = embedded("Yes")
    if yes_box != True:
        return value(dollars(0), evidence=[src, q])
    return value(min(line_9, line_10), evidence=[src, q])


@field_rule(
    target="federal.source_documents.f5695.page_1.field_31",
    type="money",
    mode="user_entry",
)
def residential_clean_energy_carryforward_from_2024(context):
    res = fact(
        context,
        "residential_clean_energy_credit_carryforward_from_prior_year",
        type="money",
        label="Residential clean energy credit carryforward from 2024",
        description="Amount, if any, from your 2024 Form 5695, line 16.",
    )
    return value(
        res,
        evidence=[
            embedded(
                "Credit carryforward from 2024. Enter the amount, if any, from your 2024 Form 5695, line 16"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_1.field_32",
    type="money",
    mode="calculated",
    provides="residential_clean_energy_credit_total",
)
def residential_clean_energy_line_13_total(context):
    line_6b = field(context, "federal.source_documents.f5695.page_1.field_16", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f5695.page_1.field_30", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f5695.page_1.field_31", type="money", blank="zero")
    return value(
        line_6b + line_11 + line_12,
        evidence=[embedded("Add lines 6b, 11, and 12")],
    )

@field_rule(target='federal.source_documents.f5695.page_1.field_33', type='money', mode='calculated', provides='residential_clean_energy_credit_tax_liability_limit')
def residential_clean_energy_line_14_tax_liability_limit(context):
    ws_line_1 = instruction('federal.source_documents.i5695.section_0023', 'Enter the amount from Form 1040,\n1040-SR, or 1040-NR, line 18')
    ws_line_2 = instruction('federal.source_documents.i5695.section_0023', 'Enter the total of the following\ncredit(s)/adjustment(s) if you are\ntaking the credit(s)/adjustment(s) on\nyour 2025 income tax return:')
    ws_line_3 = instruction('federal.source_documents.i5695.section_0023', 'Subtract line 2 from line 1. Also enter\nthis amount on Form 5695, line 14. If\nzero or less, enter ‐0‐ on Form 5695,\nlines 14 and 15')
    form_src = embedded('Limitation based on tax liability. Enter the amount from the Residential Clean Energy Credit Limit')
    line_1 = semantic_value(context, 'tax_before_credits', type='money')
    if line_1 is None:
        return no_value(evidence=[form_src, ws_line_1, ws_line_3])
    sch3_6l = semantic_value(context, 'negative_form_8978_adjustment_credit', type='money', blank='zero')
    ftc = semantic_value(context, 'schedule3_line1_foreign_tax_credit', type='money', blank='zero')
    care = semantic_value(context, 'child_and_dependent_care_credit', type='money', blank='zero')
    elderly = semantic_value(context, 'credit_for_elderly_or_disabled', type='money', blank='zero')
    education = semantic_value(context, 'nonrefundable_education_credits', type='money', blank='zero')
    saver = semantic_value(context, 'saver_credit', type='money', blank='zero')
    eehic = field(context, 'federal.source_documents.f5695.page_4.field_23', type='money', blank='zero')
    line_13_rce = field(context, 'federal.source_documents.f5695.page_1.field_32', type='money', blank='zero')
    prev_owned = fact(context, 'previously_owned_clean_vehicles_credit', type='money', label='Credit for previously owned clean vehicles (Schedule 3, line 6m, from Form 8936)')
    clean_vehicle = fact(context, 'clean_vehicle_credit', type='money', label='Clean vehicle credit (Schedule 3, line 6f, from Form 8936)')
    mortgage = fact(context, 'mortgage_interest_credit', type='money', label='Mortgage interest credit (Schedule 3, line 6g, from Form 8396)')
    adoption = fact(context, 'adoption_credit', type='money', label='Adoption credit (Schedule 3, line 6c, from Form 8839)')
    dc_homebuyer = fact(context, 'district_of_columbia_first_time_homebuyer_credit', type='money', label='DC first-time homebuyer credit carryforward (Schedule 3, line 6h, from Form 8859)')
    has_wb_listed = (
        line_13_rce > dollars(0)
        or (mortgage is not None and mortgage > dollars(0))
        or (adoption is not None and adoption > dollars(0))
        or (dc_homebuyer is not None and dc_homebuyer > dollars(0))
    )
    wb_2 = semantic_value(context, 'qualifying_children_additional_credit_maximum', type='money')
    if wb_2 is None:
        qc_init = semantic_value(context, 'qualifying_children_credit_initial_amount', type='money', blank='zero')
        wb_2 = round_cents((qc_init // dollars(2200)) * dollars(1700)) if qc_init > dollars(0) else dollars(0)
    use_wb = False
    if has_wb_listed and wb_2 > dollars(0):
        filing_2555 = fact(context, 'filing_form_2555_indicator', type='boolean', label='Are you filing Form 2555 (Foreign Earned Income)?')
        if not filing_2555:
            use_wb = True
    if use_wb:
        wb_1 = semantic_value(context, 'child_tax_credit_tentative_amount', type='money', blank='zero')
        wb_5_raw = semantic_value(context, 'additional_child_tax_credit_earned_income_percentage', type='money')
        if wb_5_raw is not None:
            wb_5 = wb_5_raw
        else:
            ei_1040 = semantic_value(context, 'total_earned_income', type='money', blank='zero')
            wb_5 = round_cents(max(dollars(0), ei_1040 - dollars(2500)) * 0.15)
        wb_11_raw = semantic_value(context, 'excess_social_security_and_medicare_taxes', type='money')
        if wb_11_raw is None and wb_5 < wb_1:
            ei_1040 = semantic_value(context, 'total_earned_income', type='money', blank='zero')
            ss_wh = fact(context, 'social_security_tax_withheld', type='money', label='Social security tax withheld (Form W-2, box 4)')
            med_wh = fact(context, 'medicare_tax_withheld', type='money', label='Medicare tax withheld (Form W-2, box 6)')
            half_se = semantic_value(context, 'deductible_part_of_self_employment_tax', type='money', blank='zero')
            ss_med = (ss_wh or dollars(0)) + (med_wh or dollars(0)) + half_se
            if ss_med <= dollars(0) and ei_1040 > dollars(0):
                ss_med = round_cents(min(ei_1040, dollars(176100)) * 0.062 + ei_1040 * 0.0145)
            eic_amt = semantic_value(context, 'earned_income_credit', type='money', blank='zero')
            wb_11_inline = max(dollars(0), ss_med - eic_amt)
        else:
            wb_11_inline = wb_11_raw if wb_11_raw is not None else dollars(0)
        if wb_2 < dollars(5100):
            pr_res = fact(context, 'bona_fide_resident_of_puerto_rico', type='boolean', label='Are you a bona fide resident of Puerto Rico?')
            wb_11 = wb_11_inline if (pr_res and wb_5 < wb_1) else dollars(0)
        else:
            wb_11 = dollars(0) if wb_5 >= wb_1 else wb_11_inline
        wb_12 = max(wb_5, wb_11)
        wb_13 = min(wb_2, wb_12)
        ctc = dollars(0) if wb_13 > wb_1 else wb_1 - wb_13
    else:
        ctc = semantic_value(context, 'child_tax_credit_and_credit_for_other_dependents', type='money', blank='zero')
    extra_total = dollars(0)
    for amt in [prev_owned, clean_vehicle, mortgage, adoption, dc_homebuyer]:
        if amt is not None:
            extra_total = extra_total + amt
    line_2 = sch3_6l + ftc + care + elderly + education + saver + eehic + ctc + extra_total
    line_3 = line_1 - line_2
    if line_3 < dollars(0):
        line_3 = dollars(0)
    return value(line_3, evidence=[form_src, ws_line_1, ws_line_2, ws_line_3])

@field_rule(
    target="federal.source_documents.f5695.page_1.field_34",
    type="money",
    mode="calculated",
    provides="residential_clean_energy_credit",
)
def residential_clean_energy_credit(context):
    line_13 = field(
        context,
        "federal.source_documents.f5695.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f5695.page_1.field_33",
        type="money",
        blank="zero",
    )
    res = min(line_13, line_14)
    return value(
        res,
        evidence=[
            embedded(
                "Residential clean energy credit. Enter the smaller of line 13 or line 14. Also include this amount on"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f5695.page_1.field_35",
    type="money",
    mode="calculated",
    provides="residential_clean_energy_credit_carryforward_to_next_year",
)
def residential_clean_energy_credit_carryforward_to_next_year(context):
    line_13 = field(
        context,
        "federal.source_documents.f5695.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "federal.source_documents.f5695.page_1.field_34",
        type="money",
        blank="zero",
    )
    proof = embedded(
        "Credit carryforward to 2026. If line 15 is less than line 13, subtract line 15 from"
    )
    if line_15 < line_13:
        return value(line_13 - line_15, evidence=[proof])
    return value(dollars(0), evidence=[proof])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_page_2(context):
    res = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(res, evidence=[embedded("Name(s) shown on return.")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_2(context):
    res = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(res, evidence=[embedded("Your social security number")])

@field_rule(
    target="federal.source_documents.f5695.page_2.field_3",
    type="choice",
    mode="choice",
)
def improvements_main_home_in_us_yes(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_main_home_in_us",
        label="Are the qualified energy efficiency improvements installed in or on your main home located in the United States?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("17 a Are the qualified energy efficiency improvements installed in or on your main home located in the")
    if selected == "Yes":
        return value("Yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_4",
    type="choice",
    mode="choice",
)
def improvements_main_home_in_us_no(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_main_home_in_us",
        label="Are the qualified energy efficiency improvements installed in or on your main home located in the United States?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("17 a Are the qualified energy efficiency improvements installed in or on your main home located in the")
    if selected == "No":
        return value("No", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_5",
    type="choice",
    mode="choice",
)
def improvements_original_user_yes(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_original_user",
        label="Are you the original user of the qualified energy efficiency improvements?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("Are you the original user of the qualified energy efficiency improvements?")
    if selected == "Yes":
        return value("Yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_6",
    type="choice",
    mode="choice",
)
def improvements_original_user_no(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_original_user",
        label="Are you the original user of the qualified energy efficiency improvements?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("Are you the original user of the qualified energy efficiency improvements?")
    if selected == "No":
        return value("No", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_7",
    type="choice",
    mode="choice",
)
def improvements_expected_life_5_years_yes(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_expected_life_5_years",
        label="Are the components reasonably expected to remain in use for at least 5 years?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("Are the components reasonably expected to remain in use for at least 5 years? .")
    if selected == "Yes":
        return value("Yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_8",
    type="choice",
    mode="choice",
)
def improvements_expected_life_5_years_no(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_expected_life_5_years",
        label="Are the components reasonably expected to remain in use for at least 5 years?",
        options={"No": "No", "Yes": "Yes"},
    )
    src = embedded("Are the components reasonably expected to remain in use for at least 5 years? .")
    if selected == "No":
        return value("No", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_9",
    type="text",
    mode="user_entry",
)
def improvements_main_home_street_address(context):
    res = fact(
        context,
        "improvements_main_home_street_address",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_10",
    type="text",
    mode="user_entry",
)
def improvements_main_home_unit_number(context):
    res = fact(
        context,
        "improvements_main_home_unit_number",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_11",
    type="text",
    mode="user_entry",
)
def improvements_main_home_city(context):
    res = fact(
        context,
        "improvements_main_home_city",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_12",
    type="text",
    mode="user_entry",
)
def improvements_main_home_state(context):
    res = fact(
        context,
        "improvements_main_home_state",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_13",
    type="text",
    mode="user_entry",
)
def improvements_main_home_zip_code(context):
    res = fact(
        context,
        "improvements_main_home_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_14",
    type="choice",
    mode="choice",
)
def improvements_related_to_construction_yes(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_related_to_construction",
        label="Were any of these improvements related to the construction of this main home?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Were any of these improvements related to the construction of this main home?")
    if selected == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_15",
    type="choice",
    mode="choice",
)
def improvements_related_to_construction_no(context):
    selected = choice(
        context,
        "qualified_energy_efficiency_improvements_related_to_construction",
        label="Were any of these improvements related to the construction of this main home?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Were any of these improvements related to the construction of this main home?")
    if selected == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_2.field_16",
    type="money",
    mode="user_entry",
)
def insulation_or_air_sealing_material_costs(context):
    res = fact(
        context,
        "insulation_or_air_sealing_material_costs",
        type="money",
        label="Enter the cost of insulation material or system (include air sealing material or system) specifically and primarily designed to reduce heat loss or gain of your home that meets the criteria established by the IECC. (See instructions.)",
    )
    return value(
        res,
        evidence=[
            embedded(
                "Enter the cost of insulation material or system (include air sealing material or system) specifically and primarily designed to reduce heat loss or gain of your home that meets the criteria established by the IECC. (See instructions.)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_17",
    type="money",
    mode="calculated",
    provides="insulation_or_air_sealing_material_credit",
)
def insulation_or_air_sealing_material_credit(context):
    line_18a = field(
        context,
        "federal.source_documents.f5695.page_2.field_16",
        type="money",
        blank="zero",
    )
    src = embedded(
        "Multiply line 18a by 30% (0.30). Enter the results. Do not enter more than $1,200"
    )
    res = min(round_cents(line_18a * 0.30), dollars(1200))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_2.field_18",
    type="money",
    mode="user_entry",
)
def exterior_doors_most_expensive_door_cost(context):
    res = fact(
        context,
        "exterior_doors_most_expensive_door_cost",
        type="money",
        label="Enter the cost of the most expensive door you bought",
    )
    return value(
        res,
        evidence=[
            embedded("Enter the cost of the most expensive door you bought")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_19",
    type="text",
    mode="user_entry",
)
def exterior_doors_most_expensive_door_qmin_digits_1_4(context):
    res = fact(
        context,
        "exterior_doors_most_expensive_door_qmin_digits_1_4",
        type="text",
        label="Enter the Qualified Manufacturer Identification Number of the door.",
    )
    return value(
        res,
        evidence=[
            embedded(
                "b Enter the Qualified Manufacturer Identification Number of the door."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_20",
    type="text",
    mode="informational",
)
def exterior_doors_most_expensive_door_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('b Enter the Qualified Manufacturer Identification Number of the door.')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_21",
    type="money",
    mode="calculated",
    provides="exterior_doors_most_expensive_door_credit",
)
def exterior_doors_most_expensive_door_credit(context):
    line_19a = field(
        context,
        "federal.source_documents.f5695.page_2.field_18",
        type="money",
        blank="zero",
    )
    src = embedded(
        "c Multiply line 19a by 30% (0.30). Do not enter more than $250"
    )
    res = min(round_cents(line_19a * 0.30), dollars(250))
    return value(res, evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_22",
    type="money",
    mode="calculated",
    provides="exterior_doors_next_most_expensive_doors_total_cost",
)
def exterior_doors_next_most_expensive_doors_total_cost(context):
    door_2_cost = field(
        context,
        "federal.source_documents.f5695.page_2.field_25",
        type="money",
        blank="zero",
    )
    door_3_cost = field(
        context,
        "federal.source_documents.f5695.page_2.field_28",
        type="money",
        blank="zero",
    )
    src = embedded(
        "d Enter the Qualified Manufacturer Identification Number(s) and cost(s) of the"
    )
    return value(door_2_cost + door_3_cost, evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_23",
    type="text",
    mode="user_entry",
)
def exterior_doors_next_most_expensive_door_qmin_digits_1_4_door_2(context):
    res = fact(
        context,
        "exterior_doors_next_most_expensive_door_qmin_digits_1_4.door_2",
        type="text",
        label="(i)",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_24",
    type="text",
    mode="informational",
)
def exterior_doors_next_most_expensive_door_qmin_digits_5_17_door_2(context):
    return no_value(evidence=[embedded('(i)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_25",
    type="money",
    mode="user_entry",
)
def exterior_doors_next_most_expensive_door_cost_door_2(context):
    res = fact(
        context,
        "exterior_doors_next_most_expensive_door_cost.door_2",
        type="money",
        label="(i) $",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_26",
    type="text",
    mode="user_entry",
)
def exterior_doors_next_most_expensive_door_qmin_digits_1_4_door_3(context):
    res = fact(
        context,
        "exterior_doors_next_most_expensive_door_qmin_digits_1_4.door_3",
        type="text",
        label="(ii)",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_27",
    type="text",
    mode="informational",
)
def exterior_doors_next_most_expensive_door_qmin_digits_5_17_door_3(context):
    return no_value(evidence=[embedded('(ii)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_28",
    type="money",
    mode="user_entry",
)
def exterior_doors_next_most_expensive_door_cost_door_3(context):
    res = fact(
        context,
        "exterior_doors_next_most_expensive_door_cost.door_3",
        type="money",
        label="(ii) $",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_29",
    type="money",
    mode="user_entry",
)
def exterior_doors_other_qualifying_doors_cost(context):
    res = fact(
        context,
        "exterior_doors_other_qualifying_doors_cost",
        type="money",
        label="Enter the cost of all other qualifying exterior doors. If none, enter -0-",
    )
    return value(
        res,
        evidence=[
            embedded(
                "Enter the cost of all other qualifying exterior doors. If none, enter -0-"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_30",
    type="money",
    mode="calculated",
    provides="exterior_doors_lines_19d_and_19e_total",
)
def exterior_doors_lines_19d_and_19e_total(context):
    line_19d = field(
        context,
        "federal.source_documents.f5695.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_19e = field(
        context,
        "federal.source_documents.f5695.page_2.field_29",
        type="money",
        blank="zero",
    )
    src = embedded("Add lines 19d and 19e")
    return value(line_19d + line_19e, evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_31",
    type="money",
    mode="calculated",
    provides="exterior_doors_additional_doors_tentative_credit",
)
def exterior_doors_additional_doors_tentative_credit(context):
    line_19f = field(
        context,
        "federal.source_documents.f5695.page_2.field_30",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 19f by 30% (0.30)")
    return value(round_cents(line_19f * 0.30), evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_32",
    type="money",
    mode="calculated",
    provides="exterior_doors_credit",
)
def exterior_doors_credit(context):
    line_19c = field(
        context,
        "federal.source_documents.f5695.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_19g = field(
        context,
        "federal.source_documents.f5695.page_2.field_31",
        type="money",
        blank="zero",
    )
    src = embedded("Add lines 19c and 19g. Do not enter more than $500")
    res = min(line_19c + line_19g, dollars(500))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_2.field_33",
    type="money",
    mode="calculated",
    provides="windows_and_skylights_four_most_expensive_total_cost",
)
def windows_and_skylights_four_most_expensive_total_cost(context):
    w1 = field(
        context,
        "federal.source_documents.f5695.page_2.field_36",
        type="money",
        blank="zero",
    )
    w2 = field(
        context,
        "federal.source_documents.f5695.page_2.field_39",
        type="money",
        blank="zero",
    )
    w3 = field(
        context,
        "federal.source_documents.f5695.page_2.field_42",
        type="money",
        blank="zero",
    )
    w4 = field(
        context,
        "federal.source_documents.f5695.page_2.field_45",
        type="money",
        blank="zero",
    )
    return value(
        w1 + w2 + w3 + w4,
        evidence=[embedded("four most expensive window(s)/skylight(s)")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_34",
    type="text",
    mode="user_entry",
)
def windows_and_skylights_qmin_digits_1_4_window_1(context):
    res = fact(
        context,
        "windows_and_skylights_qmin_digits_1_4.window_1",
        type="text",
        label="(i)",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_35",
    type="text",
    mode="informational",
)
def windows_and_skylights_qmin_digits_5_17_window_1(context):
    return no_value(evidence=[embedded('(i)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_36",
    type="money",
    mode="user_entry",
)
def windows_and_skylights_cost_window_1(context):
    res = fact(
        context,
        "windows_and_skylights_cost.window_1",
        type="money",
        label="(i) $",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_37",
    type="text",
    mode="user_entry",
)
def windows_and_skylights_qmin_digits_1_4_window_2(context):
    res = fact(
        context,
        "windows_and_skylights_qmin_digits_1_4.window_2",
        type="text",
        label="(ii)",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_38",
    type="text",
    mode="informational",
)
def windows_and_skylights_qmin_digits_5_17_window_2(context):
    return no_value(evidence=[embedded('(ii)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_39",
    type="money",
    mode="user_entry",
)
def windows_and_skylights_cost_window_2(context):
    res = fact(
        context,
        "windows_and_skylights_cost.window_2",
        type="money",
        label="(ii) $",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_40",
    type="text",
    mode="user_entry",
)
def windows_and_skylights_qmin_digits_1_4_window_3(context):
    res = fact(
        context,
        "windows_and_skylights_qmin_digits_1_4.window_3",
        type="text",
        label="(iii)",
    )
    return value(res, evidence=[embedded("(iii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_41",
    type="text",
    mode="informational",
)
def windows_and_skylights_qmin_digits_5_17_window_3(context):
    return no_value(evidence=[embedded('(iii)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_42",
    type="money",
    mode="user_entry",
)
def windows_and_skylights_cost_window_3(context):
    res = fact(
        context,
        "windows_and_skylights_cost.window_3",
        type="money",
        label="(iii) $",
    )
    return value(res, evidence=[embedded("(iii)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_43",
    type="text",
    mode="user_entry",
)
def windows_and_skylights_qmin_digits_1_4_window_4(context):
    res = fact(
        context,
        "windows_and_skylights_qmin_digits_1_4.window_4",
        type="text",
        label="(iv)",
    )
    return value(res, evidence=[embedded("(iv)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_44",
    type="text",
    mode="informational",
)
def windows_and_skylights_qmin_digits_5_17_window_4(context):
    return no_value(evidence=[embedded('(iv)')])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_45",
    type="money",
    mode="user_entry",
)
def windows_and_skylights_cost_window_4(context):
    res = fact(
        context,
        "windows_and_skylights_cost.window_4",
        type="money",
        label="(iv) $",
    )
    return value(res, evidence=[embedded("(iv)")])


@field_rule(
    target="federal.source_documents.f5695.page_2.field_46",
    type="money",
    mode="user_entry",
)
def windows_and_skylights_other_cost(context):
    res = fact(
        context,
        "windows_and_skylights_other_cost",
        type="money",
        label="Enter the cost of all other exterior windows and skylights. If none, enter -0-. (See instructions.)",
    )
    return value(
        res,
        evidence=[
            embedded(
                "b Enter the cost of all other exterior windows and skylights. If none, enter -0-."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_2.field_47",
    type="money",
    mode="calculated",
    provides="windows_and_skylights_lines_20a_and_20b_total",
)
def windows_and_skylights_lines_20a_and_20b_total(context):
    line_20a = field(
        context,
        "federal.source_documents.f5695.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_20b = field(
        context,
        "federal.source_documents.f5695.page_2.field_46",
        type="money",
        blank="zero",
    )
    return value(line_20a + line_20b, evidence=[embedded("c Add lines 20a and 20b")])

@field_rule(
    target="federal.source_documents.f5695.page_2.field_48",
    type="money",
    mode="calculated",
    provides="windows_and_skylights_credit",
)
def windows_and_skylights_credit(context):
    line_20c = field(
        context,
        "federal.source_documents.f5695.page_2.field_47",
        type="money",
        blank="zero",
    )
    src = embedded(
        "Multiply line 20c by 30% (0.30). Enter the results. Do not enter more than $600"
    )
    res = min(round_cents(line_20c * 0.30), dollars(600))
    return value(res, evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_1",
    type="choice",
    mode="choice",
)
def qualified_energy_property_home_in_us_yes(context):
    selected = choice(
        context,
        "qualified_energy_property_home_in_us",
        label="Did you incur costs for qualified energy property installed on or in connection with a home located in the United States that you use as a residence?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_2",
    type="choice",
    mode="choice",
)
def qualified_energy_property_home_in_us_no(context):
    selected = choice(
        context,
        "qualified_energy_property_home_in_us",
        label="Did you incur costs for qualified energy property installed on or in connection with a home located in the United States that you use as a residence?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("No")
    if selected == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_3",
    type="choice",
    mode="choice",
)
def qualified_energy_property_original_user_yes(context):
    selected = choice(
        context,
        "qualified_energy_property_original_user",
        label="Was the qualified energy property originally placed into service by you?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_4",
    type="choice",
    mode="choice",
)
def qualified_energy_property_original_user_no(context):
    selected = choice(
        context,
        "qualified_energy_property_original_user",
        label="Was the qualified energy property originally placed into service by you?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("No")
    if selected == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_3.field_5",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_street_address_property_1(context):
    res = fact(
        context,
        "qualified_energy_property_street_address.property_1",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_6",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_unit_number_property_1(context):
    res = fact(
        context,
        "qualified_energy_property_unit_number.property_1",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_7",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_city_property_1(context):
    res = fact(
        context,
        "qualified_energy_property_city.property_1",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_8",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_state_property_1(context):
    res = fact(
        context,
        "qualified_energy_property_state.property_1",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_9",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_zip_code_property_1(context):
    res = fact(
        context,
        "qualified_energy_property_zip_code.property_1",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_10",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_street_address_property_2(context):
    res = fact(
        context,
        "qualified_energy_property_street_address.property_2",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_11",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_unit_number_property_2(context):
    res = fact(
        context,
        "qualified_energy_property_unit_number.property_2",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_12",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_city_property_2(context):
    res = fact(
        context,
        "qualified_energy_property_city.property_2",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_13",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_state_property_2(context):
    res = fact(
        context,
        "qualified_energy_property_state.property_2",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_14",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_zip_code_property_2(context):
    res = fact(
        context,
        "qualified_energy_property_zip_code.property_2",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_15",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_street_address_property_3(context):
    res = fact(
        context,
        "qualified_energy_property_street_address.property_3",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_16",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_unit_number_property_3(context):
    res = fact(
        context,
        "qualified_energy_property_unit_number.property_3",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_17",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_city_property_3(context):
    res = fact(
        context,
        "qualified_energy_property_city.property_3",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_18",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_state_property_3(context):
    res = fact(
        context,
        "qualified_energy_property_state.property_3",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_19",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_zip_code_property_3(context):
    res = fact(
        context,
        "qualified_energy_property_zip_code.property_3",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])

@field_rule(
    target="federal.source_documents.f5695.page_3.field_20",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_street_address_property_4(context):
    res = fact(
        context,
        "qualified_energy_property_street_address.property_4",
        type="text",
        label="Number and street",
    )
    return value(res, evidence=[embedded("Number and street")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_21",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_unit_number_property_4(context):
    res = fact(
        context,
        "qualified_energy_property_unit_number.property_4",
        type="text",
        label="Unit no.",
    )
    return value(res, evidence=[embedded("Unit no.")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_22",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_city_property_4(context):
    res = fact(
        context,
        "qualified_energy_property_city.property_4",
        type="text",
        label="City or town",
    )
    return value(res, evidence=[embedded("City or town")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_23",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_state_property_4(context):
    res = fact(
        context,
        "qualified_energy_property_state.property_4",
        type="text",
        label="State",
    )
    return value(res, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_24",
    type="text",
    mode="user_entry",
)
def qualified_energy_property_zip_code_property_4(context):
    res = fact(
        context,
        "qualified_energy_property_zip_code.property_4",
        type="text",
        label="ZIP code",
    )
    return value(res, evidence=[embedded("ZIP code")])

@field_rule(
    target="federal.source_documents.f5695.page_3.field_25",
    type="money",
    mode="user_entry",
)
def central_air_conditioner_most_expensive_cost(context):
    res = fact(
        context,
        "central_air_conditioner_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive central air conditioner",
    )
    return value(
        res,
        evidence=[
            embedded(
                "a Enter the Qualified Manufacturer Identification Number and cost of the most"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_26",
    type="text",
    mode="user_entry",
)
def central_air_conditioner_most_expensive_qmin_digits_1_4(context):
    res = fact(
        context,
        "central_air_conditioner_most_expensive_qmin_digits_1_4",
        type="text",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive central air conditioner",
    )
    return value(
        res,
        evidence=[
            embedded(
                "a Enter the Qualified Manufacturer Identification Number and cost of the most"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_27",
    type="text",
    mode="informational",
)
def central_air_conditioner_most_expensive_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('a Enter the Qualified Manufacturer Identification Number and cost of the most')])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_28",
    type="money",
    mode="user_entry",
)
def central_air_conditioner_other_cost(context):
    res = fact(
        context,
        "central_air_conditioner_other_cost",
        type="money",
        label="Enter the cost of all other central air conditioners. If none, enter -0-",
    )
    return value(
        res,
        evidence=[
            embedded(
                "b Enter the cost of all other central air conditioners. If none, enter -0-"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_29",
    type="money",
    mode="calculated",
    provides="central_air_conditioner_lines_22a_and_22b_total",
)
def central_air_conditioner_lines_22a_and_22b_total(context):
    line_22a = field(
        context,
        "federal.source_documents.f5695.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_22b = field(
        context,
        "federal.source_documents.f5695.page_3.field_28",
        type="money",
        blank="zero",
    )
    return value(
        line_22a + line_22b,
        evidence=[embedded("c Add lines 22a and 22b")],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_30",
    type="money",
    mode="calculated",
    provides="central_air_conditioner_credit",
)
def central_air_conditioner_credit(context):
    line_22c = field(
        context,
        "federal.source_documents.f5695.page_3.field_29",
        type="money",
        blank="zero",
    )
    src = embedded(
        "d Multiply line 22c by 30% (0.30). Enter the results. Do not enter more than $600"
    )
    return value(
        min(round_cents(line_22c * 0.30), dollars(600)),
        evidence=[src],
    )

@field_rule(
    target="federal.source_documents.f5695.page_3.field_31",
    type="money",
    mode="calculated",
    provides="water_heaters_two_most_expensive_total_cost",
)
def water_heaters_two_most_expensive_total_cost(context):
    cost_1 = field(
        context,
        "federal.source_documents.f5695.page_3.field_34",
        type="money",
        blank="zero",
    )
    cost_2 = field(
        context,
        "federal.source_documents.f5695.page_3.field_37",
        type="money",
        blank="zero",
    )
    return value(
        cost_1 + cost_2,
        evidence=[
            embedded(
                "23 a Enter the Qualified Manufacturer Identification Number(s) and cost(s) of the two"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_32",
    type="text",
    mode="user_entry",
)
def water_heaters_qmin_digits_1_4_water_heater_1(context):
    res = fact(
        context,
        "water_heaters_qmin_digits_1_4.water_heater_1",
        type="text",
        label="(i)",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_33",
    type="text",
    mode="informational",
)
def water_heaters_qmin_digits_5_17_water_heater_1(context):
    return no_value(evidence=[embedded('(i)')])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_34",
    type="money",
    mode="user_entry",
)
def water_heaters_cost_water_heater_1(context):
    res = fact(
        context,
        "water_heaters_cost.water_heater_1",
        type="money",
        label="(i) $",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_35",
    type="text",
    mode="user_entry",
)
def water_heaters_qmin_digits_1_4_water_heater_2(context):
    res = fact(
        context,
        "water_heaters_qmin_digits_1_4.water_heater_2",
        type="text",
        label="(ii)",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_36",
    type="text",
    mode="informational",
)
def water_heaters_qmin_digits_5_17_water_heater_2(context):
    return no_value(evidence=[embedded('(ii)')])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_37",
    type="money",
    mode="user_entry",
)
def water_heaters_cost_water_heater_2(context):
    res = fact(
        context,
        "water_heaters_cost.water_heater_2",
        type="money",
        label="(ii) $",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_38",
    type="money",
    mode="user_entry",
)
def water_heaters_other_cost(context):
    res = fact(
        context,
        "water_heaters_other_cost",
        type="money",
        label="Enter the cost of all other natural gas, propane, or oil water heaters. If none, enter -0-",
    )
    return value(
        res,
        evidence=[
            embedded(
                "b Enter the cost of all other natural gas, propane, or oil water heaters. If none,"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_39",
    type="money",
    mode="calculated",
    provides="water_heaters_lines_23a_and_23b_total",
)
def water_heaters_lines_23a_and_23b_total(context):
    line_23a = field(
        context,
        "federal.source_documents.f5695.page_3.field_31",
        type="money",
        blank="zero",
    )
    line_23b = field(
        context,
        "federal.source_documents.f5695.page_3.field_38",
        type="money",
        blank="zero",
    )
    return value(line_23a + line_23b, evidence=[embedded("c Add lines 23a and 23b")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_40",
    type="money",
    mode="calculated",
    provides="water_heaters_credit",
)
def water_heaters_credit(context):
    line_23c = field(
        context,
        "federal.source_documents.f5695.page_3.field_39",
        type="money",
        blank="zero",
    )
    src = embedded(
        "d Multiply line 23c by 30% (0.30). Enter the results. Do not enter more than $600"
    )
    res = min(round_cents(line_23c * 0.30), dollars(600))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_3.field_41",
    type="money",
    mode="user_entry",
)
def furnace_or_hot_water_boiler_most_expensive_cost(context):
    res = fact(
        context,
        "furnace_or_hot_water_boiler_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive natural gas, propane, or oil furnace or hot water boiler",
    )
    return value(
        res,
        evidence=[
            embedded(
                "24 a Enter the Qualified Manufacturer Identification Number and cost of the most"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_42",
    type="text",
    mode="user_entry",
)
def furnace_or_hot_water_boiler_most_expensive_qmin_digits_1_4(context):
    res = fact(
        context,
        "furnace_or_hot_water_boiler_most_expensive_qmin_digits_1_4",
        type="text",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive natural gas, propane, or oil furnace or hot water boiler",
    )
    return value(
        res,
        evidence=[
            embedded(
                "24 a Enter the Qualified Manufacturer Identification Number and cost of the most"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_43",
    type="text",
    mode="informational",
)
def furnace_or_hot_water_boiler_most_expensive_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('24 a Enter the Qualified Manufacturer Identification Number and cost of the most')])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_44",
    type="money",
    mode="user_entry",
)
def furnace_or_hot_water_boiler_other_cost(context):
    res = fact(
        context,
        "furnace_or_hot_water_boiler_other_cost",
        type="money",
        label="Enter the cost of all other natural gas, propane, or oil furnace or hot water boilers. If none, enter -0-",
    )
    return value(
        res,
        evidence=[
            embedded(
                "b Enter the cost of all other natural gas, propane, or oil furnace or hot water"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_45",
    type="money",
    mode="calculated",
    provides="furnace_or_hot_water_boiler_lines_24a_and_24b_total",
)
def furnace_or_hot_water_boiler_lines_24a_and_24b_total(context):
    line_24a = field(
        context,
        "federal.source_documents.f5695.page_3.field_41",
        type="money",
        blank="zero",
    )
    line_24b = field(
        context,
        "federal.source_documents.f5695.page_3.field_44",
        type="money",
        blank="zero",
    )
    return value(line_24a + line_24b, evidence=[embedded("c Add lines 24a and 24b")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_46",
    type="money",
    mode="calculated",
    provides="furnace_or_hot_water_boiler_credit",
)
def furnace_or_hot_water_boiler_credit(context):
    line_24c = field(
        context,
        "federal.source_documents.f5695.page_3.field_45",
        type="money",
        blank="zero",
    )
    src = embedded(
        "d Multiply line 24c by 30% (0.30). Enter the results. Do not enter more than $600"
    )
    res = min(round_cents(line_24c * 0.30), dollars(600))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_3.field_47",
    type="choice",
    mode="choice",
)
def enabling_property_installed_in_tax_year_yes(context):
    selected = choice(
        context,
        "enabling_property_installed_in_tax_year",
        label="Did you install improvements or replacements of panelboards, subpanelboards, branch circuits, or feeders (enabling property) to enable the installation and use of a separate qualified energy efficient improvement or qualified energy property (enabled property), and were both the enabling property and the enabled property installed in 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_48",
    type="choice",
    mode="choice",
)
def enabling_property_installed_in_tax_year_no(context):
    selected = choice(
        context,
        "enabling_property_installed_in_tax_year",
        label="Did you install improvements or replacements of panelboards, subpanelboards, branch circuits, or feeders (enabling property) to enable the installation and use of a separate qualified energy efficient improvement or qualified energy property (enabled property), and were both the enabling property and the enabled property installed in 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("No")
    if selected == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_49",
    type="text",
    mode="user_entry",
)
def enabled_property_code_1(context):
    res = fact(
        context,
        "enabled_property_code.code_1",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_50",
    type="text",
    mode="user_entry",
)
def enabled_property_code_2(context):
    res = fact(
        context,
        "enabled_property_code.code_2",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_51",
    type="text",
    mode="user_entry",
)
def enabled_property_code_3(context):
    res = fact(
        context,
        "enabled_property_code.code_3",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_52",
    type="text",
    mode="user_entry",
)
def enabled_property_code_4(context):
    res = fact(
        context,
        "enabled_property_code.code_4",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_53",
    type="text",
    mode="user_entry",
)
def enabled_property_code_5(context):
    res = fact(
        context,
        "enabled_property_code.code_5",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_54",
    type="text",
    mode="user_entry",
)
def enabled_property_code_6(context):
    res = fact(
        context,
        "enabled_property_code.code_6",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_55",
    type="text",
    mode="user_entry",
)
def enabled_property_code_7(context):
    res = fact(
        context,
        "enabled_property_code.code_7",
        type="text",
        label="If you checked the “Yes” box for line 25a, enter the code for the type of enabled property. Code(s)",
    )
    return value(res, evidence=[embedded("Code(s)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_56",
    type="money",
    mode="user_entry",
)
def enabling_property_costs(context):
    res = fact(
        context,
        "enabling_property_costs",
        type="money",
        label="Enter the cost of improvements or replacement of enabling property",
    )
    return value(
        res,
        evidence=[
            embedded("Enter the cost of improvements or replacement of enabling property")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_3.field_57",
    type="text",
    mode="user_entry",
)
def enabling_property_qmin_digits_1_4_enabling_property_1(context):
    res = fact(
        context,
        "enabling_property_qmin_digits_1_4.enabling_property_1",
        type="text",
        label="Enter the Qualified Manufacturer Identification Number(s) of the enabling property. (i)",
    )
    return value(res, evidence=[embedded("(i)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_58",
    type="text",
    mode="user_entry",
)
def enabling_property_qmin_digits_1_4_enabling_property_2(context):
    res = fact(
        context,
        "enabling_property_qmin_digits_1_4.enabling_property_2",
        type="text",
        label="Enter the Qualified Manufacturer Identification Number(s) of the enabling property. (ii)",
    )
    return value(res, evidence=[embedded("(ii)")])


@field_rule(
    target="federal.source_documents.f5695.page_3.field_59",
    type="money",
    mode="calculated",
    provides="enabling_property_credit",
)
def enabling_property_credit(context):
    line_25c = field(
        context,
        "federal.source_documents.f5695.page_3.field_56",
        type="money",
        blank="zero",
    )
    src = embedded(
        "e Multiply line 25c by 30% (0.30). Enter the results. Do not enter more than $600"
    )
    res = min(round_cents(line_25c * 0.30), dollars(600))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_4.field_1",
    type="choice",
    mode="choice",
)
def home_energy_audit_costs_incurred_yes(context):
    selected = choice(
        context,
        "home_energy_audit_costs_incurred",
        label="Did you incur costs for a home energy audit of your main home in the United States with a written report by a certified home energy auditor?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Did you incur costs for a home energy audit that included an inspection of your main home located in")
    if selected == "yes":
        return value("yes", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_2",
    type="choice",
    mode="choice",
)
def home_energy_audit_costs_incurred_no(context):
    selected = choice(
        context,
        "home_energy_audit_costs_incurred",
        label="Did you incur costs for a home energy audit of your main home in the United States with a written report by a certified home energy auditor?",
        options={"no": "No", "yes": "Yes"},
    )
    src = embedded("Did you incur costs for a home energy audit that included an inspection of your main home located in")
    if selected == "no":
        return value("no", evidence=[src])
    return no_value(evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_3",
    type="money",
    mode="user_entry",
)
def home_energy_audit_costs(context):
    res = fact(
        context,
        "home_energy_audit_costs",
        type="money",
        label="Cost of home energy audits",
        description="Enter the amounts you paid for home energy audits in 2025.",
    )
    return value(
        res,
        evidence=[
            embedded("Enter the cost of the home energy audits"),
            instruction(
                "federal.source_documents.i5695.section_0039",
                "Line 26b. Enter the amounts you paid for home energy audits in\n2025.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_4",
    type="money",
    mode="calculated",
    provides="home_energy_audit_credit",
)
def home_energy_audit_credit(context):
    audit_no = field(context, "federal.source_documents.f5695.page_4.field_2", type="choice")
    line_26b = field(context, "federal.source_documents.f5695.page_4.field_3", type="money", blank="zero")
    src = embedded("Multiply line 26b by 30% (0.30). Enter the results. Do not enter more than $150 .")
    gate = instruction(
        "federal.source_documents.i5695.section_0039",
        "If you check the “No” box, you can't claim the home energy audit\ncredit.",
    )
    if audit_no == "no":
        return value(dollars(0), evidence=[src, gate])
    return value(min(round_cents(line_26b * 0.30), dollars(150)), evidence=[src, gate])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_5",
    type="money",
    mode="calculated",
    provides="energy_efficiency_improvements_and_energy_property_subtotal",
)
def energy_efficiency_line_27_subtotal(context):
    a17_no = field(context, "federal.source_documents.f5695.page_2.field_4", type="choice")
    b17_no = field(context, "federal.source_documents.f5695.page_2.field_6", type="choice")
    c17_no = field(context, "federal.source_documents.f5695.page_2.field_8", type="choice")
    e17_yes = field(context, "federal.source_documents.f5695.page_2.field_14", type="choice")
    a21_no = field(context, "federal.source_documents.f5695.page_3.field_2", type="choice")
    b21_no = field(context, "federal.source_documents.f5695.page_3.field_4", type="choice")
    a25_no = field(context, "federal.source_documents.f5695.page_3.field_48", type="choice")
    a26_no = field(context, "federal.source_documents.f5695.page_4.field_2", type="choice")

    l18b = field(context, "federal.source_documents.f5695.page_2.field_17", type="money", blank="zero")
    l19h = field(context, "federal.source_documents.f5695.page_2.field_32", type="money", blank="zero")
    l20d = field(context, "federal.source_documents.f5695.page_2.field_48", type="money", blank="zero")
    l22d = field(context, "federal.source_documents.f5695.page_3.field_30", type="money", blank="zero")
    l23d = field(context, "federal.source_documents.f5695.page_3.field_40", type="money", blank="zero")
    l24d = field(context, "federal.source_documents.f5695.page_3.field_46", type="money", blank="zero")
    l25e = field(context, "federal.source_documents.f5695.page_3.field_59", type="money", blank="zero")
    l26c = field(context, "federal.source_documents.f5695.page_4.field_4", type="money", blank="zero")

    gate17 = a17_no == "No" or b17_no == "No" or c17_no == "No"

    if gate17 or e17_yes == "yes":
        l18b = dollars(0)
        l19h = dollars(0)
        l20d = dollars(0)
    if a21_no == "no" or b21_no == "no":
        l22d = dollars(0)
        l23d = dollars(0)
        l24d = dollars(0)
        l25e = dollars(0)
    if a25_no == "no":
        l25e = dollars(0)
    if a26_no == "no":
        l26c = dollars(0)

    total = l18b + l19h + l20d + l22d + l23d + l24d + l25e + l26c
    return value(
        total,
        evidence=[
            embedded("Add lines 18b, 19h, 20d, 22d, 23d, 24d, 25e, and 26c ."),
            instruction(
                "federal.source_documents.i5695.section_0038",
                "If you check the\n“No” box, you can't take the credit for enabling property costs.",
            ),
            instruction(
                "federal.source_documents.i5695.section_0039",
                "If you check the “No” box, you can't claim the home energy audit\ncredit.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f5695.page_4.field_6",
    type="money",
    mode="calculated",
    provides="energy_efficiency_improvements_and_energy_property_credit_limit",
)
def energy_efficiency_improvements_and_energy_property_credit_limit(context):
    line_27 = field(
        context,
        "federal.source_documents.f5695.page_4.field_5",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the smaller of line 27 or $1,200 .")
    res = min(line_27, dollars(1200))
    return value(res, evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_4.field_7",
    type="money",
    mode="user_entry",
)
def heat_pump_most_expensive_cost(context):
    res = fact(
        context,
        "heat_pump_most_expensive_cost",
        type="money",
        label="Cost of the most expensive electric or natural gas heat pump",
        description="Amount you paid for the most expensive electric or natural gas heat pump that achieves the highest CEE efficiency tier.",
    )
    return value(
        res,
        evidence=[
            embedded("expensive electric or natural gas heat pump"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29a. Enter the QMID and amount you paid for the most\nexpensive electric or natural gas heat pump",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_8",
    type="text",
    mode="user_entry",
)
def heat_pump_most_expensive_qmin_digits_1_4(context):
    res = fact(
        context,
        "heat_pump_most_expensive_qmin_digits_1_4",
        type="text",
        label="Heat pump QMID (first 4 characters)",
        description="First 4 characters of the Qualified Manufacturer Identification Number of the most expensive electric or natural gas heat pump.",
    )
    return value(
        res,
        evidence=[
            embedded("a Enter the Qualified Manufacturer Identification Number and cost of the most")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_9",
    type="text",
    mode="informational",
)
def heat_pump_most_expensive_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('a Enter the Qualified Manufacturer Identification Number and cost of the most')])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_10",
    type="money",
    mode="user_entry",
)
def heat_pump_other_cost(context):
    res = fact(
        context,
        "heat_pump_other_cost",
        type="money",
        label="Cost of all other electric or natural gas heat pumps",
        description="Amounts paid for all other qualifying electric or natural gas heat pumps. If none, enter 0.",
    )
    return value(
        res,
        evidence=[
            embedded("Enter the cost of all other electric or natural gas heat pumps. If none, enter -0-"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29b. Enter the amounts you paid for all other electric or natural\ngas heat pumps",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_11",
    type="money",
    mode="user_entry",
)
def heat_pump_water_heater_most_expensive_cost(context):
    res = fact(
        context,
        "heat_pump_water_heater_most_expensive_cost",
        type="money",
        label="Cost of the most expensive heat pump water heater",
        description="Amount you paid for the most expensive electric or natural gas heat pump water heater that achieves the highest CEE efficiency tier.",
    )
    return value(
        res,
        evidence=[
            embedded("expensive electric or natural gas heat pump water heater"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29c. Enter the QMID and amount you paid for the most\nexpensive electric or natural gas heat pump water heater",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_12",
    type="text",
    mode="user_entry",
)
def heat_pump_water_heater_most_expensive_qmin_digits_1_4(context):
    res = fact(
        context,
        "heat_pump_water_heater_most_expensive_qmin_digits_1_4",
        type="text",
        label="Heat pump water heater QMID (first 4 characters)",
    )
    return value(
        res,
        evidence=[
            embedded("c Enter the Qualified Manufacturer Identification Number and cost of the most")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_13",
    type="text",
    mode="informational",
)
def heat_pump_water_heater_most_expensive_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('c Enter the Qualified Manufacturer Identification Number and cost of the most')])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_14",
    type="money",
    mode="user_entry",
)
def heat_pump_water_heater_other_cost(context):
    res = fact(
        context,
        "heat_pump_water_heater_other_cost",
        type="money",
        label="Cost of all other heat pump water heaters",
        description="Amounts paid for all other qualifying electric or natural gas heat pump water heaters. If none, enter 0.",
    )
    return value(
        res,
        evidence=[
            embedded("d Enter the cost of all other electric or natural gas heat pump water heaters. If"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29d. Enter the amounts you paid for all other electric or natural\ngas heat pump water heaters",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_15",
    type="money",
    mode="user_entry",
)
def biomass_stove_or_boiler_most_expensive_cost(context):
    res = fact(
        context,
        "biomass_stove_or_boiler_most_expensive_cost",
        type="money",
        label="Cost of the most expensive biomass stove or boiler",
        description="Amount you paid for the most expensive biomass stove or boiler with a thermal efficiency rating of at least 75%.",
    )
    return value(
        res,
        evidence=[
            embedded("expensive biomass stove or boiler"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29e. Enter the QMID and amount you paid for the most\nexpensive biomass stove or biomass boiler",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_16",
    type="text",
    mode="user_entry",
)
def biomass_stove_or_boiler_most_expensive_qmin_digits_1_4(context):
    res = fact(
        context,
        "biomass_stove_or_boiler_most_expensive_qmin_digits_1_4",
        type="text",
        label="Biomass stove or boiler QMID (first 4 characters)",
    )
    return value(
        res,
        evidence=[
            embedded("e Enter the Qualified Manufacturer Identification Number and cost of the most")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_17",
    type="text",
    mode="informational",
)
def biomass_stove_or_boiler_most_expensive_qmin_digits_5_17(context):
    return no_value(evidence=[embedded('e Enter the Qualified Manufacturer Identification Number and cost of the most')])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_18",
    type="money",
    mode="user_entry",
)
def biomass_stove_or_boiler_other_cost(context):
    res = fact(
        context,
        "biomass_stove_or_boiler_other_cost",
        type="money",
        label="Cost of all other biomass stoves and boilers",
        description="Amounts paid for all other qualifying biomass stoves and biomass boilers. If none, enter 0.",
    )
    return value(
        res,
        evidence=[
            embedded("Enter the cost of all other biomass stoves and biomass boilers. If none, enter -0-"),
            instruction(
                "federal.source_documents.i5695.section_0040",
                "Line 29f. Enter the amounts you paid for all other biomass stoves\nand biomass boilers",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_19",
    type="money",
    mode="calculated",
    provides="heat_pumps_and_biomass_stoves_total_cost",
)
def heat_pumps_and_biomass_line_29g_total(context):
    a21_no = field(context, "federal.source_documents.f5695.page_3.field_2", type="choice")
    b21_no = field(context, "federal.source_documents.f5695.page_3.field_4", type="choice")
    l29a = field(context, "federal.source_documents.f5695.page_4.field_7", type="money", blank="zero")
    l29b = field(context, "federal.source_documents.f5695.page_4.field_10", type="money", blank="zero")
    l29c = field(context, "federal.source_documents.f5695.page_4.field_11", type="money", blank="zero")
    l29d = field(context, "federal.source_documents.f5695.page_4.field_14", type="money", blank="zero")
    l29e = field(context, "federal.source_documents.f5695.page_4.field_15", type="money", blank="zero")
    l29f = field(context, "federal.source_documents.f5695.page_4.field_18", type="money", blank="zero")
    src = embedded("Add lines 29a through 29f")
    gated = a21_no == "no" or b21_no == "no"
    if gated:
        return value(dollars(0), evidence=[src])
    return value(l29a + l29b + l29c + l29d + l29e + l29f, evidence=[src])


@field_rule(
    target="federal.source_documents.f5695.page_4.field_20",
    type="money",
    mode="calculated",
    provides="heat_pumps_and_biomass_stoves_credit",
)
def heat_pumps_and_biomass_line_29h_credit(context):
    a21_no = field(context, "federal.source_documents.f5695.page_3.field_2", type="choice")
    b21_no = field(context, "federal.source_documents.f5695.page_3.field_4", type="choice")
    line_29g = field(context, "federal.source_documents.f5695.page_4.field_19", type="money", blank="zero")
    src = embedded(
        "Multiply line 29g by 30% (0.30). Enter the results. Do not enter more than $2,000"
    )
    gated = a21_no == "no" or b21_no == "no"
    if gated:
        return value(dollars(0), evidence=[src])
    return value(min(round_cents(line_29g * 0.30), dollars(2000)), evidence=[src])

@field_rule(
    target="federal.source_documents.f5695.page_4.field_21",
    type="money",
    mode="calculated",
    provides="energy_efficient_home_improvement_credit_tentative_amount",
)
def energy_efficient_home_improvement_credit_tentative_amount(context):
    line_28 = field(
        context,
        "federal.source_documents.f5695.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_29h = field(
        context,
        "federal.source_documents.f5695.page_4.field_20",
        type="money",
        blank="zero",
    )
    return value(
        line_28 + line_29h, evidence=[embedded("Add lines 28 and 29h")]
    )

@field_rule(
    target="federal.source_documents.f5695.page_4.field_22",
    type="money",
    mode="calculated",
    provides="energy_efficient_home_improvement_credit_tax_liability_limit",
)
def energy_efficient_home_improvement_line_31_tax_liability_limit(context):
    form_src = embedded(
        "Limitation based on tax liability. Enter the amount from the Energy Efficient Home Improvement Credit"
    )
    ws_line_1 = instruction(
        "federal.source_documents.i5695.section_0043",
        "Enter the amount from Form 1040,\n1040-SR, or 1040-NR, line 18",
    )
    ws_line_2 = instruction(
        "federal.source_documents.i5695.section_0043",
        "Enter the total of the following\ncredit(s)/adjustment(s) if you are\ntaking the credit(s)/adjustment(s) on\nyour 2025 income tax return:",
    )
    ws_line_3 = instruction(
        "federal.source_documents.i5695.section_0043",
        "Subtract line 2 from line 1. Also\nenter this amount on Form 5695,\nline 31.",
    )
    line_1 = semantic_value(context, "tax_before_credits", type="money")
    if line_1 is None:
        return no_value(evidence=[form_src, ws_line_1, ws_line_3])
    sch3_6l = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    ftc = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    care = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    elderly = semantic_value(context, "credit_for_elderly_or_disabled", type="money", blank="zero")
    education = semantic_value(context, "nonrefundable_education_credits", type="money", blank="zero")
    saver = semantic_value(context, "saver_credit", type="money", blank="zero")
    line_2 = sch3_6l + ftc + care + elderly + education + saver
    line_3 = line_1 - line_2
    if line_3 < dollars(0):
        line_3 = dollars(0)
    return value(line_3, evidence=[form_src, ws_line_1, ws_line_2, ws_line_3])

@field_rule(
    target="federal.source_documents.f5695.page_4.field_23",
    type="money",
    mode="calculated",
    provides="energy_efficient_home_improvement_credit",
)
def energy_efficient_home_improvement_credit(context):
    line_30 = field(
        context,
        "federal.source_documents.f5695.page_4.field_21",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "federal.source_documents.f5695.page_4.field_22",
        type="money",
        blank="zero",
    )
    res = min(line_30, line_31)
    return value(
        res,
        evidence=[
            embedded(
                "Energy efficient home improvement credit. Enter the smaller of line 30 or line 31. Also include this"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_24",
    type="boolean",
    mode="user_entry",
)
def energy_efficient_home_improvement_joint_occupants_rule_applies(context):
    res = fact(
        context,
        "energy_efficient_home_improvement_joint_occupants_rule_applies",
        type="boolean",
        label="If the special rule for joint occupants applies, check here",
    )
    return value(
        res,
        evidence=[
            embedded("If the special rule for joint occupants applies, check here")
        ],
    )


@field_rule(
    target="federal.source_documents.f5695.page_4.field_25",
    type="boolean",
    mode="user_entry",
)
def energy_efficient_home_improvement_condo_or_coop_fractional_share(context):
    res = fact(
        context,
        "energy_efficient_home_improvement_condo_or_coop_fractional_share",
        type="boolean",
        label="If you live in a condominium or cooperative and have a fractional share of the qualified energy efficiency improvements or residential energy property expenditures, check here",
    )
    return value(
        res,
        evidence=[
            embedded(
                "If you live in a condominium or cooperative and have a fractional share of the qualified energy efficiency"
            )
        ],
    )
