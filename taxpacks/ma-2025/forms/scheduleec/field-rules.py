@field_rule(target="ma.source_documents.2025_schedule_ec.page_1.field_1", type="text", mode="copied")
def taxpayer_name_copied(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
        description="Name(s) as shown on Massachusetts Form 1 or 1-NR/PY",
    )
    return value(name, evidence=[embedded("Name(s) as shown on Massachusetts Form 1 or 1-NR/PY")])

@field_rule(target="ma.source_documents.2025_schedule_ec.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn_copied(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_ec.page_1.field_3", type="text", mode="user_entry")
def principal_residence_street_address_entry(context):
    address = fact(
        context,
        "principal_residence_street_address",
        type="text",
        label="Principal residence street address",
        description="Address of principal residence in Massachusetts (do not enter PO box)",
    )
    return value(
        address,
        evidence=[
            embedded("Address of principal residence in Massachusetts (do not enter PO box)"),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0001",
                "The address of principal residence in Massachusetts must be the ac-\ntual street address of the residence, not a PO box.",
            ),
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_ec.page_1.field_4", type="text", mode="user_entry")
def principal_residence_city_entry(context):
    city = fact(
        context,
        "principal_residence_city",
        type="text",
        label="Principal residence city or town",
        description="City/Town",
    )
    return value(city, evidence=[embedded("City/Town")])

@field_rule(target="ma.source_documents.2025_schedule_ec.page_1.field_5", type="text", mode="user_entry")
def principal_residence_state_entry(context):
    st = fact(
        context,
        "principal_residence_state",
        type="text",
        label="Principal residence state",
        description="State",
    )
    return value(st, evidence=[embedded("state")])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_6",
    type="text",
    mode="user_entry",
)
def principal_residence_zip_code_entry(context):
    zip_code = fact(
        context,
        "principal_residence_zip_code",
        type="text",
        label="Principal residence zip code",
        description="Zip",
    )
    return value(zip_code, evidence=[embedded("Zip")])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_7",
    type="money",
    mode="user_entry",
)
def solar_wind_energy_property_cost_entry(context):
    cost = fact(
        context,
        "solar_wind_energy_property_cost",
        type="money",
        label="Cost of renewable solar and/or wind energy property",
        description="Cost of renewable solar and/or wind energy property installed in your principal Massachusetts residence in 2025. Enclose a statement describing the nature of the expenditures",
    )
    return value(
        cost,
        evidence=[
            embedded("1 Cost of renewable solar and/or wind energy property installed in your principal Massachusetts residence in 2025. Enclose a statement describing the nature of the expenditures"),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Line 1. Enter the cost, including installation, of the renewable energy\nsource properties for your principal residence.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_8",
    type="money",
    mode="user_entry",
)
def hud_grant_or_rebate_entry(context):
    grant = fact(
        context,
        "hud_grant_or_rebate_for_energy_property",
        type="money",
        label="U.S. HUD grant or rebate for renewable energy property expenditures",
        description="Enter any U.S. HUD grant or rebate for such expenditures",
    )
    return value(
        grant,
        evidence=[
            embedded("2 Enter any U.S. HUD grant or rebate for such expenditures"),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Line 2. Enter the amount of any U.S. HUD grant or rebate related to re-\nnewable solar and wind energy source property installed in your principal\nMassachusetts residence.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_9",
    type="money",
    mode="calculated",
    provides="net_energy_property_expenditures",
)
def net_energy_property_expenditures(context):
    source = embedded("3 Net 2025 expenditures. Subtract line 2 from line 1. Not less than 0")
    line_1 = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_7", type="money")
    line_2 = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_8", type="money", blank="zero")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_1 - line_2), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_10",
    type="money",
    mode="calculated",
    provides="energy_property_tentative_credit",
)
def energy_property_tentative_credit(context):
    source = embedded("4 Enter 15% of line 3")
    line_3 = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_9", type="money")
    if line_3 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_3 * 0.15), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_11",
    type="money",
    mode="user_entry",
)
def prior_years_energy_credit_taken_entry(context):
    credit = fact(
        context,
        "prior_years_energy_credit_taken",
        type="money",
        label="Total prior years credit taken for this principal residence",
        description="5b Total prior years credit taken by taxpayer for this principal residence",
    )
    return value(
        credit,
        evidence=[
            embedded("5b Total prior years credit taken by taxpayer for this principal residence"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_12",
    type="money",
    mode="calculated",
    provides="remaining_energy_credit_limit",
)
def remaining_energy_credit_limit(context):
    source = embedded("5c Subtract line 5b from line 5a. Not less than 0")
    limit_evidence = embedded("Not more than $1,000")
    line_4 = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_10", type="money")
    line_5b_raw = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_11", type="money")
    if line_4 is None and line_5b_raw is None:
        return no_value(evidence=[source, limit_evidence])
    line_5b = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_11", type="money", blank="zero")
    return value(max(dollars(0), dollars(1000) - line_5b), evidence=[source, limit_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_13",
    type="money",
    mode="calculated",
    provides="energy_credit_current_year",
)
def energy_credit_current_year(context):
    source = embedded("6 2025 Massachusetts Energy Credit. Enter line 4 or line 5c, whichever is less")
    line_4 = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_10", type="money")
    line_5c = field(context, "ma.source_documents.2025_schedule_ec.page_1.field_12", type="money")
    if line_4 is None or line_5c is None:
        return no_value(evidence=[source])
    return value(min(line_4, line_5c), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_14",
    type="money",
    mode="user_entry",
)
def unused_energy_credit_carryover_2022_entry(context):
    carryover = fact(
        context,
        "unused_energy_credit_carryover_2022",
        type="money",
        label="2022 unused Massachusetts Energy Credit",
        description="7a Enter 2022 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "7a Enter 2022 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)"
            ),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Lines 5 through 8. Complete all appropriate lines to determine the\namount of credit available this year.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_15",
    type="money",
    mode="user_entry",
)
def unused_energy_credit_carryover_2023_entry(context):
    carryover = fact(
        context,
        "unused_energy_credit_carryover_2023",
        type="money",
        label="2023 unused Massachusetts Energy Credit",
        description="7b Enter 2023 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "7b Enter 2023 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)"
            ),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Lines 5 through 8. Complete all appropriate lines to determine the\namount of credit available this year.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_16",
    type="money",
    mode="user_entry",
)
def unused_energy_credit_carryover_2024_entry(context):
    carryover = fact(
        context,
        "unused_energy_credit_carryover_2024",
        type="money",
        label="2024 unused Massachusetts Energy Credit",
        description="7c Enter 2024 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "7c Enter 2024 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)"
            ),
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Lines 5 through 8. Complete all appropriate lines to determine the\namount of credit available this year.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_17",
    type="money",
    mode="calculated",
    provides="energy_credit_available",
)
def energy_credit_available(context):
    source = embedded(
        "8 Massachusetts Energy Credit available this year. Add lines 6, 7a, 7b and 7c"
    )
    line_6_raw = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_13", type="money"
    )
    line_7a_raw = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_14", type="money"
    )
    line_7b_raw = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_15", type="money"
    )
    line_7c_raw = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_16", type="money"
    )
    if (
        line_6_raw is None
        and line_7a_raw is None
        and line_7b_raw is None
        and line_7c_raw is None
    ):
        return no_value(evidence=[source])
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_7b = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7c = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_16",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_7a + line_7b + line_7c, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_18",
    type="money",
    mode="calculated",
    provides="tax_limitation_for_energy_credit",
)
def tax_limitation_for_energy_credit(context):
    form_source = embedded(
        "9 Total tax from Form 1, line 28 or Form 1-NR/PY, line 32 less Limited Income Credit, and/or Credit for Taxes Paid to Other Jurisdictions, and/or certain other credits, if any (see instructions). Not less than 0."
    )
    instr_source = instruction(
        "ma.source_documents.2025_schedule_ec.section_0004",
        "If you are taking another credit in addition to the Solar and Wind Energy\nCredit on your tax return, you must reduce the amount of tax reported\nin line 9 of Schedule EC (from Form 1, line 28 or Form 1-NR/PY, line 32\nor Form 2, line 41) by any Limited Income Credit and/or Credit for Taxes\nPaid to Other Jurisdiction and any other credits you may be eligible for.",
    )
    form1_total_tax = semantic_value(context, "return.total_tax", type="money")
    if form1_total_tax is not None:
        if form1_total_tax <= dollars(0):
            return value(dollars(0), evidence=[form_source, instr_source])
        limited_income_credit = semantic_value(
            context, "return.limited_income_credit", type="money", blank="zero"
        )
        other_jurisdiction_credit = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
        other_credits = fact(
            context,
            "other_credits_applied_before_energy_credit",
            type="money",
            label="Other nonrefundable credits taken before the Energy Credit",
            description="Total of any other nonrefundable credits taken on your return (from Schedule CMS or other credit schedules such as Lead Paint, Septic, Economic Opportunity Area, EDIP, Brownfields, Low-Income Housing, Historic Rehabilitation, Film Incentive, Medical Device, Employer Wellness Program, Farming and Fisheries, Low-Income Housing Donation, or Veterans Hire credits) before applying the Solar and Wind Energy Credit",
        )
        if other_credits is None:
            other_credits = dollars(0)
        tax_limit = max(
            dollars(0),
            form1_total_tax
            - limited_income_credit
            - other_jurisdiction_credit
            - other_credits,
        )
        return value(tax_limit, evidence=[form_source, instr_source])

    form1nrpy_total_tax = semantic_value(context, "total_tax", type="money")
    if form1nrpy_total_tax is not None:
        if form1nrpy_total_tax <= dollars(0):
            return value(dollars(0), evidence=[form_source, instr_source])
        limited_income_credit = semantic_value(
            context, "limited_income_credit", type="money", blank="zero"
        )
        other_jurisdiction_credit = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
        other_credits = fact(
            context,
            "other_credits_applied_before_energy_credit",
            type="money",
            label="Other nonrefundable credits taken before the Energy Credit",
            description="Total of any other nonrefundable credits taken on your return (from Schedule CMS or other credit schedules such as Lead Paint, Septic, Economic Opportunity Area, EDIP, Brownfields, Low-Income Housing, Historic Rehabilitation, Film Incentive, Medical Device, Employer Wellness Program, Farming and Fisheries, Low-Income Housing Donation, or Veterans Hire credits) before applying the Solar and Wind Energy Credit",
        )
        if other_credits is None:
            other_credits = dollars(0)
        tax_limit = max(
            dollars(0),
            form1nrpy_total_tax
            - limited_income_credit
            - other_jurisdiction_credit
            - other_credits,
        )
        return value(tax_limit, evidence=[form_source, instr_source])

    return no_value(evidence=[form_source, instr_source])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_19",
    type="money",
    mode="calculated",
    provides="energy_credit_allowable",
)
def energy_credit_allowable(context):
    source = embedded(
        "10 Massachusetts Energy Credit allowable this year. Enter the smaller of line 8 or line 9 here and on the Credit Manager Schedule. Not more than $1,000. You must enclose Schedule EC with your return. Failure to do so will result in this credit being disallowed on your tax return and an adjustment of your reported tax"
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_17",
        type="money",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_18",
        type="money",
    )
    if line_8 is None or line_9 is None:
        return no_value(evidence=[source])
    return value(min(line_8, line_9, dollars(1000)), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_20",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_available_two_years_prior",
)
def energy_credit_carryover_available_2023(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    row_source = embedded("2023 (2024 Sch EC, line 11, 2023 col c)")
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_17",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_7b = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7c = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_16",
        type="money",
        blank="zero",
    )
    if not (
        (line_8 is not None and line_10 is not None and line_8 > line_10)
        or (line_7a > dollars(0) or line_7b > dollars(0) or line_7c > dollars(0))
    ):
        return no_value(evidence=[gate_source, row_source])
    line_7b_raw = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_15",
        type="money",
    )
    if line_7b_raw is None:
        return no_value(evidence=[gate_source, row_source])
    return value(line_7b_raw, evidence=[gate_source, row_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_21",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_used_two_years_prior",
)
def energy_credit_carryover_used_2023(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    col_source = embedded("11b 2023 Portion used this year")
    instr_source = instruction(
        "ma.source_documents.2025_schedule_ec.section_0003",
        "Lines 9 through 11. If the amount of energy credit available in line 8 is\nmore than your total tax in line 9, less any Limited Income Credit and/or\nCredit for Taxes Paid to Other Jurisdictions, the excess may be carried\nover three succeeding years. Excesses are not refundable.",
    )
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_20",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    if col_a_2023 is None or line_10 is None:
        return no_value(evidence=[gate_source, col_source, instr_source])
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(dollars(0), line_10 - line_7a)
    used_2023 = min(col_a_2023, remaining_allowable)
    return value(used_2023, evidence=[gate_source, col_source, instr_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_22",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_remaining_two_years_prior",
)
def energy_credit_carryover_remaining_2023(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    sub_source = embedded("Subtract col.")
    sub_source_2 = embedded("b from col. a")
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_20",
        type="money",
    )
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_21",
        type="money",
    )
    if col_a_2023 is None or col_b_2023 is None:
        return no_value(evidence=[gate_source, sub_source, sub_source_2])
    return value(
        max(dollars(0), col_a_2023 - col_b_2023),
        evidence=[gate_source, sub_source, sub_source_2],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_23",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_available_prior_year",
)
def energy_credit_carryover_available_2024(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    row_source = embedded("2024 (2024 Sch EC, line 11, 2024 col c)")
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_17",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_7b = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7c = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_16",
        type="money",
        blank="zero",
    )
    if not (
        (line_8 is not None and line_10 is not None and line_8 > line_10)
        or (line_7a > dollars(0) or line_7b > dollars(0) or line_7c > dollars(0))
    ):
        return no_value(evidence=[gate_source, row_source])
    line_7c_raw = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_16",
        type="money",
    )
    if line_7c_raw is None:
        return no_value(evidence=[gate_source, row_source])
    return value(line_7c_raw, evidence=[gate_source, row_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_24",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_used_prior_year",
)
def energy_credit_carryover_used_2024(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    col_source = embedded("11b 2024 Portion used this year")
    instr_source = instruction(
        "ma.source_documents.2025_schedule_ec.section_0003",
        "Lines 9 through 11. If the amount of energy credit available in line 8 is\nmore than your total tax in line 9, less any Limited Income Credit and/or\nCredit for Taxes Paid to Other Jurisdictions, the excess may be carried\nover three succeeding years. Excesses are not refundable.",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_23",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    if col_a_2024 is None or line_10 is None:
        return no_value(evidence=[gate_source, col_source, instr_source])
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_21",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(dollars(0), line_10 - line_7a - used_2023)
    used_2024 = min(col_a_2024, remaining_allowable)
    return value(used_2024, evidence=[gate_source, col_source, instr_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_25",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_remaining_prior_year",
)
def energy_credit_carryover_remaining_2024(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    sub_source = embedded("Subtract col.")
    sub_source_2 = embedded("b from col. a")
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_23",
        type="money",
    )
    col_b_2024 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_24",
        type="money",
    )
    if col_a_2024 is None or col_b_2024 is None:
        return no_value(evidence=[gate_source, sub_source, sub_source_2])
    return value(
        max(dollars(0), col_a_2024 - col_b_2024),
        evidence=[gate_source, sub_source, sub_source_2],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_26",
    type="money",
    mode="copied",
)
def energy_credit_carryover_available_2025(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    row_source = embedded("2025 (2025 Sch. EC, line 6)")
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_17",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_7b = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7c = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_16",
        type="money",
        blank="zero",
    )
    if not (
        (line_8 is not None and line_10 is not None and line_8 > line_10)
        or (line_7a > dollars(0) or line_7b > dollars(0) or line_7c > dollars(0))
    ):
        return no_value(evidence=[gate_source, row_source])
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_13",
        type="money",
    )
    if line_6 is None:
        return no_value(evidence=[gate_source, row_source])
    return value(line_6, evidence=[gate_source, row_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_27",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_used_current_year",
)
def energy_credit_carryover_used_2025(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    col_source = embedded("11b 2025 Portion used this year")
    instr_source = instruction(
        "ma.source_documents.2025_schedule_ec.section_0003",
        "Lines 9 through 11. If the amount of energy credit available in line 8 is\nmore than your total tax in line 9, less any Limited Income Credit and/or\nCredit for Taxes Paid to Other Jurisdictions, the excess may be carried\nover three succeeding years. Excesses are not refundable.",
    )
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_26",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_19",
        type="money",
    )
    if col_a_2025 is None or line_10 is None:
        return no_value(evidence=[gate_source, col_source, instr_source])
    line_7a = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_14",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_21",
        type="money",
        blank="zero",
    )
    used_2024 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_24",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(dollars(0), line_10 - line_7a - used_2023 - used_2024)
    used_2025 = min(col_a_2025, remaining_allowable)
    return value(used_2025, evidence=[gate_source, col_source, instr_source])


@field_rule(
    target="ma.source_documents.2025_schedule_ec.page_1.field_28",
    type="money",
    mode="calculated",
    provides="energy_credit_carryover_remaining_current_year",
)
def energy_credit_carryover_remaining_2025(context):
    gate_source = embedded(
        "11 Complete only if line 8 is more than line 10, or if you have unused credits from prior years."
    )
    sub_source = embedded("Subtract col.")
    sub_source_2 = embedded("b from col. a")
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_26",
        type="money",
    )
    col_b_2025 = field(
        context,
        "ma.source_documents.2025_schedule_ec.page_1.field_27",
        type="money",
    )
    if col_a_2025 is None or col_b_2025 is None:
        return no_value(evidence=[gate_source, sub_source, sub_source_2])
    return value(
        max(dollars(0), col_a_2025 - col_b_2025),
        evidence=[gate_source, sub_source, sub_source_2],
    )

@field_rule(target='ma.source_documents.2025_schedule_ec.page_1.field_29', type='money', mode='calculated', provides='energy_credit_carryover_available_total')
def energy_credit_carryover_available_total(context):
    row_20 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_20', type='money')
    row_23 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_23', type='money')
    row_26 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_26', type='money')
    evidence_list = [embedded('Totals'), embedded('a. Unused credits from prior years'), embedded('and current year credit')]
    if row_20 is None and row_23 is None and (row_26 is None):
        return no_value(evidence=[embedded('Totals'), embedded('a. Unused credits from prior years'), embedded('and current year credit')])
    val_20 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_20', type='money', blank='zero')
    val_23 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_23', type='money', blank='zero')
    val_26 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_26', type='money', blank='zero')
    return value(val_20 + val_23 + val_26, evidence=[embedded('Totals'), embedded('a. Unused credits from prior years'), embedded('and current year credit')])

@field_rule(target='ma.source_documents.2025_schedule_ec.page_1.field_30', type='money', mode='calculated', provides='energy_credit_carryover_used_total')
def energy_credit_carryover_used_total(context):
    row_21 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_21', type='money')
    row_24 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_24', type='money')
    row_27 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_27', type='money')
    evidence_list = [embedded('Totals'), embedded('b. Portion used'), embedded('this year')]
    if row_21 is None and row_24 is None and (row_27 is None):
        return no_value(evidence=[embedded('Totals'), embedded('b. Portion used'), embedded('this year')])
    val_21 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_21', type='money', blank='zero')
    val_24 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_24', type='money', blank='zero')
    val_27 = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_27', type='money', blank='zero')
    return value(val_21 + val_24 + val_27, evidence=[embedded('Totals'), embedded('b. Portion used'), embedded('this year')])

@field_rule(target='ma.source_documents.2025_schedule_ec.page_1.field_31', type='money', mode='calculated', provides='energy_credit_carryover_remaining_total')
def energy_credit_carryover_remaining_total(context):
    evidence_list = [embedded('Totals'), embedded('c. Unused credit'), embedded('available'), embedded('Subtract col.'), embedded('b from col. a')]
    col_a = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_29', type='money')
    if col_a is None:
        return no_value(evidence=[embedded('Totals'), embedded('c. Unused credit'), embedded('available'), embedded('Subtract col.'), embedded('b from col. a')])
    col_b = field(context, 'ma.source_documents.2025_schedule_ec.page_1.field_30', type='money', blank='zero')
    return value(max(dollars(0), col_a - col_b), evidence=[embedded('Totals'), embedded('c. Unused credit'), embedded('available'), embedded('Subtract col.'), embedded('b from col. a')])


@row_rule(collection="ma.schedulecms.section_1_rows")
def schedule_ec_cms_section_1_rows(context):
    ev = embedded(
        "10 Massachusetts Energy Credit allowable this year. Enter the smaller of line 8 or line 9 here and on the Credit Manager Schedule."
    )
    avail_2022 = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_14", type="money", blank="zero"
    )
    avail_2023 = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_15", type="money", blank="zero"
    )
    avail_2024 = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_16", type="money", blank="zero"
    )
    avail_2025 = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_13", type="money", blank="zero"
    )
    allowable = field(
        context, "ma.source_documents.2025_schedule_ec.page_1.field_19", type="money", blank="zero"
    )
    rem = max(dollars(0), allowable)
    if avail_2022 > dollars(0):
        used_2022 = min(avail_2022, rem)
        rem = max(dollars(0), rem - used_2022)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SLRWND"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2022-12-31"),
                "certificate_number": None,
                "available": avail_2022,
                "taken": used_2022,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2023 > dollars(0):
        used_2023 = min(avail_2023, rem)
        rem = max(dollars(0), rem - used_2023)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SLRWND"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2023-12-31"),
                "certificate_number": None,
                "available": avail_2023,
                "taken": used_2023,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2024 > dollars(0):
        used_2024 = min(avail_2024, rem)
        rem = max(dollars(0), rem - used_2024)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SLRWND"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2024-12-31"),
                "certificate_number": None,
                "available": avail_2024,
                "taken": used_2024,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2025 > dollars(0):
        used_2025 = min(avail_2025, rem)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SLRWND"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2025-12-31"),
                "certificate_number": None,
                "available": avail_2025,
                "taken": used_2025,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
