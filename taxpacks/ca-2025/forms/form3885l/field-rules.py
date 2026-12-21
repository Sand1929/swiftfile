@field_rule(target="ca.source_documents.2025_3885l.page_1.field_1", type="text", mode="user_entry")
def name_as_shown_on_return(context):
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Name as shown on return",
        description="Limited liability company name as shown on Form 568.",
    )
    return value(name, evidence=[embedded("Name as shown on return")])


@field_rule(target="ca.source_documents.2025_3885l.page_1.field_2", type="text", mode="user_entry")
def california_sos_file_number(context):
    sos_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="12-digit California Secretary of State (SOS) file number.",
    )
    return value(
        sos_number,
        evidence=[embedded("California Secretary of State (SOS) file number")],
    )


@field_rule(target="ca.source_documents.2025_3885l.page_1.field_3", type="text", mode="user_entry")
def federal_employer_identification_number(context):
    employer_id = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="9-digit Federal Employer Identification Number (FEIN).",
    )
    return value(employer_id, evidence=[embedded("FEIN")])

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_4",
    type="text",
    mode="user_entry",
)
def property_description_asset_1(context):
    desc = fact(
        context,
        "property_description.asset_1",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_5",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_1(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_1",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_6",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_1(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_1",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_7",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_1(context):
    method = fact(
        context,
        "depreciation_method.asset_1",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_8",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_1(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_1",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_9",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_1",
)
def depreciation_for_this_year_asset_1(context):
    depr = record(
        context,
        "depreciation_deduction.asset_1",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_10",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_1(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_1",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_11",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_1(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_1",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_12",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_1(context):
    amort = fact(
        context,
        "amortization_amount.asset_1",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_13",
    type="text",
    mode="user_entry",
)
def property_description_asset_2(context):
    desc = fact(
        context,
        "property_description.asset_2",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_14",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_2(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_2",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_15",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_2(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_2",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_16",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_2(context):
    method = fact(
        context,
        "depreciation_method.asset_2",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_17",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_2(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_2",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_18",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_2",
)
def depreciation_for_this_year_asset_2(context):
    depr = record(
        context,
        "depreciation_deduction.asset_2",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_19",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_2(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_2",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_20",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_2(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_2",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_21",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_2(context):
    amort = fact(
        context,
        "amortization_amount.asset_2",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_22",
    type="text",
    mode="user_entry",
)
def property_description_asset_3(context):
    desc = fact(
        context,
        "property_description.asset_3",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_23",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_3(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_3",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_24",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_3(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_3",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_25",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_3(context):
    method = fact(
        context,
        "depreciation_method.asset_3",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_26",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_3(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_3",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_27",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_3",
)
def depreciation_for_this_year_asset_3(context):
    depr = record(
        context,
        "depreciation_deduction.asset_3",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_28",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_3(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_3",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_29",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_3(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_3",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_30",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_3(context):
    amort = fact(
        context,
        "amortization_amount.asset_3",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_31",
    type="text",
    mode="user_entry",
)
def property_description_asset_4(context):
    desc = fact(
        context,
        "property_description.asset_4",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_32",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_4(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_4",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_33",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_4(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_4",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_34",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_4(context):
    method = fact(
        context,
        "depreciation_method.asset_4",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_35",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_4(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_4",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_36",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_4",
)
def depreciation_for_this_year_asset_4(context):
    depr = record(
        context,
        "depreciation_deduction.asset_4",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_37",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_4(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_4",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_38",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_4(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_4",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_39",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_4(context):
    amort = fact(
        context,
        "amortization_amount.asset_4",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_40",
    type="text",
    mode="user_entry",
)
def property_description_asset_5(context):
    desc = fact(
        context,
        "property_description.asset_5",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_41",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_5(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_5",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_42",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_5(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_5",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_43",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_5(context):
    method = fact(
        context,
        "depreciation_method.asset_5",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_44",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_5(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_5",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_45",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_5",
)
def depreciation_for_this_year_asset_5(context):
    depr = record(
        context,
        "depreciation_deduction.asset_5",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_46",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_5(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_5",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_47",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_5(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_5",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_48",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_5(context):
    amort = fact(
        context,
        "amortization_amount.asset_5",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_49",
    type="text",
    mode="user_entry",
)
def property_description_asset_6(context):
    desc = fact(
        context,
        "property_description.asset_6",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(evidence=[embedded("Description of property")])
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_50",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_6(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_6",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[embedded("Date placed in"), embedded("service")]
        )
    return value(
        date_val, evidence=[embedded("Date placed in"), embedded("service")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_51",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_6(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_6",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(evidence=[embedded("Cost or"), embedded("other basis")])
    return value(cost, evidence=[embedded("Cost or"), embedded("other basis")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_52",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_6(context):
    method = fact(
        context,
        "depreciation_method.asset_6",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_53",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_6(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_6",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(evidence=[embedded("Life or"), embedded("rate")])
    return value(life_rate, evidence=[embedded("Life or"), embedded("rate")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_54",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_6",
)
def depreciation_for_this_year_asset_6(context):
    depr = record(
        context,
        "depreciation_deduction.asset_6",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[embedded("Depreciation"), embedded("for this year")]
        )
    return value(
        depr, evidence=[embedded("Depreciation"), embedded("for this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_55",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_6(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_6",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(evidence=[embedded("Code"), embedded("section")])
    return value(code_sec, evidence=[embedded("Code"), embedded("section")])


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_56",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_6(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_6",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[embedded("Period or"), embedded("percentage")]
        )
    return value(
        period, evidence=[embedded("Period or"), embedded("percentage")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_57",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_6(context):
    amort = fact(
        context,
        "amortization_amount.asset_6",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[embedded("Amortization for"), embedded("this year")]
        )
    return value(
        amort, evidence=[embedded("Amortization for"), embedded("this year")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_58",
    type="text",
    mode="user_entry",
)
def property_description_asset_7(context):
    desc = fact(
        context,
        "property_description.asset_7",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(
            evidence=[embedded("(a)"), embedded("Description of property")]
        )
    return value(
        desc, evidence=[embedded("(a)"), embedded("Description of property")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_59",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_7(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_7",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[
                embedded("(b)"),
                embedded("Date placed in"),
                embedded("service"),
            ]
        )
    return value(
        date_val,
        evidence=[
            embedded("(b)"),
            embedded("Date placed in"),
            embedded("service"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_60",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_7(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_7",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(
            evidence=[
                embedded("(c)"),
                embedded("Cost or"),
                embedded("other basis"),
            ]
        )
    return value(
        cost,
        evidence=[
            embedded("(c)"),
            embedded("Cost or"),
            embedded("other basis"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_61",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_7(context):
    method = fact(
        context,
        "depreciation_method.asset_7",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("(d)"),
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("(d)"),
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_62",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_7(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_7",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(
            evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")]
        )
    return value(
        life_rate,
        evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_63",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_7",
)
def depreciation_for_this_year_asset_7(context):
    depr = record(
        context,
        "depreciation_deduction.asset_7",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[
                embedded("(f)"),
                embedded("Depreciation"),
                embedded("for this year"),
            ]
        )
    return value(
        depr,
        evidence=[
            embedded("(f)"),
            embedded("Depreciation"),
            embedded("for this year"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_64",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_7(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_7",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(
            evidence=[embedded("(g)"), embedded("Code"), embedded("section")]
        )
    return value(
        code_sec,
        evidence=[embedded("(g)"), embedded("Code"), embedded("section")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_65",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_7(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_7",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[
                embedded("(h)"),
                embedded("Period or"),
                embedded("percentage"),
            ]
        )
    return value(
        period,
        evidence=[
            embedded("(h)"),
            embedded("Period or"),
            embedded("percentage"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_66",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_7(context):
    amort = fact(
        context,
        "amortization_amount.asset_7",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[
                embedded("(i)"),
                embedded("Amortization for"),
                embedded("this year"),
            ]
        )
    return value(
        amort,
        evidence=[
            embedded("(i)"),
            embedded("Amortization for"),
            embedded("this year"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_67",
    type="text",
    mode="user_entry",
)
def property_description_asset_8(context):
    desc = fact(
        context,
        "property_description.asset_8",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(
            evidence=[embedded("(a)"), embedded("Description of property")]
        )
    return value(
        desc, evidence=[embedded("(a)"), embedded("Description of property")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_68",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_8(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_8",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[
                embedded("(b)"),
                embedded("Date placed in"),
                embedded("service"),
                embedded("(mm/dd/yyyy)"),
            ]
        )
    return value(
        date_val,
        evidence=[
            embedded("(b)"),
            embedded("Date placed in"),
            embedded("service"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_69",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_8(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_8",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(
            evidence=[
                embedded("(c)"),
                embedded("Cost or"),
                embedded("other basis"),
            ]
        )
    return value(
        cost,
        evidence=[
            embedded("(c)"),
            embedded("Cost or"),
            embedded("other basis"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_70",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_8(context):
    method = fact(
        context,
        "depreciation_method.asset_8",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("(d)"),
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("(d)"),
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_71",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_8(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_8",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(
            evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")]
        )
    return value(
        life_rate,
        evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_72",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_8",
)
def depreciation_for_this_year_asset_8(context):
    depr = record(
        context,
        "depreciation_deduction.asset_8",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[
                embedded("(f)"),
                embedded("Depreciation"),
                embedded("for this year"),
            ]
        )
    return value(
        depr,
        evidence=[
            embedded("(f)"),
            embedded("Depreciation"),
            embedded("for this year"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_73",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_8(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_8",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(
            evidence=[embedded("(g)"), embedded("Code"), embedded("section")]
        )
    return value(
        code_sec,
        evidence=[embedded("(g)"), embedded("Code"), embedded("section")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_74",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_8(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_8",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[
                embedded("(h)"),
                embedded("Period or"),
                embedded("percentage"),
            ]
        )
    return value(
        period,
        evidence=[
            embedded("(h)"),
            embedded("Period or"),
            embedded("percentage"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_75",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_8(context):
    amort = fact(
        context,
        "amortization_amount.asset_8",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[
                embedded("(i)"),
                embedded("Amortization for"),
                embedded("this year"),
            ]
        )
    return value(
        amort,
        evidence=[
            embedded("(i)"),
            embedded("Amortization for"),
            embedded("this year"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_76",
    type="text",
    mode="user_entry",
)
def property_description_asset_9(context):
    desc = fact(
        context,
        "property_description.asset_9",
        type="text",
        label="Description of property",
    )
    if desc is None:
        return no_value(
            evidence=[embedded("(a)"), embedded("Description of property")]
        )
    return value(
        desc, evidence=[embedded("(a)"), embedded("Description of property")]
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_77",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_asset_9(context):
    date_val = fact(
        context,
        "date_placed_in_service.asset_9",
        type="date",
        label="Date placed in service (mm/dd/yyyy)",
    )
    if date_val is None:
        return no_value(
            evidence=[
                embedded("(b)"),
                embedded("Date placed in"),
                embedded("service"),
                embedded("(mm/dd/yyyy)"),
            ]
        )
    return value(
        date_val,
        evidence=[
            embedded("(b)"),
            embedded("Date placed in"),
            embedded("service"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_78",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_asset_9(context):
    cost = fact(
        context,
        "cost_or_other_basis.asset_9",
        type="money",
        label="Cost or other basis",
    )
    if cost is None:
        return no_value(
            evidence=[
                embedded("(c)"),
                embedded("Cost or"),
                embedded("other basis"),
            ]
        )
    return value(
        cost,
        evidence=[
            embedded("(c)"),
            embedded("Cost or"),
            embedded("other basis"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_79",
    type="text",
    mode="user_entry",
)
def depreciation_method_asset_9(context):
    method = fact(
        context,
        "depreciation_method.asset_9",
        type="text",
        label="Method of figuring depreciation",
    )
    if method is None:
        return no_value(
            evidence=[
                embedded("(d)"),
                embedded("Method"),
                embedded("of figuring"),
                embedded("depreciation"),
            ]
        )
    return value(
        method,
        evidence=[
            embedded("(d)"),
            embedded("Method"),
            embedded("of figuring"),
            embedded("depreciation"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_80",
    type="text",
    mode="user_entry",
)
def depreciation_life_or_rate_asset_9(context):
    life_rate = fact(
        context,
        "depreciation_life_or_rate.asset_9",
        type="text",
        label="Life or rate",
    )
    if life_rate is None:
        return no_value(
            evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")]
        )
    return value(
        life_rate,
        evidence=[embedded("(e)"), embedded("Life or"), embedded("rate")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_81",
    type="money",
    mode="calculated",
    provides="depreciation_amount_row_9",
)
def depreciation_for_this_year_asset_9(context):
    depr = record(
        context,
        "depreciation_deduction.asset_9",
        type="money",
        label="Depreciation for this year",
    )
    if depr is None:
        return no_value(
            evidence=[
                embedded("(f)"),
                embedded("Depreciation"),
                embedded("for this year"),
            ]
        )
    return value(
        depr,
        evidence=[
            embedded("(f)"),
            embedded("Depreciation"),
            embedded("for this year"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_82",
    type="text",
    mode="user_entry",
)
def amortization_code_section_asset_9(context):
    code_sec = fact(
        context,
        "amortization_code_section.asset_9",
        type="text",
        label="Code section",
    )
    if code_sec is None:
        return no_value(
            evidence=[embedded("(g)"), embedded("Code"), embedded("section")]
        )
    return value(
        code_sec,
        evidence=[embedded("(g)"), embedded("Code"), embedded("section")],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_83",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_asset_9(context):
    period = fact(
        context,
        "amortization_period_or_percentage.asset_9",
        type="text",
        label="Period or percentage",
    )
    if period is None:
        return no_value(
            evidence=[
                embedded("(h)"),
                embedded("Period or"),
                embedded("percentage"),
            ]
        )
    return value(
        period,
        evidence=[
            embedded("(h)"),
            embedded("Period or"),
            embedded("percentage"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_84",
    type="money",
    mode="user_entry",
)
def amortization_for_this_year_asset_9(context):
    amort = fact(
        context,
        "amortization_amount.asset_9",
        type="money",
        label="Amortization for this year",
    )
    if amort is None:
        return no_value(
            evidence=[
                embedded("(i)"),
                embedded("Amortization for"),
                embedded("this year"),
            ]
        )
    return value(
        amort,
        evidence=[
            embedded("(i)"),
            embedded("Amortization for"),
            embedded("this year"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_85",
    type="money",
    mode="calculated",
    provides="depreciation_column_f_total",
)
def enter_line_1_column_f_total(context):
    r1 = field(context, "ca.source_documents.2025_3885l.page_1.field_9", type="money", blank="zero")
    r2 = field(context, "ca.source_documents.2025_3885l.page_1.field_18", type="money", blank="zero")
    r3 = field(context, "ca.source_documents.2025_3885l.page_1.field_27", type="money", blank="zero")
    r4 = field(context, "ca.source_documents.2025_3885l.page_1.field_36", type="money", blank="zero")
    r5 = field(context, "ca.source_documents.2025_3885l.page_1.field_45", type="money", blank="zero")
    r6 = field(context, "ca.source_documents.2025_3885l.page_1.field_54", type="money", blank="zero")
    r7 = field(context, "ca.source_documents.2025_3885l.page_1.field_63", type="money", blank="zero")
    r8 = field(context, "ca.source_documents.2025_3885l.page_1.field_72", type="money", blank="zero")
    r9 = field(context, "ca.source_documents.2025_3885l.page_1.field_81", type="money", blank="zero")
    total = r1 + r2 + r3 + r4 + r5 + r6 + r7 + r8 + r9
    return value(
        total,
        evidence=[
            embedded("1 Enter line 1, column (f) and column (i) totals"),
            instruction("ca.source_documents.2025_3885l.section_0002", "Enter the column (f)\ntotals on line 1(f)."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_86",
    type="money",
    mode="calculated",
    provides="amortization_column_i_total",
)
def enter_line_1_column_i_total(context):
    r1 = field(context, "ca.source_documents.2025_3885l.page_1.field_12", type="money", blank="zero")
    r2 = field(context, "ca.source_documents.2025_3885l.page_1.field_21", type="money", blank="zero")
    r3 = field(context, "ca.source_documents.2025_3885l.page_1.field_30", type="money", blank="zero")
    r4 = field(context, "ca.source_documents.2025_3885l.page_1.field_39", type="money", blank="zero")
    r5 = field(context, "ca.source_documents.2025_3885l.page_1.field_48", type="money", blank="zero")
    r6 = field(context, "ca.source_documents.2025_3885l.page_1.field_57", type="money", blank="zero")
    r7 = field(context, "ca.source_documents.2025_3885l.page_1.field_66", type="money", blank="zero")
    r8 = field(context, "ca.source_documents.2025_3885l.page_1.field_75", type="money", blank="zero")
    r9 = field(context, "ca.source_documents.2025_3885l.page_1.field_84", type="money", blank="zero")
    total = r1 + r2 + r3 + r4 + r5 + r6 + r7 + r8 + r9
    return value(
        total,
        evidence=[
            embedded("1 Enter line 1, column (f) and column (i) totals"),
            instruction("ca.source_documents.2025_3885l.section_0002", "Enter the column (i) totals on line 1(i)."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_87",
    type="money",
    mode="user_entry",
)
def california_depreciation_prior_years_line_2(context):
    depr = fact(
        context,
        "california_depreciation_prior_years",
        type="money",
        label="California depreciation for assets placed in service beginning before the 2025 taxable year",
    )
    if depr is None:
        return no_value(
            evidence=[
                embedded(
                    "2 California depreciation for assets placed in service beginning before the 2025 taxable year 2"
                )
            ]
        )
    return value(
        depr,
        evidence=[
            embedded(
                "2 California depreciation for assets placed in service beginning before the 2025 taxable year 2"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_88",
    type="money",
    mode="calculated",
    provides="total_california_depreciation_3885l",
)
def total_california_depreciation_line_3(context):
    line_1f = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_85",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_87",
        type="money",
        blank="zero",
    )
    total = line_1f + line_2
    return value(
        total,
        evidence=[
            embedded(
                "3 Total California depreciation. Add line 1(f) totals and line 2 3"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_89",
    type="money",
    mode="user_entry",
)
def california_amortization_prior_years_line_4(context):
    amort = fact(
        context,
        "california_amortization_prior_years",
        type="money",
        label="California amortization for intangibles placed in service beginning before the 2025 taxable year",
    )
    if amort is None:
        return no_value(
            evidence=[
                embedded(
                    "4 California amortization for intangibles placed in service beginning before the 2025 taxable year 4"
                )
            ]
        )
    return value(
        amort,
        evidence=[
            embedded(
                "4 California amortization for intangibles placed in service beginning before the 2025 taxable year 4"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_90",
    type="money",
    mode="calculated",
    provides="total_california_amortization_3885l",
)
def total_california_amortization_line_5(context):
    line_1i = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_86",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_89",
        type="money",
        blank="zero",
    )
    total = line_1i + line_4
    return value(
        total,
        evidence=[
            embedded(
                "5 Total California amortization. Add line 1(i) totals and line 4 5"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_91",
    type="money",
    mode="calculated",
    provides="total_depreciation_and_amortization",
)
def total_depreciation_and_amortization_line_6(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_88",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_90",
        type="money",
        blank="zero",
    )
    total = line_3 + line_5
    if total == dollars(0):
        return no_value(
            evidence=[
                instruction(
                    "ca.source_documents.2025_3885l.section_0006",
                    "Add line 3 and line 5. Enter the total on line 6 and on Form 568,\nSchedule B, line 17a.",
                )
            ]
        )
    return value(
        total,
        evidence=[
            instruction(
                "ca.source_documents.2025_3885l.section_0006",
                "Add line 3 and line 5. Enter the total on line 6 and on Form 568,\nSchedule B, line 17a.",
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_92",
    type="money",
    mode="calculated",
    provides="section_179_expense_deduction",
)
def section_179_expense_deduction_line_7(context):
    form_line_7 = embedded(
        "7 IRC Section 179 expense deduction from line 12 of the worksheet in the instructions 7"
    )
    instr_line_7 = instruction(
        "ca.source_documents.2025_3885l.section_0007",
        "Enter the IRC Section 179 expense deduction amount from line 12 of the\nfollowing worksheet.",
    )
    ws_lines_1_to_5 = instruction(
        "ca.source_documents.2025_3885l.section_0008",
        "1 Maximum dollar limitation\n$ 25,000\n2 Total cost of IRC Section 179 property placed in service\nduring the taxable year\n3 Threshold cost of IRC Section 179 property placed in service\nduring the taxable year\n$200,000\n4 Reduction in limitation. Subtract line 3 from line 2. If zero\nor less, enter 0\n5 Dollar limitation for taxable year. Subtract line 4 from line 1.\nIf zero or less, enter 0",
    )
    ws_lines_8_to_12 = instruction(
        "ca.source_documents.2025_3885l.section_0008",
        "8 Total elected cost of IRC Section 179 property. Add amounts\nin column (c), line 6 and line 7\n9 Tentative deduction. Enter the smaller of line 5 or line 8\n10 Carryover of disallowed deduction from 2024. See\ninstructions for line 10 through line 12 on federal\nForm 4562\n11 Income limitation. Enter the smaller of line 5 or the\naggregate of the LLC’s items of income and expense\ndescribed in IRC Section 702(a) from any business actively\nconducted by the LLC, other than credits, tax‑exempt\nIRC Section 179 expense deduction, and guaranteed\npayments under IRC Section 707(c)\n12 IRC Section 179 expense deduction. Add line 9 and line 10,\nbut do not enter more than line 11. Enter on\nSchedule K (568), line 12 and on form FTB 3885L, line 7",
    )

    elected = election(
        context,
        "section_179_election_2025",
        label="Elect to expense IRC Section 179 property placed in service in 2025?",
        description="Whether the LLC elects to expense tangible property under IRC Section 179 for 2025.",
    )
    if elected is True:
        elected_cost = fact(
            context,
            "section_179_total_elected_cost",
            type="money",
            label="Total elected cost of Section 179 property",
            description="Total elected cost of IRC Section 179 property placed in service in 2025 (worksheet line 8, including California-adjusted listed property from federal Form 4562, Part V, line 29).",
        )
        line_8 = elected_cost if elected_cost is not None else dollars(0)
    else:
        line_8 = dollars(0)

    carryover_2024 = fact(
        context,
        "section_179_carryover_from_2024",
        type="money",
        label="Section 179 disallowed deduction carried over from 2024",
        description="Carryover of disallowed IRC Section 179 deduction from 2024 (worksheet line 10).",
    )
    line_10 = carryover_2024 if carryover_2024 is not None else dollars(0)

    if line_8 <= dollars(0) and line_10 <= dollars(0):
        return no_value(
            evidence=[form_line_7, instr_line_7, ws_lines_1_to_5, ws_lines_8_to_12]
        )

    total_cost = fact(
        context,
        "section_179_total_cost_placed_in_service",
        type="money",
        label="Total cost of Section 179 property placed in service",
        description="Total cost of IRC Section 179 property placed in service during the 2025 taxable year (worksheet line 2).",
    )
    line_1 = dollars(25000)
    line_2 = total_cost if total_cost is not None else dollars(0)
    line_3 = dollars(200000)
    line_4 = max(dollars(0), line_2 - line_3)
    line_5 = max(dollars(0), line_1 - line_4)
    line_9 = min(line_5, line_8)

    if line_5 > dollars(0):
        business_income = fact(
            context,
            "section_179_business_income",
            type="money",
            label="Business income for the Section 179 limitation",
            description="Aggregate of the LLC's items of income and expense described in IRC Section 702(a) from any business actively conducted by the LLC, other than credits, tax-exempt IRC Section 179 expense deduction, and guaranteed payments under IRC Section 707(c) (worksheet line 11).",
        )
        income = business_income if business_income is not None else dollars(0)
        line_11 = max(dollars(0), min(line_5, income))
    else:
        line_11 = dollars(0)

    line_12 = min(line_9 + line_10, line_11)
    return value(
        line_12,
        evidence=[form_line_7, instr_line_7, ws_lines_1_to_5, ws_lines_8_to_12],
    )

@field_rule(
    target="ca.source_documents.2025_3885l.page_1.field_93",
    type="money",
    mode="calculated",
    provides="carryover_disallowed_section_179_deduction",
)
def carryover_disallowed_section_179_deduction_line_8(context):
    form_line_8 = embedded(
        "8 Carryover of disallowed deduction to 2026 from line 13 of the worksheet in the instructions 8"
    )
    ws_lines_1_to_5 = instruction(
        "ca.source_documents.2025_3885l.section_0008",
        "1 Maximum dollar limitation\n$ 25,000\n2 Total cost of IRC Section 179 property placed in service\nduring the taxable year\n3 Threshold cost of IRC Section 179 property placed in service\nduring the taxable year\n$200,000\n4 Reduction in limitation. Subtract line 3 from line 2. If zero\nor less, enter 0\n5 Dollar limitation for taxable year. Subtract line 4 from line 1.\nIf zero or less, enter 0",
    )
    ws_lines_8_to_10 = instruction(
        "ca.source_documents.2025_3885l.section_0008",
        "8 Total elected cost of IRC Section 179 property. Add amounts\nin column (c), line 6 and line 7\n9 Tentative deduction. Enter the smaller of line 5 or line 8\n10 Carryover of disallowed deduction from 2024. See\ninstructions for line 10 through line 12 on federal\nForm 4562",
    )
    ws_line_13 = instruction(
        "ca.source_documents.2025_3885l.section_0008",
        "13 Carryover of disallowed deduction to 2026. Add line 9 and\nline 10 and subtract line 12. Enter here and on form\nFTB 3885L, line 8.",
    )

    elected = election(
        context,
        "section_179_election_2025",
        label="Elect to expense IRC Section 179 property placed in service in 2025?",
        description="Whether the LLC elects to expense tangible property under IRC Section 179 for 2025.",
    )
    if elected is True:
        elected_cost = fact(
            context,
            "section_179_total_elected_cost",
            type="money",
            label="Total elected cost of Section 179 property",
            description="Total elected cost of IRC Section 179 property placed in service in 2025 (worksheet line 8, including California-adjusted listed property from federal Form 4562, Part V, line 29).",
        )
        line_8 = elected_cost if elected_cost is not None else dollars(0)
    else:
        line_8 = dollars(0)

    carryover_2024 = fact(
        context,
        "section_179_carryover_from_2024",
        type="money",
        label="Section 179 disallowed deduction carried over from 2024",
        description="Carryover of disallowed IRC Section 179 deduction from 2024 (worksheet line 10).",
    )
    line_10 = carryover_2024 if carryover_2024 is not None else dollars(0)

    if line_8 <= dollars(0) and line_10 <= dollars(0):
        return no_value(
            evidence=[form_line_8, ws_lines_1_to_5, ws_lines_8_to_10, ws_line_13]
        )

    total_cost = fact(
        context,
        "section_179_total_cost_placed_in_service",
        type="money",
        label="Total cost of Section 179 property placed in service",
        description="Total cost of IRC Section 179 property placed in service during the 2025 taxable year (worksheet line 2).",
    )
    line_1 = dollars(25000)
    line_2 = total_cost if total_cost is not None else dollars(0)
    line_3 = dollars(200000)
    line_4 = max(dollars(0), line_2 - line_3)
    line_5 = max(dollars(0), line_1 - line_4)
    line_9 = min(line_5, line_8)

    if line_9 <= dollars(0) and line_10 <= dollars(0):
        return no_value(
            evidence=[form_line_8, ws_lines_1_to_5, ws_lines_8_to_10, ws_line_13]
        )

    line_12 = field(
        context,
        "ca.source_documents.2025_3885l.page_1.field_92",
        type="money",
        blank="zero",
    )
    line_13 = max(dollars(0), line_9 + line_10 - line_12)
    return value(
        line_13,
        evidence=[form_line_8, ws_lines_1_to_5, ws_lines_8_to_10, ws_line_13],
    )
