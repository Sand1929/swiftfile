@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_1(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
    )
    return value(
        name,
        evidence=[
            embedded("Name(s) as shown on Massachusetts Form 1, 1-NR/PY or 2")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_1(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="TAXPAYER’S SOCIAL SECURITY NUMBER",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number(s)")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_3",
    type="text",
    mode="user_entry",
)
def interim_control_unit_address_unit_1(context):
    address = fact(
        context,
        "interim_control_unit_address.unit_1",
        type="text",
        label="Address of Massachusetts unit under an emergency lead management plan. Include unit or apartment number, if applicable.",
    )
    return value(
        address,
        evidence=[
            embedded(
                "1a Address of Massachusetts unit under an emergency lead management plan. Include unit or apartment number, if applicable."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_4",
    type="text",
    mode="user_entry",
)
def interim_control_risk_assessor_license_number_unit_1(context):
    license_number = fact(
        context,
        "interim_control_risk_assessor_license_number.unit_1",
        type="text",
        label="License number of risk assessor",
    )
    return value(
        license_number,
        evidence=[
            embedded("Part 1, line 1b. License number of risk assessor")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_5",
    type="date",
    mode="user_entry",
)
def interim_control_compliance_or_payment_date_unit_1(context):
    comp_date = fact(
        context,
        "interim_control_compliance_or_payment_date.unit_1",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 1, line 1c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_6",
    type="money",
    mode="user_entry",
)
def interim_control_measures_cost_unit_1(context):
    cost = fact(
        context,
        "interim_control_measures_cost.unit_1",
        type="money",
        label="Total cost of qualified interim control measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 1, line 1d. Total cost of qualified interim control measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_7",
    type="money",
    mode="calculated",
    provides="interim_control_measures_cost_half_row_1",
)
def interim_control_measures_cost_half_row_1(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_6",
        type="money",
    )
    cite = embedded("Enter 50%")
    if cost is None:
        return no_value(evidence=[cite])
    return value(round_dollars(cost * 0.5), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_8",
    type="money",
    mode="calculated",
    provides="interim_control_credit_allowable_row_1",
)
def interim_control_credit_allowable_row_1(context):
    half_cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_7",
        type="money",
    )
    cite = embedded("of col. e or $1,000")
    if half_cost is None:
        return no_value(evidence=[cite])
    return value(min(half_cost, dollars(1000)), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_9",
    type="text",
    mode="user_entry",
)
def interim_control_unit_address_unit_2(context):
    address = fact(
        context,
        "interim_control_unit_address.unit_2",
        type="text",
        label="Address.",
    )
    return value(
        address,
        evidence=[embedded("2a Address.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_10",
    type="text",
    mode="user_entry",
)
def interim_control_risk_assessor_license_number_unit_2(context):
    license_number = fact(
        context,
        "interim_control_risk_assessor_license_number.unit_2",
        type="text",
        label="License number of risk assessor",
    )
    return value(
        license_number,
        evidence=[
            embedded("Part 1, line 2b. License number of risk assessor")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_11",
    type="date",
    mode="user_entry",
)
def interim_control_compliance_or_payment_date_unit_2(context):
    comp_date = fact(
        context,
        "interim_control_compliance_or_payment_date.unit_2",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 1, line 2c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_12",
    type="money",
    mode="user_entry",
)
def interim_control_measures_cost_unit_2(context):
    cost = fact(
        context,
        "interim_control_measures_cost.unit_2",
        type="money",
        label="Total cost of qualified interim control measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 1, line 2d. Total cost of qualified interim control measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_13",
    type="money",
    mode="calculated",
    provides="interim_control_measures_cost_half_row_2",
)
def interim_control_measures_cost_half_row_2(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_12",
        type="money",
    )
    cite = embedded("Enter 50%")
    if cost is None:
        return no_value(evidence=[cite])
    return value(round_dollars(cost * 0.5), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_14",
    type="money",
    mode="calculated",
    provides="interim_control_credit_allowable_row_2",
)
def interim_control_credit_allowable_row_2(context):
    half_cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_13",
        type="money",
    )
    cite = embedded("of col. e or $1,000")
    if half_cost is None:
        return no_value(evidence=[cite])
    return value(min(half_cost, dollars(1000)), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_15",
    type="text",
    mode="user_entry",
)
def interim_control_unit_address_unit_3(context):
    address = fact(
        context,
        "interim_control_unit_address.unit_3",
        type="text",
        label="Address.",
    )
    return value(
        address,
        evidence=[embedded("3a Address.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_16",
    type="text",
    mode="user_entry",
)
def interim_control_risk_assessor_license_number_unit_3(context):
    license_number = fact(
        context,
        "interim_control_risk_assessor_license_number.unit_3",
        type="text",
        label="License number of risk assessor",
    )
    return value(
        license_number,
        evidence=[
            embedded("Part 1, line 3b. License number of risk assessor")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_17",
    type="date",
    mode="user_entry",
)
def interim_control_compliance_or_payment_date_unit_3(context):
    comp_date = fact(
        context,
        "interim_control_compliance_or_payment_date.unit_3",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 1, line 3c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_18",
    type="money",
    mode="user_entry",
)
def interim_control_measures_cost_unit_3(context):
    cost = fact(
        context,
        "interim_control_measures_cost.unit_3",
        type="money",
        label="Total cost of qualified interim control measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 1, line 3d. Total cost of qualified interim control measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_19",
    type="money",
    mode="calculated",
    provides="interim_control_measures_cost_half_row_3",
)
def interim_control_measures_cost_half_row_3(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_18",
        type="money",
    )
    cite = embedded("Enter 50%")
    if cost is None:
        return no_value(evidence=[cite])
    return value(round_dollars(cost * 0.5), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_20",
    type="money",
    mode="calculated",
    provides="interim_control_credit_allowable_row_3",
)
def interim_control_credit_allowable_row_3(context):
    half_cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_19",
        type="money",
    )
    cite = embedded("of col. e or $1,000")
    if half_cost is None:
        return no_value(evidence=[cite])
    return value(min(half_cost, dollars(1000)), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_1.field_21",
    type="money",
    mode="calculated",
    provides="interim_control_credit_total",
)
def interim_control_credit_total(context):
    row_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_8",
        type="money",
    )
    row_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_14",
        type="money",
    )
    row_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_20",
        type="money",
    )
    cite = embedded("Total amounts qualifying for interim control deleading. Add all amounts in col. f")
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[cite])

    val_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_8",
        type="money",
        blank="zero",
    )
    val_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_14",
        type="money",
        blank="zero",
    )
    val_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_20",
        type="money",
        blank="zero",
    )
    return value(val_1 + val_2 + val_3, evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
    )
    return value(
        name,
        evidence=[
            embedded("Name(s) as shown on Massachusetts Form 1, 1-NR/PY or 2")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="TAXPAYER’S SOCIAL SECURITY NUMBER",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_3",
    type="text",
    mode="user_entry",
)
def full_compliance_unit_address_unit_1(context):
    address = fact(
        context,
        "full_compliance_unit_address.unit_1",
        type="text",
        label="Address of Massachusetts unit deleaded. Include unit or apartment number, if applicable.",
    )
    return value(
        address,
        evidence=[
            embedded(
                "1a Address of Massachusetts unit deleaded. Include unit or apartment number, if applicable."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_4",
    type="text",
    mode="user_entry",
)
def full_compliance_inspector_license_number_unit_1(context):
    license_number = fact(
        context,
        "full_compliance_inspector_license_number.unit_1",
        type="text",
        label="License number of inspector of final deleading",
    )
    return value(
        license_number,
        evidence=[
            embedded(
                "Part 2, line 1b. License number of inspector of final deleading"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_5",
    type="date",
    mode="user_entry",
)
def full_compliance_compliance_or_payment_date_unit_1(context):
    comp_date = fact(
        context,
        "full_compliance_compliance_or_payment_date.unit_1",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 2, line 1c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_6",
    type="money",
    mode="user_entry",
)
def full_compliance_measures_cost_unit_1(context):
    cost = fact(
        context,
        "full_compliance_measures_cost.unit_1",
        type="money",
        label="Total cost of qualified lead removal or covering measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 2, line 1d. Total cost of qualified lead removal or covering measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_7",
    type="money",
    mode="calculated",
    provides="full_compliance_measures_cost_capped_row_1",
)
def full_compliance_measures_cost_capped_row_1(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_6",
        type="money",
    )
    cite = embedded("Part 2, line 1e. Total cost or $3,000, whicheve is less")
    if cost is None:
        return no_value(evidence=[cite])
    return value(min(cost, dollars(3000)), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_8",
    type="money",
    mode="calculated",
    provides="full_compliance_credit_allowable_row_1",
)
def full_compliance_credit_allowable_row_1(context):
    col_e = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_7",
        type="money",
    )
    cite = embedded(
        "Part 2, line 1f. Subtract from column e any entry in Part 1, column f or any entry from 2018 through 2024 of Schedule LP, Part 1, column f"
    )
    instr_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0001",
        "This $1,000 amount applies toward the $3,000 limit.",
    )
    if col_e is None:
        return no_value(evidence=[cite, instr_cite])

    unit_address = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_3",
        type="text",
    )
    part_1_addr_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_3",
        type="text",
    )
    part_1_col_f_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_8",
        type="money",
        blank="zero",
    )
    part_1_addr_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_9",
        type="text",
    )
    part_1_col_f_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_14",
        type="money",
        blank="zero",
    )
    part_1_addr_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_15",
        type="text",
    )
    part_1_col_f_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_20",
        type="money",
        blank="zero",
    )

    matching_2025_part_1_credit = dollars(0)
    if unit_address is not None and unit_address != "":
        if part_1_addr_1 is not None and part_1_addr_1 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_1
            )
        if part_1_addr_2 is not None and part_1_addr_2 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_2
            )
        if part_1_addr_3 is not None and part_1_addr_3 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_3
            )

    prior_interim_credit = fact(
        context,
        "prior_interim_control_credit.unit_1",
        type="money",
        label="2018 through 2024 Schedule LP, Part 1, col. f interim control credit for unit 1",
        description="Any interim control credit claimed for this residential unit on 2018 through 2024 Massachusetts Schedule LP, Part 1, column f.",
    )
    if prior_interim_credit is None:
        prior_interim_credit = dollars(0)

    allowable = max(
        dollars(0),
        col_e - matching_2025_part_1_credit - prior_interim_credit,
    )
    return value(allowable, evidence=[cite, instr_cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_9",
    type="text",
    mode="user_entry",
)
def full_compliance_unit_address_unit_2(context):
    address = fact(
        context,
        "full_compliance_unit_address.unit_2",
        type="text",
        label="Address of Massachusetts unit deleaded. Include unit or apartment number, if applicable.",
    )
    return value(
        address,
        evidence=[embedded("2a Address.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_10",
    type="text",
    mode="user_entry",
)
def full_compliance_inspector_license_number_unit_2(context):
    license_number = fact(
        context,
        "full_compliance_inspector_license_number.unit_2",
        type="text",
        label="License number of inspector of final deleading",
    )
    return value(
        license_number,
        evidence=[
            embedded(
                "Part 2, line 2b. License number of inspector of final deleading"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_11",
    type="date",
    mode="user_entry",
)
def full_compliance_compliance_or_payment_date_unit_2(context):
    comp_date = fact(
        context,
        "full_compliance_compliance_or_payment_date.unit_2",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 2, line 2c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_12",
    type="money",
    mode="user_entry",
)
def full_compliance_measures_cost_unit_2(context):
    cost = fact(
        context,
        "full_compliance_measures_cost.unit_2",
        type="money",
        label="Total cost of qualified lead removal or covering measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 2, line 2d. Total cost of qualified lead removal or covering measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_13",
    type="money",
    mode="calculated",
    provides="full_compliance_measures_cost_capped_row_2",
)
def full_compliance_measures_cost_capped_row_2(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_12",
        type="money",
    )
    cite = embedded("Part 2, line 2e. Total cost or $3,000, whicheve is less")
    if cost is None:
        return no_value(evidence=[cite])
    return value(min(cost, dollars(3000)), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_14",
    type="money",
    mode="calculated",
    provides="full_compliance_credit_allowable_row_2",
)
def full_compliance_credit_allowable_row_2(context):
    col_e = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_13",
        type="money",
    )
    cite = embedded(
        "Part 2, line 2f. Subtract from column e any entry in Part 1, column f or any entry from 2018 through 2024 of Schedule LP, Part 1, column f"
    )
    instr_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0001",
        "This $1,000 amount applies toward the $3,000 limit.",
    )
    if col_e is None:
        return no_value(evidence=[cite, instr_cite])

    unit_address = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_9",
        type="text",
    )
    part_1_addr_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_3",
        type="text",
    )
    part_1_col_f_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_8",
        type="money",
        blank="zero",
    )
    part_1_addr_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_9",
        type="text",
    )
    part_1_col_f_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_14",
        type="money",
        blank="zero",
    )
    part_1_addr_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_15",
        type="text",
    )
    part_1_col_f_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_20",
        type="money",
        blank="zero",
    )

    matching_2025_part_1_credit = dollars(0)
    if unit_address is not None and unit_address != "":
        if part_1_addr_1 is not None and part_1_addr_1 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_1
            )
        if part_1_addr_2 is not None and part_1_addr_2 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_2
            )
        if part_1_addr_3 is not None and part_1_addr_3 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_3
            )

    prior_interim_credit = fact(
        context,
        "prior_interim_control_credit.unit_2",
        type="money",
        label="2018 through 2024 Schedule LP, Part 1, col. f interim control credit for unit 2",
        description="Any interim control credit claimed for this residential unit on 2018 through 2024 Massachusetts Schedule LP, Part 1, column f.",
    )
    if prior_interim_credit is None:
        prior_interim_credit = dollars(0)

    allowable = max(
        dollars(0),
        col_e - matching_2025_part_1_credit - prior_interim_credit,
    )
    return value(allowable, evidence=[cite, instr_cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_15",
    type="text",
    mode="user_entry",
)
def full_compliance_unit_address_unit_3(context):
    address = fact(
        context,
        "full_compliance_unit_address.unit_3",
        type="text",
        label="Address of Massachusetts unit deleaded. Include unit or apartment number, if applicable.",
    )
    return value(
        address,
        evidence=[embedded("3a Address.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_16",
    type="text",
    mode="user_entry",
)
def full_compliance_inspector_license_number_unit_3(context):
    license_number = fact(
        context,
        "full_compliance_inspector_license_number.unit_3",
        type="text",
        label="License number of inspector of final deleading",
    )
    return value(
        license_number,
        evidence=[
            embedded(
                "Part 2, line 3b. License number of inspector of final deleading"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_17",
    type="date",
    mode="user_entry",
)
def full_compliance_compliance_or_payment_date_unit_3(context):
    comp_date = fact(
        context,
        "full_compliance_compliance_or_payment_date.unit_3",
        type="date",
        label="Date of compliance or payment, whichever is later",
    )
    return value(
        comp_date,
        evidence=[
            embedded(
                "Part 2, line 3c. Date of compliance or payment, whichever is later"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_18",
    type="money",
    mode="user_entry",
)
def full_compliance_measures_cost_unit_3(context):
    cost = fact(
        context,
        "full_compliance_measures_cost.unit_3",
        type="money",
        label="Total cost of qualified lead removal or covering measures",
    )
    return value(
        cost,
        evidence=[
            embedded(
                "Part 2, line 3d. Total cost of qualified lead removal or covering measures"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_19",
    type="money",
    mode="calculated",
    provides="full_compliance_measures_cost_capped_row_3",
)
def full_compliance_measures_cost_capped_row_3(context):
    cost = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_18",
        type="money",
    )
    cite = embedded("Part 2, line 3e. Total cost or $3,000, whicheve is less")
    if cost is None:
        return no_value(evidence=[cite])
    return value(min(cost, dollars(3000)), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_20",
    type="money",
    mode="calculated",
    provides="full_compliance_credit_allowable_row_3",
)
def full_compliance_credit_allowable_row_3(context):
    col_e = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_19",
        type="money",
    )
    cite = embedded(
        "Part 2, line 3f. Subtract from column e any entry in Part 1, column f or any entry from 2018 through 2024 of Schedule LP, Part 1, column f"
    )
    instr_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0001",
        "This $1,000 amount applies toward the $3,000 limit.",
    )
    if col_e is None:
        return no_value(evidence=[cite, instr_cite])

    unit_address = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_15",
        type="text",
    )
    part_1_addr_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_3",
        type="text",
    )
    part_1_col_f_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_8",
        type="money",
        blank="zero",
    )
    part_1_addr_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_9",
        type="text",
    )
    part_1_col_f_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_14",
        type="money",
        blank="zero",
    )
    part_1_addr_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_15",
        type="text",
    )
    part_1_col_f_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_20",
        type="money",
        blank="zero",
    )

    matching_2025_part_1_credit = dollars(0)
    if unit_address is not None and unit_address != "":
        if part_1_addr_1 is not None and part_1_addr_1 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_1
            )
        if part_1_addr_2 is not None and part_1_addr_2 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_2
            )
        if part_1_addr_3 is not None and part_1_addr_3 == unit_address:
            matching_2025_part_1_credit = (
                matching_2025_part_1_credit + part_1_col_f_3
            )

    prior_interim_credit = fact(
        context,
        "prior_interim_control_credit.unit_3",
        type="money",
        label="2018 through 2024 Schedule LP, Part 1, col. f interim control credit for unit 3",
        description="Any interim control credit claimed for this residential unit on 2018 through 2024 Massachusetts Schedule LP, Part 1, column f.",
    )
    if prior_interim_credit is None:
        prior_interim_credit = dollars(0)

    allowable = max(
        dollars(0),
        col_e - matching_2025_part_1_credit - prior_interim_credit,
    )
    return value(allowable, evidence=[cite, instr_cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_21",
    type="money",
    mode="calculated",
    provides="full_compliance_credit_total",
)
def full_compliance_credit_total(context):
    row_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_8",
        type="money",
    )
    row_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_14",
        type="money",
    )
    row_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_20",
        type="money",
    )
    cite = embedded(
        "4 Total amounts qualifying for full compliance deleading. Add all amounts in col. f."
    )
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[cite])

    val_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_8",
        type="money",
        blank="zero",
    )
    val_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_14",
        type="money",
        blank="zero",
    )
    val_3 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_20",
        type="money",
        blank="zero",
    )
    return value(val_1 + val_2 + val_3, evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_22",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_current_year_total",
)
def lead_paint_credit_current_year_total(context):
    part_1_total = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_21",
        type="money",
    )
    part_2_total = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_21",
        type="money",
    )
    pass_through_credit = fact(
        context,
        "lead_paint_credit_pass_through",
        type="money",
        label="Current-year Lead Paint Credit from a pass-through entity",
        description="Current-year Massachusetts Lead Paint Credit originating from a pass-through entity (such as a partnership or S corporation, reported on Massachusetts Schedule 3K-1 or SK-1).",
    )
    form_cite = embedded(
        "5 Total Lead Paint Credits for this year. Add Part 1, line 4 and Part 2, line 4."
    )
    instr_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0004",
        "If this credit originated from a pass-through entity, for example, a partner-\nship, omit Parts 1 and 2 and begin completing this schedule at Part 3, line 5.",
    )
    if (
        part_1_total is None
        and part_2_total is None
        and pass_through_credit is None
    ):
        return no_value(evidence=[form_cite, instr_cite])

    val_1 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_1.field_21",
        type="money",
        blank="zero",
    )
    val_2 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_21",
        type="money",
        blank="zero",
    )
    val_pt = (
        pass_through_credit if pass_through_credit is not None else dollars(0)
    )
    return value(val_1 + val_2 + val_pt, evidence=[form_cite, instr_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_23",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_prior_year_unused(context):
    prior_unused = fact(
        context,
        "lead_paint_credit_prior_year_unused",
        type="money",
        label="Unused Lead Paint Credits from prior year (from 2024 Schedule LP, line 11, col. c)",
        description="Total unused Lead Paint Credits from prior year from 2024 Massachusetts Schedule LP, line 11, column c.",
    )
    cite = embedded(
        "6 Enter unused credits from prior year (from 2024 Schedule LP, line 11, col. c)."
    )
    if prior_unused is None:
        return no_value(evidence=[cite])
    return value(prior_unused, evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_24",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_available",
)
def lead_paint_credit_available(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_22",
        type="money",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
    )
    cite = embedded(
        "7 Massachusetts Lead Paint Credit available this year. Add lines 5 and 6."
    )
    if line_5 is None and line_6 is None:
        return no_value(evidence=[cite])

    val_5 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_22",
        type="money",
        blank="zero",
    )
    val_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    return value(val_5 + val_6, evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_25",
    type="money",
    mode="calculated",
    provides="tax_less_certain_credits",
)
def tax_less_certain_credits(context):
    form_cite = embedded(
        "Part 3, line 8. Total tax from return (Form 1, line 28; Form 1-NR/PY, line 32; or Form 2, line 41) less Limited Income Credit, and/or Credit for Taxes Paid to Other Jurisdictions, and/or certain other credits, if any. Not less than 0. See instructions"
    )
    instr_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "If you are taking another credit in addition to the Lead Paint Credit on\nyour tax return, you must reduce the amount of tax reported in line 8 of\nSchedule LP (from Form 1, line 28 or Form 1-NR/PY, line 32 or Form\n2, line 41) by any Limited Income Credit and/or Credit for Taxes Paid to\nOther Jurisdiction and any other credits you may be eligible for.",
    )
    tax_form1 = semantic_value(context, "return.total_tax", type="money")
    tax_nrpy = semantic_value(context, "total_tax", type="money")

    if tax_form1 is not None:
        tax = tax_form1
        lic = semantic_value(
            context,
            "return.limited_income_credit",
            type="money",
            blank="zero",
        )
        ojc = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    elif tax_nrpy is not None:
        tax = tax_nrpy
        lic = semantic_value(
            context,
            "limited_income_credit",
            type="money",
            blank="zero",
        )
        ojc = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    else:
        tax = fact(
            context,
            "form_2_total_tax",
            type="money",
            label="Total tax from Massachusetts Form 2, line 41",
            description="Total tax from Massachusetts Form 2 (Fiduciary Income Tax Return), line 41.",
        )
        if tax is None:
            return no_value(evidence=[form_cite, instr_cite])
        lic = dollars(0)
        ojc = fact(
            context,
            "form_2_taxes_paid_to_other_jurisdictions_credit",
            type="money",
            label="Credit for taxes due to other jurisdictions from Massachusetts Form 2",
            description="Credit for taxes due to other jurisdictions claimed on Massachusetts Form 2.",
        )
        if ojc is None:
            ojc = dollars(0)

    other_credits = fact(
        context,
        "lead_paint_other_credits_applied_before_lp",
        type="money",
        label="Other nonrefundable credits applied before the Lead Paint Credit",
        description="Total of any other nonrefundable Massachusetts credits taken on Schedule CMS or other credit schedules (such as Energy, Economic Opportunity Area, Septic, Brownfields, Low-Income Housing, Historic Rehabilitation, Film Incentive, Medical Device, Employer Wellness Program, Farming and Fisheries, Low-Income Housing Donation, or Veterans Hire credits) applied before the Lead Paint Credit.",
    )
    if other_credits is None:
        other_credits = dollars(0)

    return value(
        max(dollars(0), tax - lic - ojc - other_credits),
        evidence=[form_cite, instr_cite],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_26",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_allowable",
)
def lead_paint_credit_allowable(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_24",
        type="money",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_25",
        type="money",
    )
    cite = embedded(
        "Massachusetts Lead Paint Credit allowable this year (smaller of lines 7 or 8). Enter here and on Schedule CMS."
    )
    if line_7 is None or line_8 is None:
        return no_value(evidence=[cite])
    return value(min(line_7, line_8), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_27",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2019(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2019 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2019",
        type="money",
        label="2019 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2019 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_28",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_1",
)
def lead_paint_credit_carryover_used_2019(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        col_a + avail_2020 + avail_2021 + avail_2022 + avail_2023 + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    remaining_allowable = max(dollars(0), allowable - expiring_2018)
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_29",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_1",
)
def lead_paint_credit_carryover_remaining_2019(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_30",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2020(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2020 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2020",
        type="money",
        label="2020 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2020 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_31",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_2",
)
def lead_paint_credit_carryover_used_2020(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019 + col_a + avail_2021 + avail_2022 + avail_2023 + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(dollars(0), allowable - expiring_2018 - used_2019)
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_32",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_2",
)
def lead_paint_credit_carryover_remaining_2020(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_33",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2021(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2021 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2021",
        type="money",
        label="2021 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2021 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_34",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_3",
)
def lead_paint_credit_carryover_used_2021(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019 + avail_2020 + col_a + avail_2022 + avail_2023 + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    used_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(
        dollars(0), allowable - expiring_2018 - used_2019 - used_2020
    )
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_35",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_3",
)
def lead_paint_credit_carryover_remaining_2021(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_36",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2022(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2022 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2022",
        type="money",
        label="2022 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2022 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_37",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_4",
)
def lead_paint_credit_carryover_used_2022(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019 + avail_2020 + avail_2021 + col_a + avail_2023 + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    used_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(
        dollars(0),
        allowable - expiring_2018 - used_2019 - used_2020 - used_2021,
    )
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_38",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_4",
)
def lead_paint_credit_carryover_remaining_2022(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_37",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_39",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2023(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2023 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2023",
        type="money",
        label="2023 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2023 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_40",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_5",
)
def lead_paint_credit_carryover_used_2023(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019 + avail_2020 + avail_2021 + avail_2022 + col_a + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    used_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_37",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(
        dollars(0),
        allowable
        - expiring_2018
        - used_2019
        - used_2020
        - used_2021
        - used_2022,
    )
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_41",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_5",
)
def lead_paint_credit_carryover_remaining_2023(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_40",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_42",
    type="money",
    mode="user_entry",
)
def lead_paint_credit_carryover_available_2024(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2024 (2024 Sch. LP, line 11, col. c)")
    if line_6 <= dollars(0):
        return no_value(evidence=[cond_cite, row_cite])
    avail = fact(
        context,
        "lead_paint_credit_carryover_available.2024",
        type="money",
        label="2024 unused Lead Paint Credit available (from 2024 Schedule LP, line 11, col. c)",
        description="Unused 2024 Massachusetts Lead Paint Credit carried over from 2024 Schedule LP, line 11, column c.",
    )
    if avail is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(avail, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_43",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_6",
)
def lead_paint_credit_carryover_used_2024(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019 + avail_2020 + avail_2021 + avail_2022 + avail_2023 + col_a
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    used_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_37",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_40",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(
        dollars(0),
        allowable
        - expiring_2018
        - used_2019
        - used_2020
        - used_2021
        - used_2022
        - used_2023,
    )
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_44",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_6",
)
def lead_paint_credit_carryover_remaining_2024(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_43",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_45",
    type="money",
    mode="copied",
)
def lead_paint_credit_carryover_available_2025(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_22",
        type="money",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_24",
        type="money",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_25",
        type="money",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
    )
    cond_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    row_cite = embedded("2025 (2025 Sch. LP, line 5)")
    should_complete_line_10 = (
        (line_7 is not None and line_8 is not None and line_7 > line_8)
        or (line_6 is not None and line_6 > dollars(0))
        or (avail_2019 is not None and avail_2019 > dollars(0))
        or (avail_2020 is not None and avail_2020 > dollars(0))
        or (avail_2021 is not None and avail_2021 > dollars(0))
        or (avail_2022 is not None and avail_2022 > dollars(0))
        or (avail_2023 is not None and avail_2023 > dollars(0))
        or (avail_2024 is not None and avail_2024 > dollars(0))
    )
    if not should_complete_line_10 or line_5 is None:
        return no_value(evidence=[cond_cite, row_cite])
    return value(line_5, evidence=[cond_cite, row_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_46",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_row_7",
)
def lead_paint_credit_carryover_used_2025(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_45",
        type="money",
    )
    allowable = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_26",
        type="money",
    )
    col_cite = embedded("b. Portion used")
    fifo_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0009",
        "Note: It is more advantageous to use the credit(s) that is going to expire\nfirst.",
    )
    carryover_cite = instruction(
        "ma.source_documents.2025_schedule_lp.section_0010",
        "You may carry over an unused\nportion of the original credit for up to seven years.",
    )
    if col_a is None or allowable is None:
        return no_value(evidence=[col_cite, fifo_cite, carryover_cite])

    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
        blank="zero",
    )
    avail_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    avail_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    avail_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    avail_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    avail_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    avail_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    sum_2019_to_2024 = (
        avail_2019
        + avail_2020
        + avail_2021
        + avail_2022
        + avail_2023
        + avail_2024
    )
    expiring_2018 = max(dollars(0), line_6 - sum_2019_to_2024)
    used_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    used_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_37",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_40",
        type="money",
        blank="zero",
    )
    used_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_43",
        type="money",
        blank="zero",
    )
    remaining_allowable = max(
        dollars(0),
        allowable
        - expiring_2018
        - used_2019
        - used_2020
        - used_2021
        - used_2022
        - used_2023
        - used_2024,
    )
    used = min(col_a, remaining_allowable)
    return value(used, evidence=[col_cite, fifo_cite, carryover_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_47",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_row_7",
)
def lead_paint_credit_carryover_remaining_2025(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_45",
        type="money",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_46",
        type="money",
    )
    cite = embedded("Subtract col. b from col. a")
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), col_a - col_b), evidence=[cite])

