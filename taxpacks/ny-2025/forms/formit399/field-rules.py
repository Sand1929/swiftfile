@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def it399_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def it399_identifying_number(context):
    number = fact(
        context,
        "identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(
        number, evidence=[embedded("Identifying number as shown on return")]
    )

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def return_type_it201(context):
    selected = choice(
        context,
        "return_filed",
        label="Return type filed",
        options={
            "IT-201": "IT-201, Resident",
            "IT-203": "IT-203, Nonresident and part-year resident",
            "IT-204": "IT-204, Partnership",
            "IT-205": "IT-205, Fiduciary",
        },
    )
    if selected == "IT-201":
        return value("IT-201", evidence=[embedded("IT-201, Resident")])
    return no_value(evidence=[embedded("IT-201, Resident")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def return_type_it203(context):
    selected = choice(
        context,
        "return_filed",
        label="Return type filed",
        options={
            "IT-201": "IT-201, Resident",
            "IT-203": "IT-203, Nonresident and part-year resident",
            "IT-204": "IT-204, Partnership",
            "IT-205": "IT-205, Fiduciary",
        },
    )
    if selected == "IT-203":
        return value(
            "IT-203",
            evidence=[embedded("IT-203, Nonresident and part-year resident")],
        )
    return no_value(
        evidence=[embedded("IT-203, Nonresident and part-year resident")]
    )


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_5",
    type="choice",
    mode="choice",
)
def return_type_it204(context):
    selected = choice(
        context,
        "return_filed",
        label="Return type filed",
        options={
            "IT-201": "IT-201, Resident",
            "IT-203": "IT-203, Nonresident and part-year resident",
            "IT-204": "IT-204, Partnership",
            "IT-205": "IT-205, Fiduciary",
        },
    )
    if selected == "IT-204":
        return value("IT-204", evidence=[embedded("IT-204, Partnership")])
    return no_value(evidence=[embedded("IT-204, Partnership")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_6",
    type="choice",
    mode="choice",
)
def return_type_it205(context):
    selected = choice(
        context,
        "return_filed",
        label="Return type filed",
        options={
            "IT-201": "IT-201, Resident",
            "IT-203": "IT-203, Nonresident and part-year resident",
            "IT-204": "IT-204, Partnership",
            "IT-205": "IT-205, Fiduciary",
        },
    )
    if selected == "IT-205":
        return value("IT-205", evidence=[embedded("IT-205, Fiduciary")])
    return no_value(evidence=[embedded("IT-205, Fiduciary")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def property_description_property_1(context):
    desc = fact(
        context,
        "property_description.property_1",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_8",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_property_1(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_1",
        type="date",
        label="Date placed in service (mmddyyyy)",
    )
    return value(date_val, evidence=[embedded("Date placed")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def depreciable_basis_property_1(context):
    basis = fact(
        context,
        "depreciable_basis.property_1",
        type="money",
        label="Depreciable basis",
    )
    return value(basis, evidence=[embedded("Depreciable")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def depreciation_method_property_1(context):
    method = fact(
        context,
        "depreciation_method.property_1",
        type="text",
        label="Depreciation method",
    )
    return value(method, evidence=[embedded("Depr.")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def life_or_rate_property_1(context):
    rate_val = fact(
        context,
        "life_or_rate.property_1",
        type="text",
        label="Life or rate",
    )
    return value(rate_val, evidence=[embedded("Life or")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def ny_depreciation_property_1(context):
    ny_depr = fact(
        context,
        "ny_depreciation.property_1",
        type="money",
        label="New York depreciation",
    )
    return value(ny_depr, evidence=[embedded("New York")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def federal_acrs_deduction_property_1(context):
    deduction = fact(
        context,
        "federal_acrs_deduction.property_1",
        type="money",
        label="Federal ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Federal ACRS")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def property_description_property_2(context):
    desc = fact(
        context,
        "property_description.property_2",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_15",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_property_2(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_2",
        type="date",
        label="Date placed in service (mmddyyyy)",
    )
    return value(date_val, evidence=[embedded("Date placed")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def depreciable_basis_property_2(context):
    basis = fact(
        context,
        "depreciable_basis.property_2",
        type="money",
        label="Depreciable basis",
    )
    return value(basis, evidence=[embedded("Depreciable")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def depreciation_method_property_2(context):
    method = fact(
        context,
        "depreciation_method.property_2",
        type="text",
        label="Depreciation method",
    )
    return value(method, evidence=[embedded("Depr.")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def life_or_rate_property_2(context):
    rate_val = fact(
        context,
        "life_or_rate.property_2",
        type="text",
        label="Life or rate",
    )
    return value(rate_val, evidence=[embedded("Life or")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def ny_depreciation_property_2(context):
    ny_depr = fact(
        context,
        "ny_depreciation.property_2",
        type="money",
        label="New York depreciation",
    )
    return value(ny_depr, evidence=[embedded("New York")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def federal_acrs_deduction_property_2(context):
    deduction = fact(
        context,
        "federal_acrs_deduction.property_2",
        type="money",
        label="Federal ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Federal ACRS")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def property_description_property_3(context):
    desc = fact(
        context,
        "property_description.property_3",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_22",
    type="date",
    mode="user_entry",
)
def date_placed_in_service_property_3(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_3",
        type="date",
        label="Date placed in service (mmddyyyy)",
    )
    return value(date_val, evidence=[embedded("Date placed")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def depreciable_basis_property_3(context):
    basis = fact(
        context,
        "depreciable_basis.property_3",
        type="money",
        label="Depreciable basis",
    )
    return value(basis, evidence=[embedded("Depreciable")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def depreciation_method_property_3(context):
    method = fact(
        context,
        "depreciation_method.property_3",
        type="text",
        label="Depreciation method",
    )
    return value(method, evidence=[embedded("Depr.")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def life_or_rate_property_3(context):
    rate_val = fact(
        context,
        "life_or_rate.property_3",
        type="text",
        label="Life or rate",
    )
    return value(rate_val, evidence=[embedded("Life or")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def ny_depreciation_property_3(context):
    ny_depr = fact(
        context,
        "ny_depreciation.property_3",
        type="money",
        label="New York depreciation",
    )
    return value(ny_depr, evidence=[embedded("New York")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_27",
    type="money",
    mode="user_entry",
)
def federal_acrs_deduction_property_3(context):
    deduction = fact(
        context,
        "federal_acrs_deduction.property_3",
        type="money",
        label="Federal ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Federal ACRS")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_ny_depreciation",
)
def total_ny_depreciation(context):
    f1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_12",
        type="money",
    )
    f2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_19",
        type="money",
    )
    f3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_26",
        type="money",
    )
    ev = embedded(
        "1 Enter column F and column G totals................................................................"
    )
    if f1 is None and f2 is None and f3 is None:
        return no_value(evidence=[ev])
    val1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    val2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_19",
        type="money",
        blank="zero",
    )
    val3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_26",
        type="money",
        blank="zero",
    )
    return value(val1 + val2 + val3, evidence=[ev])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_federal_acrs_deduction",
)
def total_federal_acrs_deduction(context):
    g1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_13",
        type="money",
    )
    g2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_20",
        type="money",
    )
    g3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_27",
        type="money",
    )
    ev = embedded(
        "1 Enter column F and column G totals................................................................"
    )
    if g1 is None and g2 is None and g3 is None:
        return no_value(evidence=[ev])
    val1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_13",
        type="money",
        blank="zero",
    )
    val2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    val3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_27",
        type="money",
        blank="zero",
    )
    return value(val1 + val2 + val3, evidence=[ev])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_30",
    type="boolean",
    mode="user_entry",
)
def claimed_investment_credit(context):
    flag = fact(
        context,
        "claimed_investment_credit_flag",
        type="boolean",
        label="Mark an X in the box if you claimed an investment credit on Form IT-212, Investment Credit, for any property listed below (see instructions)",
    )
    return value(
        flag,
        evidence=[
            embedded(
                "Mark an X in the box if you claimed an investment credit on Form IT-212, Investment Credit, for any property listed"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def disposition_property_description_1(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_1",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_32",
    type="date",
    mode="user_entry",
)
def disposition_date_1(context):
    disp_date = fact(
        context,
        "disposition_date.disposition_property_1",
        type="date",
        label="Date of disposition",
    )
    return value(disp_date, evidence=[embedded("Date of")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_33",
    type="text",
    mode="user_entry",
)
def disposition_method_1(context):
    method = fact(
        context,
        "disposition_method.disposition_property_1",
        type="text",
        label="Method of disposition",
    )
    return value(method, evidence=[embedded("Method of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def disposition_ny_depreciation_1(context):
    depr = fact(
        context,
        "disposition_ny_depreciation.disposition_property_1",
        type="money",
        label="Amount of New York depreciation",
    )
    return value(depr, evidence=[embedded("Amount of New")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def disposition_federal_acrs_deduction_1(context):
    deduction = fact(
        context,
        "disposition_federal_acrs_deduction.disposition_property_1",
        type="money",
        label="Amount of ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Amount of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def disposition_property_description_2(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_2",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_37",
    type="date",
    mode="user_entry",
)
def disposition_date_2(context):
    disp_date = fact(
        context,
        "disposition_date.disposition_property_2",
        type="date",
        label="Date of disposition",
    )
    return value(disp_date, evidence=[embedded("Date of")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def disposition_method_2(context):
    method = fact(
        context,
        "disposition_method.disposition_property_2",
        type="text",
        label="Method of disposition",
    )
    return value(method, evidence=[embedded("Method of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def disposition_ny_depreciation_2(context):
    depr = fact(
        context,
        "disposition_ny_depreciation.disposition_property_2",
        type="money",
        label="Amount of New York depreciation",
    )
    return value(depr, evidence=[embedded("Amount of New")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_40",
    type="money",
    mode="user_entry",
)
def disposition_federal_acrs_deduction_2(context):
    deduction = fact(
        context,
        "disposition_federal_acrs_deduction.disposition_property_2",
        type="money",
        label="Amount of ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Amount of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_41",
    type="text",
    mode="user_entry",
)
def disposition_property_description_3(context):
    desc = fact(
        context,
        "disposition_property_description.disposition_property_3",
        type="text",
        label="Description of property",
        description="Description of property (submit schedule if needed)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_42",
    type="date",
    mode="user_entry",
)
def disposition_date_3(context):
    disp_date = fact(
        context,
        "disposition_date.disposition_property_3",
        type="date",
        label="Date of disposition",
    )
    return value(disp_date, evidence=[embedded("Date of")])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def disposition_method_3(context):
    method = fact(
        context,
        "disposition_method.disposition_property_3",
        type="text",
        label="Method of disposition",
    )
    return value(method, evidence=[embedded("Method of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def disposition_ny_depreciation_3(context):
    depr = fact(
        context,
        "disposition_ny_depreciation.disposition_property_3",
        type="money",
        label="Amount of New York depreciation",
    )
    return value(depr, evidence=[embedded("Amount of New")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_45",
    type="money",
    mode="user_entry",
)
def disposition_federal_acrs_deduction_3(context):
    deduction = fact(
        context,
        "disposition_federal_acrs_deduction.disposition_property_3",
        type="money",
        label="Amount of ACRS deduction",
    )
    return value(deduction, evidence=[embedded("Amount of")])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_46",
    type="money",
    mode="calculated",
    provides="total_disposition_ny_depreciation",
)
def total_disposition_ny_depreciation(context):
    d1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_34",
        type="money",
    )
    d2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_39",
        type="money",
    )
    d3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_44",
        type="money",
    )
    ev = embedded(
        "2 Enter column D and column E totals................................................................"
    )
    if d1 is None and d2 is None and d3 is None:
        return no_value(evidence=[ev])
    val1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    val2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_39",
        type="money",
        blank="zero",
    )
    val3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_44",
        type="money",
        blank="zero",
    )
    return value(val1 + val2 + val3, evidence=[ev])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_47",
    type="money",
    mode="calculated",
    provides="total_disposition_federal_acrs_deduction",
)
def total_disposition_federal_acrs_deduction(context):
    e1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_35",
        type="money",
    )
    e2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_40",
        type="money",
    )
    e3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_45",
        type="money",
    )
    ev = embedded(
        "2 Enter column D and column E totals................................................................"
    )
    if e1 is None and e2 is None and e3 is None:
        return no_value(evidence=[ev])
    val1 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    val2 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    val3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_45",
        type="money",
        blank="zero",
    )
    return value(val1 + val2 + val3, evidence=[ev])

@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_48",
    type="money",
    mode="calculated",
    provides="disposition_adjustment_larger_amount",
)
def disposition_adjustment_larger_amount(context):
    col_d = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_46",
        type="money",
    )
    col_e = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_47",
        type="money",
    )
    ev = embedded(
        "3 Enter amount from line 2, column D or column E, whichever is larger...................................................."
    )
    if col_d is None and col_e is None:
        return no_value(evidence=[ev])
    d_val = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_46",
        type="money",
        blank="zero",
    )
    e_val = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    return value(max(d_val, e_val), evidence=[ev])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_49",
    type="money",
    mode="calculated",
    provides="disposition_adjustment_smaller_amount",
)
def disposition_adjustment_smaller_amount(context):
    col_d = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_46",
        type="money",
    )
    col_e = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_47",
        type="money",
    )
    ev = embedded(
        "4 Enter amount from line 2, column D or column E, whichever is smaller.................................................."
    )
    if col_d is None and col_e is None:
        return no_value(evidence=[ev])
    d_val = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_46",
        type="money",
        blank="zero",
    )
    e_val = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    return value(min(d_val, e_val), evidence=[ev])


@field_rule(
    target="ny.source_documents.it399_2025_fill_in.page_1.field_50",
    type="money",
    mode="calculated",
    provides="disposition_adjustment_net_amount",
)
def disposition_adjustment_net_amount(context):
    line_3 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_48",
        type="money",
    )
    line_4 = field(
        context,
        "ny.source_documents.it399_2025_fill_in.page_1.field_49",
        type="money",
    )
    ev = embedded(
        "5 Subtract line 4 from line 3........................................................................................................................"
    )
    if line_3 is None or line_4 is None:
        return no_value(evidence=[ev])
    return value(line_3 - line_4, evidence=[ev])
