@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_1", type="text", mode="copied")
def name_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on return")
    if name is None:
        return no_value(evidence=[embedded("Name as shown on return")])
    return value(name, evidence=[embedded("Name as shown on return")])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_2", type="date", mode="copied")
def tax_year_ending(context):
    end_date = fact(context, "tax_year_end_date", type="date", label="Tax year ending (mmddyyyy)")
    if end_date is None:
        return no_value(evidence=[embedded("Tax year ending (mmddyyyy)")])
    return value(end_date, evidence=[embedded("Tax year ending (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_3", type="text", mode="copied")
def social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social security number")
    if ssn is None:
        return no_value(evidence=[embedded("Social security number")])
    return value(ssn, evidence=[embedded("Social security number")])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def business_allocation_nys(context):
    selected = choice(
        context,
        "business_allocation_type",
        label="Business allocation for",
        options={
            "nys": "NYS",
            "mctd_zone_1": "MCTD Zone 1",
            "mctd_zone_2": "MCTD Zone 2",
        },
    )
    cite = embedded("A Business allocation for (see instructions)....................................................... NYS")
    if selected == "nys":
        return value("nys", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def business_allocation_mctd_zone_1(context):
    selected = choice(
        context,
        "business_allocation_type",
        label="Business allocation for",
        options={
            "nys": "NYS",
            "mctd_zone_1": "MCTD Zone 1",
            "mctd_zone_2": "MCTD Zone 2",
        },
    )
    cite = embedded("MCTD Zone 1")
    if selected == "mctd_zone_1":
        return value("mctd_zone_1", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def business_allocation_mctd_zone_2(context):
    selected = choice(
        context,
        "business_allocation_type",
        label="Business allocation for",
        options={
            "nys": "NYS",
            "mctd_zone_1": "MCTD Zone 1",
            "mctd_zone_2": "MCTD Zone 2",
        },
    )
    cite = embedded("MCTD Zone 2")
    if selected == "mctd_zone_2":
        return value("mctd_zone_2", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def business_place_street_address_1(context):
    street_address = fact(
        context,
        "business_place_street_address.business_place_1",
        type="text",
        label="Schedule A – 1 – Street address",
    )
    cite = embedded("1 – Street address")
    if street_address is None:
        return no_value(evidence=[cite])
    return value(street_address, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def business_place_city_state_1(context):
    city_state = fact(
        context,
        "business_place_city_state.business_place_1",
        type="text",
        label="Schedule A – 2 – City and state",
    )
    cite = embedded("2 – City and state")
    if city_state is None:
        return no_value(evidence=[cite])
    return value(city_state, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def business_place_description_1(context):
    desc = fact(
        context,
        "business_place_description.business_place_1",
        type="text",
        label="Schedule A – 3 – Description (see instructions)",
    )
    cite = embedded("3 – Description (see instructions)")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def business_place_street_address_2(context):
    street_address = fact(
        context,
        "business_place_street_address.business_place_2",
        type="text",
        label="Schedule A – 1 – Street address",
    )
    cite = embedded("1 – Street address")
    if street_address is None:
        return no_value(evidence=[cite])
    return value(street_address, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def business_place_city_state_2(context):
    city_state = fact(
        context,
        "business_place_city_state.business_place_2",
        type="text",
        label="Schedule A – 2 – City and state",
    )
    cite = embedded("2 – City and state")
    if city_state is None:
        return no_value(evidence=[cite])
    return value(city_state, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def business_place_description_2(context):
    desc = fact(
        context,
        "business_place_description.business_place_2",
        type="text",
        label="Schedule A – 3 – Description (see instructions)",
    )
    cite = embedded("3 – Description (see instructions)")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def business_place_street_address_3(context):
    street_address = fact(
        context,
        "business_place_street_address.business_place_3",
        type="text",
        label="Schedule A – 1 – Street address",
    )
    cite = embedded("1 – Street address")
    if street_address is None:
        return no_value(evidence=[cite])
    return value(street_address, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def business_place_city_state_3(context):
    city_state = fact(
        context,
        "business_place_city_state.business_place_3",
        type="text",
        label="Schedule A – 2 – City and state",
    )
    cite = embedded("2 – City and state")
    if city_state is None:
        return no_value(evidence=[cite])
    return value(city_state, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def business_place_description_3(context):
    desc = fact(
        context,
        "business_place_description.business_place_3",
        type="text",
        label="Schedule A – 3 – Description (see instructions)",
    )
    cite = embedded("3 – Description (see instructions)")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def business_place_street_address_4(context):
    street_address = fact(
        context,
        "business_place_street_address.business_place_4",
        type="text",
        label="Schedule A – 1 – Street address",
    )
    cite = embedded("1 – Street address")
    if street_address is None:
        return no_value(evidence=[cite])
    return value(street_address, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def business_place_city_state_4(context):
    city_state = fact(
        context,
        "business_place_city_state.business_place_4",
        type="text",
        label="Schedule A – 2 – City and state",
    )
    cite = embedded("2 – City and state")
    if city_state is None:
        return no_value(evidence=[cite])
    return value(city_state, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def business_place_description_4(context):
    desc = fact(
        context,
        "business_place_description.business_place_4",
        type="text",
        label="Schedule A – 3 – Description (see instructions)",
    )
    cite = embedded("3 – Description (see instructions)")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_19", type="boolean", mode="user_entry")
def income_determined_from_books(context):
    val = fact(
        context,
        "business_income_determined_from_books_ind",
        type="boolean",
        label="Income (or net earnings from self-employment) determined from books",
    )
    cite = embedded("Income (or net earnings from self-employment) determined from books (see instructions)")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def real_property_owned_total(context):
    amount = fact(
        context,
        "real_property_owned_total_amount",
        type="money",
        label="1 Real property owned – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("1 Real property owned................................")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_21", type="money", mode="user_entry")
def real_property_owned_nys_mctd(context):
    amount = fact(
        context,
        "real_property_owned_nys_mctd_amount",
        type="money",
        label="1 Real property owned – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("1 Real property owned................................")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_22", type="money", mode="user_entry")
def real_property_rented_total(context):
    amount = fact(
        context,
        "real_property_rented_total_amount",
        type="money",
        label="2 Real property rented from others – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("2 Real property rented from others.............")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_23", type="money", mode="user_entry")
def real_property_rented_nys_mctd(context):
    amount = fact(
        context,
        "real_property_rented_nys_mctd_amount",
        type="money",
        label="2 Real property rented from others – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("2 Real property rented from others.............")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def tangible_personal_property_owned_total(context):
    amount = fact(
        context,
        "tangible_personal_property_owned_total_amount",
        type="money",
        label="3 Tangible personal property owned – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("3 Tangible personal property owned...........")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_25", type="money", mode="user_entry")
def tangible_personal_property_owned_nys_mctd(context):
    amount = fact(
        context,
        "tangible_personal_property_owned_nys_mctd_amount",
        type="money",
        label="3 Tangible personal property owned – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("3 Tangible personal property owned...........")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def tangible_personal_property_rented_total(context):
    amount = fact(
        context,
        "tangible_personal_property_rented_total_amount",
        type="money",
        label="3a Tangible personal property rented from others – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("3a Tangible personal property rented from others 3a")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="ny.source_documents.it203a_2025_fill_in.page_1.field_27", type="money", mode="user_entry")
def tangible_personal_property_rented_nys_mctd(context):
    amount = fact(
        context,
        "tangible_personal_property_rented_nys_mctd_amount",
        type="money",
        label="3a Tangible personal property rented from others – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("3a Tangible personal property rented from others 3a")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="property_total_amount",
)
def property_percentage_column_a(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Add lines 1 through 3a in Columns A and B and enter the totals\non line 4.",
    )
    line_1 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_20",
        type="money",
    )
    line_2 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_3 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_24",
        type="money",
    )
    line_3a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_26",
        type="money",
    )
    if line_1 is None and line_2 is None and line_3 is None and line_3a is None:
        return no_value(evidence=[cite])
    total = (
        field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_20",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_22",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_24",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_26",
            type="money",
            blank="zero",
        )
    )
    return value(total, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_29",
    type="money",
    mode="calculated",
    provides="property_nys_mctd_amount",
)
def property_percentage_column_b(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Add lines 1 through 3a in Columns A and B and enter the totals\non line 4.",
    )
    col_a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_28",
        type="money",
    )
    line_1 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_21",
        type="money",
    )
    line_2 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_23",
        type="money",
    )
    line_3 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_25",
        type="money",
    )
    line_3a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_27",
        type="money",
    )
    if (
        col_a is None
        and line_1 is None
        and line_2 is None
        and line_3 is None
        and line_3a is None
    ):
        return no_value(evidence=[cite])
    total = (
        field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_21",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_23",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_25",
            type="money",
            blank="zero",
        )
        + field(
            context,
            "ny.source_documents.it203a_2025_fill_in.page_1.field_27",
            type="money",
            blank="zero",
        )
    )
    return value(total, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_30",
    type="rate",
    mode="calculated",
    provides="property_percentage",
)
def property_percentage_column_c(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Divide the Column B total by the Column A total. Round the\nresult to the fourth decimal place and enter it as a percentage in\nColumn C.",
    )
    col_a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_28",
        type="money",
    )
    col_b = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_29",
        type="money",
    )
    if col_a is None or col_b is None or col_a <= 0:
        return no_value(evidence=[cite])
    return value(min(1.0, max(0.0, round_rate(col_b / col_a, 4))), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_31",
    type="money",
    mode="user_entry",
)
def payroll_total(context):
    amount = fact(
        context,
        "payroll_total_amount",
        type="money",
        label="5 Payroll percentage (see instructions) – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("5 Payroll percentage (see instructions)")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_32",
    type="money",
    mode="user_entry",
)
def payroll_nys_mctd(context):
    amount = fact(
        context,
        "payroll_nys_mctd_amount",
        type="money",
        label="5 Payroll percentage (see instructions) – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("5 Payroll percentage (see instructions)")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_33",
    type="rate",
    mode="calculated",
    provides="payroll_percentage",
)
def payroll_percentage_column_c(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Divide the Column B amount by the Column A amount.\nRound the result to the fourth decimal place and enter it as a\npercentage in Column C.",
    )
    col_a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_31",
        type="money",
    )
    col_b = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_32",
        type="money",
    )
    if col_a is None or col_b is None or col_a <= 0:
        return no_value(evidence=[cite])
    return value(min(1.0, max(0.0, round_rate(col_b / col_a, 4))), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def gross_income_total(context):
    amount = fact(
        context,
        "gross_income_total_amount",
        type="money",
        label="6 Gross income percentage (see instructions) – Column A Totals – in and out of New York State (or MCTD [Zone 1 or Zone 2])",
    )
    cite = embedded("6 Gross income percentage (see instructions)")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def gross_income_nys_mctd(context):
    amount = fact(
        context,
        "gross_income_nys_mctd_amount",
        type="money",
        label="6 Gross income percentage (see instructions) – Column B New York State (or MCTD [Zone 1 or Zone 2]) amounts",
    )
    cite = embedded("6 Gross income percentage (see instructions)")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_36",
    type="rate",
    mode="calculated",
    provides="gross_income_percentage",
)
def gross_income_percentage_column_c(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Divide the Column B amount by the Column A amount.\nRound the result to the fourth decimal place and enter it as a\npercentage in Column C.",
    )
    col_a = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_34",
        type="money",
    )
    col_b = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_35",
        type="money",
    )
    if col_a is None or col_b is None or col_a <= 0:
        return no_value(evidence=[cite])
    return value(min(1.0, max(0.0, round_rate(col_b / col_a, 4))), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_37",
    type="rate",
    mode="calculated",
    provides="total_percentages",
)
def total_of_percentages(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Add lines 4, 5, and 6 in Column C and enter the total.",
    )
    line_4 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_30",
        type="rate",
    )
    line_5 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_33",
        type="rate",
    )
    line_6 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_36",
        type="rate",
    )
    if line_4 is None and line_5 is None and line_6 is None:
        return no_value(evidence=[cite])
    total = 0
    if line_4 is not None:
        total = total + line_4
    if line_5 is not None:
        total = total + line_5
    if line_6 is not None:
        total = total + line_6
    return value(total, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_38",
    type="rate",
    mode="calculated",
    provides="business_allocation_percentage",
)
def business_allocation_percentage(context):
    cite = instruction(
        "ny.source_documents.it203ai_2025.section_0005",
        "Divide line 7 by three (or by the actual number of percentages\nif less than three). Round the result to the fourth decimal place\nand enter the result as a percentage.",
    )
    line_7 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_37",
        type="rate",
    )
    if line_7 is None:
        return no_value(evidence=[cite])
    line_4 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_30",
        type="rate",
    )
    line_5 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_33",
        type="rate",
    )
    line_6 = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_36",
        type="rate",
    )
    count = 0
    if line_4 is not None:
        count = count + 1
    if line_5 is not None:
        count = count + 1
    if line_6 is not None:
        count = count + 1
    if count == 0:
        return no_value(evidence=[cite])
    return value(line_7 / count, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_39",
    type="text",
    mode="user_entry",
)
def allocated_business_income_line_number_row_1(context):
    line_num = fact(
        context,
        "allocated_business_income_form_it203_line_number.allocated_item_1",
        type="text",
        label="Line number",
    )
    cite = embedded("Line number")
    if line_num is None:
        return no_value(evidence=[cite])
    return value(line_num, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_40",
    type="money",
    mode="user_entry",
)
def allocated_business_income_federal_amount_row_1(context):
    amount = fact(
        context,
        "allocated_business_income_federal_amount.allocated_item_1",
        type="money",
        label="Federal amount",
    )
    cite = embedded("$")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_41",
    type="rate",
    mode="copied",
)
def allocated_business_income_percentage_row_1(context):
    pct = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_38",
        type="rate",
    )
    cite = embedded("% (line 8) = $")
    if pct is None:
        return no_value(evidence=[cite])
    return value(pct, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_42",
    type="money",
    mode="calculated",
    provides="allocated_business_income_nys_amount_row_1",
)
def allocated_business_income_nys_amount_row_1(context):
    cite = embedded("Line number $ .00 X % (line 8) = $ .00")
    fed_amount = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_40",
        type="money",
    )
    percentage = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_41",
        type="rate",
    )
    if fed_amount is None or percentage is None:
        return no_value(evidence=[cite])
    return value(round_cents(fed_amount * percentage), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def allocated_business_income_line_number_row_2(context):
    line_num = fact(
        context,
        "allocated_business_income_form_it203_line_number.allocated_item_2",
        type="text",
        label="Line number",
    )
    cite = embedded("Line number")
    if line_num is None:
        return no_value(evidence=[cite])
    return value(line_num, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def allocated_business_income_federal_amount_row_2(context):
    amount = fact(
        context,
        "allocated_business_income_federal_amount.allocated_item_2",
        type="money",
        label="Federal amount",
    )
    cite = embedded("$")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_45",
    type="rate",
    mode="copied",
)
def allocated_business_income_percentage_row_2(context):
    pct = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_38",
        type="rate",
    )
    cite = embedded("% (line 8) = $")
    if pct is None:
        return no_value(evidence=[cite])
    return value(pct, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_46",
    type="money",
    mode="calculated",
    provides="allocated_business_income_nys_amount_row_2",
)
def allocated_business_income_nys_amount_row_2(context):
    cite = embedded("Line number $ .00 X % (line 8) = $ .00")
    fed_amount = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_44",
        type="money",
    )
    percentage = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_45",
        type="rate",
    )
    if fed_amount is None or percentage is None:
        return no_value(evidence=[cite])
    return value(round_cents(fed_amount * percentage), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def allocated_business_income_line_number_row_3(context):
    line_num = fact(
        context,
        "allocated_business_income_form_it203_line_number.allocated_item_3",
        type="text",
        label="Line number",
    )
    cite = embedded("Line number")
    if line_num is None:
        return no_value(evidence=[cite])
    return value(line_num, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_48",
    type="money",
    mode="user_entry",
)
def allocated_business_income_federal_amount_row_3(context):
    amount = fact(
        context,
        "allocated_business_income_federal_amount.allocated_item_3",
        type="money",
        label="Federal amount",
    )
    cite = embedded("$")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_49",
    type="rate",
    mode="copied",
)
def allocated_business_income_percentage_row_3(context):
    pct = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_38",
        type="rate",
    )
    cite = embedded("% (line 8)")
    if pct is None:
        return no_value(evidence=[cite])
    return value(pct, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_50",
    type="money",
    mode="calculated",
    provides="allocated_business_income_nys_amount_row_3",
)
def allocated_business_income_nys_amount_row_3(context):
    cite = embedded("Line number $ .00 X % (line 8) = $ .00")
    fed_amount = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_48",
        type="money",
    )
    percentage = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_49",
        type="rate",
    )
    if fed_amount is None or percentage is None:
        return no_value(evidence=[cite])
    return value(round_cents(fed_amount * percentage), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def allocated_business_income_line_number_row_4(context):
    line_num = fact(
        context,
        "allocated_business_income_form_it203_line_number.allocated_item_4",
        type="text",
        label="Line number",
    )
    cite = embedded("Line number")
    if line_num is None:
        return no_value(evidence=[cite])
    return value(line_num, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_52",
    type="money",
    mode="user_entry",
)
def allocated_business_income_federal_amount_row_4(context):
    amount = fact(
        context,
        "allocated_business_income_federal_amount.allocated_item_4",
        type="money",
        label="Federal amount",
    )
    cite = embedded("$")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_53",
    type="rate",
    mode="copied",
)
def allocated_business_income_percentage_row_4(context):
    pct = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_38",
        type="rate",
    )
    cite = embedded("% (line 8)")
    if pct is None:
        return no_value(evidence=[cite])
    return value(pct, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_54",
    type="money",
    mode="calculated",
    provides="allocated_business_income_nys_amount_row_4",
)
def allocated_business_income_nys_amount_row_4(context):
    cite = embedded("Line number $ .00 X % (line 8) = $ .00")
    fed_amount = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_52",
        type="money",
    )
    percentage = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_53",
        type="rate",
    )
    if fed_amount is None or percentage is None:
        return no_value(evidence=[cite])
    return value(round_cents(fed_amount * percentage), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_55",
    type="money",
    mode="user_entry",
)
def net_earnings_from_self_employment_total(context):
    amount = fact(
        context,
        "net_earnings_from_self_employment_total_amount",
        type="money",
        label="10 Allocation of net earnings from self-employment to Zone 1 or Zone 2 of the MCTD – Net earnings",
    )
    cite = embedded("Net earnings $ .00 X % (line 8) = $ .00")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_56",
    type="rate",
    mode="copied",
)
def net_earnings_allocation_percentage(context):
    pct = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_38",
        type="rate",
    )
    cite = embedded("% (line 8) = $")
    if pct is None:
        return no_value(evidence=[cite])
    return value(pct, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203a_2025_fill_in.page_1.field_57",
    type="money",
    mode="calculated",
    provides="allocated_net_earnings_from_self_employment_mctd_amount",
)
def allocated_net_earnings_from_self_employment_mctd_amount(context):
    cite = embedded("Net earnings $ .00 X % (line 8) = $ .00")
    net_earnings = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_55",
        type="money",
    )
    percentage = field(
        context,
        "ny.source_documents.it203a_2025_fill_in.page_1.field_56",
        type="rate",
    )
    if net_earnings is None or percentage is None:
        return no_value(evidence=[cite])
    return value(round_cents(net_earnings * percentage), evidence=[cite])
