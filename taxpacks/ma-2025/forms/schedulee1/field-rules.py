@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_entry(context):
    val = fact(context, "taxpayer_name", type="text", label="Name of taxpayer")
    return value(val, evidence=[embedded("Full Name")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn_entry(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    return value(val, evidence=[embedded("Social Security Number")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_3", type="text", mode="user_entry")
def type_of_real_estate_entry(context):
    val = fact(context, "type_of_real_estate", type="text", label="Type of real estate")
    return value(val, evidence=[embedded("Type of Real Estate")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_4", type="text", mode="user_entry")
def property_street_address_entry(context):
    val = fact(context, "property_street_address", type="text", label="Street address")
    return value(val, evidence=[embedded("Street address")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_5", type="text", mode="user_entry")
def property_city_entry(context):
    val = fact(context, "property_city", type="text", label="City/Town")
    return value(val, evidence=[embedded("City/Town")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_6", type="text", mode="user_entry")
def property_state_entry(context):
    val = fact(context, "property_state", type="text", label="State")
    return value(val, evidence=[embedded("State")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_7", type="text", mode="user_entry")
def property_zip_code_entry(context):
    val = fact(context, "property_zip_code", type="text", label="Zip")
    return value(val, evidence=[embedded("Zip")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_8", type="choice", mode="choice")
def property_activity_type_rental_real_estate(context):
    selected = choice(
        context,
        "property_activity_type",
        label="Type of property activity",
        options={
            "rental_real_estate": "Rental real estate",
            "royalty": "Royalty",
        },
    )
    if selected == "rental_real_estate":
        return value("rental_real_estate", evidence=[embedded("Rental real estate")])
    return no_value(evidence=[embedded("Rental real estate")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_9", type="choice", mode="choice")
def property_activity_type_royalty(context):
    selected = choice(
        context,
        "property_activity_type",
        label="Type of property activity",
        options={
            "rental_real_estate": "Rental real estate",
            "royalty": "Royalty",
        },
    )
    if selected == "royalty":
        return value("royalty", evidence=[embedded("Royalty")])
    return no_value(evidence=[embedded("Royalty")])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_10", type="boolean", mode="user_entry")
def is_short_term_rental_entry(context):
    ev = embedded("Fill in if rental property used for short-term rentals (see instructions)")
    rental_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_8",
        type="choice",
    )
    if rental_selected != "rental_real_estate":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "is_short_term_rental",
        type="boolean",
        label="Rental property used for short-term rentals",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_11", type="money", mode="user_entry", provides="schedule_e1.line_1_rents_received")
def rents_received_entry(context):
    val = fact(context, "rents_received", type="money", label="Rents received")
    return value(
        val,
        evidence=[
            embedded("1 Rents received. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_12", type="money", mode="user_entry", provides="schedule_e1.line_2_royalties_received")
def royalties_received_entry(context):
    val = fact(context, "royalties_received", type="money", label="Royalties received")
    return value(
        val,
        evidence=[
            embedded("2 Royalties received. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_13", type="money", mode="user_entry", provides="schedule_e1.line_3_advertising")
def advertising_expense_entry(context):
    val = fact(context, "advertising_expense", type="money", label="Advertising")
    return value(
        val,
        evidence=[
            embedded("3 Advertising. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_14", type="money", mode="user_entry", provides="schedule_e1.line_4_auto_and_travel")
def auto_and_travel_expense_entry(context):
    val = fact(context, "auto_and_travel_expense", type="money", label="Auto and travel")
    return value(
        val,
        evidence=[
            embedded("4 Auto and travel. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_15", type="money", mode="user_entry", provides="schedule_e1.line_5_cleaning_and_maintenance")
def cleaning_and_maintenance_expense_entry(context):
    val = fact(context, "cleaning_and_maintenance_expense", type="money", label="Cleaning and maintenance")
    return value(
        val,
        evidence=[
            embedded("5 Cleaning and maintenance. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_16", type="money", mode="user_entry", provides="schedule_e1.line_6_commissions")
def commissions_expense_entry(context):
    val = fact(context, "commissions_expense", type="money", label="Commissions")
    return value(
        val,
        evidence=[
            embedded("6 Commissions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_17", type="money", mode="user_entry", provides="schedule_e1.line_7_insurance")
def insurance_expense_entry(context):
    val = fact(context, "insurance_expense", type="money", label="Insurance")
    return value(
        val,
        evidence=[
            embedded("7 Insurance. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_18", type="money", mode="user_entry", provides="schedule_e1.line_8_legal_and_professional_fees")
def legal_and_professional_fees_expense_entry(context):
    val = fact(context, "legal_and_professional_fees_expense", type="money", label="Legal and other professional fees")
    return value(
        val,
        evidence=[
            embedded("8 Legal and other professional fees. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_19", type="money", mode="user_entry", provides="schedule_e1.line_9_management_fees")
def management_fees_expense_entry(context):
    val = fact(context, "management_fees_expense", type="money", label="Management fees")
    return value(
        val,
        evidence=[
            embedded("9 Management fees. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_20", type="money", mode="user_entry", provides="schedule_e1.line_10_mortgage_interest")
def mortgage_interest_expense_entry(context):
    val = fact(context, "mortgage_interest_expense", type="money", label="Mortgage interest paid to banks, etc.")
    return value(
        val,
        evidence=[
            embedded("10 Mortgage interest paid to banks, etc. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_21", type="money", mode="user_entry", provides="schedule_e1.line_11_other_interest")
def other_interest_expense_entry(context):
    val = fact(context, "other_interest_expense", type="money", label="Other interest")
    return value(
        val,
        evidence=[
            embedded("11 Other interest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_22", type="money", mode="user_entry", provides="schedule_e1.line_12_repairs")
def repairs_expense_entry(context):
    val = fact(context, "repairs_expense", type="money", label="Repairs")
    return value(
        val,
        evidence=[
            embedded("12 Repairs. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_23", type="money", mode="user_entry", provides="schedule_e1.line_13_supplies")
def supplies_expense_entry(context):
    val = fact(context, "supplies_expense", type="money", label="Supplies")
    return value(
        val,
        evidence=[
            embedded("13 Supplies. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_24", type="money", mode="user_entry", provides="schedule_e1.line_14_taxes")
def taxes_expense_entry(context):
    val = fact(context, "taxes_expense", type="money", label="Taxes")
    return value(
        val,
        evidence=[
            embedded("14 Taxes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_25", type="money", mode="user_entry", provides="schedule_e1.line_15_utilities")
def utilities_expense_entry(context):
    val = fact(context, "utilities_expense", type="money", label="Utilities")
    return value(
        val,
        evidence=[
            embedded("15 Utilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_26", type="money", mode="user_entry", provides="schedule_e1.line_16_other_expenses")
def other_expenses_entry(context):
    val = fact(context, "other_expenses", type="money", label="Other expenses")
    return value(
        val,
        evidence=[
            embedded("16 Other expenses (enclose statement). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_27",
    type="money",
    mode="calculated",
    provides="rental_and_royalty_expenses_lines_3_through_16",
)
def rental_and_royalty_expenses_lines_3_through_16_calc(context):
    line_3 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_13", type="money", blank="zero")
    line_4 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_14", type="money", blank="zero")
    line_5 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_15", type="money", blank="zero")
    line_6 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_16", type="money", blank="zero")
    line_7 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_17", type="money", blank="zero")
    line_8 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_18", type="money", blank="zero")
    line_9 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_19", type="money", blank="zero")
    line_10 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_20", type="money", blank="zero")
    line_11 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_21", type="money", blank="zero")
    line_12 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_22", type="money", blank="zero")
    line_13 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_23", type="money", blank="zero")
    line_14 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_24", type="money", blank="zero")
    line_15 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_25", type="money", blank="zero")
    line_16 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_26", type="money", blank="zero")
    total = (
        line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
    )
    return value(
        total,
        evidence=[
            embedded("17 Add lines 3 through 16 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17")
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_1.page_1.field_28", type="money", mode="user_entry", provides="schedule_e1.line_18_depreciation_or_depletion")
def depreciation_or_depletion_expense_entry(context):
    val = fact(
        context,
        "depreciation_or_depletion_expense",
        type="money",
        label="Depreciation expense or depletion",
    )
    return value(
        val,
        evidence=[
            embedded("18 Depreciation expense or depletion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_rental_and_royalty_expenses",
)
def total_rental_and_royalty_expenses_calc(context):
    line_17 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_27", type="money", blank="zero")
    line_18 = field(context, "ma.source_documents.2025_schedule_e_1.page_1.field_28", type="money", blank="zero")
    return value(
        line_17 + line_18,
        evidence=[
            embedded("19 Total expenses. Add lines 17 and 18. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_30",
    type="boolean",
    mode="calculated",
    provides="rental_real_estate_or_royalty_income_or_loss_is_loss",
)
def rental_real_estate_or_royalty_income_or_loss_is_loss_calc(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_29",
        type="money",
        blank="zero",
    )
    net = line_1 + line_2 - line_19
    return value(
        boolean(net < dollars(0)),
        evidence=[
            embedded("IF A LOSS, FILL IN OVAL"),
            embedded(
                "20 Income or (loss) from rental real estate or royalty properties. Subtract line 19 from line 1 (rents) and/or line 2"
            ),
            embedded("(royalties). See U. S. Schedule E, line 21"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_31",
    type="money",
    mode="calculated",
    provides="rental_real_estate_or_royalty_income_or_loss",
)
def rental_real_estate_or_royalty_income_or_loss_calc(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_29",
        type="money",
        blank="zero",
    )
    net = line_1 + line_2 - line_19
    return value(
        abs(net),
        evidence=[
            embedded(
                "20 Income or (loss) from rental real estate or royalty properties. Subtract line 19 from line 1 (rents) and/or line 2"
            ),
            embedded("(royalties). See U. S. Schedule E, line 21"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_32",
    type="boolean",
    mode="calculated",
    provides="rental_real_estate_deductible_loss_is_loss",
)
def rental_real_estate_deductible_loss_is_loss_calc(context):
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_33",
        type="money",
    )
    is_loss = line_21 is not None and line_21 > dollars(0)
    return value(
        boolean(is_loss),
        evidence=[
            embedded("IF A LOSS, FILL IN OVAL"),
            embedded(
                "21 Deductible rental real estate (loss). Your rental real estate loss on line 20 may be limited. See U. S. Schedule E, line 22 21"
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_33",
    type="money",
    mode="user_entry",
)
def deductible_rental_real_estate_loss_entry(context):
    rental_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_8",
        type="choice",
    )
    form_ev = embedded(
        "21 Deductible rental real estate (loss). Your rental real estate loss on line 20 may be limited. See U. S. Schedule E, line 22 21"
    )
    instr_ev = instruction(
        "ma.source_documents.2025_schedule_e.section_0007",
        "Line 21. This line must be completed if all or part of your loss in line 20\nis deductible.",
    )
    if rental_selected != "rental_real_estate":
        return no_value(evidence=[form_ev, instr_ev])
    deductible_loss = fact(
        context,
        "deductible_rental_real_estate_loss",
        type="money",
        label="Deductible rental real estate loss",
        description="Deductible rental real estate loss (from U.S. Schedule E, line 22), entered as a positive amount.",
    )
    if deductible_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(deductible_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_34",
    type="money",
    mode="calculated",
    provides="rental_real_estate_and_royalty_income",
)
def rental_real_estate_and_royalty_income_calc(context):
    line_20_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_30",
        type="boolean",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_31",
        type="money",
    )
    ev = embedded(
        "22 Income. Enter positive amounts shown on line 20. Do not include any (losses)"
    )
    if line_20_is_loss or line_20 is None or line_20 <= dollars(0):
        return no_value(evidence=[ev])
    return value(line_20, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_35",
    type="boolean",
    mode="calculated",
    provides="rental_real_estate_and_royalty_losses_is_loss",
)
def rental_real_estate_and_royalty_losses_is_loss_calc(context):
    rental_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_8",
        type="choice",
    )
    royalty_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_9",
        type="choice",
    )
    oval_ev = embedded("IF A LOSS, FILL IN OVAL")
    line_ev = embedded(
        "23 Losses. Enter royalty losses from line 20 or rental real estate (losses) from line 21"
    )
    if royalty_selected == "royalty":
        line_20_is_loss = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_30",
            type="boolean",
        )
        line_20 = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_31",
            type="money",
        )
        is_loss = line_20_is_loss is True and line_20 is not None and line_20 > dollars(0)
        return value(boolean(is_loss), evidence=[oval_ev, line_ev])
    if rental_selected == "rental_real_estate":
        line_21 = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_33",
            type="money",
        )
        is_loss = line_21 is not None and line_21 > dollars(0)
        return value(boolean(is_loss), evidence=[oval_ev, line_ev])
    return value(boolean(False), evidence=[oval_ev, line_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_36",
    type="money",
    mode="calculated",
    provides="rental_real_estate_and_royalty_losses",
)
def rental_real_estate_and_royalty_losses_calc(context):
    rental_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_8",
        type="choice",
    )
    royalty_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_9",
        type="choice",
    )
    line_ev = embedded(
        "23 Losses. Enter royalty losses from line 20 or rental real estate (losses) from line 21"
    )
    if royalty_selected == "royalty":
        line_20_is_loss = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_30",
            type="boolean",
        )
        line_20 = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_31",
            type="money",
        )
        if line_20_is_loss is True and line_20 is not None and line_20 > dollars(0):
            return value(line_20, evidence=[line_ev])
        return no_value(evidence=[line_ev])
    if rental_selected == "rental_real_estate":
        line_21 = field(
            context,
            "ma.source_documents.2025_schedule_e_1.page_1.field_33",
            type="money",
        )
        if line_21 is not None and line_21 > dollars(0):
            return value(line_21, evidence=[line_ev])
        return no_value(evidence=[line_ev])
    return no_value(evidence=[line_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_37",
    type="boolean",
    mode="calculated",
    provides="entity_total_rental_real_estate_and_royalty_income_or_loss_is_loss",
)
def entity_total_rental_real_estate_and_royalty_income_or_loss_is_loss_calc(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_36",
        type="money",
        blank="zero",
    )
    net = line_22 - line_23
    return value(
        boolean(net < dollars(0)),
        evidence=[
            embedded("IF A LOSS, FILL IN OVAL"),
            embedded(
                "24 Total rental real estate and royalty income or (loss). Combine lines 22 and 23. (Enter loss as negative amount. )"
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_38",
    type="money",
    mode="calculated",
    provides="entity_total_rental_real_estate_and_royalty_income_or_loss",
)
def entity_total_rental_real_estate_and_royalty_income_or_loss_calc(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_36",
        type="money",
        blank="zero",
    )
    net = line_22 - line_23
    return value(
        net,
        evidence=[
            embedded(
                "24 Total rental real estate and royalty income or (loss). Combine lines 22 and 23. (Enter loss as negative amount. )"
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_1.page_1.field_39",
    type="boolean",
    mode="user_entry",
)
def rental_property_personal_use_exceeded_limit_entry(context):
    ev1 = embedded(
        "25 Fill in if this rental property used by you or your family for more than 14 days or more than 10 percent of the total number of days that"
    )
    ev2 = embedded("the property was rented at fair market value. \u25cf")
    rental_selected = field(
        context,
        "ma.source_documents.2025_schedule_e_1.page_1.field_8",
        type="choice",
    )
    if rental_selected != "rental_real_estate":
        return no_value(evidence=[ev1, ev2])
    val = fact(
        context,
        "rental_property_personal_use_exceeded_limit",
        type="boolean",
        label="Rental property personal use exceeded limit",
        description="Whether this rental property was used by you or your family for more than 14 days or more than 10 percent of the total number of days that the property was rented at fair market value.",
    )
    return value(val, evidence=[ev1, ev2])
