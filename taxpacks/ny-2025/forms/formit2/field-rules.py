@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def page_1_field_1_employee_ssn_w2_record_1(context):
    val = fact(
        context,
        "employee_ssn.w2_record_1",
        type="text",
        label="Box a Employee’s Social Security number for this W-2 Record",
    )
    return value(
        val,
        evidence=[
            embedded("Box a\u2002 Employee’s Social Security number"),
            embedded("for this W-2 Record"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def page_1_field_2_employer_ein_w2_record_1(context):
    val = fact(
        context,
        "employer_ein.w2_record_1",
        type="text",
        label="Box b Employer identification number (EIN)",
    )
    return value(
        val,
        evidence=[embedded("Box b\u2002 Employer identification number (EIN)")],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def page_1_field_3_employer_name_w2_record_1(context):
    val = fact(
        context,
        "employer_name.w2_record_1",
        type="text",
        label="Box c Employer’s information Employer’s name",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("Employer’s name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def page_1_field_4_employer_street_address_w2_record_1(context):
    val = fact(
        context,
        "employer_street_address.w2_record_1",
        type="text",
        label="Box c Employer’s information Employer’s address (number and street)",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("Employer’s address (number and street)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def page_1_field_5_employer_city_w2_record_1(context):
    val = fact(
        context,
        "employer_city.w2_record_1",
        type="text",
        label="Box c Employer’s information City",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("City"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def page_1_field_6_employer_state_w2_record_1(context):
    val = fact(
        context,
        "employer_state.w2_record_1",
        type="text",
        label="Box c Employer’s information State",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("State"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def page_1_field_7_employer_zip_code_w2_record_1(context):
    val = fact(
        context,
        "employer_zip_code.w2_record_1",
        type="text",
        label="Box c Employer’s information ZIP code",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("ZIP code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def page_1_field_8_employer_country_w2_record_1(context):
    val = fact(
        context,
        "employer_country.w2_record_1",
        type="text",
        label="Box c Employer’s information Country",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("Country"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def page_1_field_9_wages_tips_other_compensation_w2_record_1(context):
    val = fact(
        context,
        "wages_tips_other_compensation.w2_record_1",
        type="money",
        label="Box 1 Wages, tips, other compensation",
    )
    return value(
        val,
        evidence=[
            embedded("Box 1\u2002 Wages, tips, other compensation"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_10",
    type="money",
    mode="user_entry",
)
def page_1_field_10_allocated_tips_w2_record_1(context):
    val = fact(
        context,
        "allocated_tips.w2_record_1",
        type="money",
        label="Box 8 Allocated tips",
    )
    return value(
        val,
        evidence=[
            embedded("Box 8\u2002 Allocated tips"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def page_1_field_11_dependent_care_benefits_w2_record_1(context):
    val = fact(
        context,
        "dependent_care_benefits.w2_record_1",
        type="money",
        label="Box 10 Dependent care benefits",
    )
    return value(
        val,
        evidence=[
            embedded("Box 10"),
            embedded("Dependent care benefits"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def page_1_field_12_nonqualified_plans_w2_record_1(context):
    val = fact(
        context,
        "nonqualified_plans.w2_record_1",
        type="money",
        label="Box 11 Nonqualified plans",
    )
    return value(
        val,
        evidence=[
            embedded("Box 11"),
            embedded("Nonqualified plans"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def page_1_field_13_box_12a_amount_w2_record_1(context):
    val = fact(
        context,
        "box_12a_amount.w2_record_1",
        type="money",
        label="Box 12a Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12a"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def page_1_field_14_box_12a_code_w2_record_1(context):
    val = fact(
        context,
        "box_12a_code.w2_record_1",
        type="text",
        label="Box 12a Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12a"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def page_1_field_15_box_12b_amount_w2_record_1(context):
    val = fact(
        context,
        "box_12b_amount.w2_record_1",
        type="money",
        label="Box 12b Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12b"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def page_1_field_16_box_12b_code_w2_record_1(context):
    val = fact(
        context,
        "box_12b_code.w2_record_1",
        type="text",
        label="Box 12b Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12b"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def page_1_field_17_box_12c_amount_w2_record_1(context):
    val = fact(
        context,
        "box_12c_amount.w2_record_1",
        type="money",
        label="Box 12c Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12c"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def page_1_field_18_box_12c_code_w2_record_1(context):
    val = fact(
        context,
        "box_12c_code.w2_record_1",
        type="text",
        label="Box 12c Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12c"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def page_1_field_19_box_12d_amount_w2_record_1(context):
    val = fact(
        context,
        "box_12d_amount.w2_record_1",
        type="money",
        label="Box 12d Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12d"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def page_1_field_20_box_12d_code_w2_record_1(context):
    val = fact(
        context,
        "box_12d_code.w2_record_1",
        type="text",
        label="Box 12d Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12d"),
            embedded("Code"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def page_1_field_21_statutory_employee_w2_record_1(context):
    val = fact(
        context,
        "statutory_employee.w2_record_1",
        type="boolean",
        label="Box 13 Statutory employee",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Statutory employee"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def page_1_field_22_retirement_plan_w2_record_1(context):
    val = fact(
        context,
        "retirement_plan.w2_record_1",
        type="boolean",
        label="Box 13 Retirement plan",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Retirement plan"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def page_1_field_23_third_party_sick_pay_w2_record_1(context):
    val = fact(
        context,
        "third_party_sick_pay.w2_record_1",
        type="boolean",
        label="Box 13 Third-party sick pay",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Third-party sick pay"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def page_1_field_24_box_14a_amount_w2_record_1(context):
    val = fact(
        context,
        "box_14a_amount.w2_record_1",
        type="money",
        label="Box 14a Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14a"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def page_1_field_25_box_14a_description_w2_record_1(context):
    val = fact(
        context,
        "box_14a_description.w2_record_1",
        type="text",
        label="Box 14a Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14a"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def page_1_field_26_box_14b_amount_w2_record_1(context):
    val = fact(
        context,
        "box_14b_amount.w2_record_1",
        type="money",
        label="Box 14b Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14b"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def page_1_field_27_box_14b_description_w2_record_1(context):
    val = fact(
        context,
        "box_14b_description.w2_record_1",
        type="text",
        label="Box 14b Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14b"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_28",
    type="money",
    mode="user_entry",
)
def page_1_field_28_box_14c_amount_w2_record_1(context):
    val = fact(
        context,
        "box_14c_amount.w2_record_1",
        type="money",
        label="Box 14c Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14c"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def page_1_field_29_box_14c_description_w2_record_1(context):
    val = fact(
        context,
        "box_14c_description.w2_record_1",
        type="text",
        label="Box 14c Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14c"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_30",
    type="money",
    mode="user_entry",
)
def page_1_field_30_box_14d_amount_w2_record_1(context):
    val = fact(
        context,
        "box_14d_amount.w2_record_1",
        type="money",
        label="Box 14d Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14d  Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def page_1_field_31_box_14d_description_w2_record_1(context):
    val = fact(
        context,
        "box_14d_description.w2_record_1",
        type="text",
        label="Box 14d Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14d  Amount"),
            embedded("Description"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_32",
    type="boolean",
    mode="user_entry",
)
def page_1_field_32_corrected_w2c_w2_record_1(context):
    val = fact(
        context,
        "corrected_w2c.w2_record_1",
        type="boolean",
        label="Corrected (W-2c)",
    )
    return value(
        val,
        evidence=[
            embedded("Corrected (W-2c)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def page_1_field_33_nys_wages_tips_w2_record_1(context):
    val = fact(
        context,
        "nys_wages_tips.w2_record_1",
        type="money",
        label="Box 16a NYS wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("NY State information:"),
            embedded("Box 16a NYS wages, tips, etc."),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def page_1_field_34_nys_income_tax_withheld_w2_record_1(context):
    val = fact(
        context,
        "nys_income_tax_withheld.w2_record_1",
        type="money",
        label="Box 17a NYS income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("NY State information:"),
            embedded("Box 17a NYS income tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def page_1_field_35_other_state_code_w2_record_1(context):
    val = fact(
        context,
        "other_state_code.w2_record_1",
        type="text",
        label="Other state information: Box 15b other state",
    )
    return value(
        val,
        evidence=[
            embedded("Other state information:"),
            embedded("Box 15b other state"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_36",
    type="money",
    mode="user_entry",
)
def page_1_field_36_other_state_wages_tips_w2_record_1(context):
    val = fact(
        context,
        "other_state_wages_tips.w2_record_1",
        type="money",
        label="Box 16b Other state wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("Other state information:"),
            embedded("Box 16b Other state wages, tips, etc."),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def page_1_field_37_other_state_income_tax_withheld_w2_record_1(context):
    val = fact(
        context,
        "other_state_income_tax_withheld.w2_record_1",
        type="money",
        label="Box 17b Other state income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("Other state information:"),
            embedded("Box 17b  Other state income tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def page_1_field_38_locality_a_local_wages_tips_w2_record_1(context):
    val = fact(
        context,
        "locality_a_local_wages_tips.w2_record_1",
        type="money",
        label="NYC and Yonkers information: Locality a Box 18 Local wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 18  Local wages, tips, etc."),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def page_1_field_39_locality_b_local_wages_tips_w2_record_1(context):
    val = fact(
        context,
        "locality_b_local_wages_tips.w2_record_1",
        type="money",
        label="NYC and Yonkers information: Locality b Box 18 Local wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 18  Local wages, tips, etc."),
            embedded("Locality b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_40",
    type="money",
    mode="user_entry",
)
def page_1_field_40_locality_a_local_income_tax_withheld_w2_record_1(context):
    val = fact(
        context,
        "locality_a_local_income_tax_withheld.w2_record_1",
        type="money",
        label="NYC and Yonkers information: Locality a Box 19 Local income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers"),
            embedded("Box 19  Local income tax withheld"),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def page_1_field_41_locality_b_local_income_tax_withheld_w2_record_1(context):
    val = fact(
        context,
        "locality_b_local_income_tax_withheld.w2_record_1",
        type="money",
        label="NYC and Yonkers information: Locality b Box 19 Local income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers"),
            embedded("Box 19  Local income tax withheld"),
            embedded("Locality b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_42",
    type="text",
    mode="user_entry",
)
def page_1_field_42_locality_a_locality_name_w2_record_1(context):
    val = fact(
        context,
        "locality_a_locality_name.w2_record_1",
        type="text",
        label="NYC and Yonkers information: Locality a Box 20 Locality name",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers"),
            embedded("Box 20  Locality name"),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def page_1_field_43_locality_b_locality_name_w2_record_1(context):
    val = fact(
        context,
        "locality_b_locality_name.w2_record_1",
        type="text",
        label="NYC and Yonkers information: Locality b Box 20 Locality name",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers"),
            embedded("Box 20  Locality name"),
            embedded("Locality b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_44",
    type="text",
    mode="user_entry",
)
def page_1_field_44_employee_ssn_w2_record_2(context):
    val = fact(
        context,
        "employee_ssn.w2_record_2",
        type="text",
        label="Box a Employee’s Social Security number for this W-2 Record",
    )
    return value(
        val,
        evidence=[
            embedded("W-2  Record 2"),
            embedded("Box a  Employee’s Social Security number"),
            embedded("for this W-2 Record"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def page_1_field_45_employer_ein_w2_record_2(context):
    val = fact(
        context,
        "employer_ein.w2_record_2",
        type="text",
        label="Box b Employer identification number (EIN)",
    )
    return value(
        val,
        evidence=[
            embedded("W-2  Record 2"),
            embedded("Box b  Employer identification number (EIN)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_46",
    type="text",
    mode="user_entry",
)
def page_1_field_46_employer_name_w2_record_2(context):
    val = fact(
        context,
        "employer_name.w2_record_2",
        type="text",
        label="Box c Employer’s information Employer’s name",
    )
    return value(
        val,
        evidence=[
            embedded("W-2  Record 2"),
            embedded("Box c  Employer’s information"),
            embedded("Employer’s name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def page_1_field_47_employer_street_address_w2_record_2(context):
    val = fact(
        context,
        "employer_street_address.w2_record_2",
        type="text",
        label="Box c Employer’s information Employer’s address (number and street)",
    )
    return value(
        val,
        evidence=[
            embedded("W-2  Record 2"),
            embedded("Box c  Employer’s information"),
            embedded("Employer’s address (number and street)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def page_1_field_48_employer_city_w2_record_2(context):
    val = fact(
        context,
        "employer_city.w2_record_2",
        type="text",
        label="Box c Employer’s information City",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("City"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_49",
    type="text",
    mode="user_entry",
)
def page_1_field_49_employer_state_w2_record_2(context):
    val = fact(
        context,
        "employer_state.w2_record_2",
        type="text",
        label="Box c Employer’s information State",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("State"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def page_1_field_50_employer_zip_code_w2_record_2(context):
    val = fact(
        context,
        "employer_zip_code.w2_record_2",
        type="text",
        label="Box c Employer’s information ZIP code",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("ZIP code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def page_1_field_51_employer_country_w2_record_2(context):
    val = fact(
        context,
        "employer_country.w2_record_2",
        type="text",
        label="Box c Employer’s information Country",
    )
    return value(
        val,
        evidence=[
            embedded("Box c\u2002 Employer’s information"),
            embedded("Country"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_52",
    type="money",
    mode="user_entry",
)
def page_1_field_52_wages_tips_other_compensation_w2_record_2(context):
    val = fact(
        context,
        "wages_tips_other_compensation.w2_record_2",
        type="money",
        label="Box 1 Wages, tips, other compensation",
    )
    return value(
        val,
        evidence=[
            embedded("Box 1\u2002 Wages, tips, other compensation"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_53",
    type="money",
    mode="user_entry",
)
def page_1_field_53_allocated_tips_w2_record_2(context):
    val = fact(
        context,
        "allocated_tips.w2_record_2",
        type="money",
        label="Box 8 Allocated tips",
    )
    return value(
        val,
        evidence=[
            embedded("Box 8\u2002 Allocated tips"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_54",
    type="money",
    mode="user_entry",
)
def page_1_field_54_dependent_care_benefits_w2_record_2(context):
    val = fact(
        context,
        "dependent_care_benefits.w2_record_2",
        type="money",
        label="Box 10 Dependent care benefits",
    )
    return value(
        val,
        evidence=[
            embedded("Box 10\u2002 Dependent care benefits"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_55",
    type="money",
    mode="user_entry",
)
def page_1_field_55_nonqualified_plans_w2_record_2(context):
    val = fact(
        context,
        "nonqualified_plans.w2_record_2",
        type="money",
        label="Box 11 Nonqualified plans",
    )
    return value(
        val,
        evidence=[
            embedded("Box 11\u2002 Nonqualified plans"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_56",
    type="money",
    mode="user_entry",
)
def page_1_field_56_box_12a_amount_w2_record_2(context):
    val = fact(
        context,
        "box_12a_amount.w2_record_2",
        type="money",
        label="Box 12a Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12a\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_57",
    type="text",
    mode="user_entry",
)
def page_1_field_57_box_12a_code_w2_record_2(context):
    val = fact(
        context,
        "box_12a_code.w2_record_2",
        type="text",
        label="Box 12a Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12a\u2002 Amount"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_58",
    type="money",
    mode="user_entry",
)
def page_1_field_58_box_12b_amount_w2_record_2(context):
    val = fact(
        context,
        "box_12b_amount.w2_record_2",
        type="money",
        label="Box 12b Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12b\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_59",
    type="text",
    mode="user_entry",
)
def page_1_field_59_box_12b_code_w2_record_2(context):
    val = fact(
        context,
        "box_12b_code.w2_record_2",
        type="text",
        label="Box 12b Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12b\u2002 Amount"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_60",
    type="money",
    mode="user_entry",
)
def page_1_field_60_box_12c_amount_w2_record_2(context):
    val = fact(
        context,
        "box_12c_amount.w2_record_2",
        type="money",
        label="Box 12c Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12c\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry",
)
def page_1_field_61_box_12c_code_w2_record_2(context):
    val = fact(
        context,
        "box_12c_code.w2_record_2",
        type="text",
        label="Box 12c Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12c\u2002 Amount"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_62",
    type="money",
    mode="user_entry",
)
def page_1_field_62_box_12d_amount_w2_record_2(context):
    val = fact(
        context,
        "box_12d_amount.w2_record_2",
        type="money",
        label="Box 12d Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12d\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_63",
    type="text",
    mode="user_entry",
)
def page_1_field_63_box_12d_code_w2_record_2(context):
    val = fact(
        context,
        "box_12d_code.w2_record_2",
        type="text",
        label="Box 12d Code",
    )
    return value(
        val,
        evidence=[
            embedded("Box 12d\u2002 Amount"),
            embedded("Code"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_64",
    type="boolean",
    mode="user_entry",
)
def page_1_field_64_statutory_employee_w2_record_2(context):
    val = fact(
        context,
        "statutory_employee.w2_record_2",
        type="boolean",
        label="Box 13 Statutory employee",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Statutory employee"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_65",
    type="boolean",
    mode="user_entry",
)
def page_1_field_65_retirement_plan_w2_record_2(context):
    val = fact(
        context,
        "retirement_plan.w2_record_2",
        type="boolean",
        label="Box 13 Retirement plan",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Retirement plan"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_66",
    type="boolean",
    mode="user_entry",
)
def page_1_field_66_third_party_sick_pay_w2_record_2(context):
    val = fact(
        context,
        "third_party_sick_pay.w2_record_2",
        type="boolean",
        label="Box 13 Third-party sick pay",
    )
    return value(
        val,
        evidence=[
            embedded("Box 13"),
            embedded("Third-party sick pay"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_67",
    type="money",
    mode="user_entry",
)
def page_1_field_67_box_14a_amount_w2_record_2(context):
    val = fact(
        context,
        "box_14a_amount.w2_record_2",
        type="money",
        label="Box 14a Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14a\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry",
)
def page_1_field_68_box_14a_description_w2_record_2(context):
    val = fact(
        context,
        "box_14a_description.w2_record_2",
        type="text",
        label="Box 14a Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14a\u2002 Amount"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_69",
    type="money",
    mode="user_entry",
)
def page_1_field_69_box_14b_amount_w2_record_2(context):
    val = fact(
        context,
        "box_14b_amount.w2_record_2",
        type="money",
        label="Box 14b Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14b\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_70",
    type="text",
    mode="user_entry",
)
def page_1_field_70_box_14b_description_w2_record_2(context):
    val = fact(
        context,
        "box_14b_description.w2_record_2",
        type="text",
        label="Box 14b Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14b\u2002 Amount"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_71",
    type="money",
    mode="user_entry",
)
def page_1_field_71_box_14c_amount_w2_record_2(context):
    val = fact(
        context,
        "box_14c_amount.w2_record_2",
        type="money",
        label="Box 14c Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14c\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry",
)
def page_1_field_72_box_14c_description_w2_record_2(context):
    val = fact(
        context,
        "box_14c_description.w2_record_2",
        type="text",
        label="Box 14c Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14c\u2002 Amount"),
            embedded("Description"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_73",
    type="money",
    mode="user_entry",
)
def page_1_field_73_box_14d_amount_w2_record_2(context):
    val = fact(
        context,
        "box_14d_amount.w2_record_2",
        type="money",
        label="Box 14d Amount",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14d\u2002 Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_74",
    type="text",
    mode="user_entry",
)
def page_1_field_74_box_14d_description_w2_record_2(context):
    val = fact(
        context,
        "box_14d_description.w2_record_2",
        type="text",
        label="Box 14d Description",
    )
    return value(
        val,
        evidence=[
            embedded("Box 14d\u2002 Amount"),
            embedded("Description"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_75",
    type="boolean",
    mode="user_entry",
)
def page_1_field_75_corrected_w2c_w2_record_2(context):
    val = fact(
        context,
        "corrected_w2c.w2_record_2",
        type="boolean",
        label="Corrected (W-2c)",
    )
    return value(
        val,
        evidence=[
            embedded("Corrected (W-2c)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_76",
    type="money",
    mode="user_entry",
)
def page_1_field_76_nys_wages_tips_w2_record_2(context):
    val = fact(
        context,
        "nys_wages_tips.w2_record_2",
        type="money",
        label="Box 16a NYS wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("Box 16a\u2002 NYS wages, tips, etc."),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_77",
    type="money",
    mode="user_entry",
)
def page_1_field_77_nys_income_tax_withheld_w2_record_2(context):
    val = fact(
        context,
        "nys_income_tax_withheld.w2_record_2",
        type="money",
        label="Box 17a NYS income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("Box 17a\u2002 NYS income tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_78",
    type="text",
    mode="user_entry",
)
def page_1_field_78_other_state_code_w2_record_2(context):
    val = fact(
        context,
        "other_state_code.w2_record_2",
        type="text",
        label="Other state information: Box 15b other state",
    )
    return value(
        val,
        evidence=[
            embedded("Other state information:"),
            embedded("Box 15b\nother state"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_79",
    type="money",
    mode="user_entry",
)
def page_1_field_79_other_state_wages_tips_w2_record_2(context):
    val = fact(
        context,
        "other_state_wages_tips.w2_record_2",
        type="money",
        label="Box 16b Other state wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("Box 16b\u2002 Other state wages, tips, etc."),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_80",
    type="money",
    mode="user_entry",
)
def page_1_field_80_other_state_income_tax_withheld_w2_record_2(context):
    val = fact(
        context,
        "other_state_income_tax_withheld.w2_record_2",
        type="money",
        label="Box 17b Other state income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("Other state information:"),
            embedded("Box 17b\u2002 Other state income tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_81",
    type="money",
    mode="user_entry",
)
def page_1_field_81_locality_a_local_wages_tips_w2_record_2(context):
    val = fact(
        context,
        "locality_a_local_wages_tips.w2_record_2",
        type="money",
        label="NYC and Yonkers information: Locality a Box 18 Local wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 18\u2002 Local wages, tips, etc."),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_82",
    type="money",
    mode="user_entry",
)
def page_1_field_82_locality_b_local_wages_tips_w2_record_2(context):
    val = fact(
        context,
        "locality_b_local_wages_tips.w2_record_2",
        type="money",
        label="NYC and Yonkers information: Locality b Box 18 Local wages, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 18\u2002 Local wages, tips, etc."),
            embedded("Locality b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_83",
    type="money",
    mode="user_entry",
)
def page_1_field_83_locality_a_local_income_tax_withheld_w2_record_2(context):
    val = fact(
        context,
        "locality_a_local_income_tax_withheld.w2_record_2",
        type="money",
        label="NYC and Yonkers information: Locality a Box 19 Local income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 19\u2002 Local income tax withheld"),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_84",
    type="money",
    mode="user_entry",
)
def page_1_field_84_locality_b_local_income_tax_withheld_w2_record_2(context):
    val = fact(
        context,
        "locality_b_local_income_tax_withheld.w2_record_2",
        type="money",
        label="NYC and Yonkers information: Locality b Box 19 Local income tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 19\u2002 Local income tax withheld"),
            embedded("Locality b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_85",
    type="text",
    mode="user_entry",
)
def page_1_field_85_locality_a_locality_name_w2_record_2(context):
    val = fact(
        context,
        "locality_a_locality_name.w2_record_2",
        type="text",
        label="NYC and Yonkers information: Locality a Box 20 Locality name",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers\ninformation (see instr.):"),
            embedded("Box 20\u2002 Locality name"),
            embedded("Locality a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it2_2025_fill_in.page_1.field_86",
    type="text",
    mode="user_entry",
)
def page_1_field_86_locality_b_locality_name_w2_record_2(context):
    val = fact(
        context,
        "locality_b_locality_name.w2_record_2",
        type="text",
        label="NYC and Yonkers information: Locality b Box 20 Locality name",
    )
    return value(
        val,
        evidence=[
            embedded("NYC and Yonkers"),
            embedded("information (see instr.):"),
            embedded("Box 20\u2002 Locality name"),
            embedded("Locality b"),
        ],
    )
