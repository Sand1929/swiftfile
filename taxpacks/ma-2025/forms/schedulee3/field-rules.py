@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name(context):
    result = fact(context, "taxpayer_name", type="text", label="Name")
    return value(result, evidence=[embedded("Name")])

@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn(context):
    result = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    return value(result, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_3", type="text", mode="user_entry")
def entity_name(context):
    result = fact(context, "schedulee3_entity_name", type="text", label="Name of entity")
    return value(result, evidence=[embedded("Name of entity")])

@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_4", type="text", mode="user_entry")
def entity_fein(context):
    result = fact(context, "entity_fein", type="text", label="Federal Identification number")
    return value(result, evidence=[embedded("Federal Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_5", type="choice", mode="choice")
def entity_type_estate_trust(context):
    prompt = embedded("Fill in one only:")
    option_text = embedded("● Estate/trust")
    selected = choice(
        context,
        "entity_type",
        label="Entity type",
        description="Select the type of entity reported on this Schedule E-3.",
        options={
            "estate_trust": "Estate/trust",
            "remic": "REMIC",
            "farm": "Farm",
        },
    )
    if selected == "estate_trust":
        return value("estate_trust", evidence=[prompt, option_text])
    return no_value(evidence=[prompt, option_text])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_6", type="choice", mode="choice")
def entity_type_remic(context):
    prompt = embedded("Fill in one only:")
    option_text = embedded("● REMIC")
    selected = choice(
        context,
        "entity_type",
        label="Entity type",
        description="Select the type of entity reported on this Schedule E-3.",
        options={
            "estate_trust": "Estate/trust",
            "remic": "REMIC",
            "farm": "Farm",
        },
    )
    if selected == "remic":
        return value("remic", evidence=[prompt, option_text])
    return no_value(evidence=[prompt, option_text])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_7", type="choice", mode="choice")
def entity_type_farm(context):
    prompt = embedded("Fill in one only:")
    option_text = embedded("● Farm")
    selected = choice(
        context,
        "entity_type",
        label="Entity type",
        description="Select the type of entity reported on this Schedule E-3.",
        options={
            "estate_trust": "Estate/trust",
            "remic": "REMIC",
            "farm": "Farm",
        },
    )
    if selected == "farm":
        return value("farm", evidence=[prompt, option_text])
    return no_value(evidence=[prompt, option_text])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_8", type="money", mode="user_entry")
def pte_excise_credit_claimed(context):
    source = embedded("Enter amount of 90% refundable PTE Excise Credit claimed from the Massachusetts K-1 issued by this entity (see Schedule E instructions):")
    instr = instruction("ma.source_documents.2025_schedule_e.section_0009", "reported on Schedule 2K-1, line 19e of each Schedule 2K-1")
    result = fact(
        context,
        "schedulee3_pte_excise_credit_claimed",
        type="money",
        label="90% refundable PTE Excise Credit claimed from Massachusetts K-1",
        description="Amount of 90% refundable PTE Excise Credit claimed from Massachusetts Schedule 2K-1, line 19e, issued by this entity (if any).",
    )
    if result is None:
        return no_value(evidence=[source, instr])
    return value(result, evidence=[source, instr])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_9", type="money", mode="user_entry")
def estate_trust_passive_deduction_or_loss_allowed(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 1. Passive deduction or (loss) allowed. (Enter as positive amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_passive_deduction_or_loss_allowed",
        type="money",
        label="Passive deduction or (loss) allowed (Enter as a positive amount.)",
        description="Passive deduction or (loss) allowed from estates and trusts. Enter as a positive amount.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(abs(result), evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_10", type="money", mode="user_entry")
def estate_trust_passive_income(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 2. Passive income (from U.S. Schedule K-1).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_passive_income",
        type="money",
        label="Passive income (from U.S. Schedule K-1)",
        description="Passive income from U.S. Schedule K-1 for estates and trusts.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_11", type="money", mode="user_entry")
def estate_trust_deduction_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 3. Deduction or (loss) (from U.S. Schedule K-1). (Enter as positive amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_deduction_or_loss",
        type="money",
        label="Deduction or (loss) (from U.S. Schedule K-1) (Enter as a positive amount.)",
        description="Deduction or (loss) from U.S. Schedule K-1 for estates and trusts. Enter as a positive amount.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(abs(result), evidence=[source])


@field_rule(target="ma.source_documents.2025_schedule_e_3.page_1.field_12", type="money", mode="user_entry")
def estate_trust_other_income(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 4. Other income (from U.S. Schedule K-1).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_other_income",
        type="money",
        label="Other income (from U.S. Schedule K-1)",
        description="Other income from U.S. Schedule K-1 for estates and trusts.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_13",
    type="money",
    mode="calculated",
    provides="estate_trust_combined_income",
)
def estate_trust_combined_income(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 5. Combine lines 2 and 4.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_12",
        type="money",
        blank="zero",
    )
    return value(line_2 + line_4, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_14",
    type="boolean",
    mode="calculated",
    provides="estate_trust_combined_deductions_is_loss",
)
def estate_trust_combined_deductions_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("6 Combine lines 1 and 3.")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    line_1_text = embedded("Line 1. Passive deduction or (loss) allowed. (Enter as positive amount.).")
    line_3_text = embedded("Line 3. Deduction or (loss) (from U.S. Schedule K-1). (Enter as positive amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_11",
        type="money",
        blank="zero",
    )
    combined_deductions = dollars(0) - (line_1 + line_3)
    return value(
        boolean(combined_deductions < dollars(0)),
        evidence=[source, loss_oval, line_1_text, line_3_text],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_15",
    type="money",
    mode="calculated",
    provides="estate_trust_combined_deductions",
)
def estate_trust_combined_deductions(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 6. Combine lines 1 and 3.")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    line_1_text = embedded("Line 1. Passive deduction or (loss) allowed. (Enter as positive amount.).")
    line_3_text = embedded("Line 3. Deduction or (loss) (from U.S. Schedule K-1). (Enter as positive amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_11",
        type="money",
        blank="zero",
    )
    combined_deductions = dollars(0) - (line_1 + line_3)
    return value(
        combined_deductions,
        evidence=[source, loss_oval, line_1_text, line_3_text],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_16",
    type="boolean",
    mode="calculated",
    provides="estate_trust_combined_income_or_loss_is_loss",
)
def estate_trust_combined_income_or_loss_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("7 Estate and trust income or (loss). Combine lines 5 and 6. (Enter loss as negative amount.).")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_15",
        type="money",
        blank="zero",
    )
    combined = line_5 + line_6
    return value(boolean(combined < dollars(0)), evidence=[source, loss_oval])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_17",
    type="money",
    mode="calculated",
    provides="estate_trust_combined_income_or_loss",
)
def estate_trust_combined_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 7. Estate and trust income or (loss). Combine lines 5 and 6. (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_15",
        type="money",
        blank="zero",
    )
    return value(line_5 + line_6, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_18",
    type="money",
    mode="user_entry",
)
def estate_trust_income_taxed_from_form_2(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 8. Estate or non-grantor type income taxed from Form 2, if included on line 7.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_income_taxed_from_form_2",
        type="money",
        label="Estate or non-grantor type income taxed from Form 2, if included on line 7",
        description="Estate or non-grantor type trust income taxed from Massachusetts Form 2, if included on Schedule E-3, line 7.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_19",
    type="boolean",
    mode="calculated",
    provides="grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss",
)
def grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source_1 = embedded("9 Grantor type trust and non-Massachusetts estate and trust income or (loss). Subtract line 8 from line 7. (Enter loss")
    source_2 = embedded("as negative amount.)")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_18",
        type="money",
        blank="zero",
    )
    net_amount = line_7 - line_8
    return value(
        boolean(net_amount < dollars(0)),
        evidence=[source_1, source_2, loss_oval],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_20",
    type="money",
    mode="calculated",
    provides="grantor_trust_and_non_ma_estate_trust_income_or_loss",
)
def grantor_trust_and_non_ma_estate_trust_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 9. Grantor type trust and non-Massachusetts estate and trust income or (loss). Subtract line 8 from line 7. (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_18",
        type="money",
        blank="zero",
    )
    return value(line_7 - line_8, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_21",
    type="money",
    mode="user_entry",
)
def estate_trust_interest_and_dividends_in_line_9(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 10. Interest (other than from Massachusetts banks) and dividends if included in line 9.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_interest_and_dividends_in_line_9",
        type="money",
        label="Interest (other than from Massachusetts banks) and dividends if included in line 9",
        description="Interest (other than from Massachusetts banks) and dividends included in Schedule E-3, line 9.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_22",
    type="money",
    mode="user_entry",
)
def estate_trust_adjustments_to_5_percent_income(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 11. Adjustments to 5.0% income. Enclose statement.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "estate_trust_adjustments_to_5_percent_income",
        type="money",
        label="Adjustments to 5.0% income",
        description="Adjustments to 5.0% income for estates and trusts reported on Schedule E-3, line 11. Enclose statement.",
    )
    if result is None:
        return no_value(evidence=[source])
    if result != dollars(0):
        supporting(
            context,
            "estate_trust_adjustments_to_5_percent_income_statement",
            type="text",
            label="Statement explaining adjustments to 5.0% income",
            evidence=[source],
        )
        require(
            context,
            "estate_trust_adjustments_to_5_percent_income_statement",
            evidence=[source],
        )
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_23",
    type="money",
    mode="calculated",
    provides="estate_trust_adjustments_subtotal",
)
def estate_trust_adjustments_subtotal(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 12. Subtotal. Combine lines 10 and 11.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_22",
        type="money",
        blank="zero",
    )
    return value(line_10 + line_11, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_24",
    type="boolean",
    mode="calculated",
    provides="net_grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss",
)
def net_grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source_1 = embedded("13 Income or (loss) from grantor-type trusts and non-Massachusetts estates and trusts. Subtract line 12 from line 9.")
    source_2 = embedded("(Enter loss as negative amount.)")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_23",
        type="money",
        blank="zero",
    )
    net_amount = line_9 - line_12
    return value(
        boolean(net_amount < dollars(0)),
        evidence=[source_1, source_2, loss_oval],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_25",
    type="money",
    mode="calculated",
    provides="net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
)
def net_grantor_trust_and_non_ma_estate_trust_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or (loss) from Estates and Trusts")
    source = embedded("Line 13. Income or (loss) from grantor-type trusts and non-Massachusetts estates and trusts. Subtract line 12 from line 9. (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_5",
        type="choice",
    )
    if selected_entity_type != "estate_trust":
        return no_value(evidence=[section_gate, section_heading])
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_23",
        type="money",
        blank="zero",
    )
    return value(line_9 - line_12, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_26",
    type="money",
    mode="user_entry",
)
def remic_excess_inclusion(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("Line 14. Excess inclusion (from U.S. Schedule Q, line 2c). Not less than 0.")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "remic_excess_inclusion",
        type="money",
        label="Excess inclusion (from U.S. Schedule Q, line 2c)",
        description="Excess inclusion from U.S. Schedule Q, line 2c, for a REMIC. Not less than 0.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(max(result, dollars(0)), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_27",
    type="boolean",
    mode="calculated",
    provides="schedule_e3_entity_remic_taxable_income_or_loss_is_loss",
)
def schedule_e3_entity_remic_taxable_income_or_loss_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("15 Taxable income or net (loss) (from U.S. Schedule Q, line 1b). (Enter loss as negative amount.).")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_28",
        type="money",
    )
    if line_15 is None:
        return no_value(evidence=[source, loss_oval])
    return value(boolean(line_15 < dollars(0)), evidence=[source, loss_oval])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_28",
    type="money",
    mode="user_entry",
)
def remic_taxable_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("Line 15. Taxable income or net (loss) (from U.S. Schedule Q, line 1b). (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "remic_taxable_income_or_loss",
        type="money",
        label="Taxable income or net (loss) (from U.S. Schedule Q, line 1b)",
        description="Taxable income or net (loss) from U.S. Schedule Q, line 1b, for a REMIC. Enter loss as a negative amount.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_29",
    type="money",
    mode="user_entry",
)
def remic_income(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("Line 16. Income (from U.S. Schedule Q, line 3b).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "remic_income",
        type="money",
        label="Income (from U.S. Schedule Q, line 3b)",
        description="Income from U.S. Schedule Q, line 3b, for a REMIC.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_30",
    type="boolean",
    mode="calculated",
    provides="remic_combined_income_or_loss_is_loss",
)
def remic_combined_income_or_loss_is_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("17 Combine lines 15 and 16. (Enter loss as negative amount.).")
    loss_oval = embedded("IF A LOSS, FILL IN OVAL")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_29",
        type="money",
        blank="zero",
    )
    combined = line_15 + line_16
    return value(boolean(combined < dollars(0)), evidence=[source, loss_oval])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_31",
    type="money",
    mode="calculated",
    provides="remic_combined_income_or_loss",
)
def remic_combined_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Income or Loss from Real Estate Mortgage Investment Conduits (REMICs)")
    source = embedded("Line 17.  Combine lines 15 and 16. (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_6",
        type="choice",
    )
    if selected_entity_type != "remic":
        return no_value(evidence=[section_gate, section_heading])
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_29",
        type="money",
        blank="zero",
    )
    return value(line_15 + line_16, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_e_3.page_1.field_32",
    type="money",
    mode="user_entry",
)
def net_farm_rental_income_or_loss(context):
    section_gate = embedded("Fill in one only:")
    section_heading = embedded("Farm Income")
    source = embedded("Line 18. Net farm rental income or (loss) (from U.S. Form 4835). (Enter loss as negative amount.).")
    selected_entity_type = field(
        context,
        "ma.source_documents.2025_schedule_e_3.page_1.field_7",
        type="choice",
    )
    if selected_entity_type != "farm":
        return no_value(evidence=[section_gate, section_heading])
    result = fact(
        context,
        "net_farm_rental_income_or_loss",
        type="money",
        label="Net farm rental income or (loss) (from U.S. Form 4835)",
        description="Net farm rental income or (loss) from U.S. Form 4835. Enter loss as a negative amount.",
    )
    if result is None:
        return no_value(evidence=[source])
    return value(result, evidence=[source])
