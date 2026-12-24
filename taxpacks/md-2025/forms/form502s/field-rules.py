@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    return value(name, evidence=[embedded("Name of taxpayer(s)")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_2",
    type="boolean",
    mode="user_entry",
)
def credit_derived_from_other_entity(context):
    derived = fact(
        context,
        "credit_derived_from_other_entity",
        type="boolean",
        label="Credit is derived from an entity other than that shown above",
    )
    return value(
        derived,
        evidence=[
            embedded(
                "Check here if this credit is derived from an entity other than that shown above."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_3",
    type="text",
    mode="user_entry",
)
def derived_entity_fein(context):
    fein = fact(
        context,
        "derived_entity_fein",
        type="text",
        label="Entity’s Federal Employer Identification Number",
    )
    return value(
        fein,
        evidence=[
            embedded("Enter the entity’s Federal Employer Identification Number")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Identification Number",
    )
    return value(ssn, evidence=[embedded("Taxpayer Identification Number")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def claimed_for_more_than_one_property(context):
    multiple = fact(
        context,
        "claimed_for_more_than_one_property",
        type="boolean",
        label="Credit is being claimed for more than one property",
    )
    return value(
        multiple,
        evidence=[
            embedded(
                "Check here if a credit is being claimed for more than one property. See Special Instructions for Multiple Properties."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_6",
    type="text",
    mode="user_entry",
)
def mht_project_number(context):
    project_number = fact(
        context,
        "mht_project_number",
        type="text",
        label="Enter MHT Project Number.",
    )
    return value(project_number, evidence=[embedded("Enter MHT Project Number.")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_7",
    type="text",
    mode="user_entry",
)
def property_street_address(context):
    address = fact(
        context,
        "property_street_address",
        type="text",
        label="Location of Property Street Address",
    )
    return value(address, evidence=[embedded("Street Address")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_8",
    type="text",
    mode="user_entry",
)
def property_city(context):
    city = fact(
        context,
        "property_city",
        type="text",
        label="Location of Property City or Town",
    )
    return value(city, evidence=[embedded("City or Town")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_9",
    type="text",
    mode="user_entry",
)
def property_state(context):
    state = fact(
        context,
        "property_state",
        type="text",
        label="Location of Property State",
    )
    return value(state, evidence=[embedded("State")])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_10",
    type="text",
    mode="user_entry",
)
def property_zip_code(context):
    zip_code = fact(
        context,
        "property_zip_code",
        type="text",
        label="Location of Property ZIP Code+4",
    )
    return value(zip_code, evidence=[embedded("ZIP Code+4")])

@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_11",
    type="money",
    mode="user_entry",
)
def certified_rehabilitation_expenditures(context):
    expenditures = fact(
        context,
        "certified_rehabilitation_expenditures",
        type="money",
        label="Certified rehabilitation expenditures",
    )
    return value(
        expenditures,
        evidence=[
            embedded(
                "Certified rehabilitation expenditures . . . . . . . . . . . . . . . . . . . . . . . . 2."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_12",
    type="money",
    mode="calculated",
    provides="credit_for_certified_rehabilitation_expenditures",
)
def credit_for_certified_rehabilitation_expenditures(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502s.page_1.field_11",
        type="money",
    )
    cite = embedded(
        "Credit for certified rehabilitation expenditures (Multiply line 2 by 20% (.20) and enter on line 3.).. . 3."
    )
    if line_2 is None:
        return no_value(evidence=[cite])
    credit = round_dollars(line_2 * 0.20)
    return value(credit, evidence=[cite])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_13",
    type="money",
    mode="calculated",
    provides="high_performance_building_additional_credit",
)
def high_performance_building_additional_credit(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502s.page_1.field_11",
        type="money",
    )
    cite = embedded(
        "multiply line 2 by 5% (.05) and enter on line 4. Otherwise, enter 0.). . . . . . . . . . . . . 4."
    )
    if line_2 is None:
        return no_value(evidence=[cite])
    is_high_perf = fact(
        context,
        "is_high_performance_building",
        type="boolean",
        label="Certified rehabilitation of a high performance building",
    )
    if is_high_perf:
        credit = round_dollars(line_2 * 0.05)
        return value(credit, evidence=[cite])
    return value(dollars(0), evidence=[cite])


@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_14",
    type="money",
    mode="calculated",
    provides="total_credit_amount",
)
def total_credit_amount(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502s.page_1.field_12",
        type="money",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502s.page_1.field_13",
        type="money",
        blank="zero",
    )
    cite_lines = embedded(
        "Total credit amount (Add lines 3 and 4. For commercial rehabilitations, enter the lesser of the total"
    )
    cite_limits = embedded(
        "or $5,000,000. For all other rehabilitations, enter the lesser of the total or $50,000.). . . . . . . 5."
    )
    if line_3 is None:
        return no_value(evidence=[cite_lines, cite_limits])
    total = line_3 + line_4
    is_commercial = fact(
        context,
        "is_commercial_rehabilitation",
        type="boolean",
        label="Commercial rehabilitation",
    )
    is_high_perf = fact(
        context,
        "is_high_performance_building",
        type="boolean",
        label="Certified rehabilitation of a high performance building",
    )
    if is_commercial or is_high_perf:
        limit = dollars(5000000)
    else:
        limit = dollars(50000)
    result = min(total, limit)
    return value(result, evidence=[cite_lines, cite_limits])

@field_rule(
    target="md.source_documents.2025_form_502s.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_credit_amount_less_recaptures",
)
def total_credit_amount_less_recaptures(context):
    line_5 = field(
        context,
        "md.source_documents.2025_form_502s.page_1.field_14",
        type="money",
    )
    cite_form = embedded(
        "Total credit amount less recaptures (Enter line 5 less any recaptures if applicable."
    )
    cite_inst = instruction(
        "md.source_documents.2025_form_502s.section_0007",
        "Line\n5 must be reduced by the amount of the recapture and\nentered on line 6.",
    )
    year = choice(
        context,
        "md.form502s.recapture_year",
        label="Recapture year (if applicable)",
        options={
            "none": "No recapture",
            "first": "First year",
            "second": "Second year",
            "third": "Third year",
            "fourth": "Fourth year",
            "fifth": "Fifth year",
        },
    )
    if year is not None and year != "none":
        recapture_rate = lookup(
            context,
            "md.form502s.recapture_schedule",
            keys=[year],
            type="rate",
            column="recapture_rate",
        )
        if recapture_rate is None:
            return no_value(evidence=[cite_form, cite_inst])
        recapture_base = fact(
            context,
            "historic_revitalization_credit_subject_to_recapture",
            type="money",
            label="Historic revitalization credit subject to recapture",
        )
        if recapture_base is None:
            recapture_base = line_5 if line_5 is not None else dollars(0)
        recapture_amount = round_dollars(recapture_base * recapture_rate)
        current_credit = line_5 if line_5 is not None else dollars(0)
        return value(current_credit - recapture_amount, evidence=[cite_form, cite_inst])

    if line_5 is None:
        return no_value(evidence=[cite_form, cite_inst])

    return value(line_5, evidence=[cite_form, cite_inst])