@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_48",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_available_total",
)
def lead_paint_credit_carryover_available_total(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_24",
        type="money",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_25",
        type="money",
    )
    col_a_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    col_a_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    col_a_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    col_a_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_45",
        type="money",
        blank="zero",
    )
    gate_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    line_cite = embedded("11 Totals")
    col_cite = embedded("a. Unused credits from prior years")
    has_prior_col_a = (
        col_a_2019 > dollars(0)
        or col_a_2020 > dollars(0)
        or col_a_2021 > dollars(0)
        or col_a_2022 > dollars(0)
        or col_a_2023 > dollars(0)
        or col_a_2024 > dollars(0)
    )
    should_complete_line_10 = (
        (line_7 is not None and line_8 is not None and line_7 > line_8)
        or (line_6 is not None and line_6 > dollars(0))
        or has_prior_col_a
    )
    if not should_complete_line_10:
        return no_value(evidence=[gate_cite, line_cite, col_cite])

    total = (
        col_a_2019
        + col_a_2020
        + col_a_2021
        + col_a_2022
        + col_a_2023
        + col_a_2024
        + col_a_2025
    )
    return value(total, evidence=[gate_cite, line_cite, col_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_49",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_used_total",
)
def lead_paint_credit_carryover_used_total(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_24",
        type="money",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_25",
        type="money",
    )
    col_a_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    col_a_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    col_a_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    col_a_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    gate_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    line_cite = embedded(
        "11 Totals _______________ ________________ ________________"
    )
    col_cite = embedded("b. Portion used")
    has_prior_col_a = (
        col_a_2019 > dollars(0)
        or col_a_2020 > dollars(0)
        or col_a_2021 > dollars(0)
        or col_a_2022 > dollars(0)
        or col_a_2023 > dollars(0)
        or col_a_2024 > dollars(0)
    )
    should_complete_line_10 = (
        (line_7 is not None and line_8 is not None and line_7 > line_8)
        or (line_6 is not None and line_6 > dollars(0))
        or has_prior_col_a
    )
    if not should_complete_line_10:
        return no_value(evidence=[gate_cite, line_cite, col_cite])

    col_b_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_28",
        type="money",
        blank="zero",
    )
    col_b_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_31",
        type="money",
        blank="zero",
    )
    col_b_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_34",
        type="money",
        blank="zero",
    )
    col_b_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_37",
        type="money",
        blank="zero",
    )
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_40",
        type="money",
        blank="zero",
    )
    col_b_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_43",
        type="money",
        blank="zero",
    )
    col_b_2025 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_46",
        type="money",
        blank="zero",
    )
    total = (
        col_b_2019
        + col_b_2020
        + col_b_2021
        + col_b_2022
        + col_b_2023
        + col_b_2024
        + col_b_2025
    )
    return value(total, evidence=[gate_cite, line_cite, col_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_50",
    type="money",
    mode="calculated",
    provides="lead_paint_credit_carryover_remaining_total",
)
def lead_paint_credit_carryover_remaining_total(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_23",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_24",
        type="money",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_25",
        type="money",
    )
    col_a_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_27",
        type="money",
        blank="zero",
    )
    col_a_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_30",
        type="money",
        blank="zero",
    )
    col_a_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_33",
        type="money",
        blank="zero",
    )
    col_a_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_36",
        type="money",
        blank="zero",
    )
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_39",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_42",
        type="money",
        blank="zero",
    )
    gate_cite = embedded(
        "10 Complete only if line 7 is greater than line 8, or if you have unused credits from prior years."
    )
    line_cite = embedded(
        "11 Totals _______________ ________________ ________________"
    )
    col_cite = embedded("c. Unused credit available")
    has_prior_col_a = (
        col_a_2019 > dollars(0)
        or col_a_2020 > dollars(0)
        or col_a_2021 > dollars(0)
        or col_a_2022 > dollars(0)
        or col_a_2023 > dollars(0)
        or col_a_2024 > dollars(0)
    )
    should_complete_line_10 = (
        (line_7 is not None and line_8 is not None and line_7 > line_8)
        or (line_6 is not None and line_6 > dollars(0))
        or has_prior_col_a
    )
    if not should_complete_line_10:
        return no_value(evidence=[gate_cite, line_cite, col_cite])

    col_c_2019 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_29",
        type="money",
        blank="zero",
    )
    col_c_2020 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_32",
        type="money",
        blank="zero",
    )
    col_c_2021 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_35",
        type="money",
        blank="zero",
    )
    col_c_2022 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_38",
        type="money",
        blank="zero",
    )
    col_c_2023 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_41",
        type="money",
        blank="zero",
    )
    col_c_2024 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_44",
        type="money",
        blank="zero",
    )
    col_c_2025 = field(
        context,
        "ma.source_documents.2025_schedule_lp.page_2.field_47",
        type="money",
        blank="zero",
    )
    total = (
        col_c_2019
        + col_c_2020
        + col_c_2021
        + col_c_2022
        + col_c_2023
        + col_c_2024
        + col_c_2025
    )
    return value(total, evidence=[gate_cite, line_cite, col_cite])


