@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_page_1(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_identifying_number_page_1(context):
    identifying_number = fact(context, "taxpayer_id", type="text", label="Identifying number as shown on return")
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def return_type_filed_it_201(context):
    selected = choice(
        context,
        "return_type_filed",
        label="Income tax return filed with this form",
        options={
            "it_201": "IT-201, Resident",
            "it_203": "IT-203, Nonresident and part-year resident",
            "it_204": "IT-204, Partnership",
            "it_205": "IT-205, Fiduciary",
        },
    )
    if selected == "it_201":
        return value("it_201", evidence=[embedded("IT-201, Resident")])
    return no_value(evidence=[embedded("IT-201, Resident")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def return_type_filed_it_203(context):
    selected = choice(
        context,
        "return_type_filed",
        label="Income tax return filed with this form",
        options={
            "it_201": "IT-201, Resident",
            "it_203": "IT-203, Nonresident and part-year resident",
            "it_204": "IT-204, Partnership",
            "it_205": "IT-205, Fiduciary",
        },
    )
    if selected == "it_203":
        return value("it_203", evidence=[embedded("IT-203, Nonresident and part-year resident")])
    return no_value(evidence=[embedded("IT-203, Nonresident and part-year resident")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def return_type_filed_it_204(context):
    selected = choice(
        context,
        "return_type_filed",
        label="Income tax return filed with this form",
        options={
            "it_201": "IT-201, Resident",
            "it_203": "IT-203, Nonresident and part-year resident",
            "it_204": "IT-204, Partnership",
            "it_205": "IT-205, Fiduciary",
        },
    )
    if selected == "it_204":
        return value("it_204", evidence=[embedded("IT-204, Partnership")])
    return no_value(evidence=[embedded("IT-204, Partnership")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def return_type_filed_it_205(context):
    selected = choice(
        context,
        "return_type_filed",
        label="Income tax return filed with this form",
        options={
            "it_201": "IT-201, Resident",
            "it_203": "IT-203, Nonresident and part-year resident",
            "it_204": "IT-204, Partnership",
            "it_205": "IT-205, Fiduciary",
        },
    )
    if selected == "it_205":
        return value("it_205", evidence=[embedded("IT-205, Fiduciary")])
    return no_value(evidence=[embedded("IT-205, Fiduciary")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def property_description_property_1(context):
    desc = fact(
        context,
        "property_description.property_1",
        type="text",
        label="Description of property (property 1)",
    )
    return value(desc, evidence=[embedded("Description of property")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_8", type="date", mode="user_entry")
def date_placed_in_service_property_1(context):
    val = fact(
        context,
        "date_placed_in_service.property_1",
        type="date",
        label="Date placed in service (property 1)",
    )
    return value(val, evidence=[embedded("Date placed"), embedded("in service"), embedded("(mmddyyyy)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def depreciable_basis_property_1(context):
    val = fact(
        context,
        "depreciable_basis.property_1",
        type="money",
        label="Depreciable basis (property 1)",
    )
    return value(val, evidence=[embedded("Depreciable"), embedded("basis")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def depreciation_convention_property_1(context):
    val = fact(
        context,
        "depreciation_convention.property_1",
        type="text",
        label="Depreciation convention (property 1)",
    )
    return value(val, evidence=[embedded("Conv.")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def depreciation_method_property_1(context):
    val = fact(
        context,
        "depreciation_method.property_1",
        type="text",
        label="Depreciation method (property 1)",
    )
    return value(val, evidence=[embedded("Method")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def ny_depreciation_deduction_property_1(context):
    val = fact(
        context,
        "ny_depreciation_deduction.property_1",
        type="money",
        label="New York depreciation deduction (property 1)",
    )
    return value(val, evidence=[embedded("New York"), embedded("depreciation deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_13", type="money", mode="user_entry")
def federal_depreciation_deduction_property_1(context):
    val = fact(
        context,
        "federal_depreciation_deduction.property_1",
        type="money",
        label="Federal depreciation deduction (property 1)",
    )
    return value(val, evidence=[embedded("Federal depreciation"), embedded("deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def property_description_property_2(context):
    desc = fact(
        context,
        "property_description.property_2",
        type="text",
        label="Description of property (property 2)",
    )
    return value(desc, evidence=[embedded("Description of property"), embedded("(use additional sheet if needed)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_15", type="date", mode="user_entry")
def date_placed_in_service_property_2(context):
    val = fact(
        context,
        "date_placed_in_service.property_2",
        type="date",
        label="Date placed in service (property 2)",
    )
    return value(val, evidence=[embedded("Date placed"), embedded("in service"), embedded("(mmddyyyy)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def depreciable_basis_property_2(context):
    val = fact(
        context,
        "depreciable_basis.property_2",
        type="money",
        label="Depreciable basis (property 2)",
    )
    return value(val, evidence=[embedded("Depreciable"), embedded("basis")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def depreciation_convention_property_2(context):
    val = fact(
        context,
        "depreciation_convention.property_2",
        type="text",
        label="Depreciation convention (property 2)",
    )
    return value(val, evidence=[embedded("Conv.")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def depreciation_method_property_2(context):
    val = fact(
        context,
        "depreciation_method.property_2",
        type="text",
        label="Depreciation method (property 2)",
    )
    return value(val, evidence=[embedded("Method")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_19", type="money", mode="user_entry")
def ny_depreciation_deduction_property_2(context):
    val = fact(
        context,
        "ny_depreciation_deduction.property_2",
        type="money",
        label="New York depreciation deduction (property 2)",
    )
    return value(val, evidence=[embedded("New York"), embedded("depreciation deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def federal_depreciation_deduction_property_2(context):
    val = fact(
        context,
        "federal_depreciation_deduction.property_2",
        type="money",
        label="Federal depreciation deduction (property 2)",
    )
    return value(val, evidence=[embedded("Federal depreciation"), embedded("deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def property_description_property_3(context):
    desc = fact(
        context,
        "property_description.property_3",
        type="text",
        label="Description of property (property 3)",
    )
    return value(desc, evidence=[embedded("Description of property"), embedded("(use additional sheet if needed)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_22", type="date", mode="user_entry")
def date_placed_in_service_property_3(context):
    val = fact(
        context,
        "date_placed_in_service.property_3",
        type="date",
        label="Date placed in service (property 3)",
    )
    return value(val, evidence=[embedded("Date placed"), embedded("in service"), embedded("(mmddyyyy)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_23", type="money", mode="user_entry")
def depreciable_basis_property_3(context):
    val = fact(
        context,
        "depreciable_basis.property_3",
        type="money",
        label="Depreciable basis (property 3)",
    )
    return value(val, evidence=[embedded("Depreciable"), embedded("basis")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def depreciation_convention_property_3(context):
    val = fact(
        context,
        "depreciation_convention.property_3",
        type="text",
        label="Depreciation convention (property 3)",
    )
    return value(val, evidence=[embedded("Conv.")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def depreciation_method_property_3(context):
    val = fact(
        context,
        "depreciation_method.property_3",
        type="text",
        label="Depreciation method (property 3)",
    )
    return value(val, evidence=[embedded("Method")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def ny_depreciation_deduction_property_3(context):
    val = fact(
        context,
        "ny_depreciation_deduction.property_3",
        type="money",
        label="New York depreciation deduction (property 3)",
    )
    return value(val, evidence=[embedded("New York"), embedded("depreciation deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_27", type="money", mode="user_entry")
def federal_depreciation_deduction_property_3(context):
    val = fact(
        context,
        "federal_depreciation_deduction.property_3",
        type="money",
        label="Federal depreciation deduction (property 3)",
    )
    return value(val, evidence=[embedded("Federal depreciation"), embedded("deduction")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def property_description_property_4(context):
    desc = fact(
        context,
        "property_description.property_4",
        type="text",
        label="Description of property (property 4)",
    )
    return value(desc, evidence=[embedded("Description of property"), embedded("(use additional sheet if needed)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_29", type="date", mode="user_entry")
def date_placed_in_service_property_4(context):
    val = fact(
        context,
        "date_placed_in_service.property_4",
        type="date",
        label="Date placed in service (property 4)",
    )
    return value(val, evidence=[embedded("Date placed"), embedded("in service"), embedded("(mmddyyyy)")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def depreciable_basis_property_4(context):
    val = fact(
        context,
        "depreciable_basis.property_4",
        type="money",
        label="Depreciable basis (property 4)",
    )
    return value(val, evidence=[embedded("Depreciable"), embedded("basis")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def depreciation_convention_property_4(context):
    val = fact(
        context,
        "depreciation_convention.property_4",
        type="text",
        label="Depreciation convention (property 4)",
    )
    return value(val, evidence=[embedded("Conv.")])

@field_rule(target="ny.source_documents.it398_2025_fill_in.page_1.field_32", type="text", mode="user_entry")
def depreciation_method_property_4(context):
    val = fact(
        context,
        "depreciation_method.property_4",
        type="text",
        label="Depreciation method (property 4)",
    )
    return value(val, evidence=[embedded("Method")])

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def ny_depreciation_deduction_property_4(context):
    val = fact(
        context,
        "ny_depreciation_deduction.property_4",
        type="money",
        label="New York depreciation deduction (property 4)",
    )
    return value(val, evidence=[embedded("New York"), embedded("depreciation deduction")])

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def federal_depreciation_deduction_property_4(context):
    val = fact(
        context,
        "federal_depreciation_deduction.property_4",
        type="money",
        label="Federal depreciation deduction (property 4)",
    )
    return value(val, evidence=[embedded("Federal depreciation"), embedded("deduction")])

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_35",
    type="money",
    mode="calculated",
    provides="ny_depreciation_deduction_total",
)
def ny_depreciation_deduction_total_line_1(context):
    row_1 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_12", type="money", blank="zero")
    row_2 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_19", type="money", blank="zero")
    row_3 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_26", type="money", blank="zero")
    row_4 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_33", type="money", blank="zero")
    total = row_1 + row_2 + row_3 + row_4
    return value(
        total,
        evidence=[
            embedded("1 Enter column F and column G totals................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_36",
    type="money",
    mode="calculated",
    provides="federal_depreciation_deduction_total",
)
def federal_depreciation_deduction_total_line_1(context):
    row_1 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_13", type="money", blank="zero")
    row_2 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_20", type="money", blank="zero")
    row_3 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_27", type="money", blank="zero")
    row_4 = field(context, "ny.source_documents.it398_2025_fill_in.page_1.field_34", type="money", blank="zero")
    total = row_1 + row_2 + row_3 + row_4
    return value(
        total,
        evidence=[
            embedded("1 Enter column F and column G totals................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_37",
    type="boolean",
    mode="user_entry",
)
def claimed_investment_credit_flag_page_1(context):
    val = fact(
        context,
        "claimed_investment_credit_flag",
        type="boolean",
        label="Mark an X in the box if you claimed an investment credit on Form IT-212, Investment Credit, for any property listed below (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("Mark an X in the box if you claimed an investment credit on Form IT-212, Investment Credit, for any property listed"),
            embedded("below (see instructions).........................................................................................................................................................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def disposition_property_description_disposition_property_1(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_1",
        type="text",
        label="Description of property (disposition property 1)",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of property"),
            embedded("(use additional sheet if needed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_39",
    type="date",
    mode="user_entry",
)
def disposition_date_disposition_property_1(context):
    val = fact(
        context,
        "disposition_date.disposition_property_1",
        type="date",
        label="Date of disposition (disposition property 1)",
    )
    return value(
        val,
        evidence=[
            embedded("Date of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_40",
    type="text",
    mode="user_entry",
)
def disposition_method_disposition_property_1(context):
    val = fact(
        context,
        "disposition_method.disposition_property_1",
        type="text",
        label="Method of disposition (disposition property 1)",
    )
    return value(
        val,
        evidence=[
            embedded("Method of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def disposition_total_ny_depreciation_deduction_disposition_property_1(context):
    val = fact(
        context,
        "disposition_total_ny_depreciation_deduction.disposition_property_1",
        type="money",
        label="Total New York depreciation deduction (disposition property 1)",
    )
    return value(
        val,
        evidence=[
            embedded("Total New York"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def disposition_total_federal_depreciation_deduction_disposition_property_1(context):
    val = fact(
        context,
        "disposition_total_federal_depreciation_deduction.disposition_property_1",
        type="money",
        label="Total federal depreciation deduction (disposition property 1)",
    )
    return value(
        val,
        evidence=[
            embedded("Total federal"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def disposition_property_description_disposition_property_2(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_2",
        type="text",
        label="Description of property (disposition property 2)",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of property"),
            embedded("(use additional sheet if needed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_44",
    type="date",
    mode="user_entry",
)
def disposition_date_disposition_property_2(context):
    val = fact(
        context,
        "disposition_date.disposition_property_2",
        type="date",
        label="Date of disposition (disposition property 2)",
    )
    return value(
        val,
        evidence=[
            embedded("Date of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def disposition_method_disposition_property_2(context):
    val = fact(
        context,
        "disposition_method.disposition_property_2",
        type="text",
        label="Method of disposition (disposition property 2)",
    )
    return value(
        val,
        evidence=[
            embedded("Method of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_46",
    type="money",
    mode="user_entry",
)
def disposition_total_ny_depreciation_deduction_disposition_property_2(context):
    val = fact(
        context,
        "disposition_total_ny_depreciation_deduction.disposition_property_2",
        type="money",
        label="Total New York depreciation deduction (disposition property 2)",
    )
    return value(
        val,
        evidence=[
            embedded("Total New York"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_47",
    type="money",
    mode="user_entry",
)
def disposition_total_federal_depreciation_deduction_disposition_property_2(context):
    val = fact(
        context,
        "disposition_total_federal_depreciation_deduction.disposition_property_2",
        type="money",
        label="Total federal depreciation deduction (disposition property 2)",
    )
    return value(
        val,
        evidence=[
            embedded("Total federal"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def disposition_property_description_disposition_property_3(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_3",
        type="text",
        label="Description of property (disposition property 3)",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of property"),
            embedded("(use additional sheet if needed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_49",
    type="date",
    mode="user_entry",
)
def disposition_date_disposition_property_3(context):
    val = fact(
        context,
        "disposition_date.disposition_property_3",
        type="date",
        label="Date of disposition (disposition property 3)",
    )
    return value(
        val,
        evidence=[
            embedded("Date of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def disposition_method_disposition_property_3(context):
    val = fact(
        context,
        "disposition_method.disposition_property_3",
        type="text",
        label="Method of disposition (disposition property 3)",
    )
    return value(
        val,
        evidence=[
            embedded("Method of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_51",
    type="money",
    mode="user_entry",
)
def disposition_total_ny_depreciation_deduction_disposition_property_3(context):
    val = fact(
        context,
        "disposition_total_ny_depreciation_deduction.disposition_property_3",
        type="money",
        label="Total New York depreciation deduction (disposition property 3)",
    )
    return value(
        val,
        evidence=[
            embedded("Total New York"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_52",
    type="money",
    mode="user_entry",
)
def disposition_total_federal_depreciation_deduction_disposition_property_3(context):
    val = fact(
        context,
        "disposition_total_federal_depreciation_deduction.disposition_property_3",
        type="money",
        label="Total federal depreciation deduction (disposition property 3)",
    )
    return value(
        val,
        evidence=[
            embedded("Total federal"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def disposition_property_description_disposition_property_4(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_4",
        type="text",
        label="Description of property (disposition property 4)",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of property"),
            embedded("(use additional sheet if needed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_54",
    type="date",
    mode="user_entry",
)
def disposition_date_disposition_property_4(context):
    val = fact(
        context,
        "disposition_date.disposition_property_4",
        type="date",
        label="Date of disposition (disposition property 4)",
    )
    return value(
        val,
        evidence=[
            embedded("Date of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def disposition_method_disposition_property_4(context):
    val = fact(
        context,
        "disposition_method.disposition_property_4",
        type="text",
        label="Method of disposition (disposition property 4)",
    )
    return value(
        val,
        evidence=[
            embedded("Method of"),
            embedded("disposition"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_56",
    type="money",
    mode="user_entry",
)
def disposition_total_ny_depreciation_deduction_disposition_property_4(context):
    val = fact(
        context,
        "disposition_total_ny_depreciation_deduction.disposition_property_4",
        type="money",
        label="Total New York depreciation deduction (disposition property 4)",
    )
    return value(
        val,
        evidence=[
            embedded("Total New York"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_57",
    type="money",
    mode="user_entry",
)
def disposition_total_federal_depreciation_deduction_disposition_property_4(context):
    val = fact(
        context,
        "disposition_total_federal_depreciation_deduction.disposition_property_4",
        type="money",
        label="Total federal depreciation deduction (disposition property 4)",
    )
    return value(
        val,
        evidence=[
            embedded("Total federal"),
            embedded("depreciation deduction"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_58",
    type="money",
    mode="calculated",
    provides="disposition_ny_depreciation_deduction_total",
)
def disposition_ny_depreciation_deduction_total_line_2(context):
    row_1 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    row_2 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_46",
        type="money",
        blank="zero",
    )
    row_3 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_51",
        type="money",
        blank="zero",
    )
    row_4 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_56",
        type="money",
        blank="zero",
    )
    total = row_1 + row_2 + row_3 + row_4
    return value(
        total,
        evidence=[
            embedded("2 Enter column D and column E totals................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_59",
    type="money",
    mode="calculated",
    provides="disposition_federal_depreciation_deduction_total",
)
def disposition_federal_depreciation_deduction_total_line_2(context):
    row_1 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    row_2 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    row_3 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_52",
        type="money",
        blank="zero",
    )
    row_4 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_57",
        type="money",
        blank="zero",
    )
    total = row_1 + row_2 + row_3 + row_4
    return value(
        total,
        evidence=[
            embedded("2 Enter column D and column E totals................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_60",
    type="money",
    mode="copied",
)
def disposition_federal_depreciation_deduction_line_3(context):
    val = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_59",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("3 Enter amount from line 2, column E........................................................................................................"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("3 Enter amount from line 2, column E........................................................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_61",
    type="money",
    mode="copied",
)
def disposition_ny_depreciation_deduction_line_4(context):
    val = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_58",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("4 Enter amount from line 2, column D........................................................................................................"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("4 Enter amount from line 2, column D........................................................................................................"),
        ],
    )

@field_rule(
    target="ny.source_documents.it398_2025_fill_in.page_1.field_62",
    type="money",
    mode="calculated",
    provides="disposition_adjustment_amount",
)
def disposition_adjustment_amount_line_5(context):
    line_3 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_60",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ny.source_documents.it398_2025_fill_in.page_1.field_61",
        type="money",
        blank="zero",
    )
    return value(
        line_3 - line_4,
        evidence=[
            embedded("5 Subtract line 4 from line 3........................................................................................................................"),
        ],
    )
