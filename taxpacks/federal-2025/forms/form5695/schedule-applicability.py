@decision_rule(target="federal.form5695", kind="schedule")
def form5695_schedule_requirement(context):
    solar_elec = (fact(
        context,
        "qualified_solar_electric_property_costs",
        type="money",
        label="Qualified solar electric property costs",
    ) or dollars(0))
    solar_water = (fact(
        context,
        "qualified_solar_water_heating_property_costs",
        type="money",
        label="Qualified solar water heating property costs",
    ) or dollars(0))
    wind = (fact(
        context,
        "qualified_small_wind_energy_property_costs",
        type="money",
        label="Qualified small wind energy property costs",
    ) or dollars(0))
    geothermal = (fact(
        context,
        "qualified_geothermal_heat_pump_property_costs",
        type="money",
        label="Qualified geothermal heat pump property costs",
    ) or dollars(0))
    battery = (fact(
        context,
        "qualified_battery_technology_costs",
        type="money",
        label="If you checked the “Yes” box, enter the qualified battery technology costs",
    ) or dollars(0))
    fuel_cell = (fact(
        context,
        "qualified_fuel_cell_property_costs",
        type="money",
        label="Qualified fuel cell property costs",
    ) or dollars(0))
    carryforward = (fact(
        context,
        "residential_clean_energy_credit_carryforward_from_prior_year",
        type="money",
        label="Credit carryforward from 2024. Enter the amount, if any, from your 2024 Form 5695, line 16",
    ) or dollars(0))

    insulation = (fact(
        context,
        "insulation_or_air_sealing_material_costs",
        type="money",
        label="Enter the cost of insulation material or system (include air sealing material or system) specifically and primarily designed to reduce heat loss or gain of your home that meets the criteria established by the IECC. (See instructions.)",
    ) or dollars(0))
    door1 = (fact(
        context,
        "exterior_doors_most_expensive_door_cost",
        type="money",
        label="Enter the cost of the most expensive door you bought",
    ) or dollars(0))
    door2 = (fact(
        context,
        "exterior_doors_next_most_expensive_door_cost.door_2",
        type="money",
        label="(i) $",
    ) or dollars(0))
    door3 = (fact(
        context,
        "exterior_doors_next_most_expensive_door_cost.door_3",
        type="money",
        label="(ii) $",
    ) or dollars(0))
    door_other = (fact(
        context,
        "exterior_doors_other_qualifying_doors_cost",
        type="money",
        label="Enter the cost of all other qualifying exterior doors. If none, enter -0-",
    ) or dollars(0))
    win1 = (fact(
        context,
        "windows_and_skylights_cost.window_1",
        type="money",
        label="(i) $",
    ) or dollars(0))
    win2 = (fact(
        context,
        "windows_and_skylights_cost.window_2",
        type="money",
        label="(ii) $",
    ) or dollars(0))
    win3 = (fact(
        context,
        "windows_and_skylights_cost.window_3",
        type="money",
        label="(iii) $",
    ) or dollars(0))
    win4 = (fact(
        context,
        "windows_and_skylights_cost.window_4",
        type="money",
        label="(iv) $",
    ) or dollars(0))
    win_other = (fact(
        context,
        "windows_and_skylights_other_cost",
        type="money",
        label="Enter the cost of all other exterior windows and skylights. If none, enter -0-. (See instructions.)",
    ) or dollars(0))
    ac1 = (fact(
        context,
        "central_air_conditioner_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive central air conditioner",
    ) or dollars(0))
    ac_other = (fact(
        context,
        "central_air_conditioner_other_cost",
        type="money",
        label="Enter the cost of all other central air conditioners. If none, enter -0-",
    ) or dollars(0))
    water1 = (fact(
        context,
        "water_heaters_cost.water_heater_1",
        type="money",
        label="(i) $",
    ) or dollars(0))
    water2 = (fact(
        context,
        "water_heaters_cost.water_heater_2",
        type="money",
        label="(ii) $",
    ) or dollars(0))
    water_other = (fact(
        context,
        "water_heaters_other_cost",
        type="money",
        label="Enter the cost of all other natural gas, propane, or oil water heaters. If none, enter -0-",
    ) or dollars(0))
    furnace1 = (fact(
        context,
        "furnace_or_hot_water_boiler_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive natural gas, propane, or oil furnace or hot water boiler",
    ) or dollars(0))
    furnace_other = (fact(
        context,
        "furnace_or_hot_water_boiler_other_cost",
        type="money",
        label="Enter the cost of all other natural gas, propane, or oil furnace or hot water boilers. If none, enter -0-",
    ) or dollars(0))
    enabling = (fact(
        context,
        "enabling_property_costs",
        type="money",
        label="Enter the cost of improvements or replacement of enabling property",
    ) or dollars(0))
    audit = (fact(
        context,
        "home_energy_audit_costs",
        type="money",
        label="Enter the cost of the home energy audits",
    ) or dollars(0))
    hp1 = (fact(
        context,
        "heat_pump_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive electric or natural gas heat pump",
    ) or dollars(0))
    hp_other = (fact(
        context,
        "heat_pump_other_cost",
        type="money",
        label="Enter the cost of all other electric or natural gas heat pumps. If none, enter -0-",
    ) or dollars(0))
    hp_water1 = (fact(
        context,
        "heat_pump_water_heater_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive electric or natural gas heat pump water heater",
    ) or dollars(0))
    hp_water_other = (fact(
        context,
        "heat_pump_water_heater_other_cost",
        type="money",
        label="Enter the cost of all other electric or natural gas heat pump water heaters. If none, enter -0-",
    ) or dollars(0))
    biomass1 = (fact(
        context,
        "biomass_stove_or_boiler_most_expensive_cost",
        type="money",
        label="Enter the Qualified Manufacturer Identification Number and cost of the most expensive biomass stove or boiler",
    ) or dollars(0))
    biomass_other = (fact(
        context,
        "biomass_stove_or_boiler_other_cost",
        type="money",
        label="Enter the cost of all other biomass stoves and biomass boilers. If none, enter -0-",
    ) or dollars(0))

    has_clean_energy_expenses = (
        solar_elec > 0
        or solar_water > 0
        or wind > 0
        or geothermal > 0
        or battery > 0
        or fuel_cell > 0
        or carryforward > 0
    )

    has_home_improvement_expenses = (
        insulation > 0
        or door1 > 0
        or door2 > 0
        or door3 > 0
        or door_other > 0
        or win1 > 0
        or win2 > 0
        or win3 > 0
        or win4 > 0
        or win_other > 0
        or ac1 > 0
        or ac_other > 0
        or water1 > 0
        or water2 > 0
        or water_other > 0
        or furnace1 > 0
        or furnace_other > 0
        or enabling > 0
        or audit > 0
        or hp1 > 0
        or hp_other > 0
        or hp_water1 > 0
        or hp_water_other > 0
        or biomass1 > 0
        or biomass_other > 0
    )

    if has_clean_energy_expenses or has_home_improvement_expenses:
        doc_ref = instruction(
            "federal.source_documents.i5695.section_0006",
            "Use Form 5695 to figure and take your residential energy credits.",
        )
        return outcome(
            "required",
            reason="Form 5695 is required to calculate and claim residential energy credits or carryforwards.",
            evidence=[doc_ref],
        )

    doc_ref_na = instruction(
        "federal.source_documents.i5695.section_0006",
        "Use Form 5695 to figure and take your residential energy credits.",
    )
    return outcome(
        "not_applicable",
        reason="Form 5695 is not applicable because the taxpayer has no qualifying residential energy expenses or credit carryforward.",
        evidence=[doc_ref_na],
    )