@field_rule(
    target="ma.source_documents.2025_schedule_lp.page_2.field_51",
    type="text",
    mode="informational",
)
def lead_paint_credit_carryover_totals_for(context):
    return no_value(
        evidence=[
            embedded(
                "11 Totals _______________ ________________ ________________"
            ),
            embedded("c. Unused credit available"),
            embedded("For"),
        ]
    )


@row_rule(collection="ma.schedulecms.section_1_rows")
def schedule_lp_cms_section_1_rows(context):
    ev = embedded(
        "9 Massachusetts Lead Paint Credit allowable this year (smaller of lines 7 or 8). Enter here and on Schedule CMS."
    )
    avail_2025 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_22", type="money", blank="zero"
    )
    prior_total = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_23", type="money", blank="zero"
    )
    allowable = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_26", type="money", blank="zero"
    )
    avail_2019 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_27", type="money", blank="zero"
    )
    avail_2020 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_30", type="money", blank="zero"
    )
    avail_2021 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_33", type="money", blank="zero"
    )
    avail_2022 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_36", type="money", blank="zero"
    )
    avail_2023 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_39", type="money", blank="zero"
    )
    avail_2024 = field(
        context, "ma.source_documents.2025_schedule_lp.page_2.field_42", type="money", blank="zero"
    )
    avail_2018 = max(
        dollars(0),
        prior_total - (avail_2019 + avail_2020 + avail_2021 + avail_2022 + avail_2023 + avail_2024),
    )
    rem = max(dollars(0), allowable)
    if avail_2018 > dollars(0):
        used_2018 = min(avail_2018, rem)
        rem = max(dollars(0), rem - used_2018)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("LEDPNT"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2018-12-31"),
                "certificate_number": None,
                "available": avail_2018,
                "taken": used_2018,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2019 > dollars(0):
        used_2019 = min(avail_2019, rem)
        rem = max(dollars(0), rem - used_2019)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("LEDPNT"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2019-12-31"),
                "certificate_number": None,
                "available": avail_2019,
                "taken": used_2019,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2020 > dollars(0):
        used_2020 = min(avail_2020, rem)
        rem = max(dollars(0), rem - used_2020)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("LEDPNT"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2020-12-31"),
                "certificate_number": None,
                "available": avail_2020,
                "taken": used_2020,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2021 > dollars(0):
        used_2021 = min(avail_2021, rem)
        rem = max(dollars(0), rem - used_2021)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("LEDPNT"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2021-12-31"),
                "certificate_number": None,
                "available": avail_2021,
                "taken": used_2021,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2022 > dollars(0):
        used_2022 = min(avail_2022, rem)
        rem = max(dollars(0), rem - used_2022)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("LEDPNT"),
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
                "credit_type": text("LEDPNT"),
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
                "credit_type": text("LEDPNT"),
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
                "credit_type": text("LEDPNT"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2025-12-31"),
                "certificate_number": None,
                "available": avail_2025,
                "taken": used_2025,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
