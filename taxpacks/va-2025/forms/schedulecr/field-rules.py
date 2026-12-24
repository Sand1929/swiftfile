@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_1_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    source = embedded("Name(s) as shown on Virginia return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_1_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_3",
    type="money",
    mode="calculated",
    provides="nonrefundable_credits_maximum_allowable_amount",
)
def nonrefundable_credits_maximum_allowable(context):
    tax_760 = semantic_value(context, "tax_amount", type="money")
    tax_760py = semantic_value(context, "total_tax", type="money")
    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
    osc_credit = semantic_value(
        context, "total_credit", type="money", blank="zero"
    )
    form_source = embedded(
        "Enter the total tax computed on your return less the total of Spouse Tax Adjustment, Credit\n"
        "for Low-Income Individuals or the nonrefundable Virginia Earned Income Credit that may be\n"
        "claimed on Form 760PY or Form 763, and Credit for Tax Paid to Another State."
    )
    inst_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0003",
        "The total nonrefundable credits claimed on Schedule CR\n"
        "may not exceed the amount of tax shown on your return less\n"
        "the total amount reported for the spouse tax adjustment,\n"
        "credit for tax paid to another state, and credit for low-income\n"
        "individuals or the nonrefundable Virginia Earned Income\n"
        "Credit that may be claimed on Form 760PY or Form 763.",
    )
    if tax_760 is not None:
        sta = semantic_value(
            context, "spouse_tax_adjustment", type="money", blank="zero"
        )
        low_income_760_total = semantic_value(
            context,
            "credit_for_low_income_individuals_or_earned_income_credit",
            type="money",
            blank="zero",
        )
        refundable_eic_760 = semantic_value(
            context,
            "refundable_earned_income_credit",
            type="money",
            blank="zero",
        )
        if low_income_760_total > refundable_eic_760:
            low_income = low_income_760_total
        else:
            low_income = dollars(0)
        result = max(dollars(0), tax_760 - sta - low_income - osc_credit)
        return value(result, evidence=[form_source, inst_source])
    if tax_760py is not None:
        low_income = semantic_value(
            context,
            "credit_amount_low_income_or_eic",
            type="money",
            blank="zero",
        )
        result = max(dollars(0), tax_760py - low_income - osc_credit)
        return value(result, evidence=[form_source, inst_source])
    if tax_763 is not None:
        low_income = semantic_value(
            context,
            "low_income_credit.credit_amount",
            type="money",
            blank="zero",
        )
        result = max(dollars(0), tax_763 - low_income - osc_credit)
        return value(result, evidence=[form_source, inst_source])
    return no_value(evidence=[form_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_4",
    type="money",
    mode="calculated",
    provides="enterprise_zone_act_credit_allowable",
)
def enterprise_zone_act_credit_allowable_amount(context):
    carryover = fact(
        context,
        "enterprise_zone_act_credit_carryover_prior_years",
        type="money",
        label="Enterprise Zone Real Property Investment Tax Credit carryover from prior years",
        description="Credit carried over from prior years on Line A of the Enterprise Zone Act Tax Credit worksheet in the Schedule CR instructions.",
    )
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    form_source = embedded("Credit allowable this year (see instructions).")
    worksheet_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0005",
        "Enter the allowable credit from Line B of the worksheet in\n"
        "Section 1, Line 2A.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    if carryover is None or max_credit is None:
        return no_value(evidence=[form_source, worksheet_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Credit allowed under Va. Code § 58.1-370 from your enclosed credit computation schedule (Schedule CR instructions).",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(dollars(0), max_credit - trust_amount - line_9g - line_13b)
    allowable = max(dollars(0), min(carryover, balance))
    return value(
        allowable,
        evidence=[form_source, worksheet_source, order_source, trust_source],
    )

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_5",
    type="money",
    mode="user_entry",
)
def neighborhood_assistance_credit_authorized_amount(context):
    form_source = embedded("Authorized amount of Neighborhood Assistance Act Credit")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0006",
        "The Virginia Neighborhood Assistance Act provides tax\n"
        "credits to individuals and businesses that make qualified\n"
        "donations\ndirectly\nto\npre-approved\nNeighborhood\n"
        "Assistance Program organizations whose primary function\n"
        "is to provide educational or other qualified services for the\n"
        "benefit of low-income families.",
    )
    authorized_amount = fact(
        context,
        "neighborhood_assistance_credit_authorized_amount",
        type="money",
        label="Authorized amount of Neighborhood Assistance Act Credit",
        description="Authorized amount of Virginia Neighborhood Assistance Act Tax Credit for the current tax year.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, instr_source])
    return value(authorized_amount, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_6",
    type="money",
    mode="user_entry",
)
def neighborhood_assistance_credit_carryover_prior_years(context):
    form_source = embedded("Carryover credit from prior year(s)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0006",
        "Any unused tax credits may\nbe carried forward for the next 5 taxable years.",
    )
    carryover = fact(
        context,
        "neighborhood_assistance_credit_carryover_prior_years",
        type="money",
        label="Neighborhood Assistance Act Credit carryover from prior year(s)",
        description="Unused Neighborhood Assistance Act Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_7",
    type="money",
    mode="calculated",
    provides="neighborhood_assistance_credit_total_available",
)
def neighborhood_assistance_credit_total_available(context):
    source = embedded("Add Lines A and B")
    line_3a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_5",
        type="money",
    )
    line_3b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_6",
        type="money",
    )
    if line_3a is None and line_3b is None:
        return no_value(evidence=[source])
    amount_3a = line_3a if line_3a is not None else dollars(0)
    amount_3b = line_3b if line_3b is not None else dollars(0)
    return value(amount_3a + amount_3b, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_8",
    type="money",
    mode="calculated",
    provides="neighborhood_assistance_credit_allowable",
)
def neighborhood_assistance_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line C or balance of maximum credit\n"
        "available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\ncarryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_3c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_7",
        type="money",
    )
    if line_3c is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(dollars(0), max_credit - trust_amount - line_9g - line_13b - line_2a)
    return value(
        max(dollars(0), min(line_3c, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_9",
    type="money",
    mode="calculated",
    provides="neighborhood_assistance_credit_carryover_to_next_year",
)
def neighborhood_assistance_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line C less Line D (applicable only if\n"
        "within 5-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0006",
        "Any unused tax credits may\nbe carried forward for the next 5 taxable years.",
    )
    line_3c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_7",
        type="money",
    )
    if line_3c is None:
        return no_value(evidence=[form_source, instr_source])
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_3c - line_3d)
    return value(carryover, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_10",
    type="money",
    mode="user_entry",
)
def recyclable_materials_processing_equipment_credit_tentative(context):
    form_source = embedded("Enter 20% of qualifying recyclable equipment cost")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0007",
        "The credit is 20% of expenditures and cannot exceed 40%\n"
        "of the taxpayer’s Virginia income tax liability for the year,\n"
        "computed prior to computing the credit.",
    )
    tentative_credit = fact(
        context,
        "recyclable_materials_processing_equipment_credit_tentative",
        type="money",
        label="20% of qualifying recyclable equipment cost",
        description="20% of the qualifying purchase price paid during the taxable year for certified recyclable materials processing equipment, as approved on Form RMC.",
    )
    if tentative_credit is None:
        return no_value(evidence=[form_source, instr_source])
    return value(tentative_credit, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_11",
    type="money",
    mode="user_entry",
)
def recyclable_materials_processing_equipment_credit_carryover_prior_years(context):
    form_source = embedded("Carryover credit from prior year(s)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0007",
        "Any amount unused\n"
        "this year may be carried forward for the next 10 taxable\n"
        "years.",
    )
    carryover = fact(
        context,
        "recyclable_materials_processing_equipment_credit_carryover_prior_years",
        type="money",
        label="Recyclable Materials Processing Equipment Credit carryover from prior year(s)",
        description="Unused Recyclable Materials Processing Equipment Tax Credit carried forward from prior tax year(s) within the 10-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_12",
    type="money",
    mode="calculated",
    provides="recyclable_materials_processing_equipment_credit_total_available",
)
def recyclable_materials_processing_equipment_credit_total_available(context):
    source = embedded("Add Lines A and B")
    line_4a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_10",
        type="money",
    )
    line_4b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_11",
        type="money",
    )
    if line_4a is None and line_4b is None:
        return no_value(evidence=[source])
    amount_4a = line_4a if line_4a is not None else dollars(0)
    amount_4b = line_4b if line_4b is not None else dollars(0)
    return value(amount_4a + amount_4b, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_13",
    type="money",
    mode="calculated",
    provides="recyclable_materials_processing_equipment_credit_tax_limit",
)
def recyclable_materials_processing_equipment_credit_tax_limit(context):
    form_source = embedded("Enter 40% of tax per return")
    rounding_source = embedded("Whole Dollars Only")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0007",
        "The credit is 20% of expenditures and cannot exceed 40%\n"
        "of the taxpayer’s Virginia income tax liability for the year,\n"
        "computed prior to computing the credit.",
    )
    line_4c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_12",
        type="money",
    )
    if line_4c is None:
        return no_value(evidence=[form_source, instr_source])
    tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    tax_760py = semantic_value(context, "total_tax", type="money")
    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
    if tax_760 is not None:
        return_tax = tax_760
    elif tax_760py is not None:
        return_tax = tax_760py
    elif tax_763 is not None:
        return_tax = tax_763
    else:
        forms_source = instruction(
            "va.source_documents.2025_schedule_cr_instructions.section_0001",
            "For use with Forms 760, 760PY, 763, and 765",
        )
        tax_765 = fact(
            context,
            "form_765_total_tax",
            type="money",
            label="Total tax computed on Form 765",
            description="Total tax computed on Virginia Form 765 (Unified Nonresident Individual Income Tax Return), if applicable.",
        )
        if tax_765 is None:
            return no_value(evidence=[form_source, instr_source, forms_source])
        return value(
            max(dollars(0), round_dollars(tax_765 * 0.40)),
            evidence=[form_source, rounding_source, instr_source, forms_source],
        )
    return value(
        max(dollars(0), round_dollars(return_tax * 0.40)),
        evidence=[form_source, rounding_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_14",
    type="money",
    mode="calculated",
    provides="recyclable_materials_processing_equipment_credit_maximum",
)
def recyclable_materials_processing_equipment_credit_maximum(context):
    source = embedded(
        "Maximum Recyclable Materials Processing Equipment Credit. .....................\n"
        "Line C or Line D, whichever is less"
    )
    line_4c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_12",
        type="money",
    )
    line_4d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_13",
        type="money",
    )
    if line_4c is None or line_4d is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), min(line_4c, line_4d)), evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_15",
    type="money",
    mode="calculated",
    provides="recyclable_materials_processing_equipment_credit_allowable",
)
def recyclable_materials_processing_equipment_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line E or balance of maximum credit\n"
        "available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_4e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_14",
        type="money",
    )
    if line_4e is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit - trust_amount - line_9g - line_13b - line_2a - line_3d,
    )
    return value(
        max(dollars(0), min(line_4e, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_16",
    type="money",
    mode="calculated",
    provides="recyclable_materials_processing_equipment_credit_carryover_to_next_year",
)
def recyclable_materials_processing_equipment_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line C less Line F (applicable only if\n"
        "within 10-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0007",
        "Any amount unused\n"
        "this year may be carried forward for the next 10 taxable\n"
        "years.",
    )
    line_4c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_12",
        type="money",
    )
    if line_4c is None:
        return no_value(evidence=[form_source, instr_source])
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_4c - line_4f)
    return value(carryover, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_17",
    type="money",
    mode="user_entry",
)
def conservation_tillage_equipment_credit_carryover_prior_years(context):
    form_source = embedded("Carryover credit from prior year(s) (enclose computation)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0008",
        "Credits\nearned in prior taxable years may be carried forward for\n5 years.",
    )
    carryover = fact(
        context,
        "conservation_tillage_equipment_credit_carryover_prior_years",
        type="money",
        label="Conservation Tillage Equipment Credit carryover from prior year(s)",
        description="Unused Conservation Tillage Equipment Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_18",
    type="money",
    mode="calculated",
    provides="conservation_tillage_equipment_credit_total_available",
)
def conservation_tillage_equipment_credit_total_available(context):
    form_source = embedded("Add Lines A and B")
    reserved_source = embedded("RESERVED FOR FUTURE USE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0008",
        "The Conservation Tillage Equipment Tax Credit expired\n"
        "January 1, 2021. For taxable years beginning on and after\n"
        "January 1, 2021, taxpayers will no longer be able to earn\n"
        "the Conservation Tillage Equipment Tax Credit.",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_17",
        type="money",
    )
    if line_5b is None:
        return no_value(evidence=[form_source, reserved_source, instr_source])
    return value(
        dollars(0) + line_5b,
        evidence=[form_source, reserved_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_19",
    type="money",
    mode="calculated",
    provides="conservation_tillage_equipment_credit_allowable",
)
def conservation_tillage_equipment_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line C or balance of maximum credit\n"
        "available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_5c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_18",
        type="money",
    )
    if line_5c is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit - trust_amount - line_9g - line_13b - line_2a - line_3d - line_4f,
    )
    return value(
        max(dollars(0), min(line_5c, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_20",
    type="money",
    mode="calculated",
    provides="conservation_tillage_equipment_credit_carryover_to_next_year",
)
def conservation_tillage_equipment_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line C less Line D (applicable only if\n"
        "within 5-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0008",
        "Credits\nearned in prior taxable years may be carried forward for\n5 years.",
    )
    line_5c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_18",
        type="money",
    )
    if line_5c is None:
        return no_value(evidence=[form_source, instr_source])
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_5c - line_5d)
    return value(carryover, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_21",
    type="money",
    mode="user_entry",
)
def precision_fertilizer_and_pesticide_application_equipment_credit_carryover_prior_years(
    context,
):
    form_source = embedded("Carryover credit from prior year(s) (enclose computation)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0009",
        "Credits earned in prior taxable years may be carried\nforward for 5 years.",
    )
    carryover = fact(
        context,
        "precision_fertilizer_and_pesticide_application_equipment_credit_carryover_prior_years",
        type="money",
        label="Precision Fertilizer and Pesticide Application Equipment Credit carryover from prior year(s)",
        description="Unused Precision Fertilizer and Pesticide Application Equipment Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_22",
    type="money",
    mode="calculated",
    provides="precision_fertilizer_and_pesticide_application_equipment_credit_total_available",
)
def precision_fertilizer_and_pesticide_application_equipment_credit_total_available(
    context,
):
    form_source = embedded("Add Lines A and B")
    reserved_source = embedded("RESERVED FOR FUTURE USE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0009",
        "The Precision Fertilizer and Pesticide Application Tax Credit\n"
        "expired January 1, 2021. For taxable years beginning on\n"
        "and after January 1, 2021, taxpayers will no longer be able\n"
        "to earn the Precision Fertilizer and Pesticide Application Tax\n"
        "Credit.",
    )
    line_6b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_21",
        type="money",
    )
    if line_6b is None:
        return no_value(evidence=[form_source, reserved_source, instr_source])
    return value(
        dollars(0) + line_6b,
        evidence=[form_source, reserved_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_23",
    type="money",
    mode="calculated",
    provides="precision_fertilizer_and_pesticide_application_equipment_credit_allowable",
)
def precision_fertilizer_and_pesticide_application_equipment_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line C or balance of maximum credit\n"
        "available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_6c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_22",
        type="money",
    )
    if line_6c is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit - trust_amount - line_9g - line_13b - line_2a - line_3d - line_4f - line_5d,
    )
    return value(
        max(dollars(0), min(line_6c, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_1.field_24",
    type="money",
    mode="calculated",
    provides="precision_fertilizer_and_pesticide_application_equipment_credit_carryover_to_next_year",
)
def precision_fertilizer_and_pesticide_application_equipment_credit_carryover_to_next_year(
    context,
):
    form_source = embedded(
        "Carryover credit to next year: Line C less Line D (applicable only if\n"
        "within 5-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0009",
        "Credits earned in prior taxable years may be carried\nforward for 5 years.",
    )
    line_6c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_22",
        type="money",
    )
    if line_6c is None:
        return no_value(evidence=[form_source, instr_source])
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_6c - line_6d)
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_2_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_2_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_3",
    type="money",
    mode="user_entry",
)
def vehicle_emissions_testing_equipment_credit_tentative(context):
    form_source = embedded(
        "Enter 20% of the purchase or lease price paid during the year for\n"
        "qualified vehicle emissions testing equipment"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0010",
        "The Vehicle Emissions Testing Equipment Tax Credit is 20%\n"
        "of the purchase or lease price paid during the taxable year\n"
        "for equipment certified by the Department of Environmental\n"
        "Quality (DEQ) for vehicle emissions testing",
    )
    tentative_credit = fact(
        context,
        "vehicle_emissions_testing_equipment_credit_tentative",
        type="money",
        label="20% of qualified vehicle emissions testing equipment cost",
        description="20% of the purchase or lease price paid during the taxable year for DEQ-certified qualified vehicle emissions testing equipment.",
    )
    if tentative_credit is None:
        return no_value(evidence=[form_source, instr_source])
    return value(tentative_credit, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_4",
    type="money",
    mode="user_entry",
)
def vehicle_emissions_testing_equipment_credit_carryover_prior_years(context):
    form_source = embedded("Carryover credit from prior year(s) (enclose computation)")
    carryover = fact(
        context,
        "vehicle_emissions_testing_equipment_credit_carryover_prior_years",
        type="money",
        label="Vehicle Emissions Testing Equipment Credit carryover from prior year(s)",
        description="Unused Vehicle Emissions Testing Equipment Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source])
    return value(carryover, evidence=[form_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_5",
    type="money",
    mode="calculated",
    provides="vehicle_emissions_testing_equipment_credit_total_available",
)
def vehicle_emissions_testing_equipment_credit_total_available(context):
    source = embedded("Add Lines D and E")
    line_7d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_3",
        type="money",
    )
    line_7e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_4",
        type="money",
    )
    if line_7d is None and line_7e is None:
        return no_value(evidence=[source])
    amount_7d = line_7d if line_7d is not None else dollars(0)
    amount_7e = line_7e if line_7e is not None else dollars(0)
    return value(amount_7d + amount_7e, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_6",
    type="money",
    mode="calculated",
    provides="vehicle_emissions_testing_equipment_credit_allowable",
)
def vehicle_emissions_testing_equipment_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line F or balance of maximum credit\n"
        "available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_7f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_5",
        type="money",
    )
    if line_7f is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_9g
        - line_13b
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d,
    )
    return value(
        max(dollars(0), min(line_7f, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_7",
    type="money",
    mode="calculated",
    provides="vehicle_emissions_testing_equipment_credit_carryover_to_next_year",
)
def vehicle_emissions_testing_equipment_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line F less Line G (applicable only\n"
        "if within 5-year carryover period)"
    )
    line_7f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_5",
        type="money",
    )
    if line_7f is None:
        return no_value(evidence=[form_source])
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_7f - line_7g)
    return value(carryover, evidence=[form_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_8",
    type="money",
    mode="user_entry",
)
def major_business_facility_job_tax_credit_authorized_amount(context):
    form_source = embedded(
        "Current credit amount authorized by the Department of Taxation\n"
        "(include all expansions)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0011",
        "A letter will be sent\n"
        "to certify the credit. To claim this credit, complete Section 1,\n"
        "Part 8 of Schedule CR.",
    )
    authorized_amount = fact(
        context,
        "major_business_facility_job_tax_credit_authorized_amount",
        type="money",
        label="Current Major Business Facility Job Tax Credit authorized amount",
        description="Current credit amount authorized by the Virginia Department of Taxation for the Major Business Facility Job Tax Credit, including all expansions.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, instr_source])
    return value(authorized_amount, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_9",
    type="money",
    mode="user_entry",
)
def major_business_facility_job_tax_credit_carryover_prior_years(context):
    form_source = embedded(
        "Carryover credit from prior years (include all expansions)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0011",
        "Unused credits may be carried forward for the next\n10 taxable years.",
    )
    carryover = fact(
        context,
        "major_business_facility_job_tax_credit_carryover_prior_years",
        type="money",
        label="Major Business Facility Job Tax Credit carryover from prior years",
        description="Unused Major Business Facility Job Tax Credit carried forward from prior tax years (including all expansions) within the 10-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_10",
    type="money",
    mode="calculated",
    provides="major_business_facility_job_tax_credit_total_available",
)
def major_business_facility_job_tax_credit_total_available(context):
    source = embedded("Add Lines A and B")
    line_8a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_8",
        type="money",
    )
    line_8b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_9",
        type="money",
    )
    if line_8a is None and line_8b is None:
        return no_value(evidence=[source])
    amount_8a = line_8a if line_8a is not None else dollars(0)
    amount_8b = line_8b if line_8b is not None else dollars(0)
    return value(amount_8a + amount_8b, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_11",
    type="money",
    mode="calculated",
    provides="major_business_facility_job_tax_credit_allowable",
)
def major_business_facility_job_tax_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Line C or the balance of the maximum\n"
        "credit available, whichever is less"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_8c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_10",
        type="money",
    )
    if line_8c is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_9g
        - line_13b
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g,
    )
    return value(
        max(dollars(0), min(line_8c, balance)),
        evidence=[form_source, general_source, order_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_12",
    type="money",
    mode="calculated",
    provides="major_business_facility_job_tax_credit_carryover_to_next_year",
)
def major_business_facility_job_tax_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line C less Line D\n"
        "(applicable only if within 10-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0011",
        "Unused credits may be carried forward for the next\n10 taxable years.",
    )
    line_8c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_10",
        type="money",
    )
    if line_8c is None:
        return no_value(evidence=[form_source, instr_source])
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_8c - line_8d)
    return value(carryover, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_13",
    type="money",
    mode="user_entry",
)
def foreign_source_retirement_income_credit_foreign_qualifying_taxable_income(
    context,
):
    form_source = embedded(
        "Qualifying taxable income on which the tax in the foreign\n"
        "country is based (See instructions)"
    )
    resident_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "A credit is available to Virginia residents who paid income\n"
        "tax to a foreign country on pension or retirement income\n"
        "derived from past employment in a foreign country, provided\n"
        "that such income is included in Virginia taxable income for\n"
        "the taxable year.",
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    if nonresident_tax is not None or nonresident_taxable_income is not None:
        return no_value(evidence=[form_source, resident_source])
    qualifying_income = fact(
        context,
        "foreign_source_retirement_income_credit_foreign_qualifying_taxable_income",
        type="money",
        label="Qualifying foreign retirement taxable income",
        description="Qualifying pension or retirement taxable income derived from past employment in a foreign country on which the foreign tax is based, converted to U.S. dollars.",
    )
    if qualifying_income is None:
        return no_value(evidence=[form_source, resident_source])
    return value(qualifying_income, evidence=[form_source, resident_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_14",
    type="money",
    mode="calculated",
    provides="foreign_source_retirement_income_credit_virginia_taxable_income",
)
def foreign_source_retirement_income_credit_virginia_taxable_income(context):
    form_source = embedded("Virginia taxable income (See instructions)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "If you filed separately in the foreign country,\n"
        "but are filing jointly in Virginia, enter only the Virginia taxable\n"
        "income attributable to the filer whose income was taxed by\n"
        "the foreign country.",
    )
    line_9a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_13",
        type="money",
    )
    if line_9a is None:
        return no_value(evidence=[form_source])
    vti_760 = semantic_value(context, "virginia_taxable_income", type="money")
    vti_760_is_loss = semantic_value(
        context, "virginia_taxable_income_is_loss", type="boolean"
    )
    if vti_760 is not None:
        effective_760_vti = (
            dollars(0) if vti_760_is_loss is True else max(dollars(0), vti_760)
        )
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
                "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
            },
        )
        if filing_status in ("married_filing_jointly", "2"):
            filed_separately = fact(
                context,
                "foreign_source_retirement_income_credit_filed_separately_foreign_joint_va",
                type="boolean",
                label="Filed separately in foreign country while filing jointly in Virginia",
                description="Whether you filed separately in the foreign country while filing a joint Virginia income tax return.",
            )
            if filed_separately is True:
                attributable_vti = fact(
                    context,
                    "foreign_source_retirement_income_credit_attributable_virginia_taxable_income",
                    type="money",
                    label="Virginia taxable income attributable to the filer taxed by the foreign country (Form 760/760PY)",
                    description="Virginia taxable income from Form 760 or Form 760PY attributable to the filer whose retirement income was taxed by the foreign country.",
                )
                if attributable_vti is None:
                    return no_value(evidence=[form_source, instr_source])
                return value(
                    max(dollars(0), attributable_vti),
                    evidence=[form_source, instr_source],
                )
        return value(effective_760_vti, evidence=[form_source])
    vti_760py_a = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    vti_760py_b = semantic_value(
        context, "spouse_virginia_taxable_income", type="money"
    )
    if vti_760py_a is not None and vti_760py_b is not None:
        taxed_filer = choice(
            context,
            "foreign_source_retirement_income_credit_taxed_filer",
            label="Filer whose retirement income was taxed by the foreign country",
            description="For Form 760PY Filing Status 4, select whose foreign retirement income was taxed by the foreign country.",
            options={
                "you": "You (Column A)",
                "spouse": "Spouse (Column B)",
                "both": "Both (Columns A and B combined)",
            },
        )
        if taxed_filer == "you":
            return value(
                max(dollars(0), vti_760py_a),
                evidence=[form_source, instr_source],
            )
        if taxed_filer == "spouse":
            return value(
                max(dollars(0), vti_760py_b),
                evidence=[form_source, instr_source],
            )
        if taxed_filer == "both":
            return value(
                max(dollars(0), vti_760py_a) + max(dollars(0), vti_760py_b),
                evidence=[form_source, instr_source],
            )
        return no_value(evidence=[form_source, instr_source])
    if vti_760py_a is not None:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
                "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
            },
        )
        if filing_status in ("married_filing_jointly", "2"):
            filed_separately = fact(
                context,
                "foreign_source_retirement_income_credit_filed_separately_foreign_joint_va",
                type="boolean",
                label="Filed separately in foreign country while filing jointly in Virginia",
                description="Whether you filed separately in the foreign country while filing a joint Virginia income tax return.",
            )
            if filed_separately is True:
                attributable_vti = fact(
                    context,
                    "foreign_source_retirement_income_credit_attributable_virginia_taxable_income",
                    type="money",
                    label="Virginia taxable income attributable to the filer taxed by the foreign country (Form 760/760PY)",
                    description="Virginia taxable income from Form 760 or Form 760PY attributable to the filer whose retirement income was taxed by the foreign country.",
                )
                if attributable_vti is None:
                    return no_value(evidence=[form_source, instr_source])
                return value(
                    max(dollars(0), attributable_vti),
                    evidence=[form_source, instr_source],
                )
        return value(max(dollars(0), vti_760py_a), evidence=[form_source])
    if vti_760py_b is not None:
        return value(max(dollars(0), vti_760py_b), evidence=[form_source])
    return no_value(evidence=[form_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_15",
    type="text",
    mode="user_entry",
)
def foreign_source_retirement_income_credit_foreign_country_name(context):
    form_source = embedded("Enter name of country:")
    resident_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "A credit is available to Virginia residents who paid income\n"
        "tax to a foreign country on pension or retirement income\n"
        "derived from past employment in a foreign country, provided\n"
        "that such income is included in Virginia taxable income for\n"
        "the taxable year.",
    )
    country_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "For the purposes of this credit, United\n"
        "States territories are considered foreign countries. Any\n"
        "foreign country that does not qualify for the federal tax credit\n"
        "(under IRC § 901(j)) does not qualify for this Virginia credit.",
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    if nonresident_tax is not None or nonresident_taxable_income is not None:
        return no_value(evidence=[form_source, resident_source])
    country_name = fact(
        context,
        "foreign_source_retirement_income_credit_foreign_country_name",
        type="text",
        label="Name of foreign country",
        description="Name of the qualifying foreign country (or U.S. territory) to which tax on retirement income was paid.",
    )
    if country_name is None:
        return no_value(evidence=[form_source, country_source])
    return value(country_name, evidence=[form_source, country_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_16",
    type="money",
    mode="user_entry",
)
def foreign_source_retirement_income_credit_foreign_tax_paid(context):
    form_source = embedded("Qualifying tax paid to the foreign country.")
    resident_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "A credit is available to Virginia residents who paid income\n"
        "tax to a foreign country on pension or retirement income\n"
        "derived from past employment in a foreign country, provided\n"
        "that such income is included in Virginia taxable income for\n"
        "the taxable year.",
    )
    currency_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "For purposes of computing the credit, the\n"
        "foreign currency must be converted to U.S. dollars using the\n"
        "prevailing exchange rate that most nearly reflects the value\n"
        "of the currency at the time the taxes were actually paid to the\n"
        "foreign country.",
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    if nonresident_tax is not None or nonresident_taxable_income is not None:
        return no_value(evidence=[form_source, resident_source])
    foreign_tax_paid = fact(
        context,
        "foreign_source_retirement_income_credit_foreign_tax_paid",
        type="money",
        label="Qualifying tax paid to the foreign country",
        description="Qualifying income tax paid to the foreign country on foreign source retirement income, converted to U.S. dollars using the prevailing exchange rate when paid.",
    )
    if foreign_tax_paid is None:
        return no_value(evidence=[form_source, currency_source])
    return value(foreign_tax_paid, evidence=[form_source, currency_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_17",
    type="money",
    mode="calculated",
    provides="foreign_source_retirement_income_credit_virginia_income_tax",
)
def foreign_source_retirement_income_credit_virginia_income_tax(context):
    form_source = embedded("Virginia income tax (See instructions)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "If you filed separately in the foreign country,\n"
        "but are filing jointly in Virginia, enter only the Virginia taxable\n"
        "income attributable to the filer whose income was taxed by\n"
        "the foreign country.",
    )
    line_9a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_13",
        type="money",
    )
    if line_9a is None:
        return no_value(evidence=[form_source])
    line_9b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_14",
        type="money",
    )
    vti_760 = semantic_value(context, "virginia_taxable_income", type="money")
    vti_760_is_loss = semantic_value(
        context, "virginia_taxable_income_is_loss", type="boolean"
    )
    tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    if vti_760 is not None or tax_760 is not None:
        if vti_760 is not None:
            effective_760_vti = (
                dollars(0)
                if vti_760_is_loss is True
                else max(dollars(0), vti_760)
            )
            if line_9b is not None and line_9b != effective_760_vti:
                separate_tax = fact(
                    context,
                    "foreign_source_retirement_income_credit_attributable_virginia_income_tax",
                    type="money",
                    label="Virginia income tax on attributable taxable income (Form 760/760PY Tax Table or Tax Rate Schedule)",
                    description="Virginia income tax from the Form 760 or Form 760PY Instructions Tax Table or Tax Rate Schedule on the separate filer's Virginia taxable income reported on Line 9B.",
                )
                if separate_tax is None:
                    return no_value(evidence=[form_source, instr_source])
                return value(
                    max(dollars(0), separate_tax),
                    evidence=[form_source, instr_source],
                )
        if tax_760 is None:
            return no_value(evidence=[form_source])
        return value(max(dollars(0), tax_760), evidence=[form_source])
    vti_760py_a = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    vti_760py_b = semantic_value(
        context, "spouse_virginia_taxable_income", type="money"
    )
    if vti_760py_a is not None and vti_760py_b is not None:
        taxed_filer = choice(
            context,
            "foreign_source_retirement_income_credit_taxed_filer",
            label="Filer whose retirement income was taxed by the foreign country",
            description="For Form 760PY Filing Status 4, select whose foreign retirement income was taxed by the foreign country.",
            options={
                "you": "You (Column A)",
                "spouse": "Spouse (Column B)",
                "both": "Both (Columns A and B combined)",
            },
        )
        if taxed_filer == "you":
            tax_a = semantic_value(context, "income_tax", type="money")
            if tax_a is None:
                return no_value(evidence=[form_source, instr_source])
            return value(
                max(dollars(0), tax_a), evidence=[form_source, instr_source]
            )
        if taxed_filer == "spouse":
            tax_b = semantic_value(context, "spouse_income_tax", type="money")
            if tax_b is None:
                return no_value(evidence=[form_source, instr_source])
            return value(
                max(dollars(0), tax_b), evidence=[form_source, instr_source]
            )
        if taxed_filer == "both":
            total_tax = semantic_value(context, "total_tax", type="money")
            if total_tax is None:
                return no_value(evidence=[form_source, instr_source])
            return value(
                max(dollars(0), total_tax), evidence=[form_source, instr_source]
            )
        return no_value(evidence=[form_source, instr_source])
    if vti_760py_a is not None:
        effective_py_vti = max(dollars(0), vti_760py_a)
        if line_9b is not None and line_9b != effective_py_vti:
            separate_tax = fact(
                context,
                "foreign_source_retirement_income_credit_attributable_virginia_income_tax",
                type="money",
                label="Virginia income tax on attributable taxable income (Form 760/760PY Tax Table or Tax Rate Schedule)",
                description="Virginia income tax from the Form 760 or Form 760PY Instructions Tax Table or Tax Rate Schedule on the separate filer's Virginia taxable income reported on Line 9B.",
            )
            if separate_tax is None:
                return no_value(evidence=[form_source, instr_source])
            return value(
                max(dollars(0), separate_tax),
                evidence=[form_source, instr_source],
            )
    total_tax = semantic_value(context, "total_tax", type="money")
    if total_tax is not None:
        return value(max(dollars(0), total_tax), evidence=[form_source])
    return no_value(evidence=[form_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_18",
    type="rate",
    mode="calculated",
    provides="foreign_source_retirement_income_credit_income_percentage",
)
def foreign_source_retirement_income_credit_income_percentage(context):
    source = embedded(
        "Income percentage. Divide Line A by Line B. Compute to one decimal\n"
        "place, not to exceed 100%. For example, 0.3163 becomes 31.6%"
    )
    line_9a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_13",
        type="money",
    )
    line_9b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_14",
        type="money",
    )
    if line_9a is None or line_9b is None or line_9b <= dollars(0):
        return no_value(evidence=[source])
    ratio = max(0.0, line_9a / line_9b)
    percentage = min(1.0, round_rate(ratio, 3))
    return value(percentage, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_19",
    type="money",
    mode="calculated",
    provides="foreign_source_retirement_income_credit_prorated_virginia_tax",
)
def foreign_source_retirement_income_credit_prorated_virginia_tax(context):
    source = embedded("Multiply Line D by Line E")
    line_9d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_17",
        type="money",
    )
    line_9e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_18",
        type="rate",
    )
    if line_9d is None or line_9e is None:
        return no_value(evidence=[source])
    return value(
        max(dollars(0), round_dollars(line_9d * line_9e)),
        evidence=[source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_20",
    type="money",
    mode="calculated",
    provides="foreign_source_retirement_income_credit_allowable",
)
def foreign_source_retirement_income_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Enter the lesser of Line C or Line F,\n"
        "not to exceed the balance of maximum credit available"
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    attach_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0012",
        "To claim this credit, complete Schedule CR and enclose a\n"
        "copy of the return filed in the foreign country or other proof\n"
        "of tax payment to the foreign country.",
    )
    line_9c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_16",
        type="money",
    )
    line_9f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_19",
        type="money",
    )
    if line_9c is None or line_9f is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    balance = max(dollars(0), max_credit - trust_amount)
    allowable = max(dollars(0), min(line_9c, line_9f, balance))
    if allowable > dollars(0):
        supporting(
            context,
            "foreign_source_retirement_income_credit_proof_of_foreign_tax_payment",
            type="text",
            label="Copy of foreign tax return or other proof of foreign tax payment",
            evidence=[attach_source],
        )
        require(
            context,
            "foreign_source_retirement_income_credit_proof_of_foreign_tax_payment",
            evidence=[attach_source],
        )
    return value(
        allowable,
        evidence=[form_source, general_source, order_source, trust_source],
    )

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_21",
    type="money",
    mode="user_entry",
)
def historic_rehabilitation_credit_eligible_expenses(context):
    form_source = embedded("Enter the amount of eligible expenses")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0013",
        "The\n"
        "credit is equal to 25% of eligible rehabilitation expenses.\n"
        "To qualify for this credit, the cost of the rehabilitation must\n"
        "equal at least 50% (25% if the building is an owner-occupied\n"
        "residence) of the assessed value of the building for local\n"
        "real estate tax purposes in the year preceding the start of\n"
        "the rehabilitation.",
    )
    eligible_expenses = fact(
        context,
        "historic_rehabilitation_credit_eligible_expenses",
        type="money",
        label="Eligible historic rehabilitation expenses",
        description="Eligible expenses incurred in the certified rehabilitation of a historic structure.",
    )
    if eligible_expenses is None:
        return no_value(evidence=[form_source, instr_source])
    return value(eligible_expenses, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_22",
    type="money",
    mode="calculated",
    provides="historic_rehabilitation_credit_tentative",
)
def historic_rehabilitation_credit_tentative(context):
    form_source = embedded("Multiply the amount on Line A by 25%")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0013",
        "The\ncredit is equal to 25% of eligible rehabilitation expenses.",
    )
    line_10a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_21",
        type="money",
    )
    if line_10a is None:
        return no_value(evidence=[form_source, instr_source])
    return value(
        max(dollars(0), round_dollars(line_10a * 0.25)),
        evidence=[form_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_23",
    type="money",
    mode="user_entry",
)
def historic_rehabilitation_credit_carryover_prior_years(context):
    form_source = embedded("Carryover credit from prior year(s)")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0013",
        "Any unused credit may be carried\nforward for 10 years.",
    )
    carryover = fact(
        context,
        "historic_rehabilitation_credit_carryover_prior_years",
        type="money",
        label="Historic Rehabilitation Credit carryover from prior year(s)",
        description="Unused Historic Rehabilitation Tax Credit carried forward from prior tax year(s) within the 10-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, instr_source])
    return value(carryover, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_24",
    type="money",
    mode="calculated",
    provides="historic_rehabilitation_credit_total_available",
)
def historic_rehabilitation_credit_total_available(context):
    source = embedded("Add Lines B and C")
    line_10b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_22",
        type="money",
    )
    line_10c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_23",
        type="money",
    )
    if line_10b is None and line_10c is None:
        return no_value(evidence=[source])
    amount_10b = line_10b if line_10b is not None else dollars(0)
    amount_10c = line_10c if line_10c is not None else dollars(0)
    return value(amount_10b + amount_10c, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_25",
    type="money",
    mode="calculated",
    provides="historic_rehabilitation_credit_allowable",
)
def historic_rehabilitation_credit_allowable(context):
    form_source = embedded(
        "Credit allowable this year: Enter the amount from Line D or the\n"
        "balance of maximum credit available, whichever is less. Each credit\n"
        "holder cannot claim more than $7.5 million"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0013",
        "For taxable years\n"
        "beginning on and after January 1, 2025, the amount of\n"
        "the credit that may be claimed by each taxpayer, including\n"
        "amounts carried over from prior taxable years, may not\n"
        "exceed $7.5 million in any taxable year.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_10d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_24",
        type="money",
    )
    if line_10d is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_9g
        - line_13b
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d,
    )
    per_holder_cap = dollars(7500000)
    capped_credit = line_10d
    if line_10d > per_holder_cap:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
                "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
            },
        )
        nonresident_tax = semantic_value(
            context, "nonresident_income_tax", type="money"
        )
        nonresident_taxable_income = semantic_value(
            context, "nonresident_taxable_income", type="money"
        )
        is_form_763 = (
            nonresident_tax is not None
            or nonresident_taxable_income is not None
        )
        is_joint_or_combined = filing_status in (
            "married_filing_jointly",
            "2",
            "married_filing_combined",
        ) or (not is_form_763 and filing_status == "4")
        if is_joint_or_combined:
            both_spouses = fact(
                context,
                "historic_rehabilitation_credit_both_spouses_hold_credits",
                type="boolean",
                label="Both spouses hold Historic Rehabilitation Tax Credits on Line 10D",
                description="Whether this is a joint or combined return where both spouses separately hold Historic Rehabilitation Tax Credits included on Line 10D.",
            )
            if both_spouses is True:
                spouse_portion = fact(
                    context,
                    "historic_rehabilitation_credit_spouse_portion_of_total_available",
                    type="money",
                    label="Spouse's portion of Line 10D Historic Rehabilitation Tax Credit",
                    description="Spouse's portion of the total available Historic Rehabilitation Tax Credit reported on Line 10D.",
                )
                if spouse_portion is not None:
                    clamped_spouse = min(
                        max(dollars(0), spouse_portion), line_10d
                    )
                    taxpayer_portion = max(
                        dollars(0), line_10d - clamped_spouse
                    )
                    capped_credit = min(taxpayer_portion, per_holder_cap) + min(
                        clamped_spouse, per_holder_cap
                    )
                else:
                    capped_credit = min(
                        line_10d, per_holder_cap + per_holder_cap
                    )
            else:
                capped_credit = min(line_10d, per_holder_cap)
        else:
            capped_credit = min(line_10d, per_holder_cap)
    return value(
        max(dollars(0), min(capped_credit, balance)),
        evidence=[
            form_source,
            cap_source,
            general_source,
            order_source,
            trust_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_2.field_26",
    type="money",
    mode="calculated",
    provides="historic_rehabilitation_credit_carryover_to_next_year",
)
def historic_rehabilitation_credit_carryover_to_next_year(context):
    form_source = embedded(
        "Carryover credit to next year: Line D less\n"
        "Line E. (applicable only within 10-year carryover period)"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0013",
        "Any unused credit may be carried\nforward for 10 years.",
    )
    line_10d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_24",
        type="money",
    )
    if line_10d is None:
        return no_value(evidence=[form_source, instr_source])
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_10d - line_10e)
    return value(carryover, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_3_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_1",
        type="text",
    )
    if name is None:
        name = semantic_value(context, "taxpayer_name", type="text")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_3_primary_ssn(context):
    source = embedded("Social Security Number")
    ssn = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_2",
        type="text",
    )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_3",
    type="money",
    mode="user_entry",
)
def qualified_equity_subordinated_debt_investments_credit_authorized_amount_spouse(
    context,
):
    form_source = embedded(
        "Credit amount authorized by the\n\tDepartment of Taxation"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "All approved investors\n"
        "filing a timely Form EDC will be notified of the allowable\n"
        "credit by June 30.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    authorized_amount = fact(
        context,
        "qualified_equity_subordinated_debt_investments_credit_authorized_amount_spouse",
        type="money",
        label="Spouse's authorized Qualified Equity and Subordinated Debt Investments Credit",
        description="Spouse's Qualified Equity and Subordinated Debt Investments Tax Credit amount authorized by the Virginia Department of Taxation on Form EDC.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(
        authorized_amount, evidence=[form_source, spouse_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_4",
    type="money",
    mode="user_entry",
)
def qualified_equity_subordinated_debt_investments_credit_authorized_amount_taxpayer(
    context,
):
    form_source = embedded(
        "Credit amount authorized by the\n\tDepartment of Taxation"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "All approved investors\n"
        "filing a timely Form EDC will be notified of the allowable\n"
        "credit by June 30.",
    )
    authorized_amount = fact(
        context,
        "qualified_equity_subordinated_debt_investments_credit_authorized_amount_taxpayer",
        type="money",
        label="Your authorized Qualified Equity and Subordinated Debt Investments Credit",
        description="Your Qualified Equity and Subordinated Debt Investments Tax Credit amount authorized by the Virginia Department of Taxation on Form EDC.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(
        authorized_amount, evidence=[form_source, you_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_5",
    type="money",
    mode="user_entry",
)
def qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_spouse(
    context,
):
    form_source = embedded("Carryover credit from prior year(s)")
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "any unused tax credits may be carried forward for the next 15\nyears.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    carryover = fact(
        context,
        "qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_spouse",
        type="money",
        label="Spouse's Qualified Equity and Subordinated Debt Investments Credit carryover from prior year(s)",
        description="Spouse's unused Qualified Equity and Subordinated Debt Investments Tax Credit carried forward from prior tax year(s) within the 15-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_6",
    type="money",
    mode="user_entry",
)
def qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_taxpayer(
    context,
):
    form_source = embedded("Carryover credit from prior year(s)")
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "any unused tax credits may be carried forward for the next 15\nyears.",
    )
    carryover = fact(
        context,
        "qualified_equity_subordinated_debt_investments_credit_carryover_prior_years_taxpayer",
        type="money",
        label="Your Qualified Equity and Subordinated Debt Investments Credit carryover from prior year(s)",
        description="Your unused Qualified Equity and Subordinated Debt Investments Tax Credit carried forward from prior tax year(s) within the 15-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(carryover, evidence=[form_source, you_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_7",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_total_available_spouse",
)
def qualified_equity_subordinated_debt_investments_credit_total_available_spouse(
    context,
):
    form_source = embedded("Add Lines A and B")
    spouse_source = embedded("SPOUSE")
    line_11a_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_3",
        type="money",
    )
    line_11b_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_5",
        type="money",
    )
    if line_11a_spouse is None and line_11b_spouse is None:
        return no_value(evidence=[form_source, spouse_source])
    amount_11a = (
        line_11a_spouse if line_11a_spouse is not None else dollars(0)
    )
    amount_11b = (
        line_11b_spouse if line_11b_spouse is not None else dollars(0)
    )
    return value(
        amount_11a + amount_11b, evidence=[form_source, spouse_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_8",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_total_available_taxpayer",
)
def qualified_equity_subordinated_debt_investments_credit_total_available_taxpayer(
    context,
):
    form_source = embedded("Add Lines A and B")
    you_source = embedded("YOU")
    line_11a_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_4",
        type="money",
    )
    line_11b_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_6",
        type="money",
    )
    if line_11a_you is None and line_11b_you is None:
        return no_value(evidence=[form_source, you_source])
    amount_11a = line_11a_you if line_11a_you is not None else dollars(0)
    amount_11b = line_11b_you if line_11b_you is not None else dollars(0)
    return value(amount_11a + amount_11b, evidence=[form_source, you_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_9",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_allowable_taxpayer",
)
def qualified_equity_subordinated_debt_investments_credit_allowable_taxpayer(
    context,
):
    form_source = embedded(
        "Your credit: Enter the amount from Line C, YOU column or the\n"
        "\tbalance of maximum credit available, whichever is less (not to exceed . 00\n"
        "\t$50,000 per taxpayer)"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "The total amount of\n"
        "credit that may be used per taxpayer per taxable year may\n"
        "not exceed $50,000.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_11c_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_8",
        type="money",
    )
    if line_11c_you is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_9g
        - line_13b
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_10e,
    )
    allowable = max(dollars(0), min(line_11c_you, balance, dollars(50000)))
    return value(
        allowable,
        evidence=[
            form_source,
            cap_source,
            general_source,
            order_source,
            trust_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_10",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_allowable_spouse",
)
def qualified_equity_subordinated_debt_investments_credit_allowable_spouse(
    context,
):
    form_source = embedded(
        "Spouse’s credit: Enter the amount from Line C, SPOUSE column or the\n"
        "\tbalance of maximum credit available, whichever is less (not to exceed . 00\n"
        "\t$50,000 per taxpayer)"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "The total amount of\n"
        "credit that may be used per taxpayer per taxable year may\n"
        "not exceed $50,000.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_11c_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_7",
        type="money",
    )
    if line_11c_spouse is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_9g
        - line_13b
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_10e
        - line_11d,
    )
    allowable = max(dollars(0), min(line_11c_spouse, balance, dollars(50000)))
    return value(
        allowable,
        evidence=[
            form_source,
            cap_source,
            general_source,
            order_source,
            trust_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_11",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_carryover_to_next_year_spouse",
)
def qualified_equity_subordinated_debt_investments_credit_carryover_to_next_year_spouse(
    context,
):
    form_source = embedded(
        "Carryover credit to next year:\n"
        "\tLine C less Line D and/or Line E (applicable\n"
        "\tonly within 15-year carryover period)"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "any unused tax credits may be carried forward for the next 15\nyears.",
    )
    line_11c_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_7",
        type="money",
    )
    if line_11c_spouse is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_11c_spouse - line_11e)
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_12",
    type="money",
    mode="calculated",
    provides="qualified_equity_subordinated_debt_investments_credit_carryover_to_next_year_taxpayer",
)
def qualified_equity_subordinated_debt_investments_credit_carryover_to_next_year_taxpayer(
    context,
):
    form_source = embedded(
        "Carryover credit to next year:\n"
        "\tLine C less Line D and/or Line E (applicable\n"
        "\tonly within 15-year carryover period)"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0014",
        "any unused tax credits may be carried forward for the next 15\nyears.",
    )
    line_11c_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_8",
        type="money",
    )
    if line_11c_you is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_11c_you - line_11d)
    return value(carryover, evidence=[form_source, you_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_13",
    type="money",
    mode="user_entry",
)
def waste_motor_oil_burning_equipment_credit_tentative(context):
    form_source = embedded(
        "Enter 50% of the purchase price paid during the taxable year for\n"
        "\tequipment used exclusively for burning waste motor oil at your facility"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0015",
        "A business that operates a business facility in Virginia\n"
        "that accepts waste motor oil from the public is allowed a\n"
        "tax credit equal to 50% of the purchase price paid for\n"
        "equipment during the taxable year, provided that the\n"
        "equipment is used exclusively for burning waste motor\n"
        "oil at the business facility.",
    )
    tentative_credit = fact(
        context,
        "waste_motor_oil_burning_equipment_credit_tentative",
        type="money",
        label="50% of waste motor oil burning equipment purchase price",
        description="50% of the purchase price paid during the taxable year for DEQ-certified equipment used exclusively for burning waste motor oil at your Virginia business facility.",
    )
    if tentative_credit is None:
        return no_value(evidence=[form_source, instr_source])
    return value(tentative_credit, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_14",
    type="money",
    mode="calculated",
    provides="waste_motor_oil_burning_equipment_credit_allowable",
)
def waste_motor_oil_burning_equipment_credit_allowable(context):
    form_source = embedded(
        "B\tCredit allowable this year: Enter the amount from Line A, up to . 00\n"
        "\t$5,000 (not to exceed balance of maximum credit available)....................................................... 13B"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0015",
        "The total credit allowed per\ntaxpayer per taxable year is limited to $5,000.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\ncarryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    attachment_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0015",
        "To\n"
        "claim the tax credit, enclose a copy of Form DEQ 50-12\n"
        "with the certification statement and receipts, invoices or\n"
        "other documentation to confirm the purchase price paid.",
    )
    line_13a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_13",
        type="money",
    )
    if line_13a is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit) if trust_credit is not None else dollars(0)
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    balance = max(dollars(0), max_credit - trust_amount - line_9g)
    allowable = max(dollars(0), min(line_13a, dollars(5000), balance))
    if allowable > dollars(0):
        supporting(
            context,
            "form_deq_50_12_and_purchase_documentation",
            type="text",
            label="Copy of Form DEQ 50-12 with certification statement and purchase price documentation",
            evidence=[attachment_source],
        )
        require(
            context,
            "form_deq_50_12_and_purchase_documentation",
            evidence=[attachment_source],
        )
    return value(
        allowable,
        evidence=[form_source, cap_source, general_source, order_source, trust_source],
    )

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_15",
    type="money",
    mode="user_entry",
)
def biodiesel_and_green_diesel_fuels_credit_authorized_or_transferred_amount(context):
    form_ev_1 = embedded(
        "Enter the amount of Biodiesel and Green Diesel Fuels Tax Credit authorized"
    )
    form_ev_2 = embedded(
        "by the Virginia Department of Taxation or the amount transferred to you"
    )
    form_ev_3 = embedded("in the current year")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0016",
        "Form BFC is used to apply to the Virginia Department of\n"
        "Taxation for a Biodiesel and Green Diesel Fuels Tax Credit\n"
        "after the Virginia Department of Energy has certified that\n"
        "you have satisfied all the requirements of Va. Code § 58.1-\n"
        "439.12:02.",
    )
    authorized = fact(
        context,
        "biodiesel_and_green_diesel_fuels_credit_authorized_or_transferred_amount",
        type="money",
        label="Authorized or transferred Biodiesel and Green Diesel Fuels Tax Credit",
        description="Biodiesel and Green Diesel Fuels Tax Credit authorized by the Virginia Department of Taxation or transferred to you in the current taxable year.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, form_ev_3, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_16",
    type="money",
    mode="user_entry",
)
def biodiesel_and_green_diesel_fuels_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "biodiesel_and_green_diesel_fuels_credit_carryover_prior_years",
        type="money",
        label="Biodiesel and Green Diesel Fuels Tax Credit carryover from prior year(s)",
        description="Unused Biodiesel and Green Diesel Fuels Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_17",
    type="money",
    mode="calculated",
    provides="biodiesel_and_green_diesel_fuels_credit_total_available",
)
def biodiesel_and_green_diesel_fuels_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_15",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_16",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_18",
    type="money",
    mode="user_entry",
)
def biodiesel_and_green_diesel_fuels_credit_transferred_to_others(context):
    form_ev = embedded("Enter the total credit transferred to others in the current year")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0016",
        "The credit may be transferred to another taxpayer. The\n"
        "transfer of the credit must be completed before the end of a\n"
        "tax year in order to use the credit for that tax year.",
    )
    transferred = fact(
        context,
        "biodiesel_and_green_diesel_fuels_credit_transferred_to_others",
        type="money",
        label="Biodiesel and Green Diesel Fuels Tax Credit transferred to others",
        description="Total Biodiesel and Green Diesel Fuels Tax Credit transferred to other taxpayers in the current taxable year.",
    )
    if transferred is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(transferred, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_19",
    type="money",
    mode="calculated",
    provides="biodiesel_and_green_diesel_fuels_credit_net_available",
)
def biodiesel_and_green_diesel_fuels_credit_net_available(context):
    form_ev = embedded("Subtract Line D from Line C")
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_17",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev])
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_18",
        type="money",
        blank="zero",
    )
    net_available = max(dollars(0), line_c - line_d)
    return value(net_available, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_20",
    type="money",
    mode="calculated",
    provides="biodiesel_and_green_diesel_fuels_credit_allowable",
)
def biodiesel_and_green_diesel_fuels_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line E")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0016",
        "The amount of the credit allowed cannot exceed the tax liability for the\n"
        "tax year the credit is being claimed.",
    )
    attach_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0016",
        "Enclose\n"
        "the letter of certification from the Virginia Department of\n"
        "Taxation authorizing the credit with your return.",
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_19",
        type="money",
    )
    if line_e is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b,
    )
    allowable = max(dollars(0), min(line_e, balance))
    if allowable > dollars(0):
        supporting(
            context,
            "biodiesel_and_green_diesel_fuels_certification_letter",
            type="text",
            label="Letter of certification from the Virginia Department of Taxation",
            evidence=[attach_ev],
        )
        require(
            context,
            "Letter of certification from the Virginia Department of Taxation authorizing the Biodiesel and Green Diesel Fuels Tax Credit",
            evidence=[attach_ev],
        )
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, instr_ev, attach_ev, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_21",
    type="money",
    mode="calculated",
    provides="biodiesel_and_green_diesel_fuels_credit_carryover_to_next_year",
)
def biodiesel_and_green_diesel_fuels_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line E less Line F")
    form_ev_2 = embedded("(applicable only within 3-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0016",
        "Any credit not used for the taxable year\n"
        "may be carried over to the next 3 taxable years.",
    )
    line_e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_19",
        type="money",
    )
    line_f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
    )
    if line_e is None or line_f is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_e - line_f)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_22",
    type="money",
    mode="user_entry",
)
def livable_home_credit_authorized_amount(context):
    form_ev_1 = embedded(
        "Enter the amount of the Livable Home Tax Credit authorized by the"
    )
    form_ev_2 = embedded("Department of Housing and Community Development")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0017",
        "Individuals or licensed\n"
        "contractors must obtain pre-approval before claiming the\n"
        "credit on their income tax returns.",
    )
    authorized = fact(
        context,
        "livable_home_credit_authorized_amount",
        type="money",
        label="Authorized Livable Home Tax Credit",
        description="Amount of the Livable Home Tax Credit authorized by the Department of Housing and Community Development.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_23",
    type="money",
    mode="user_entry",
)
def livable_home_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "livable_home_credit_carryover_prior_years",
        type="money",
        label="Livable Home Tax Credit carryover from prior year(s)",
        description="Unused Livable Home Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_24",
    type="money",
    mode="calculated",
    provides="livable_home_credit_total_available",
)
def livable_home_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_22",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_23",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_25",
    type="money",
    mode="calculated",
    provides="livable_home_credit_allowable",
)
def livable_home_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_24",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_3.field_26",
    type="money",
    mode="calculated",
    provides="livable_home_credit_carryover_to_next_year",
)
def livable_home_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 7-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0017",
        "Any tax credit that exceeds the eligible\n"
        "individual’s or licensed contractor’s tax liability may be\n"
        "carried forward for up to 7 years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_24",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_4_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_4_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_3",
    type="money",
    mode="user_entry",
)
def riparian_waterway_buffer_credit_authorized_amount(context):
    form_ev_1 = embedded(
        "Enter the amount of Riparian Waterway Buffer Tax Credit"
    )
    form_ev_2 = embedded("authorized by the Virginia Department of Forestry")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0018",
        "To\n"
        "apply for this credit, file Department of Forestry (DOF) Form\n"
        "18.8 with DOF or apply online at www.dof.virginia.gov.",
    )
    authorized = fact(
        context,
        "riparian_waterway_buffer_credit_authorized_amount",
        type="money",
        label="Authorized Riparian Waterway Buffer Tax Credit",
        description="Amount of Riparian Waterway Buffer Tax Credit authorized by the Virginia Department of Forestry.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_4",
    type="money",
    mode="user_entry",
)
def riparian_waterway_buffer_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0018",
        "The credit may be carried over for\nthe succeeding 5 taxable years.",
    )
    carryover = fact(
        context,
        "riparian_waterway_buffer_credit_carryover_prior_years",
        type="money",
        label="Riparian Waterway Buffer Tax Credit carryover from prior year(s)",
        description="Unused Riparian Waterway Buffer Tax Credit carried forward from prior taxable years within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_5",
    type="money",
    mode="calculated",
    provides="riparian_waterway_buffer_credit_total_available",
)
def riparian_waterway_buffer_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_3",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_4",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_6",
    type="money",
    mode="calculated",
    provides="riparian_waterway_buffer_credit_allowable",
)
def riparian_waterway_buffer_credit_allowable(context):
    form_ev_1 = embedded(
        "Credit allowable this year: Enter the amount from Line C"
    )
    form_ev_2 = embedded(
        "or the balance of maximum credit available, whichever is less"
    )
    cap_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0018",
        "The credit may not exceed\n"
        "$17,500 or the total amount of tax, whichever is less.",
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_5",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2, cap_ev])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, cap_ev, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d,
    )
    per_taxpayer_cap = dollars(17500)
    capped_credit = line_c
    if line_c > per_taxpayer_cap:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
                "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
            },
        )
        nonresident_tax = semantic_value(
            context, "nonresident_income_tax", type="money"
        )
        nonresident_taxable_income = semantic_value(
            context, "nonresident_taxable_income", type="money"
        )
        is_form_763 = (
            nonresident_tax is not None
            or nonresident_taxable_income is not None
        )
        is_joint_or_combined = filing_status in (
            "married_filing_jointly",
            "2",
            "married_filing_combined",
        ) or (not is_form_763 and filing_status == "4")
        if is_joint_or_combined:
            both_spouses = fact(
                context,
                "riparian_waterway_buffer_credit_both_spouses_hold_credits",
                type="boolean",
                label="Both spouses hold Riparian Waterway Buffer Tax Credits on Line 17C",
                description="Whether this is a joint or combined return where both spouses separately hold Riparian Waterway Buffer Tax Credits included on Line 17C.",
            )
            if both_spouses is True:
                spouse_portion = fact(
                    context,
                    "riparian_waterway_buffer_credit_spouse_portion_of_total_available",
                    type="money",
                    label="Spouse's portion of Line 17C Riparian Waterway Buffer Tax Credit",
                    description="Spouse's portion of the total available Riparian Waterway Buffer Tax Credit reported on Line 17C.",
                )
                if spouse_portion is not None:
                    clamped_spouse = min(
                        max(dollars(0), spouse_portion), line_c
                    )
                    taxpayer_portion = max(
                        dollars(0), line_c - clamped_spouse
                    )
                    capped_credit = min(
                        taxpayer_portion, per_taxpayer_cap
                    ) + min(clamped_spouse, per_taxpayer_cap)
                else:
                    capped_credit = min(
                        line_c, per_taxpayer_cap + per_taxpayer_cap
                    )
            else:
                capped_credit = min(line_c, per_taxpayer_cap)
        else:
            capped_credit = min(line_c, per_taxpayer_cap)
    allowable = max(dollars(0), min(capped_credit, balance))
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, cap_ev, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_7",
    type="money",
    mode="calculated",
    provides="riparian_waterway_buffer_credit_carryover_to_next_year",
)
def riparian_waterway_buffer_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0018",
        "The credit may be carried over for\nthe succeeding 5 taxable years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_5",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_8",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_authorized_or_transferred_amount_spouse(context):
    form_source = embedded(
        "Credit amount authorized or the amount\n"
        "transferred to you and/or spouse in the\n"
        "current year"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Before claiming the credit, complete and file Form LPC‑1\n"
        "and/or Form LPC-2 with the Department of Taxation at\n"
        "least 90 days before filing your income tax return.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    authorized_amount = fact(
        context,
        "land_preservation_credit_authorized_or_transferred_amount_spouse",
        type="money",
        label="Spouse's authorized or transferred Land Preservation Tax Credit",
        description="Spouse's Land Preservation Tax Credit amount authorized by the Virginia Department of Taxation or transferred to your spouse in the current year.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(
        authorized_amount, evidence=[form_source, spouse_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_9",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_authorized_or_transferred_amount_taxpayer(context):
    form_source = embedded(
        "Credit amount authorized or the amount\n"
        "transferred to you and/or spouse in the\n"
        "current year"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Before claiming the credit, complete and file Form LPC‑1\n"
        "and/or Form LPC-2 with the Department of Taxation at\n"
        "least 90 days before filing your income tax return.",
    )
    authorized_amount = fact(
        context,
        "land_preservation_credit_authorized_or_transferred_amount_taxpayer",
        type="money",
        label="Your authorized or transferred Land Preservation Tax Credit",
        description="Your Land Preservation Tax Credit amount authorized by the Virginia Department of Taxation or transferred to you in the current year.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(
        authorized_amount, evidence=[form_source, you_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_10",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_carryover_prior_years_spouse(context):
    form_source = embedded("Carryover credit from prior year(s)")
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any unused\n"
        "credit not affected by the usage limits will retain the original\n"
        "carryforward periods (10 years for donations originating on\n"
        "or after January 1, 2007).",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    carryover = fact(
        context,
        "land_preservation_credit_carryover_prior_years_spouse",
        type="money",
        label="Spouse's Land Preservation Tax Credit carryover from prior year(s)",
        description="Spouse's unused Land Preservation Tax Credit carried forward from prior tax year(s) within the applicable carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_11",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_carryover_prior_years_taxpayer(context):
    form_source = embedded("Carryover credit from prior year(s)")
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any unused\n"
        "credit not affected by the usage limits will retain the original\n"
        "carryforward periods (10 years for donations originating on\n"
        "or after January 1, 2007).",
    )
    carryover = fact(
        context,
        "land_preservation_credit_carryover_prior_years_taxpayer",
        type="money",
        label="Your Land Preservation Tax Credit carryover from prior year(s)",
        description="Your unused Land Preservation Tax Credit carried forward from prior tax year(s) within the applicable carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(carryover, evidence=[form_source, you_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_12",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_total_available_spouse",
)
def land_preservation_credit_total_available_spouse(context):
    form_source = embedded("Add Lines A and B")
    spouse_source = embedded("SPOUSE")
    line_18a_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_8",
        type="money",
    )
    line_18b_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_10",
        type="money",
    )
    if line_18a_spouse is None and line_18b_spouse is None:
        return no_value(evidence=[form_source, spouse_source])
    amount_18a = (
        line_18a_spouse if line_18a_spouse is not None else dollars(0)
    )
    amount_18b = (
        line_18b_spouse if line_18b_spouse is not None else dollars(0)
    )
    return value(
        amount_18a + amount_18b, evidence=[form_source, spouse_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_13",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_total_available_taxpayer",
)
def land_preservation_credit_total_available_taxpayer(context):
    form_source = embedded("Add Lines A and B")
    you_source = embedded("YOU")
    line_18a_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_9",
        type="money",
    )
    line_18b_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_11",
        type="money",
    )
    if line_18a_you is None and line_18b_you is None:
        return no_value(evidence=[form_source, you_source])
    amount_18a = line_18a_you if line_18a_you is not None else dollars(0)
    amount_18b = line_18b_you if line_18b_you is not None else dollars(0)
    return value(amount_18a + amount_18b, evidence=[form_source, you_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_14",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_transferred_to_others_spouse(context):
    form_source = embedded(
        "Total credit transferred to others in\nthe current year"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any taxpayer holding a Land Preservation Tax Credit that\n"
        "originated on or after January 1, 2002, may transfer unused\n"
        "but otherwise allowable credit for use by another taxpayer\n"
        "on Virginia income tax returns.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    transferred = fact(
        context,
        "land_preservation_credit_transferred_to_others_spouse",
        type="money",
        label="Spouse's Land Preservation Tax Credit transferred to others",
        description="Total Land Preservation Tax Credit transferred by your spouse to other taxpayers in the current year.",
    )
    if transferred is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(
        transferred, evidence=[form_source, spouse_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_15",
    type="money",
    mode="user_entry",
)
def land_preservation_credit_transferred_to_others_taxpayer(context):
    form_source = embedded(
        "Total credit transferred to others in\nthe current year"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any taxpayer holding a Land Preservation Tax Credit that\n"
        "originated on or after January 1, 2002, may transfer unused\n"
        "but otherwise allowable credit for use by another taxpayer\n"
        "on Virginia income tax returns.",
    )
    transferred = fact(
        context,
        "land_preservation_credit_transferred_to_others_taxpayer",
        type="money",
        label="Your Land Preservation Tax Credit transferred to others",
        description="Total Land Preservation Tax Credit transferred by you to other taxpayers in the current year.",
    )
    if transferred is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(transferred, evidence=[form_source, you_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_16",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_net_available_spouse",
)
def land_preservation_credit_net_available_spouse(context):
    form_source = embedded("Subtract Line D from Line C")
    spouse_source = embedded("SPOUSE")
    line_18c_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_12",
        type="money",
    )
    if line_18c_spouse is None:
        return no_value(evidence=[form_source, spouse_source])
    line_18d_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_14",
        type="money",
        blank="zero",
    )
    net_available = max(dollars(0), line_18c_spouse - line_18d_spouse)
    return value(net_available, evidence=[form_source, spouse_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_17",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_net_available_taxpayer",
)
def land_preservation_credit_net_available_taxpayer(context):
    form_source = embedded("Subtract Line D from Line C")
    you_source = embedded("YOU")
    line_18c_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_13",
        type="money",
    )
    if line_18c_you is None:
        return no_value(evidence=[form_source, you_source])
    line_18d_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_15",
        type="money",
        blank="zero",
    )
    net_available = max(dollars(0), line_18c_you - line_18d_you)
    return value(net_available, evidence=[form_source, you_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_18",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_allowable_taxpayer",
)
def land_preservation_credit_allowable_taxpayer(context):
    form_source = embedded(
        "Your credit: Enter the amount from Line E, YOU column\n"
        "or the balance of maximum credit available, whichever is less (not to exceed\n"
        "the limitation for each taxpayer). See instructions"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "For taxable\n"
        "years beginning on and after January 1, 2024, the credit\n"
        "claim is limited to $20,000 per taxpayer per taxable year.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_18e_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_17",
        type="money",
    )
    if line_18e_you is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source, general_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d,
    )
    allowable = max(dollars(0), min(line_18e_you, balance, dollars(20000)))
    return value(
        allowable,
        evidence=[
            form_source,
            cap_source,
            general_source,
            order_source,
            trust_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_19",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_allowable_spouse",
)
def land_preservation_credit_allowable_spouse(context):
    form_source = embedded(
        "Spouse’s credit: Enter the amount from Line E, SPOUSE column\n"
        "or the balance of maximum credit available, whichever is less (not to exceed\n"
        "the limitation for each taxpayer). See instructions"
    )
    cap_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "For taxable\n"
        "years beginning on and after January 1, 2024, the credit\n"
        "claim is limited to $20,000 per taxpayer per taxable year.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    order_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "First claim any nonrefundable credits without\n"
        "carryforward provisions;",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_18e_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_16",
        type="money",
    )
    if line_18e_spouse is None:
        return no_value(evidence=[form_source, cap_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, cap_source, general_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f,
    )
    allowable = max(dollars(0), min(line_18e_spouse, balance, dollars(20000)))
    return value(
        allowable,
        evidence=[
            form_source,
            cap_source,
            general_source,
            order_source,
            trust_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_20",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_carryover_to_next_year_spouse",
)
def land_preservation_credit_carryover_to_next_year_spouse(context):
    form_source = embedded(
        "Carryover credit to next year: Line E less\n"
        "Line F and/or Line G (see instructions)"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any unused\n"
        "credit not affected by the usage limits will retain the original\n"
        "carryforward periods (10 years for donations originating on\n"
        "or after January 1, 2007).",
    )
    line_18e_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_16",
        type="money",
    )
    if line_18e_spouse is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_18e_spouse - line_18g)
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_21",
    type="money",
    mode="calculated",
    provides="land_preservation_credit_carryover_to_next_year_taxpayer",
)
def land_preservation_credit_carryover_to_next_year_taxpayer(context):
    form_source = embedded(
        "Carryover credit to next year: Line E less\n"
        "Line F and/or Line G (see instructions)"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0019",
        "Any unused\n"
        "credit not affected by the usage limits will retain the original\n"
        "carryforward periods (10 years for donations originating on\n"
        "or after January 1, 2007).",
    )
    line_18e_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_17",
        type="money",
    )
    if line_18e_you is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_18e_you - line_18f)
    return value(carryover, evidence=[form_source, you_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_22",
    type="money",
    mode="user_entry",
)
def communities_of_opportunity_credit_authorized_amount(context):
    form_ev_1 = embedded("Enter the amount of credit authorized by the")
    form_ev_2 = embedded("Department of Housing and Community Development")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0020",
        "For taxable years beginning on or after January 1, 2010, but\n"
        "before January 1, 2026, the Communities of Opportunity\n"
        "Tax Credit may be claimed by landlords who participate in\n"
        "the Housing Choice Voucher program and rent qualified\n"
        "housing units.",
    )
    authorized = fact(
        context,
        "communities_of_opportunity_credit_authorized_amount",
        type="money",
        label="Authorized Communities of Opportunity Tax Credit",
        description="Amount of Communities of Opportunity Tax Credit authorized by the Department of Housing and Community Development.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_23",
    type="money",
    mode="user_entry",
)
def communities_of_opportunity_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "communities_of_opportunity_credit_carryover_prior_years",
        type="money",
        label="Communities of Opportunity Tax Credit carryover from prior year(s)",
        description="Unused Communities of Opportunity Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_24",
    type="money",
    mode="calculated",
    provides="communities_of_opportunity_credit_total_available",
)
def communities_of_opportunity_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_22",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_23",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_25",
    type="money",
    mode="calculated",
    provides="communities_of_opportunity_credit_allowable",
)
def communities_of_opportunity_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter amount from Line C or")
    form_ev_2 = embedded(
        "the balance of maximum credit available, whichever is less"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0020",
        "Credits taken for any tax year cannot\nexceed the tax liability for that year.",
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_24",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, instr_ev, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_26",
    type="money",
    mode="calculated",
    provides="communities_of_opportunity_credit_carryover_to_next_year",
)
def communities_of_opportunity_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0020",
        "Credits not taken for the\n"
        "year for which they are allocated may be carried forward,\n"
        "but cannot be carried forward for more than 5 years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_24",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_27",
    type="money",
    mode="user_entry",
)
def green_and_alternative_energy_job_creation_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0021",
        "Credits earned in prior taxable years can be\n"
        "carried forward for 5 taxable years or until the total amount\n"
        "of the tax credit has been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "green_and_alternative_energy_job_creation_credit_carryover_prior_years",
        type="money",
        label="Green and Alternative Energy Job Creation Tax Credit carryover from prior year(s)",
        description="Unused Green and Alternative Energy Job Creation Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_28",
    type="money",
    mode="calculated",
    provides="green_and_alternative_energy_job_creation_credit_total_available",
)
def green_and_alternative_energy_job_creation_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0021",
        "The Green and Alternative Energy Job Creation Tax Credit\n"
        "expired January 1, 2025. For taxable years beginning on\n"
        "and after January 1, 2025, taxpayers will no longer be able to\n"
        "earn the credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_27",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_29",
    type="money",
    mode="calculated",
    provides="green_and_alternative_energy_job_creation_credit_allowable",
)
def green_and_alternative_energy_job_creation_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_28",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_30",
    type="money",
    mode="calculated",
    provides="green_and_alternative_energy_job_creation_credit_carryover_to_next_year",
)
def green_and_alternative_energy_job_creation_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0021",
        "Credits earned in prior taxable years can be\n"
        "carried forward for 5 taxable years or until the total amount\n"
        "of the tax credit has been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_28",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_31",
    type="money",
    mode="user_entry",
)
def farm_wineries_and_vineyards_credit_authorized_amount(context):
    form_ev_1 = embedded("Enter the total eligible credit amount authorized by")
    form_ev_2 = embedded("the Department of Taxation")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0022",
        "This credit requires certification from the Tax\n"
        "Credit Unit to be claimed on your tax return. A letter will be\n"
        "sent to certify the credit.",
    )
    authorized = fact(
        context,
        "farm_wineries_and_vineyards_credit_authorized_amount",
        type="money",
        label="Authorized Farm Wineries and Vineyards Tax Credit",
        description="Total eligible Farm Wineries and Vineyards Tax Credit amount authorized by the Department of Taxation.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_32",
    type="money",
    mode="user_entry",
)
def farm_wineries_and_vineyards_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "farm_wineries_and_vineyards_credit_carryover_prior_years",
        type="money",
        label="Farm Wineries and Vineyards Tax Credit carryover from prior year(s)",
        description="Unused Farm Wineries and Vineyards Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_33",
    type="money",
    mode="calculated",
    provides="farm_wineries_and_vineyards_credit_total_available",
)
def farm_wineries_and_vineyards_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_31",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_32",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_34",
    type="money",
    mode="calculated",
    provides="farm_wineries_and_vineyards_credit_allowable",
)
def farm_wineries_and_vineyards_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_33",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_4.field_35",
    type="money",
    mode="calculated",
    provides="farm_wineries_and_vineyards_credit_carryover_to_next_year",
)
def farm_wineries_and_vineyards_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 10-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0022",
        "Any credit amounts that\n"
        "exceed a taxpayer\u2019s liability can be carried forward for 10\n"
        "years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_33",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_5_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_5_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_3",
    type="money",
    mode="user_entry",
)
def international_trade_facility_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0023",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 10 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "international_trade_facility_credit_carryover_prior_years",
        type="money",
        label="International Trade Facility Tax Credit carryover from prior year(s)",
        description="Unused International Trade Facility Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_4",
    type="money",
    mode="calculated",
    provides="international_trade_facility_credit_total_available",
)
def international_trade_facility_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0023",
        "The International Trade Facility Tax Credit expired January\n"
        "1, 2025. For taxable years beginning on and after January\n"
        "1, 2025, taxpayers will no longer be able to earn the credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_3",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_5",
    type="money",
    mode="calculated",
    provides="international_trade_facility_credit_tax_limit",
)
def international_trade_facility_credit_tax_limit(context):
    form_ev = embedded("Enter 50% of tax owed this taxable year")
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_4",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev])
    net_tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    total_tax_760py = semantic_value(context, "total_tax", type="money")
    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
    if net_tax_760 is not None:
        tax = net_tax_760
    elif total_tax_760py is not None:
        tax = total_tax_760py
    elif tax_763 is not None:
        tax = tax_763
    else:
        return no_value(evidence=[form_ev])
    limit = max(dollars(0), round_dollars(tax * 0.50))
    return value(limit, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_6",
    type="money",
    mode="calculated",
    provides="international_trade_facility_credit_maximum",
)
def international_trade_facility_credit_maximum(context):
    form_ev_1 = embedded("Maximum International Trade Facility Tax Credit: Enter the")
    form_ev_2 = embedded("mount from Line C or Line D, whichever is less")
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_4",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_5",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    maximum = max(dollars(0), min(line_c, line_d))
    return value(maximum, evidence=[form_ev_1, form_ev_2])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_7",
    type="money",
    mode="calculated",
    provides="international_trade_facility_credit_allowable",
)
def international_trade_facility_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line E")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_6",
        type="money",
    )
    if line_e is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d,
    )
    allowable = max(dollars(0), min(line_e, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_8",
    type="money",
    mode="calculated",
    provides="international_trade_facility_credit_carryover_to_next_year",
)
def international_trade_facility_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line F")
    form_ev_2 = embedded("(applicable only within 10-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0023",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 10 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_4",
        type="money",
    )
    line_f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
    )
    if line_c is None or line_f is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_f)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_9",
    type="money",
    mode="user_entry",
)
def port_volume_increase_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0024",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 5 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "port_volume_increase_credit_carryover_prior_years",
        type="money",
        label="Port Volume Increase Tax Credit carryover from prior year(s)",
        description="Unused Port Volume Increase Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_10",
    type="money",
    mode="calculated",
    provides="port_volume_increase_credit_total_available",
)
def port_volume_increase_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0024",
        "The Port Volume Increase Tax Credit expired January 1,\n"
        "2025. For taxable years beginning on and after January 1,\n"
        "2025, taxpayers will no longer be able to earn the credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_9",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_11",
    type="money",
    mode="calculated",
    provides="port_volume_increase_credit_net_available",
)
def port_volume_increase_credit_net_available(context):
    form_ev_1 = embedded("Line C less Line D")
    form_ev_2 = embedded("D RESERVED FOR FUTURE USE")
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_10",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    net_available = max(dollars(0), line_c - dollars(0))
    return value(net_available, evidence=[form_ev_1, form_ev_2])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_12",
    type="money",
    mode="calculated",
    provides="port_volume_increase_credit_allowable",
)
def port_volume_increase_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line E")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_11",
        type="money",
    )
    if line_e is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f,
    )
    allowable = max(dollars(0), min(line_e, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_13",
    type="money",
    mode="calculated",
    provides="port_volume_increase_credit_carryover_to_next_year",
)
def port_volume_increase_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line E less Line F")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0024",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 5 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    line_e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_11",
        type="money",
    )
    line_f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
    )
    if line_e is None or line_f is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_e - line_f)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_14",
    type="money",
    mode="user_entry",
)
def barge_and_rail_usage_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0025",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 5 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "barge_and_rail_usage_credit_carryover_prior_years",
        type="money",
        label="Barge and Rail Usage Tax Credit carryover from prior year(s)",
        description="Unused Barge and Rail Usage Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_15",
    type="money",
    mode="calculated",
    provides="barge_and_rail_usage_credit_total_available",
)
def barge_and_rail_usage_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0025",
        "The Barge and Rail Usage Tax Credit expired January 1,\n"
        "2025. For taxable years beginning on and after January 1,\n"
        "2025, taxpayers will no longer be able to earn the credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_14",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_16",
    type="money",
    mode="calculated",
    provides="barge_and_rail_usage_credit_allowable",
)
def barge_and_rail_usage_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_15",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_17",
    type="money",
    mode="calculated",
    provides="barge_and_rail_usage_credit_carryover_to_next_year",
)
def barge_and_rail_usage_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0025",
        "Credits earned in prior taxable years can be carried forward\n"
        "for 5 taxable years or until the total amount of the tax credit\n"
        "has been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_15",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_18",
    type="money",
    mode="user_entry",
)
def education_improvement_scholarships_credit_authorized_amount(context):
    form_ev_1 = embedded("Enter the total eligible credit amount authorized by")
    form_ev_2 = embedded("the Department of Education")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0026",
        "The credit is equal to 65% of the monetary or marketable\n"
        "securities donation made to the scholarship foundation.",
    )
    authorized = fact(
        context,
        "education_improvement_scholarships_credit_authorized_amount",
        type="money",
        label="Authorized Education Improvement Scholarships Tax Credit",
        description="Total eligible Education Improvement Scholarships Tax Credit amount authorized by the Department of Education.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_19",
    type="money",
    mode="user_entry",
)
def education_improvement_scholarships_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "education_improvement_scholarships_credit_carryover_prior_years",
        type="money",
        label="Education Improvement Scholarships Tax Credit carryover from prior year(s)",
        description="Unused Education Improvement Scholarships Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_20",
    type="money",
    mode="calculated",
    provides="education_improvement_scholarships_credit_total_available",
)
def education_improvement_scholarships_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_18",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_19",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_21",
    type="money",
    mode="calculated",
    provides="education_improvement_scholarships_credit_allowable",
)
def education_improvement_scholarships_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded(
        "or the balance of maximum credit available, whichever is less.....................................................26D"
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_20",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(allowable, evidence=[form_ev_1, form_ev_2, general_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_5.field_22",
    type="money",
    mode="calculated",
    provides="education_improvement_scholarships_credit_carryover_to_next_year",
)
def education_improvement_scholarships_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded(
        "(applicable only within 5-year carryover period)............................................E___________________"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0026",
        "Any unused tax credits may be carried over for the next\n"
        "5 succeeding taxable years or until the total amount of\n"
        "credit has been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_20",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_6_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_6_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_3",
    type="money",
    mode="user_entry",
)
def major_research_and_development_expenses_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0027",
        "Credits earned in prior taxable years can be carried\n"
        "forward for 10 taxable years or until the total amount of the\n"
        "tax credit has been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "major_research_and_development_expenses_credit_carryover_prior_years",
        type="money",
        label="Major Research and Development Expenses Tax Credit carryover from prior year(s)",
        description="Unused Major Research and Development Expenses Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_4",
    type="money",
    mode="calculated",
    provides="major_research_and_development_expenses_credit_total_available",
)
def major_research_and_development_expenses_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0027",
        "The Major Research and Development Tax Credit expired\n"
        "January 1, 2025. For taxable years beginning on and after\n"
        "January 1, 2025, taxpayers will no longer be able to earn the\n"
        "credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_3",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_5",
    type="money",
    mode="calculated",
    provides="major_research_and_development_expenses_credit_allowable",
)
def major_research_and_development_expenses_credit_allowable(context):
    form_ev_1 = embedded(
        "Credit allowable this year: Enter the amount from Line C or the balance"
    )
    form_ev_2 = embedded(
        "of maximum credit available, whichever is less. This amount cannot be"
    )
    form_ev_3 = embedded(
        "more than 75% of the tax on your return........................................................................................27D"
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_4",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3, general_ev])
    net_tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    total_tax_760py = semantic_value(context, "total_tax", type="money")
    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
    if net_tax_760 is not None:
        tax = net_tax_760
    elif total_tax_760py is not None:
        tax = total_tax_760py
    elif tax_763 is not None:
        tax = tax_763
    else:
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3])
    tax_limit = max(dollars(0), round_dollars(tax * 0.75))
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d,
    )
    allowable = max(dollars(0), min(line_c, balance, tax_limit))
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, form_ev_3, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_6",
    type="money",
    mode="calculated",
    provides="major_research_and_development_expenses_credit_carryover_to_next_year",
)
def major_research_and_development_expenses_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded(
        "(applicable only within 10-year carryover period)..........................................E___________________"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0027",
        "Credits earned in prior taxable years can be carried\n"
        "forward for 10 taxable years or until the total amount of the\n"
        "tax credit has been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_4",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_7",
    type="money",
    mode="user_entry",
)
def food_donation_credit_authorized_amount(context):
    form_ev = embedded(
        "Enter the total eligible credit amount authorized by\n"
        "the Department of Taxation"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0028",
        "This credit requires certification from the Tax Credit Unit to\n"
        "be claimed on your tax return. A letter will be sent to certify\n"
        "the credit.",
    )
    authorized = fact(
        context,
        "food_donation_credit_authorized_amount",
        type="money",
        label="Authorized Food Donation Tax Credit",
        description="Total eligible Food Donation Tax Credit amount authorized by the Virginia Department of Taxation.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(authorized, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_8",
    type="money",
    mode="user_entry",
)
def food_donation_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0028",
        "Any unused credit amount can be carried\nforward for 5 years.",
    )
    carryover = fact(
        context,
        "food_donation_credit_carryover_prior_years",
        type="money",
        label="Food Donation Tax Credit carryover from prior year(s)",
        description="Unused Food Donation Tax Credit carried forward from prior taxable years within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_9",
    type="money",
    mode="calculated",
    provides="food_donation_credit_total_available",
)
def food_donation_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_7",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_8",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_10",
    type="money",
    mode="calculated",
    provides="food_donation_credit_allowable",
)
def food_donation_credit_allowable(context):
    form_ev = embedded(
        "Credit allowable this year: Enter the amount from Line C\n"
        "or the balance of maximum credit available, whichever is less"
    )
    cap_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0028",
        "No\n"
        "taxpayer is permitted to claim more than $10,000 in credits\n"
        "for a taxable year.",
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_9",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev, cap_ev])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev, cap_ev, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d,
    )
    per_taxpayer_cap = dollars(10000)
    capped_credit = line_c
    if line_c > per_taxpayer_cap:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
                "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
            },
        )
        nonresident_tax = semantic_value(
            context, "nonresident_income_tax", type="money"
        )
        nonresident_taxable_income = semantic_value(
            context, "nonresident_taxable_income", type="money"
        )
        is_form_763 = (
            nonresident_tax is not None
            or nonresident_taxable_income is not None
        )
        is_joint_or_combined = filing_status in (
            "married_filing_jointly",
            "2",
            "married_filing_combined",
        ) or (not is_form_763 and filing_status == "4")
        if is_joint_or_combined:
            both_spouses = fact(
                context,
                "food_donation_credit_joint_both_spouses_hold_credits",
                type="boolean",
                label="Both spouses hold Food Donation Tax Credits on Line 28C",
                description="Whether this is a joint or combined return where both spouses separately hold Food Donation Tax Credits included on Line 28C.",
            )
            if both_spouses is True:
                spouse_portion = fact(
                    context,
                    "food_donation_credit_spouse_portion_line_28c",
                    type="money",
                    label="Spouse's portion of Line 28C Food Donation Tax Credit",
                    description="Spouse's portion of the total available Food Donation Tax Credit reported on Line 28C.",
                )
                if spouse_portion is not None:
                    clamped_spouse = min(
                        max(dollars(0), spouse_portion), line_c
                    )
                    taxpayer_portion = max(
                        dollars(0), line_c - clamped_spouse
                    )
                    capped_credit = min(
                        taxpayer_portion, per_taxpayer_cap
                    ) + min(clamped_spouse, per_taxpayer_cap)
                else:
                    capped_credit = min(
                        line_c, per_taxpayer_cap + per_taxpayer_cap
                    )
            else:
                capped_credit = min(line_c, per_taxpayer_cap)
        else:
            capped_credit = min(line_c, per_taxpayer_cap)
    allowable = max(dollars(0), min(capped_credit, balance))
    return value(
        allowable,
        evidence=[form_ev, cap_ev, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_11",
    type="money",
    mode="calculated",
    provides="food_donation_credit_carryover_to_next_year",
)
def food_donation_credit_carryover_to_next_year(context):
    form_ev = embedded(
        "Carryover credit to next year: Line C less Line D\n"
        "(applicable only within 5-year carryover period)"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0028",
        "Any unused credit amount can be carried\nforward for 5 years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_9",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_12",
    type="money",
    mode="user_entry",
)
def worker_training_credit_authorized_amount(context):
    form_ev_1 = embedded("Enter the total eligible credit amount authorized by")
    form_ev_2 = embedded("the Department of Taxation")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0029",
        "Before claiming the credit on their income tax return,\n"
        "employers and businesses must apply for certification of\n"
        "the amount of allowable credit using Form WTC, Worker\n"
        "Training Tax Credit Application, by April 1 of the year\n"
        "following the year in which the training expenses were paid\n"
        "or incurred.",
    )
    authorized = fact(
        context,
        "worker_training_credit_authorized_amount",
        type="money",
        label="Authorized Worker Training Tax Credit",
        description="Total eligible Worker Training Tax Credit amount authorized by the Department of Taxation.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_13",
    type="money",
    mode="user_entry",
)
def worker_training_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "worker_training_credit_carryover_prior_years",
        type="money",
        label="Worker Training Tax Credit carryover from prior year(s)",
        description="Unused Worker Training Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_14",
    type="money",
    mode="calculated",
    provides="worker_training_credit_total_available",
)
def worker_training_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_12",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_13",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_15",
    type="money",
    mode="calculated",
    provides="worker_training_credit_allowable",
)
def worker_training_credit_allowable(context):
    form_ev = embedded("Credit allowable this year: Enter the amount from Line C")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0029",
        "This credit is nonrefundable\n"
        "but excess credit may be carried over for up to the next\n"
        "3 taxable years.",
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_14",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d
        - line_28d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(
        allowable,
        evidence=[form_ev, instr_ev, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_16",
    type="money",
    mode="calculated",
    provides="worker_training_credit_carryover_to_next_year",
)
def worker_training_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 3-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0029",
        "This credit is nonrefundable\n"
        "but excess credit may be carried over for up to the next\n"
        "3 taxable years.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_14",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_17",
    type="money",
    mode="user_entry",
)
def virginia_housing_opportunity_credit_authorized_amount(context):
    form_ev_1 = embedded("Enter the total eligible credit amount authorized by")
    form_ev_2 = embedded("the Virginia Housing Development Authority")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0030",
        "Effective for taxable years beginning on and after January 1,\n"
        "2021, but before January 1, 2031, a housing opportunity tax\n"
        "credit (HOTC) is available for certain low-income building\n"
        "projects in an amount up to the amount of federal low-\n"
        "income housing tax credit (LIHTC) allocated or allowed by\n"
        "the Virginia Housing Development Authority (VHDA).",
    )
    authorized = fact(
        context,
        "virginia_housing_opportunity_credit_authorized_amount",
        type="money",
        label="Authorized Virginia Housing Opportunity Tax Credit",
        description="Total eligible Virginia Housing Opportunity Tax Credit amount authorized by the Virginia Housing Development Authority.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    return value(authorized, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_18",
    type="money",
    mode="user_entry",
)
def virginia_housing_opportunity_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    carryover = fact(
        context,
        "virginia_housing_opportunity_credit_carryover_prior_years",
        type="money",
        label="Virginia Housing Opportunity Tax Credit carryover from prior year(s)",
        description="Unused Virginia Housing Opportunity Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev])
    return value(carryover, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_19",
    type="money",
    mode="calculated",
    provides="virginia_housing_opportunity_credit_total_available",
)
def virginia_housing_opportunity_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    line_a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_17",
        type="money",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_18",
        type="money",
    )
    if line_a is None and line_b is None:
        return no_value(evidence=[form_ev])
    total = (line_a if line_a is not None else dollars(0)) + (
        line_b if line_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_20",
    type="money",
    mode="calculated",
    provides="virginia_housing_opportunity_credit_allowable",
)
def virginia_housing_opportunity_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded("or the balance of maximum credit available, whichever is less")
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_19",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_30d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d
        - line_28d
        - line_30d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_21",
    type="money",
    mode="calculated",
    provides="virginia_housing_opportunity_credit_carryover_to_next_year",
)
def virginia_housing_opportunity_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_19",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_20",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_22",
    type="money",
    mode="user_entry",
)
def hardwood_initiative_credit_carryover_prior_years(context):
    form_ev = embedded("Carryover credit from prior year(s)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0031",
        "Credits\n"
        "earned in prior taxable years can be carried forward for 5\n"
        "taxable years or until the total amount of the tax credit has\n"
        "been taken, whichever is sooner.",
    )
    carryover = fact(
        context,
        "hardwood_initiative_credit_carryover_prior_years",
        type="money",
        label="Hardwood Initiative Tax Credit carryover from prior year(s)",
        description="Unused Hardwood Initiative Tax Credit carried over from prior taxable years.",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_23",
    type="money",
    mode="calculated",
    provides="hardwood_initiative_credit_total_available",
)
def hardwood_initiative_credit_total_available(context):
    form_ev = embedded("Add Lines A and B")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0031",
        "The Hardwood Initiative Tax Credit expired January 1, 2025.\n"
        "For taxable years beginning on and after January 1, 2025,\n"
        "taxpayers will no longer be able to earn the credit.",
    )
    line_b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_22",
        type="money",
    )
    if line_b is None:
        return no_value(evidence=[form_ev, instr_ev])
    total = dollars(0) + line_b
    return value(total, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_24",
    type="money",
    mode="calculated",
    provides="hardwood_initiative_credit_allowable",
)
def hardwood_initiative_credit_allowable(context):
    form_ev_1 = embedded("Credit allowable this year: Enter the amount from Line C")
    form_ev_2 = embedded(
        "or the balance of maximum credit available, whichever is less ................................................... 32D"
    )
    general_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_23",
        type="money",
    )
    if line_c is None:
        return no_value(evidence=[form_ev_1, form_ev_2])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_ev_1, form_ev_2, general_ev])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code section 58.1-370.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_30d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
        blank="zero",
    )
    line_31d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_20",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d
        - line_28d
        - line_30d
        - line_31d,
    )
    allowable = max(dollars(0), min(line_c, balance))
    return value(
        allowable,
        evidence=[form_ev_1, form_ev_2, general_ev, trust_ev],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_6.field_25",
    type="money",
    mode="calculated",
    provides="hardwood_initiative_credit_carryover_to_next_year",
)
def hardwood_initiative_credit_carryover_to_next_year(context):
    form_ev_1 = embedded("Carryover credit to next year: Line C less Line D")
    form_ev_2 = embedded("(applicable only within 5-year carryover period)")
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0031",
        "Credits\n"
        "earned in prior taxable years can be carried forward for 5\n"
        "taxable years or until the total amount of the tax credit has\n"
        "been taken, whichever is sooner.",
    )
    line_c = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_23",
        type="money",
    )
    line_d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_24",
        type="money",
    )
    if line_c is None or line_d is None:
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    carryover = max(dollars(0), line_c - line_d)
    return value(carryover, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_7(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    source = embedded("Name(s) as shown on Virginia return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_7_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_3",
    type="money",
    mode="user_entry",
)
def firearm_safety_device_credit_authorized_amount_spouse(context):
    form_source = embedded(
        "Credit amount authorized by the Department\n"
        "of Taxation, not exceeding $300 per individual\n"
        "per tax year"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "For taxable years beginning on and after January 1, 2023,\n"
        "but before January 1, 2028, a nonrefundable individual\n"
        "income tax credit is available for up to $300 for the cost\n"
        "incurred for the purchase of one or more firearm safety\n"
        "device(s). Only one credit is allowed per taxable year.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    authorized_amount = fact(
        context,
        "firearm_safety_device_credit_authorized_amount_spouse",
        type="money",
        label="Spouse's authorized Firearm Safety Device Tax Credit",
        description="Spouse's Firearm Safety Device Tax Credit amount authorized by the Virginia Department of Taxation on Form FSD, not exceeding $300 per individual per tax year.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    capped_amount = max(dollars(0), min(authorized_amount, dollars(300)))
    return value(
        capped_amount, evidence=[form_source, spouse_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_4",
    type="money",
    mode="user_entry",
)
def firearm_safety_device_credit_authorized_amount_taxpayer(context):
    form_source = embedded(
        "Credit amount authorized by the Department\n"
        "of Taxation, not exceeding $300 per individual\n"
        "per tax year"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "For taxable years beginning on and after January 1, 2023,\n"
        "but before January 1, 2028, a nonrefundable individual\n"
        "income tax credit is available for up to $300 for the cost\n"
        "incurred for the purchase of one or more firearm safety\n"
        "device(s). Only one credit is allowed per taxable year.",
    )
    authorized_amount = fact(
        context,
        "firearm_safety_device_credit_authorized_amount_taxpayer",
        type="money",
        label="Your authorized Firearm Safety Device Tax Credit",
        description="Your Firearm Safety Device Tax Credit amount authorized by the Virginia Department of Taxation on Form FSD, not exceeding $300 per individual per tax year.",
    )
    if authorized_amount is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    capped_amount = max(dollars(0), min(authorized_amount, dollars(300)))
    return value(
        capped_amount, evidence=[form_source, you_source, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_5",
    type="money",
    mode="user_entry",
)
def firearm_safety_device_credit_carryover_prior_years_spouse(context):
    form_source = embedded("Carryover credit from prior year(s)")
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "Any amount exceeding the taxpayer’s liability in the taxable\n"
        "year in which the transaction occurred may be carried over\n"
        "for credit against liability in the next 5 taxable years or until\n"
        "the total amount of the tax credit has been taken, whichever\n"
        "is sooner.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Filing status claimed on your Virginia income tax return.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, Spouse Has No Income from Any Source (Form 763 Filing Status 4)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    is_form_763 = (
        nonresident_tax is not None
        or nonresident_taxable_income is not None
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "2",
        "married_filing_combined",
    ) or (not is_form_763 and filing_status == "4")
    if not is_joint_or_combined:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    carryover = fact(
        context,
        "firearm_safety_device_credit_carryover_prior_years_spouse",
        type="money",
        label="Spouse's Firearm Safety Device Tax Credit carryover from prior year(s)",
        description="Spouse's unused Firearm Safety Device Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_6",
    type="money",
    mode="user_entry",
)
def firearm_safety_device_credit_carryover_prior_years_taxpayer(context):
    form_source = embedded("Carryover credit from prior year(s)")
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "Any amount exceeding the taxpayer’s liability in the taxable\n"
        "year in which the transaction occurred may be carried over\n"
        "for credit against liability in the next 5 taxable years or until\n"
        "the total amount of the tax credit has been taken, whichever\n"
        "is sooner.",
    )
    carryover = fact(
        context,
        "firearm_safety_device_credit_carryover_prior_years_taxpayer",
        type="money",
        label="Your Firearm Safety Device Tax Credit carryover from prior year(s)",
        description="Your unused Firearm Safety Device Tax Credit carried forward from prior tax year(s) within the 5-year carryover period.",
    )
    if carryover is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    return value(carryover, evidence=[form_source, you_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_7",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_total_available_spouse",
)
def firearm_safety_device_credit_total_available_spouse(context):
    form_source = embedded("Add Lines A and B")
    spouse_source = embedded("SPOUSE")
    line_33a_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_3",
        type="money",
    )
    line_33b_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_5",
        type="money",
    )
    if line_33a_spouse is None and line_33b_spouse is None:
        return no_value(evidence=[form_source, spouse_source])
    amount_33a = (
        line_33a_spouse if line_33a_spouse is not None else dollars(0)
    )
    amount_33b = (
        line_33b_spouse if line_33b_spouse is not None else dollars(0)
    )
    return value(
        amount_33a + amount_33b, evidence=[form_source, spouse_source]
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_8",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_total_available_taxpayer",
)
def firearm_safety_device_credit_total_available_taxpayer(context):
    form_source = embedded("Add Lines A and B")
    you_source = embedded("YOU")
    line_33a_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_4",
        type="money",
    )
    line_33b_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_6",
        type="money",
    )
    if line_33a_you is None and line_33b_you is None:
        return no_value(evidence=[form_source, you_source])
    amount_33a = line_33a_you if line_33a_you is not None else dollars(0)
    amount_33b = line_33b_you if line_33b_you is not None else dollars(0)
    return value(amount_33a + amount_33b, evidence=[form_source, you_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_9",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_allowable_taxpayer",
)
def firearm_safety_device_credit_allowable_taxpayer(context):
    form_source = embedded(
        "Credit(s) allowable this year:\n"
        "Your credit: Enter the amount from Line C, YOU column or the\n"
        "balance of maximum credit available, whichever is less"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "The amount of credit claimed in any single taxable year\n"
        "cannot exceed the individual’s liability for that taxable year.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_33c_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_8",
        type="money",
    )
    if line_33c_you is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, general_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_30d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
        blank="zero",
    )
    line_31d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_20",
        type="money",
        blank="zero",
    )
    line_32d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_24",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d
        - line_28d
        - line_30d
        - line_31d
        - line_32d,
    )
    allowable = max(dollars(0), min(line_33c_you, balance))
    return value(
        allowable,
        evidence=[form_source, instr_source, general_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_10",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_allowable_spouse",
)
def firearm_safety_device_credit_allowable_spouse(context):
    form_source = embedded(
        "Spouse’s credit: Enter the amount from Line C, SPOUSE column or the\n"
        "balance of maximum credit available, whichever is less"
    )
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "The amount of credit claimed in any single taxable year\n"
        "cannot exceed the individual’s liability for that taxable year.",
    )
    general_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0002",
        "As a general rule, the\n"
        "maximum nonrefundable credit available is the amount on\n"
        "Schedule CR, Section 1, Part 1, Line 1A, reduced by the\n"
        "other credits claimed, regardless of the order on Schedule\n"
        "CR.",
    )
    trust_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A.",
    )
    line_33c_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_7",
        type="money",
    )
    if line_33c_spouse is None:
        return no_value(evidence=[form_source])
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is None:
        return no_value(evidence=[form_source, general_source])
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit amount claimed under Va. Code § 58.1-370, if any.",
    )
    trust_amount = (
        max(dollars(0), trust_credit)
        if trust_credit is not None
        else dollars(0)
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_30d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
        blank="zero",
    )
    line_31d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_20",
        type="money",
        blank="zero",
    )
    line_32d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_24",
        type="money",
        blank="zero",
    )
    line_33d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_9",
        type="money",
        blank="zero",
    )
    balance = max(
        dollars(0),
        max_credit
        - trust_amount
        - line_2a
        - line_3d
        - line_4f
        - line_5d
        - line_6d
        - line_7g
        - line_8d
        - line_9g
        - line_10e
        - line_11d
        - line_11e
        - line_13b
        - line_15f
        - line_16d
        - line_17d
        - line_18f
        - line_18g
        - line_19d
        - line_20d
        - line_21d
        - line_22f
        - line_23f
        - line_24d
        - line_26d
        - line_27d
        - line_28d
        - line_30d
        - line_31d
        - line_32d
        - line_33d,
    )
    allowable = max(dollars(0), min(line_33c_spouse, balance))
    return value(
        allowable,
        evidence=[form_source, instr_source, general_source, trust_source],
    )


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_11",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_carryover_to_next_year_spouse",
)
def firearm_safety_device_credit_carryover_to_next_year_spouse(context):
    form_source = embedded(
        "Carryover credit to next year:\n"
        "Line C less Line D and/or Line E (applicable\n"
        "only within 5-year carryover period)"
    )
    spouse_source = embedded("SPOUSE")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "Any amount exceeding the taxpayer’s liability in the taxable\n"
        "year in which the transaction occurred may be carried over\n"
        "for credit against liability in the next 5 taxable years or until\n"
        "the total amount of the tax credit has been taken, whichever\n"
        "is sooner.",
    )
    line_33c_spouse = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_7",
        type="money",
    )
    if line_33c_spouse is None:
        return no_value(evidence=[form_source, spouse_source, instr_source])
    line_33e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_10",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_33c_spouse - line_33e)
    return value(carryover, evidence=[form_source, spouse_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_12",
    type="money",
    mode="calculated",
    provides="firearm_safety_device_credit_carryover_to_next_year_taxpayer",
)
def firearm_safety_device_credit_carryover_to_next_year_taxpayer(context):
    form_source = embedded(
        "Carryover credit to next year:\n"
        "Line C less Line D and/or Line E (applicable\n"
        "only within 5-year carryover period)"
    )
    you_source = embedded("YOU")
    instr_source = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0032",
        "Any amount exceeding the taxpayer’s liability in the taxable\n"
        "year in which the transaction occurred may be carried over\n"
        "for credit against liability in the next 5 taxable years or until\n"
        "the total amount of the tax credit has been taken, whichever\n"
        "is sooner.",
    )
    line_33c_you = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_8",
        type="money",
    )
    if line_33c_you is None:
        return no_value(evidence=[form_source, you_source, instr_source])
    line_33d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_9",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_33c_you - line_33d)
    return value(carryover, evidence=[form_source, you_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_13",
    type="money",
    mode="calculated",
    provides="total_nonrefundable_credits",
)
def total_nonrefundable_credits(context):
    form_ev = embedded(
        "Add Lines 2A, 3D, 4F, 5D, 6D, 7G, 8D, 9G, 10E, 11D, 11E, 13B, 15F, 16D, 17D, 18F,\n"
        "18G, 19D, 20D, 21D, 22F, 23F, 24D, 26D, 27D, 28D, 30D, 31D, 32D, 33D and 33E\n"
        "(if you claimed more than the maximum allowed nonrefundable credits,\n"
        "see instructions)"
    )
    max_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0003",
        "The total nonrefundable credits claimed on Schedule CR\n"
        "may not exceed the amount of tax shown on your return less\n"
        "the total amount reported for the spouse tax adjustment,\n"
        "credit for tax paid to another state, and credit for low-income\n"
        "individuals or the nonrefundable Virginia Earned Income\n"
        "Credit that may be claimed on Form 760PY or Form 763.",
    )
    trust_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0004",
        "If you are claiming other\n"
        "credits on Schedule CR, add the amount of this credit to\n"
        "the total on Schedule CR, Section 2, Line 1A. A schedule\n"
        "showing the credit computation must be enclosed with\n"
        "your return.",
    )
    trust_credit = fact(
        context,
        "trust_beneficiary_accumulation_distribution_credit_amount",
        type="money",
        label="Trust Beneficiary Accumulation Distribution Tax Credit",
        description="Trust Beneficiary Accumulation Distribution Tax Credit claimed under Va. Code § 58.1-370, if any.",
    )
    if trust_credit is not None:
        trust_amount = max(dollars(0), trust_credit)
    else:
        trust_amount = dollars(0)
    if trust_amount > dollars(0):
        supporting(
            context,
            "trust_beneficiary_accumulation_distribution_credit_schedule",
            type="text",
            label="Schedule showing Trust Beneficiary Accumulation Distribution Tax Credit computation",
            evidence=[trust_ev],
        )
        require(
            context,
            "trust_beneficiary_accumulation_distribution_credit_schedule",
            evidence=[trust_ev],
        )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_4f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_8d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_9g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_11d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_11e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_15f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_20",
        type="money",
        blank="zero",
    )
    line_16d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_18f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_20d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_21d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_4.field_34",
        type="money",
        blank="zero",
    )
    line_22f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_23f = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_24d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_26d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_27d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_5",
        type="money",
        blank="zero",
    )
    line_28d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_10",
        type="money",
        blank="zero",
    )
    line_30d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_15",
        type="money",
        blank="zero",
    )
    line_31d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_20",
        type="money",
        blank="zero",
    )
    line_32d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_6.field_24",
        type="money",
        blank="zero",
    )
    line_33d = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_9",
        type="money",
        blank="zero",
    )
    line_33e = field(
        context,
        "va.source_documents.2025_schedule_cr.page_7.field_10",
        type="money",
        blank="zero",
    )
    raw_total = (
        trust_amount
        + line_2a
        + line_3d
        + line_4f
        + line_5d
        + line_6d
        + line_7g
        + line_8d
        + line_9g
        + line_10e
        + line_11d
        + line_11e
        + line_13b
        + line_15f
        + line_16d
        + line_17d
        + line_18f
        + line_18g
        + line_19d
        + line_20d
        + line_21d
        + line_22f
        + line_23f
        + line_24d
        + line_26d
        + line_27d
        + line_28d
        + line_30d
        + line_31d
        + line_32d
        + line_33d
        + line_33e
    )
    max_credit = field(
        context,
        "va.source_documents.2025_schedule_cr.page_1.field_3",
        type="money",
    )
    if max_credit is not None:
        total = max(dollars(0), min(raw_total, max(dollars(0), max_credit)))
    else:
        total = max(dollars(0), raw_total)
    return value(total, evidence=[form_ev, max_ev, trust_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_14",
    type="money",
    mode="user_entry",
)
def motion_picture_production_credit_authorized_amount(context):
    form_ev = embedded(
        "Enter amount of credit authorized by the Virginia Film Office\n"
        "within the Virginia Tourism Authority"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0033",
        "A taxpayer may only claim this credit after receiving\n"
        "the certification letter from the Virginia Film Office within the\n"
        "Virginia Tourism Authority.",
    )
    authorized = fact(
        context,
        "motion_picture_production_credit_authorized_amount",
        type="money",
        label="Authorized Motion Picture Production Tax Credit",
        description="Motion Picture Production Tax Credit amount authorized by the Virginia Film Office within the Virginia Tourism Authority.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(authorized, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_7.field_15",
    type="money",
    mode="user_entry",
)
def agricultural_best_management_practices_credit_allowable(context):
    form_ev = embedded(
        "Total Credit allowable this year: (not to exceed $75,000)"
    )
    instr_ev = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0034",
        "The maximum aggregate credit per taxpayer per taxable\n"
        "year is $75,000.",
    )
    authorized = fact(
        context,
        "agricultural_best_management_practices_credit_allowable",
        type="money",
        label="Authorized Agricultural Best Management Practices Tax Credit",
        description="Agricultural Best Management Practices (BMP) Tax Credit amount authorized by the Department of Taxation on Form ABM, not to exceed $75,000.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev, instr_ev])
    allowable = max(dollars(0), min(authorized, dollars(75000)))
    return value(allowable, evidence=[form_ev, instr_ev])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_1",
    type="text",
    mode="copied",
)
def schedule_cr_page_8_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_2",
    type="text",
    mode="copied",
)
def schedule_cr_page_8_primary_ssn(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    source = embedded("Social Security Number")
    if py_total_tax is not None or py_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your Social Security Number",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
        )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_3",
    type="money",
    mode="user_entry",
)
def conservation_tillage_and_precision_agriculture_equipment_credit_allowable(context):
    amount = fact(
        context,
        "conservation_tillage_and_precision_agriculture_equipment_credit_allowable",
        type="money",
        label="Conservation tillage and precision agriculture equipment credit authorized",
        description="Credit amount certified by the Department of Taxation Tax Credit Unit (Form AEC letter).",
    )
    source = embedded("(not to exceed $17,500)......................................................................................................................5A")
    source_inst = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0035",
        "The credit amount cannot exceed\n$17,500 in the year of purchase.",
    )
    if amount is None:
        return no_value(evidence=[source, source_inst])
    return value(min(amount, dollars(17500)), evidence=[source, source_inst])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_4",
    type="money",
    mode="user_entry",
)
def pass_through_entity_elective_tax_payment_credit_allowable(context):
    amount = fact(
        context,
        "pass_through_entity_elective_tax_payment_credit_allowable",
        type="money",
        label="Pass-through entity elective tax payment credit",
        description="Your share of PTET credit as reported on Form 502 Schedule VK-1 from the pass-through entity.",
    )
    source = embedded("Credit allowable this year: enter credit amount from Form 502 Schedule VK-1..........................6A")
    source_inst = instruction(
        "va.source_documents.2025_schedule_cr_instructions.section_0036",
        "The PTE must report the amount of PTET\non the Form 502 Schedule VK-1 and the owners may claim\ntheir share of PTET credit on Schedule CR.",
    )
    if amount is None:
        return no_value(evidence=[source, source_inst])
    return value(amount, evidence=[source, source_inst])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_5",
    type="money",
    mode="calculated",
    provides="total_refundable_credits",
)
def total_refundable_credits(context):
    source = embedded("Add Section 3, Line 2A, Line 3A, Line 5A and Line 6A.................................................................... 1A")
    line_2a = field(context, "va.source_documents.2025_schedule_cr.page_7.field_14", type="money", blank="zero")
    line_3a = field(context, "va.source_documents.2025_schedule_cr.page_7.field_15", type="money", blank="zero")
    line_5a = field(context, "va.source_documents.2025_schedule_cr.page_8.field_3", type="money", blank="zero")
    line_6a = field(context, "va.source_documents.2025_schedule_cr.page_8.field_4", type="money", blank="zero")
    total = line_2a + line_3a + line_5a + line_6a
    return value(total, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_cr.page_8.field_6",
    type="money",
    mode="calculated",
    provides="total_current_year_credits",
)
def total_current_year_credits(context):
    source_1 = embedded("Total credits allowable this year. Enter the total of Section 2, Line 1A")
    source_2 = embedded("and Section 4, Part 1 - Line 1A here and on Line 25 of Form 760, Line 25 of")
    nonrefundable = field(context, "va.source_documents.2025_schedule_cr.page_7.field_13", type="money", blank="zero")
    refundable = field(context, "va.source_documents.2025_schedule_cr.page_8.field_5", type="money", blank="zero")
    return value(nonrefundable + refundable, evidence=[source_1, source_2])
