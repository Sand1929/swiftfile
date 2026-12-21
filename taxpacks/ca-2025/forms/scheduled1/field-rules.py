@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_d_1_taxpayer_name(context):
    ev = embedded("Name(s) as shown on tax return.")
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    if name_540 is not None and name_540 != "":
        return value(name_540, evidence=[ev])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name_540nr is not None and name_540nr != "":
        return value(name_540nr, evidence=[ev])
    if (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        llc_name = fact(
            context,
            "llc_name",
            type="text",
            label="Limited liability company name",
        )
        if llc_name is None or llc_name == "":
            return no_value(evidence=[ev])
        return value(llc_name, evidence=[ev])
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on tax return",
    )
    if name is None or name == "":
        return no_value(evidence=[ev])
    return value(name, evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_d_1_taxpayer_id(context):
    ev = embedded("SSN, ITIN, CA SOS file no., California Corp. no., or FEIN")
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
    ):
        tid = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    elif (
        semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        tid = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        tid = fact(
            context,
            "ca_sos_file_number",
            type="text",
            label="CA SOS file number",
        )
        if tid is None or tid == "":
            tid = fact(
                context,
                "fein",
                type="text",
                label="FEIN",
            )
    else:
        tid = fact(
            context,
            "taxpayer_id",
            type="text",
            label="SSN, ITIN, CA SOS file no., California Corp. no., or FEIN",
        )
    if tid is None or tid == "":
        return no_value(evidence=[ev])
    return value(tid, evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_3",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_1a_gross_proceeds(context):
    gross_proceeds = fact(
        context,
        "gross_proceeds_from_1099_b_or_s",
        type="money",
        label="Enter the gross proceeds from sales or exchanges reported to you for 2025 on federal Form 1099-B, Proceeds from Broker and Barter Exchange Transactions, or federal Form 1099-S, Proceeds from Real Estate Transactions (or a substitute statement), that you are including on line 2 or line 10, column (d), or line 23",
    )
    return value(
        gross_proceeds,
        evidence=[
            embedded(
                "1a Enter the gross proceeds from sales or exchanges reported to you for 2025 on federal Form 1099-B, Proceeds from Broker"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_1b_macrs_gain(context):
    gain = fact(
        context,
        "macrs_partial_dispositions_gain",
        type="money",
        label="Enter the total amount of gain that you are including on lines 2, 10, and 27 due to the partial dispositions of MACRS assets. See instructions",
    )
    return value(
        gain,
        evidence=[
            embedded(
                "b Enter the total amount of gain that you are including on lines 2, 10, and 27 due to the partial dispositions of MACRS assets."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_5",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_1c_macrs_loss(context):
    loss = fact(
        context,
        "macrs_partial_dispositions_loss",
        type="money",
        label="Enter the total amount of loss that you are including on lines 2 and 10 due to the partial dispositions of MACRS assets. See instructions",
    )
    return value(
        loss,
        evidence=[
            embedded(
                "c Enter the total amount of loss that you are including on lines 2 and 10 due to the partial dispositions of MACRS assets."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_6",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_2a_description_property_1(context):
    desc = fact(
        context,
        "trade_or_business_property_description.property_1",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of"),
            embedded("property"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_7",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2b_date_acquired_property_1(context):
    date_acquired = fact(
        context,
        "trade_or_business_property_date_acquired.property_1",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date acquired"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_8",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2c_date_sold_property_1(context):
    date_sold = fact(
        context,
        "trade_or_business_property_date_sold.property_1",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2d_gross_sales_price_property_1(context):
    price = fact(
        context,
        "trade_or_business_property_gross_sales_price.property_1",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross sales"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2e_depreciation_allowed_property_1(context):
    deprec = fact(
        context,
        "trade_or_business_property_depreciation_allowed.property_1",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("Depreciation"),
            embedded("allowed or"),
            embedded("allowable since"),
            embedded("acquisition"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2f_cost_or_basis_property_1(context):
    cost = fact(
        context,
        "trade_or_business_property_cost_or_other_basis.property_1",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("Cost or other"),
            embedded("basis, plus"),
            embedded("improvements"),
            embedded("expense of"),
            embedded("sale"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_12",
    type="money",
    mode="calculated",
    provides="trade_or_business_property_gain_or_loss_row_1",
)
def schedule_d_1_line_2g_gain_or_loss_row_1(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_9",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_10",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_11",
        type="money",
    )
    source = embedded("Subtract (f) from")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_2a_description_property_2(context):
    desc = fact(
        context,
        "trade_or_business_property_description.property_2",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of"),
            embedded("property"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_14",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2b_date_acquired_property_2(context):
    date_acquired = fact(
        context,
        "trade_or_business_property_date_acquired.property_2",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date acquired"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_15",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2c_date_sold_property_2(context):
    date_sold = fact(
        context,
        "trade_or_business_property_date_sold.property_2",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2d_gross_sales_price_property_2(context):
    price = fact(
        context,
        "trade_or_business_property_gross_sales_price.property_2",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross sales"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_17",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2e_depreciation_allowed_property_2(context):
    deprec = fact(
        context,
        "trade_or_business_property_depreciation_allowed.property_2",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("Depreciation"),
            embedded("allowed or"),
            embedded("allowable since"),
            embedded("acquisition"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2f_cost_or_basis_property_2(context):
    cost = fact(
        context,
        "trade_or_business_property_cost_or_other_basis.property_2",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("Cost or other"),
            embedded("basis, plus"),
            embedded("improvements"),
            embedded("expense of"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_19",
    type="money",
    mode="calculated",
    provides="trade_or_business_property_gain_or_loss_row_2",
)
def schedule_d_1_line_2g_gain_or_loss_row_2(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_16",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_17",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_18",
        type="money",
    )
    source = embedded("Subtract (f) from")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_20",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_2a_description_property_3(context):
    desc = fact(
        context,
        "trade_or_business_property_description.property_3",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description of"),
            embedded("property"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_21",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2b_date_acquired_property_3(context):
    date_acquired = fact(
        context,
        "trade_or_business_property_date_acquired.property_3",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date acquired"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_22",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_2c_date_sold_property_3(context):
    date_sold = fact(
        context,
        "trade_or_business_property_date_sold.property_3",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_23",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2d_gross_sales_price_property_3(context):
    price = fact(
        context,
        "trade_or_business_property_gross_sales_price.property_3",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross sales"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_24",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2e_depreciation_allowed_property_3(context):
    deprec = fact(
        context,
        "trade_or_business_property_depreciation_allowed.property_3",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("Depreciation"),
            embedded("allowed or"),
            embedded("allowable since"),
            embedded("acquisition"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_25",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_2f_cost_or_basis_property_3(context):
    cost = fact(
        context,
        "trade_or_business_property_cost_or_other_basis.property_3",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("Cost or other"),
            embedded("basis, plus"),
            embedded("improvements"),
            embedded("expense of"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_26",
    type="money",
    mode="calculated",
    provides="trade_or_business_property_gain_or_loss_row_3",
)
def schedule_d_1_line_2g_gain_or_loss_row_3(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_23",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_24",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_25",
        type="money",
    )
    source = embedded("Subtract (f) from")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_3_gain_from_form_4684(context):
    gain = fact(
        context,
        "gain_from_federal_form_4684_line_39",
        type="money",
        label="Gain, if any, from federal Form 4684, line 39",
    )
    return value(
        gain,
        evidence=[embedded("Line 3. Gain, if any, from federal Form 4684, line 39.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_28",
    type="money",
    mode="calculated",
    provides="schedule_d1.irc_section_1231_gain_installment_sales",
)
def schedule_d_1_line_4_section_1231_installment_sales_gain(context):
    line_26 = semantic_value(
        context,
        "installment_sale.installment_sale_gain_after_recapture",
        type="money",
    )
    line_37 = semantic_value(
        context,
        "installment_sale.related_party_installment_sale_gain_after_recapture",
        type="money",
    )
    source = embedded(
        "4 IRC Section 1231 gain from installment sales from form FTB 3805E, line 26 or line 37"
    )
    if line_26 is None and line_37 is None:
        return no_value(evidence=[source])
    gain_26 = line_26 if line_26 is not None else dollars(0)
    gain_37 = line_37 if line_37 is not None else dollars(0)
    total_gain = gain_26 + gain_37
    if total_gain <= dollars(0):
        return no_value(evidence=[source])
    is_section_1231 = fact(
        context,
        "installment_sale.is_section_1231_property",
        type="boolean",
        label="Is the installment sale property on form FTB 3805E IRC Section 1231 property?",
    )
    if is_section_1231:
        return value(total_gain, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_5_section_1231_like_kind_exchanges(context):
    gain_or_loss = fact(
        context,
        "irc_section_1231_gain_or_loss_like_kind_exchanges",
        type="money",
        label="IRC Section 1231 gain or (loss) from like-kind exchanges from federal Form 8824 (California amounts)",
    )
    return value(
        gain_or_loss,
        evidence=[
            embedded(
                "5 IRC Section 1231 gain or (loss) from like-kind exchanges from federal Form 8824 (completed using California amounts)"
            ),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0005",
                "Report the exchange of like-kind property, even if no gain or loss is recognized.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_30",
    type="money",
    mode="copied",
)
def schedule_d_1_line_6_gain_from_line_35(context):
    line_35 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_103",
        type="money",
    )
    source = embedded("6 Gain, if any, from line 35, from other than casualty and theft")
    if line_35 is None or line_35 <= dollars(0):
        return no_value(evidence=[source])
    return value(line_35, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_31",
    type="money",
    mode="calculated",
    provides="section_1231_gain_or_loss",
)
def schedule_d_1_line_7_combine_lines_2_through_6(context):
    line_2_row_1_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_12",
        type="money",
    )
    line_2_row_2_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_19",
        type="money",
    )
    line_2_row_3_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_26",
        type="money",
    )
    line_3_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_27",
        type="money",
    )
    line_4_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_28",
        type="money",
    )
    line_5_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_29",
        type="money",
    )
    line_6_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_30",
        type="money",
    )
    source = embedded(
        "7 Combine line 2 through line 6. Enter gain or (loss) here and on the appropriate line as follows:"
    )
    if (
        line_2_row_1_raw is None
        and line_2_row_2_raw is None
        and line_2_row_3_raw is None
        and line_3_raw is None
        and line_4_raw is None
        and line_5_raw is None
        and line_6_raw is None
    ):
        return no_value(evidence=[source])
    line_2_row_1 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_2_row_2 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_2_row_3 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_30",
        type="money",
        blank="zero",
    )
    total = (
        line_2_row_1
        + line_2_row_2
        + line_2_row_3
        + line_3
        + line_4
        + line_5
        + line_6
    )
    return value(total, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_32",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_8_nonrecaptured_section_1231_losses(context):
    source = embedded(
        "Nonrecaptured net IRC Section 1231 losses from prior years. Enter as a positive number. See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0007",
        "Treat the amount of loss as a positive number.",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_31",
        type="money",
    )
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[source, instr_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type is None or filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[source, instr_source])
    losses = fact(
        context,
        "nonrecaptured_net_irc_section_1231_losses_prior_years",
        type="money",
        label="Nonrecaptured net IRC Section 1231 losses from prior years (enter as a positive number)",
    )
    if filer_type == "s_corporation_100s":
        if losses is None or losses < dollars(0):
            return no_value(evidence=[source, instr_source])
        return value(losses, evidence=[source, instr_source])
    if losses is None or losses <= dollars(0):
        return no_value(evidence=[source, instr_source])
    return value(losses, evidence=[source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_33",
    type="money",
    mode="calculated",
    provides="net_irc_section_1231_gain",
)
def schedule_d_1_line_9_net_section_1231_gain(context):
    source = embedded("Line 9. Subtract line 8 from line 7. If zero or less, enter 0.")
    s_corp_source = embedded(
        "S corporations: If line 9 is more than zero, enter this amount on Schedule D (100S), Section B, Part II, line 5"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0007",
        "Line 9 – If line 9 is zero, enter the amount from line 7 on line 12.",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_31",
        type="money",
    )
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[source, instr_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type is None or filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[source, instr_source])
    line_8_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_32",
        type="money",
    )
    if filer_type != "s_corporation_100s" and (
        line_8_raw is None or line_8_raw <= dollars(0)
    ):
        return no_value(evidence=[source, instr_source])
    line_8 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_32",
        type="money",
        blank="zero",
    )
    net_gain = max(line_7 - line_8, dollars(0))
    return value(net_gain, evidence=[source, s_corp_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_10a_description_property_1(context):
    desc = fact(
        context,
        "ordinary_property_description.property_1",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description"),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0008",
                "Line 10 – Report other ordinary gains and losses, including property held one year or less, on this line.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_35",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10b_date_acquired_property_1(context):
    date_acquired = fact(
        context,
        "ordinary_property_date_acquired.property_1",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date 11 acquired (b)"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_36",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10c_date_sold_property_1(context):
    date_sold = fact(
        context,
        "ordinary_property_date_sold.property_1",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date (include (c) sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10d_gross_sales_price_property_1(context):
    price = fact(
        context,
        "ordinary_property_gross_sales_price.property_1",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross held (d) 1 sales year or less):"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_38",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10e_depreciation_allowed_property_1(context):
    deprec = fact(
        context,
        "ordinary_property_depreciation_allowed.property_1",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("allowable acquisition since"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10f_cost_or_basis_property_1(context):
    cost = fact(
        context,
        "ordinary_property_cost_or_other_basis.property_1",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("expense of sale"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_40",
    type="money",
    mode="calculated",
    provides="ordinary_property_gain_or_loss_row_1",
)
def schedule_d_1_line_10g_gain_or_loss_row_1(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_37",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_38",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_39",
        type="money",
    )
    source = embedded("and (e)")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_41",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_10a_description_property_2(context):
    desc = fact(
        context,
        "ordinary_property_description.property_2",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description"),
            embedded("property"),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0008",
                "Line 10 – Report other ordinary gains and losses, including property held one year or less, on this line.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_42",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10b_date_acquired_property_2(context):
    date_acquired = fact(
        context,
        "ordinary_property_date_acquired.property_2",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date"),
            embedded("acquired"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_43",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10c_date_sold_property_2(context):
    date_sold = fact(
        context,
        "ordinary_property_date_sold.property_2",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date"),
            embedded("sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_44",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10d_gross_sales_price_property_2(context):
    price = fact(
        context,
        "ordinary_property_gross_sales_price.property_2",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross"),
            embedded("sales"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10e_depreciation_allowed_property_2(context):
    deprec = fact(
        context,
        "ordinary_property_depreciation_allowed.property_2",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("allowable acquisition since"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_46",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10f_cost_or_basis_property_2(context):
    cost = fact(
        context,
        "ordinary_property_cost_or_other_basis.property_2",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("expense of sale"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_47",
    type="money",
    mode="calculated",
    provides="ordinary_property_gain_or_loss_row_2",
)
def schedule_d_1_line_10g_gain_or_loss_row_2(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_44",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_45",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_46",
        type="money",
    )
    source = embedded("and (e)")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_48",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_10a_description_property_3(context):
    desc = fact(
        context,
        "ordinary_property_description.property_3",
        type="text",
        label="Description of property",
    )
    return value(
        desc,
        evidence=[
            embedded("Description"),
            embedded("property"),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0008",
                "Line 10 – Report other ordinary gains and losses, including property held one year or less, on this line.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_49",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10b_date_acquired_property_3(context):
    date_acquired = fact(
        context,
        "ordinary_property_date_acquired.property_3",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Date"),
            embedded("acquired"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_50",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_10c_date_sold_property_3(context):
    date_sold = fact(
        context,
        "ordinary_property_date_sold.property_3",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Date"),
            embedded("sold"),
            embedded("(mm/dd/yyyy)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_51",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10d_gross_sales_price_property_3(context):
    price = fact(
        context,
        "ordinary_property_gross_sales_price.property_3",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("Gross"),
            embedded("sales"),
            embedded("price"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_52",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10e_depreciation_allowed_property_3(context):
    deprec = fact(
        context,
        "ordinary_property_depreciation_allowed.property_3",
        type="money",
        label="Depreciation allowed or allowable since acquisition",
    )
    return value(
        deprec,
        evidence=[
            embedded("allowable acquisition since"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_53",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_10f_cost_or_basis_property_3(context):
    cost = fact(
        context,
        "ordinary_property_cost_or_other_basis.property_3",
        type="money",
        label="Cost or other basis, plus improvements and expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("expense of sale"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_54",
    type="money",
    mode="calculated",
    provides="ordinary_property_gain_or_loss_row_3",
)
def schedule_d_1_line_10g_gain_or_loss_row_3(context):
    col_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_51",
        type="money",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_52",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_53",
        type="money",
    )
    source = embedded("and (e)")
    if col_d is None:
        return no_value(evidence=[source])
    basis = col_f if col_f is not None else dollars(0)
    return value((col_d + col_e) - basis, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_55",
    type="money",
    mode="copied",
)
def schedule_d_1_line_11_loss_from_line_7(context):
    source = embedded("11 Loss, if any, from line 7")
    line_7 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_31",
        type="money",
    )
    if line_7 is None or line_7 >= dollars(0):
        return no_value(evidence=[source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type is None or filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[source])
    return value(abs(line_7), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_56",
    type="money",
    mode="calculated",
    provides="gain_from_line_7_or_amount_from_line_8",
)
def schedule_d_1_line_12_gain_from_line_7_or_line_8(context):
    form_source = embedded(
        "12 Gain, if any, from line 7, or amount from line 8, if applicable. See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Line 12 – If line 9 is zero, enter the amount from line 7. If line 9 is more than zero, enter the amount from line 8.",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_31",
        type="money",
    )
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type is None or filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[form_source, instr_source])
    line_8 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_32",
        type="money",
    )
    if line_8 is None or line_8 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    line_9 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_33",
        type="money",
    )
    if (line_9 is not None and line_9 <= dollars(0)) or line_8 >= line_7:
        return value(line_7, evidence=[form_source, instr_source])
    return value(line_8, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_57",
    type="money",
    mode="copied",
)
def schedule_d_1_line_13_gain_from_line_34(context):
    source = embedded("13 Gain, if any, from line 34")
    line_34 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_102",
        type="money",
    )
    if line_34 is None or line_34 <= dollars(0):
        return no_value(evidence=[source])
    return value(line_34, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_58",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_14_net_gain_or_loss_form_4684(context):
    net_gain_or_loss = fact(
        context,
        "net_gain_or_loss_from_federal_form_4684_lines_31_and_38a",
        type="money",
        label="Net gain or (loss) from federal Form 4684, line 31 and line 38a (completed using California amounts)",
    )
    return value(
        net_gain_or_loss,
        evidence=[
            embedded(
                "Line 14. Net gain or (loss) from federal Form 4684, line 31 and line 38a (completed using California amounts)."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_59",
    type="money",
    mode="calculated",
    provides="ordinary_gain_installment_sales",
)
def schedule_d_1_line_15_ordinary_gain_installment_sales(context):
    form_source = embedded(
        "15 Ordinary gain from installment sales from form FTB 3805E, line 25 or line 36. See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Line 15 – Enter any ordinary gain from installment sales from form FTB 3805E, line 25 or line 36.",
    )
    line_24 = semantic_value(
        context,
        "installment_sale.installment_sale_income",
        type="money",
        blank="zero",
    )
    line_26 = semantic_value(
        context,
        "installment_sale.installment_sale_gain_after_recapture",
        type="money",
        blank="zero",
    )
    line_35 = semantic_value(
        context,
        "installment_sale.related_party_installment_sale_income",
        type="money",
        blank="zero",
    )
    line_37 = semantic_value(
        context,
        "installment_sale.related_party_installment_sale_gain_after_recapture",
        type="money",
        blank="zero",
    )
    line_25 = line_24 - line_26
    line_36 = line_35 - line_37
    total = line_25 + line_36
    if total <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    return value(total, evidence=[form_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_60",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_16_ordinary_like_kind_exchanges(context):
    gain_or_loss = fact(
        context,
        "ordinary_gain_or_loss_like_kind_exchanges",
        type="money",
        label="Ordinary gain or (loss) from like-kind exchanges from federal Form 8824 (completed using California amounts)",
    )
    return value(
        gain_or_loss,
        evidence=[
            embedded(
                "16 Ordinary gain or (loss) from like-kind exchanges from federal Form 8824 (completed using California amounts)"
            ),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0005",
                "Report the exchange of like-kind property, even if no gain or loss is recognized.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_61",
    type="money",
    mode="calculated",
    provides="ordinary_gain_or_loss",
)
def schedule_d_1_line_17_combine_lines_10_through_16(context):
    line_10_row_1_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_40",
        type="money",
    )
    line_10_row_2_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_47",
        type="money",
    )
    line_10_row_3_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_54",
        type="money",
    )
    line_11_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_55",
        type="money",
    )
    line_12_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_56",
        type="money",
    )
    line_13_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_57",
        type="money",
    )
    line_14_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_58",
        type="money",
    )
    line_15_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_59",
        type="money",
    )
    line_16_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_60",
        type="money",
    )
    source = embedded("17 Combine line 10 through line 16")
    if (
        line_10_row_1_raw is None
        and line_10_row_2_raw is None
        and line_10_row_3_raw is None
        and line_11_raw is None
        and line_12_raw is None
        and line_13_raw is None
        and line_14_raw is None
        and line_15_raw is None
        and line_16_raw is None
    ):
        return no_value(evidence=[source])
    line_10_row_1 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_10_row_2 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_10_row_3 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_54",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_55",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_56",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_57",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_58",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_59",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_60",
        type="money",
        blank="zero",
    )
    total = (
        line_10_row_1
        + line_10_row_2
        + line_10_row_3
        - line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
    )
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_62",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_18a_form_4684_loss_in_line_11(context):
    form_source = embedded(
        "Line 18a. If the loss on line 11 includes a loss from federal Form 4684, Section B, Part II, column (b)(ii) of line 30 or line 35, enter that part of the loss here. See instructions."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Line 18a – If the amount of your California casualty and theft loss is not the same as the amount of your federal",
    )
    ca_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Schedule CA (540), Part II, or Schedule CA (540NR), Part III, line 15.",
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[form_source, instr_source, ca_source])
    line_11 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_55",
        type="money",
    )
    if line_11 is None or line_11 <= dollars(0):
        return no_value(evidence=[form_source, instr_source, ca_source])
    form_4684_loss = fact(
        context,
        "line_11_loss_from_federal_form_4684",
        type="money",
        label="Portion of the loss on line 11 from federal Form 4684, Section B, Part II, column (b)(ii) of line 30 or line 35 (enter as a positive number)",
    )
    if form_4684_loss is None:
        return no_value(evidence=[form_source, instr_source, ca_source])
    return value(form_4684_loss, evidence=[form_source, instr_source, ca_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_1.field_63",
    type="money",
    mode="calculated",
    provides="ordinary_gain_or_loss_redetermined",
)
def schedule_d_1_line_18b_redetermined_ordinary_gain_or_loss(context):
    source = embedded(
        "Line 18b. Redetermine the gain or (loss) on line 17, excluding the loss, if any, on line 18a. Enter here and on line 20."
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[source])
    line_17 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_61",
        type="money",
    )
    if line_17 is None:
        return no_value(evidence=[source])
    line_18a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_62",
        type="money",
        blank="zero",
    )
    return value(line_17 + abs(line_18a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_1",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_19_ordinary_federal_gain_or_loss(context):
    source = embedded(
        "Part II, Section B, Line 19. Enter ordinary federal gain or (loss) from federal Schedule 1 (Form 1040), line 4."
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[source])
    federal_amount = fact(
        context,
        "ordinary_federal_gain_or_loss",
        type="money",
        label="Ordinary federal gain or (loss) from federal Schedule 1 (Form 1040), line 4",
    )
    if federal_amount is None:
        return no_value(evidence=[source])
    return value(federal_amount, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_2",
    type="money",
    mode="copied",
)
def schedule_d_1_line_20_ordinary_california_gain_or_loss(context):
    source = embedded(
        "Line 20. Enter ordinary California gain or (loss) from line 18b."
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[source])
    line_18b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_1.field_63",
        type="money",
    )
    if line_18b is None:
        return no_value(evidence=[source])
    return value(line_18b, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_3",
    type="money",
    mode="calculated",
    provides="ordinary_gain_or_loss_adjustment_subtraction",
)
def schedule_d_1_line_21a_ordinary_gain_or_loss_subtraction(context):
    form_source = embedded(
        "Line 21a. If line 19 is more than line 20, enter the difference here and on Schedule C A (540), Part I or Schedule C A (540NR), Part II, Section B, line 4, column B."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Line 21 – Compare your federal amount entered on line 19 with your California amount entered on line 20.",
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[form_source, instr_source])
    line_19_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_1",
        type="money",
    )
    line_20_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_2",
        type="money",
    )
    if line_19_raw is None and line_20_raw is None:
        return no_value(evidence=[form_source, instr_source])
    line_19 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_2",
        type="money",
        blank="zero",
    )
    if line_19 > line_20:
        return value(line_19 - line_20, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_4",
    type="money",
    mode="calculated",
    provides="ordinary_gain_or_loss_adjustment_addition",
)
def schedule_d_1_line_21b_ordinary_gain_or_loss_addition(context):
    form_source = embedded(
        "Line 21b. If line 20 is more than line 19, enter the difference here and on Schedule C A (540), Part I or Schedule C A (540NR), Part II, Section B, line 4, column C."
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0008",
        "Line 21 – Compare your federal amount entered on line 19 with your California amount entered on line 20.",
    )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type != "individual_540_540nr":
        return no_value(evidence=[form_source, instr_source])
    line_19_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_1",
        type="money",
    )
    line_20_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_2",
        type="money",
    )
    if line_19_raw is None and line_20_raw is None:
        return no_value(evidence=[form_source, instr_source])
    line_19 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_2",
        type="money",
        blank="zero",
    )
    if line_20 > line_19:
        return value(line_20 - line_19, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_5",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_22a_description_property_a(context):
    desc = fact(
        context,
        "recapture_property_description.property_a",
        type="text",
        label="Description of IRC Sections 1245, 1250, 1252, 1254, and 1255 property.",
    )
    return value(
        desc,
        evidence=[
            embedded("22 A"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_6",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22a_date_acquired_property_a(context):
    date_acquired = fact(
        context,
        "recapture_property_date_acquired.property_a",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("22 A"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_7",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22a_date_sold_property_a(context):
    date_sold = fact(
        context,
        "recapture_property_date_sold.property_a",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("22 A"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_8",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_22b_description_property_b(context):
    desc = fact(
        context,
        "recapture_property_description.property_b",
        type="text",
        label="Description of IRC Sections 1245, 1250, 1252, 1254, and 1255 property.",
    )
    return value(
        desc,
        evidence=[
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_9",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22b_date_acquired_property_b(context):
    date_acquired = fact(
        context,
        "recapture_property_date_acquired.property_b",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_10",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22b_date_sold_property_b(context):
    date_sold = fact(
        context,
        "recapture_property_date_sold.property_b",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_11",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_22c_description_property_c(context):
    desc = fact(
        context,
        "recapture_property_description.property_c",
        type="text",
        label="Description of IRC Sections 1245, 1250, 1252, 1254, and 1255 property.",
    )
    return value(
        desc,
        evidence=[
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_12",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22c_date_acquired_property_c(context):
    date_acquired = fact(
        context,
        "recapture_property_date_acquired.property_c",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_13",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22c_date_sold_property_c(context):
    date_sold = fact(
        context,
        "recapture_property_date_sold.property_c",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_14",
    type="text",
    mode="user_entry",
)
def schedule_d_1_line_22d_description_property_d(context):
    desc = fact(
        context,
        "recapture_property_description.property_d",
        type="text",
        label="Description of IRC Sections 1245, 1250, 1252, 1254, and 1255 property.",
    )
    return value(
        desc,
        evidence=[
            embedded("Property D"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_15",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22d_date_acquired_property_d(context):
    date_acquired = fact(
        context,
        "recapture_property_date_acquired.property_d",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    return value(
        date_acquired,
        evidence=[
            embedded("Property D"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_16",
    type="date",
    mode="user_entry",
)
def schedule_d_1_line_22d_date_sold_property_d(context):
    date_sold = fact(
        context,
        "recapture_property_date_sold.property_d",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    return value(
        date_sold,
        evidence=[
            embedded("Property D"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_17",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_23_gross_sales_price_property_a(context):
    price = fact(
        context,
        "recapture_property_gross_sales_price.property_a",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("23 Gross sales price"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_18",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_23_gross_sales_price_property_b(context):
    price = fact(
        context,
        "recapture_property_gross_sales_price.property_b",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("23 Gross sales price"),
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_19",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_23_gross_sales_price_property_c(context):
    price = fact(
        context,
        "recapture_property_gross_sales_price.property_c",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("23 Gross sales price"),
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_20",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_23_gross_sales_price_property_d(context):
    price = fact(
        context,
        "recapture_property_gross_sales_price.property_d",
        type="money",
        label="Gross sales price",
    )
    return value(
        price,
        evidence=[
            embedded("23 Gross sales price"),
            embedded("Property D"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_21",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_24_cost_or_basis_property_a(context):
    cost = fact(
        context,
        "recapture_property_cost_or_other_basis.property_a",
        type="money",
        label="Cost or other basis plus expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("24 Cost or other basis plus expense of sale"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_22",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_24_cost_or_basis_property_b(context):
    cost = fact(
        context,
        "recapture_property_cost_or_other_basis.property_b",
        type="money",
        label="Cost or other basis plus expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("24 Cost or other basis plus expense of sale"),
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_23",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_24_cost_or_basis_property_c(context):
    cost = fact(
        context,
        "recapture_property_cost_or_other_basis.property_c",
        type="money",
        label="Cost or other basis plus expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("24 Cost or other basis plus expense of sale"),
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_24",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_24_cost_or_basis_property_d(context):
    cost = fact(
        context,
        "recapture_property_cost_or_other_basis.property_d",
        type="money",
        label="Cost or other basis plus expense of sale",
    )
    return value(
        cost,
        evidence=[
            embedded("24 Cost or other basis plus expense of sale"),
            embedded("Property D"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_25",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_25_depreciation_allowed_property_a(context):
    deprec = fact(
        context,
        "recapture_property_depreciation_allowed.property_a",
        type="money",
        label="Depreciation (or depletion) allowed or allowable",
    )
    return value(
        deprec,
        evidence=[
            embedded("25 Depreciation (or depletion) allowed or allowable"),
            embedded("Property A"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_26",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_25_depreciation_allowed_property_b(context):
    deprec = fact(
        context,
        "recapture_property_depreciation_allowed.property_b",
        type="money",
        label="Depreciation (or depletion) allowed or allowable",
    )
    return value(
        deprec,
        evidence=[
            embedded("25 Depreciation (or depletion) allowed or allowable"),
            embedded("Property B"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_27",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_25_depreciation_allowed_property_c(context):
    deprec = fact(
        context,
        "recapture_property_depreciation_allowed.property_c",
        type="money",
        label="Depreciation (or depletion) allowed or allowable",
    )
    return value(
        deprec,
        evidence=[
            embedded("25 Depreciation (or depletion) allowed or allowable"),
            embedded("Property C"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_28",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_25_depreciation_allowed_property_d(context):
    deprec = fact(
        context,
        "recapture_property_depreciation_allowed.property_d",
        type="money",
        label="Depreciation (or depletion) allowed or allowable",
    )
    return value(
        deprec,
        evidence=[
            embedded("25 Depreciation (or depletion) allowed or allowable"),
            embedded("Property D"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_29",
    type="money",
    mode="calculated",
    provides="recapture_property_adjusted_basis_property_a",
)
def schedule_d_1_line_26_adjusted_basis_property_a(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_21",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_25",
        type="money",
    )
    source = embedded("26 Adjusted basis. Subtract line 25 from line 24")
    if line_24 is None and line_25 is None:
        return no_value(evidence=[source])
    val_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_21",
        type="money",
        blank="zero",
    )
    val_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_25",
        type="money",
        blank="zero",
    )
    return value(val_24 - val_25, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_30",
    type="money",
    mode="calculated",
    provides="recapture_property_adjusted_basis_property_b",
)
def schedule_d_1_line_26_adjusted_basis_property_b(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_22",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_26",
        type="money",
    )
    source = embedded("26 Adjusted basis. Subtract line 25 from line 24")
    if line_24 is None and line_25 is None:
        return no_value(evidence=[source])
    val_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_22",
        type="money",
        blank="zero",
    )
    val_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_26",
        type="money",
        blank="zero",
    )
    return value(val_24 - val_25, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_31",
    type="money",
    mode="calculated",
    provides="recapture_property_adjusted_basis_property_c",
)
def schedule_d_1_line_26_adjusted_basis_property_c(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_23",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_27",
        type="money",
    )
    source = embedded("26 Adjusted basis. Subtract line 25 from line 24")
    if line_24 is None and line_25 is None:
        return no_value(evidence=[source])
    val_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_23",
        type="money",
        blank="zero",
    )
    val_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_27",
        type="money",
        blank="zero",
    )
    return value(val_24 - val_25, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_32",
    type="money",
    mode="calculated",
    provides="recapture_property_adjusted_basis_property_d",
)
def schedule_d_1_line_26_adjusted_basis_property_d(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_24",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_28",
        type="money",
    )
    source = embedded("26 Adjusted basis. Subtract line 25 from line 24")
    if line_24 is None and line_25 is None:
        return no_value(evidence=[source])
    val_24 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_24",
        type="money",
        blank="zero",
    )
    val_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_28",
        type="money",
        blank="zero",
    )
    return value(val_24 - val_25, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_33",
    type="money",
    mode="calculated",
    provides="recapture_property_total_gain_property_a",
)
def schedule_d_1_line_27_total_gain_property_a(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_17",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_29",
        type="money",
    )
    source = embedded("27 Total gain. Subtract line 26 from line 23")
    if line_23 is None and line_26 is None:
        return no_value(evidence=[source])
    val_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_17",
        type="money",
        blank="zero",
    )
    val_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_29",
        type="money",
        blank="zero",
    )
    return value(val_23 - val_26, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_34",
    type="money",
    mode="calculated",
    provides="recapture_property_total_gain_property_b",
)
def schedule_d_1_line_27_total_gain_property_b(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_18",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_30",
        type="money",
    )
    source = embedded("27 Total gain. Subtract line 26 from line 23")
    if line_23 is None and line_26 is None:
        return no_value(evidence=[source])
    val_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_18",
        type="money",
        blank="zero",
    )
    val_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_30",
        type="money",
        blank="zero",
    )
    return value(val_23 - val_26, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_35",
    type="money",
    mode="calculated",
    provides="recapture_property_total_gain_property_c",
)
def schedule_d_1_line_27_total_gain_property_c(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_19",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_31",
        type="money",
    )
    source = embedded("27 Total gain. Subtract line 26 from line 23")
    if line_23 is None and line_26 is None:
        return no_value(evidence=[source])
    val_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_19",
        type="money",
        blank="zero",
    )
    val_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_31",
        type="money",
        blank="zero",
    )
    return value(val_23 - val_26, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_36",
    type="money",
    mode="calculated",
    provides="recapture_property_total_gain_property_d",
)
def schedule_d_1_line_27_total_gain_property_d(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_20",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_32",
        type="money",
    )
    source = embedded("27 Total gain. Subtract line 26 from line 23")
    if line_23 is None and line_26 is None:
        return no_value(evidence=[source])
    val_23 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_20",
        type="money",
        blank="zero",
    )
    val_26 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_32",
        type="money",
        blank="zero",
    )
    return value(val_23 - val_26, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_37",
    type="money",
    mode="calculated",
    provides="section_1245_depreciation_allowed_property_a",
)
def schedule_d_1_line_28a_section_1245_depreciation_property_a(context):
    section_source = embedded("28 If IRC Section 1245 property:")
    line_source = embedded("a Depreciation allowed or allowable from line 25")
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_25",
        type="money",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_25 is None or line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1245":
        return no_value(evidence=[section_source, line_source])
    return value(line_25, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_38",
    type="money",
    mode="calculated",
    provides="section_1245_depreciation_allowed_property_b",
)
def schedule_d_1_line_28a_section_1245_depreciation_property_b(context):
    section_source = embedded("28 If IRC Section 1245 property:")
    line_source = embedded("a Depreciation allowed or allowable from line 25")
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_26",
        type="money",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_25 is None or line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1245":
        return no_value(evidence=[section_source, line_source])
    return value(line_25, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_39",
    type="money",
    mode="calculated",
    provides="section_1245_depreciation_allowed_property_c",
)
def schedule_d_1_line_28a_section_1245_depreciation_property_c(context):
    section_source = embedded("28 If IRC Section 1245 property:")
    line_source = embedded("a Depreciation allowed or allowable from line 25")
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_27",
        type="money",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_25 is None or line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1245":
        return no_value(evidence=[section_source, line_source])
    return value(line_25, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_40",
    type="money",
    mode="calculated",
    provides="section_1245_depreciation_allowed_property_d",
)
def schedule_d_1_line_28a_section_1245_depreciation_property_d(context):
    section_source = embedded("28 If IRC Section 1245 property:")
    line_source = embedded("a Depreciation allowed or allowable from line 25")
    line_25 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_28",
        type="money",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_25 is None or line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1245":
        return no_value(evidence=[section_source, line_source])
    return value(line_25, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_41",
    type="money",
    mode="calculated",
    provides="section_1245_recapture_gain_property_a",
)
def schedule_d_1_line_28b_section_1245_recapture_gain_property_a(context):
    source = embedded("b Enter the smaller of line 27 or line 28a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_28a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_37",
        type="money",
    )
    if line_27 is None or line_28a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_28a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_42",
    type="money",
    mode="calculated",
    provides="section_1245_recapture_gain_property_b",
)
def schedule_d_1_line_28b_section_1245_recapture_gain_property_b(context):
    source = embedded("b Enter the smaller of line 27 or line 28a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_28a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_38",
        type="money",
    )
    if line_27 is None or line_28a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_28a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_43",
    type="money",
    mode="calculated",
    provides="section_1245_recapture_gain_property_c",
)
def schedule_d_1_line_28b_section_1245_recapture_gain_property_c(context):
    source = embedded("b Enter the smaller of line 27 or line 28a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_28a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_39",
        type="money",
    )
    if line_27 is None or line_28a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_28a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_44",
    type="money",
    mode="calculated",
    provides="section_1245_recapture_gain_property_d",
)
def schedule_d_1_line_28b_section_1245_recapture_gain_property_d(context):
    source = embedded("b Enter the smaller of line 27 or line 28a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_28a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_40",
        type="money",
    )
    if line_27 is None or line_28a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_28a), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_45",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29a_section_1250_additional_depreciation_property_a(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    line_source = embedded("a Additional depreciation after 12/31/76. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29a – Enter the additional depreciation for the period after December 31, 1976.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source, instr_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, line_source, instr_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_a",
        type="boolean",
        label="Was straight-line depreciation used for Property A?",
    )
    if straight_line_used:
        return no_value(evidence=[section_source, line_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1976.property_a",
        type="money",
        label="Additional depreciation after 12/31/76 for Property A",
    )
    if additional_depreciation is None:
        return no_value(evidence=[section_source, line_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[section_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_46",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29a_section_1250_additional_depreciation_property_b(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    line_source = embedded("a Additional depreciation after 12/31/76. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29a – Enter the additional depreciation for the period after December 31, 1976.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source, instr_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, line_source, instr_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_b",
        type="boolean",
        label="Was straight-line depreciation used for Property B?",
    )
    if straight_line_used:
        return no_value(evidence=[section_source, line_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1976.property_b",
        type="money",
        label="Additional depreciation after 12/31/76 for Property B",
    )
    if additional_depreciation is None:
        return no_value(evidence=[section_source, line_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[section_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_47",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29a_section_1250_additional_depreciation_property_c(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    line_source = embedded("a Additional depreciation after 12/31/76. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29a – Enter the additional depreciation for the period after December 31, 1976.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source, instr_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, line_source, instr_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_c",
        type="boolean",
        label="Was straight-line depreciation used for Property C?",
    )
    if straight_line_used:
        return no_value(evidence=[section_source, line_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1976.property_c",
        type="money",
        label="Additional depreciation after 12/31/76 for Property C",
    )
    if additional_depreciation is None:
        return no_value(evidence=[section_source, line_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[section_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_48",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29a_section_1250_additional_depreciation_property_d(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    line_source = embedded("a Additional depreciation after 12/31/76. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29a – Enter the additional depreciation for the period after December 31, 1976.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source, instr_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, line_source, instr_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_d",
        type="boolean",
        label="Was straight-line depreciation used for Property D?",
    )
    if straight_line_used:
        return no_value(evidence=[section_source, line_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1976.property_d",
        type="money",
        label="Additional depreciation after 12/31/76 for Property D",
    )
    if additional_depreciation is None:
        return no_value(evidence=[section_source, line_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[section_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_49",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_after_1976_property_a",
)
def schedule_d_1_line_29b_section_1250_recapture_after_1976_property_a(context):
    form_source_1 = embedded("b Applicable percentage multiplied by the smaller of")
    form_source_2 = embedded("line 27 or line 29a. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29b – Use 100% as the percentage for this line unless you have low-income rental property described in IRC\nSection 1250(a)(1)(B).",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_45",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source_1, form_source_2, instr_source])
    base = max(min(line_27, line_29a), dollars(0))
    if base <= dollars(0):
        return value(dollars(0), evidence=[form_source_1, form_source_2, instr_source])
    is_low_income = fact(
        context,
        "section_1250_low_income_rental_property.property_a",
        type="boolean",
        label="Is Property A low-income rental property under IRC Section 1250(a)(1)(B)?",
    )
    if is_low_income:
        applicable_percentage = fact(
            context,
            "section_1250_applicable_percentage.property_a",
            type="rate",
            label="Applicable percentage for low-income rental Property A",
            description="Applicable percentage under IRC Section 1250(a)(1)(B) (from federal Form 4797 instructions)",
        )
        if applicable_percentage is None:
            return no_value(evidence=[form_source_1, form_source_2, instr_source])
    else:
        applicable_percentage = 1
    return value(
        round_dollars(base * applicable_percentage),
        evidence=[form_source_1, form_source_2, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_50",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_after_1976_property_b",
)
def schedule_d_1_line_29b_section_1250_recapture_after_1976_property_b(context):
    form_source_1 = embedded("b Applicable percentage multiplied by the smaller of")
    form_source_2 = embedded("line 27 or line 29a. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29b – Use 100% as the percentage for this line unless you have low-income rental property described in IRC\nSection 1250(a)(1)(B).",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_46",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source_1, form_source_2, instr_source])
    base = max(min(line_27, line_29a), dollars(0))
    if base <= dollars(0):
        return value(dollars(0), evidence=[form_source_1, form_source_2, instr_source])
    is_low_income = fact(
        context,
        "section_1250_low_income_rental_property.property_b",
        type="boolean",
        label="Is Property B low-income rental property under IRC Section 1250(a)(1)(B)?",
    )
    if is_low_income:
        applicable_percentage = fact(
            context,
            "section_1250_applicable_percentage.property_b",
            type="rate",
            label="Applicable percentage for low-income rental Property B",
            description="Applicable percentage under IRC Section 1250(a)(1)(B) (from federal Form 4797 instructions)",
        )
        if applicable_percentage is None:
            return no_value(evidence=[form_source_1, form_source_2, instr_source])
    else:
        applicable_percentage = 1
    return value(
        round_dollars(base * applicable_percentage),
        evidence=[form_source_1, form_source_2, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_51",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_after_1976_property_c",
)
def schedule_d_1_line_29b_section_1250_recapture_after_1976_property_c(context):
    form_source_1 = embedded("b Applicable percentage multiplied by the smaller of")
    form_source_2 = embedded("line 27 or line 29a. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29b – Use 100% as the percentage for this line unless you have low-income rental property described in IRC\nSection 1250(a)(1)(B).",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_47",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source_1, form_source_2, instr_source])
    base = max(min(line_27, line_29a), dollars(0))
    if base <= dollars(0):
        return value(dollars(0), evidence=[form_source_1, form_source_2, instr_source])
    is_low_income = fact(
        context,
        "section_1250_low_income_rental_property.property_c",
        type="boolean",
        label="Is Property C low-income rental property under IRC Section 1250(a)(1)(B)?",
    )
    if is_low_income:
        applicable_percentage = fact(
            context,
            "section_1250_applicable_percentage.property_c",
            type="rate",
            label="Applicable percentage for low-income rental Property C",
            description="Applicable percentage under IRC Section 1250(a)(1)(B) (from federal Form 4797 instructions)",
        )
        if applicable_percentage is None:
            return no_value(evidence=[form_source_1, form_source_2, instr_source])
    else:
        applicable_percentage = 1
    return value(
        round_dollars(base * applicable_percentage),
        evidence=[form_source_1, form_source_2, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_52",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_after_1976_property_d",
)
def schedule_d_1_line_29b_section_1250_recapture_after_1976_property_d(context):
    form_source_1 = embedded("b Applicable percentage multiplied by the smaller of")
    form_source_2 = embedded("line 27 or line 29a. See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29b – Use 100% as the percentage for this line unless you have low-income rental property described in IRC\nSection 1250(a)(1)(B).",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_48",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source_1, form_source_2, instr_source])
    base = max(min(line_27, line_29a), dollars(0))
    if base <= dollars(0):
        return value(dollars(0), evidence=[form_source_1, form_source_2, instr_source])
    is_low_income = fact(
        context,
        "section_1250_low_income_rental_property.property_d",
        type="boolean",
        label="Is Property D low-income rental property under IRC Section 1250(a)(1)(B)?",
    )
    if is_low_income:
        applicable_percentage = fact(
            context,
            "section_1250_applicable_percentage.property_d",
            type="rate",
            label="Applicable percentage for low-income rental Property D",
            description="Applicable percentage under IRC Section 1250(a)(1)(B) (from federal Form 4797 instructions)",
        )
        if applicable_percentage is None:
            return no_value(evidence=[form_source_1, form_source_2, instr_source])
    else:
        applicable_percentage = 1
    return value(
        round_dollars(base * applicable_percentage),
        evidence=[form_source_1, form_source_2, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_53",
    type="money",
    mode="calculated",
    provides="section_1250_gain_less_additional_depreciation_after_1976_property_a",
)
def schedule_d_1_line_29c_section_1250_gain_less_addl_deprec_property_a(context):
    source_1 = embedded("c Subtract line 29a from line 27. If line 27 is not more than")
    source_2 = embedded("line 29a, skip line 29d and line 29e")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_45",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[source_1, source_2])
    return value(line_27 - line_29a, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_54",
    type="money",
    mode="calculated",
    provides="section_1250_gain_less_additional_depreciation_after_1976_property_b",
)
def schedule_d_1_line_29c_section_1250_gain_less_addl_deprec_property_b(context):
    source_1 = embedded("c Subtract line 29a from line 27. If line 27 is not more than")
    source_2 = embedded("line 29a, skip line 29d and line 29e")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_46",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[source_1, source_2])
    return value(line_27 - line_29a, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_55",
    type="money",
    mode="calculated",
    provides="section_1250_gain_less_additional_depreciation_after_1976_property_c",
)
def schedule_d_1_line_29c_section_1250_gain_less_addl_deprec_property_c(context):
    source_1 = embedded("c Subtract line 29a from line 27. If line 27 is not more than")
    source_2 = embedded("line 29a, skip line 29d and line 29e")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_47",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[source_1, source_2])
    return value(line_27 - line_29a, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_56",
    type="money",
    mode="calculated",
    provides="section_1250_gain_less_additional_depreciation_after_1976_property_d",
)
def schedule_d_1_line_29c_section_1250_gain_less_addl_deprec_property_d(context):
    source_1 = embedded("c Subtract line 29a from line 27. If line 27 is not more than")
    source_2 = embedded("line 29a, skip line 29d and line 29e")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_48",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= dollars(0):
        return no_value(evidence=[source_1, source_2])
    return value(line_27 - line_29a, evidence=[source_1, source_2])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_57",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29d_section_1250_addl_deprec_1971_1976_property_a(context):
    line_source = embedded("d Additional depreciation after 12/31/70 and before 1/1/77")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29d – Enter the additional depreciation after December 31, 1970 and before January 1, 1977.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_45",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= line_29a:
        return no_value(evidence=[line_source, skip_source, instr_source])
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_6",
        type="date",
    )
    if date_acquired is not None and date_acquired >= date("1977-01-01"):
        return no_value(evidence=[line_source, skip_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1970_before_1977.property_a",
        type="money",
        label="Additional depreciation after 12/31/70 and before 1/1/77 for Property A",
    )
    if additional_depreciation is None:
        return no_value(evidence=[line_source, skip_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[line_source, skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_58",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29d_section_1250_addl_deprec_1971_1976_property_b(context):
    line_source = embedded("d Additional depreciation after 12/31/70 and before 1/1/77")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29d – Enter the additional depreciation after December 31, 1970 and before January 1, 1977.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_46",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= line_29a:
        return no_value(evidence=[line_source, skip_source, instr_source])
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_9",
        type="date",
    )
    if date_acquired is not None and date_acquired >= date("1977-01-01"):
        return no_value(evidence=[line_source, skip_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1970_before_1977.property_b",
        type="money",
        label="Additional depreciation after 12/31/70 and before 1/1/77 for Property B",
    )
    if additional_depreciation is None:
        return no_value(evidence=[line_source, skip_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[line_source, skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_59",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29d_section_1250_addl_deprec_1971_1976_property_c(context):
    line_source = embedded("d Additional depreciation after 12/31/70 and before 1/1/77")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29d – Enter the additional depreciation after December 31, 1970 and before January 1, 1977.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_47",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= line_29a:
        return no_value(evidence=[line_source, skip_source, instr_source])
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_12",
        type="date",
    )
    if date_acquired is not None and date_acquired >= date("1977-01-01"):
        return no_value(evidence=[line_source, skip_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1970_before_1977.property_c",
        type="money",
        label="Additional depreciation after 12/31/70 and before 1/1/77 for Property C",
    )
    if additional_depreciation is None:
        return no_value(evidence=[line_source, skip_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[line_source, skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_60",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29d_section_1250_addl_deprec_1971_1976_property_d(context):
    line_source = embedded("d Additional depreciation after 12/31/70 and before 1/1/77")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29d – Enter the additional depreciation after December 31, 1970 and before January 1, 1977.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_29a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_48",
        type="money",
    )
    if line_27 is None or line_29a is None or line_27 <= line_29a:
        return no_value(evidence=[line_source, skip_source, instr_source])
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_15",
        type="date",
    )
    if date_acquired is not None and date_acquired >= date("1977-01-01"):
        return no_value(evidence=[line_source, skip_source, instr_source])
    additional_depreciation = fact(
        context,
        "section_1250_additional_depreciation_after_1970_before_1977.property_d",
        type="money",
        label="Additional depreciation after 12/31/70 and before 1/1/77 for Property D",
    )
    if additional_depreciation is None:
        return no_value(evidence=[line_source, skip_source, instr_source])
    return value(
        additional_depreciation,
        evidence=[line_source, skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_61",
    type="money",
    mode="calculated",
    provides="section_1250_smaller_of_line_29c_or_line_29d_property_a",
)
def schedule_d_1_line_29e_section_1250_smaller_of_29c_or_29d_property_a(context):
    source = embedded("e Enter the smaller of line 29c or line 29d")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    line_29c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_53",
        type="money",
    )
    line_29d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_57",
        type="money",
    )
    if line_29c is None or line_29d is None or line_29c <= dollars(0):
        return no_value(evidence=[source, skip_source])
    return value(min(line_29c, line_29d), evidence=[source, skip_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_62",
    type="money",
    mode="calculated",
    provides="section_1250_smaller_of_line_29c_or_line_29d_property_b",
)
def schedule_d_1_line_29e_section_1250_smaller_of_29c_or_29d_property_b(context):
    source = embedded("e Enter the smaller of line 29c or line 29d")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    line_29c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_54",
        type="money",
    )
    line_29d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_58",
        type="money",
    )
    if line_29c is None or line_29d is None or line_29c <= dollars(0):
        return no_value(evidence=[source, skip_source])
    return value(min(line_29c, line_29d), evidence=[source, skip_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_63",
    type="money",
    mode="calculated",
    provides="section_1250_smaller_of_line_29c_or_line_29d_property_c",
)
def schedule_d_1_line_29e_section_1250_smaller_of_29c_or_29d_property_c(context):
    source = embedded("e Enter the smaller of line 29c or line 29d")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    line_29c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_55",
        type="money",
    )
    line_29d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_59",
        type="money",
    )
    if line_29c is None or line_29d is None or line_29c <= dollars(0):
        return no_value(evidence=[source, skip_source])
    return value(min(line_29c, line_29d), evidence=[source, skip_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_64",
    type="money",
    mode="calculated",
    provides="section_1250_smaller_of_line_29c_or_line_29d_property_d",
)
def schedule_d_1_line_29e_section_1250_smaller_of_29c_or_29d_property_d(context):
    source = embedded("e Enter the smaller of line 29c or line 29d")
    skip_source = embedded("line 29a, skip line 29d and line 29e")
    line_29c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_56",
        type="money",
    )
    line_29d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_60",
        type="money",
    )
    if line_29c is None or line_29d is None or line_29c <= dollars(0):
        return no_value(evidence=[source, skip_source])
    return value(min(line_29c, line_29d), evidence=[source, skip_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_65",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29f_section_1250_section_291_amount_property_a(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded(
        "IRC Section 291 amount (for corporations only). See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29f – Refer to the instructions for federal Form 4797, line 26f. California law generally follows IRC Section 291",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type not in ("corporation_100_100w", "s_corporation_100s"):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    sec_291_amount = fact(
        context,
        "section_1250_section_291_amount.property_a",
        type="money",
        label="IRC Section 291 amount for Property A (for corporations only)",
        description="Ordinary income amount computed according to federal Form 4797, line 26f instructions using California figures",
    )
    if sec_291_amount is None:
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    return value(
        sec_291_amount,
        evidence=[section_source, corp_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_66",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29f_section_1250_section_291_amount_property_b(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded(
        "IRC Section 291 amount (for corporations only). See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29f – Refer to the instructions for federal Form 4797, line 26f. California law generally follows IRC Section 291",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type not in ("corporation_100_100w", "s_corporation_100s"):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    sec_291_amount = fact(
        context,
        "section_1250_section_291_amount.property_b",
        type="money",
        label="IRC Section 291 amount for Property B (for corporations only)",
        description="Ordinary income amount computed according to federal Form 4797, line 26f instructions using California figures",
    )
    if sec_291_amount is None:
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    return value(
        sec_291_amount,
        evidence=[section_source, corp_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_67",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29f_section_1250_section_291_amount_property_c(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded(
        "IRC Section 291 amount (for corporations only). See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29f – Refer to the instructions for federal Form 4797, line 26f. California law generally follows IRC Section 291",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type not in ("corporation_100_100w", "s_corporation_100s"):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    sec_291_amount = fact(
        context,
        "section_1250_section_291_amount.property_c",
        type="money",
        label="IRC Section 291 amount for Property C (for corporations only)",
        description="Ordinary income amount computed according to federal Form 4797, line 26f instructions using California figures",
    )
    if sec_291_amount is None:
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    return value(
        sec_291_amount,
        evidence=[section_source, corp_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_68",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_29f_section_1250_section_291_amount_property_d(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded(
        "IRC Section 291 amount (for corporations only). See instructions"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 29f – Refer to the instructions for federal Form 4797, line 26f. California law generally follows IRC Section 291",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type not in ("corporation_100_100w", "s_corporation_100s"):
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    sec_291_amount = fact(
        context,
        "section_1250_section_291_amount.property_d",
        type="money",
        label="IRC Section 291 amount for Property D (for corporations only)",
        description="Ordinary income amount computed according to federal Form 4797, line 26f instructions using California figures",
    )
    if sec_291_amount is None:
        return no_value(
            evidence=[section_source, corp_source, line_source, instr_source]
        )
    return value(
        sec_291_amount,
        evidence=[section_source, corp_source, line_source, instr_source],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_69",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_gain_property_a",
)
def schedule_d_1_line_29g_section_1250_recapture_gain_property_a(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded("g Add line 29b, line 29e, and line 29f")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, corp_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, corp_source, line_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_a",
        type="boolean",
        label="Was straight-line depreciation used for Property A?",
    )
    line_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_65",
        type="money",
    )
    if straight_line_used:
        if line_29f is not None:
            return value(
                line_29f,
                evidence=[section_source, corp_source, line_source],
            )
        return value(
            dollars(0),
            evidence=[section_source, corp_source, line_source],
        )
    line_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_49",
        type="money",
    )
    line_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_61",
        type="money",
    )
    if line_29b is None and line_29e is None and line_29f is None:
        return no_value(evidence=[section_source, corp_source, line_source])
    val_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_49",
        type="money",
        blank="zero",
    )
    val_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_61",
        type="money",
        blank="zero",
    )
    val_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_65",
        type="money",
        blank="zero",
    )
    return value(
        val_29b + val_29e + val_29f,
        evidence=[section_source, corp_source, line_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_70",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_gain_property_b",
)
def schedule_d_1_line_29g_section_1250_recapture_gain_property_b(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded("g Add line 29b, line 29e, and line 29f")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, corp_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, corp_source, line_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_b",
        type="boolean",
        label="Was straight-line depreciation used for Property B?",
    )
    line_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_66",
        type="money",
    )
    if straight_line_used:
        if line_29f is not None:
            return value(
                line_29f,
                evidence=[section_source, corp_source, line_source],
            )
        return value(
            dollars(0),
            evidence=[section_source, corp_source, line_source],
        )
    line_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_50",
        type="money",
    )
    line_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_62",
        type="money",
    )
    if line_29b is None and line_29e is None and line_29f is None:
        return no_value(evidence=[section_source, corp_source, line_source])
    val_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_50",
        type="money",
        blank="zero",
    )
    val_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_62",
        type="money",
        blank="zero",
    )
    val_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_66",
        type="money",
        blank="zero",
    )
    return value(
        val_29b + val_29e + val_29f,
        evidence=[section_source, corp_source, line_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_71",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_gain_property_c",
)
def schedule_d_1_line_29g_section_1250_recapture_gain_property_c(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded("g Add line 29b, line 29e, and line 29f")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, corp_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, corp_source, line_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_c",
        type="boolean",
        label="Was straight-line depreciation used for Property C?",
    )
    line_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_67",
        type="money",
    )
    if straight_line_used:
        if line_29f is not None:
            return value(
                line_29f,
                evidence=[section_source, corp_source, line_source],
            )
        return value(
            dollars(0),
            evidence=[section_source, corp_source, line_source],
        )
    line_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_51",
        type="money",
    )
    line_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_63",
        type="money",
    )
    if line_29b is None and line_29e is None and line_29f is None:
        return no_value(evidence=[section_source, corp_source, line_source])
    val_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_51",
        type="money",
        blank="zero",
    )
    val_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_63",
        type="money",
        blank="zero",
    )
    val_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_67",
        type="money",
        blank="zero",
    )
    return value(
        val_29b + val_29e + val_29f,
        evidence=[section_source, corp_source, line_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_72",
    type="money",
    mode="calculated",
    provides="section_1250_recapture_gain_property_d",
)
def schedule_d_1_line_29g_section_1250_recapture_gain_property_d(context):
    section_source = embedded(
        "29 If IRC Section 1250 property: If straight-line depreciation was used,"
    )
    corp_source = embedded(
        "enter 0 on line 29g, except for a corporation subject to IRC Sec. 291:"
    )
    line_source = embedded("g Add line 29b, line 29e, and line 29f")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, corp_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1250":
        return no_value(evidence=[section_source, corp_source, line_source])
    straight_line_used = fact(
        context,
        "section_1250_straight_line_used.property_d",
        type="boolean",
        label="Was straight-line depreciation used for Property D?",
    )
    line_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_68",
        type="money",
    )
    if straight_line_used:
        if line_29f is not None:
            return value(
                line_29f,
                evidence=[section_source, corp_source, line_source],
            )
        return value(
            dollars(0),
            evidence=[section_source, corp_source, line_source],
        )
    line_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_52",
        type="money",
    )
    line_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_64",
        type="money",
    )
    if line_29b is None and line_29e is None and line_29f is None:
        return no_value(evidence=[section_source, corp_source, line_source])
    val_29b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_52",
        type="money",
        blank="zero",
    )
    val_29e = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_64",
        type="money",
        blank="zero",
    )
    val_29f = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_68",
        type="money",
        blank="zero",
    )
    return value(
        val_29b + val_29e + val_29f,
        evidence=[section_source, corp_source, line_source],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_73",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_30a_section_1252_expenses_property_a(context):
    section_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    skip_source = embedded(
        "of farm land or if form is being completed for a partnership."
    )
    line_source = embedded("a Soil, water, and land clearing expenses")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1252":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    expenses = fact(
        context,
        "section_1252_soil_water_land_clearing_expenses.property_a",
        type="money",
        label="Soil, water, and land clearing expenses for Property A",
    )
    if expenses is None:
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    return value(
        expenses,
        evidence=[section_source, skip_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_74",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_30a_section_1252_expenses_property_b(context):
    section_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    skip_source = embedded(
        "of farm land or if form is being completed for a partnership."
    )
    line_source = embedded("a Soil, water, and land clearing expenses")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1252":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    expenses = fact(
        context,
        "section_1252_soil_water_land_clearing_expenses.property_b",
        type="money",
        label="Soil, water, and land clearing expenses for Property B",
    )
    if expenses is None:
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    return value(
        expenses,
        evidence=[section_source, skip_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_75",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_30a_section_1252_expenses_property_c(context):
    section_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    skip_source = embedded(
        "of farm land or if form is being completed for a partnership."
    )
    line_source = embedded("a Soil, water, and land clearing expenses")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1252":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    expenses = fact(
        context,
        "section_1252_soil_water_land_clearing_expenses.property_c",
        type="money",
        label="Soil, water, and land clearing expenses for Property C",
    )
    if expenses is None:
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    return value(
        expenses,
        evidence=[section_source, skip_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_76",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_30a_section_1252_expenses_property_d(context):
    section_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    skip_source = embedded(
        "of farm land or if form is being completed for a partnership."
    )
    line_source = embedded("a Soil, water, and land clearing expenses")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1252":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    expenses = fact(
        context,
        "section_1252_soil_water_land_clearing_expenses.property_d",
        type="money",
        label="Soil, water, and land clearing expenses for Property D",
    )
    if expenses is None:
        return no_value(
            evidence=[section_source, skip_source, line_source, instr_source]
        )
    return value(
        expenses,
        evidence=[section_source, skip_source, line_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_77",
    type="money",
    mode="calculated",
    provides="section_1252_applicable_percentage_line_30a_property_a",
)
def schedule_d_1_line_30b_section_1252_applicable_pct_amount_property_a(context):
    form_source = embedded(
        "b Applicable percentage multiplied by line 30a. See instructions"
    )
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 30b – Enter 100% of line 30a on line 30b if your property was held for 10 years or longer. If your property was\nheld for less than 10 years, use the same percentage required by federal law.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_30a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_73",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0) or line_30a is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if line_30a <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_6",
        type="date",
    )
    date_sold = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_7",
        type="date",
    )
    if date_acquired is None or date_sold is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    one_day = date("2025-01-02") - date("2025-01-01")
    days_per_year = date("2026-01-01") - date("2025-01-01")
    leap_day_count = 0
    for leap_day in (
        date("1904-02-29"),
        date("1908-02-29"),
        date("1912-02-29"),
        date("1916-02-29"),
        date("1920-02-29"),
        date("1924-02-29"),
        date("1928-02-29"),
        date("1932-02-29"),
        date("1936-02-29"),
        date("1940-02-29"),
        date("1944-02-29"),
        date("1948-02-29"),
        date("1952-02-29"),
        date("1956-02-29"),
        date("1960-02-29"),
        date("1964-02-29"),
        date("1968-02-29"),
        date("1972-02-29"),
        date("1976-02-29"),
        date("1980-02-29"),
        date("1984-02-29"),
        date("1988-02-29"),
        date("1992-02-29"),
        date("1996-02-29"),
        date("2000-02-29"),
        date("2004-02-29"),
        date("2008-02-29"),
        date("2012-02-29"),
        date("2016-02-29"),
        date("2020-02-29"),
        date("2024-02-29"),
        date("2028-02-29"),
        date("2032-02-29"),
        date("2036-02-29"),
    ):
        if date_acquired < leap_day and leap_day <= date_sold:
            leap_day_count = leap_day_count + 1
    ten_years = days_per_year * 10 + one_day * leap_day_count
    if (date_sold - date_acquired) >= ten_years:
        return value(
            line_30a,
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    applicable_percentage = fact(
        context,
        "section_1252_applicable_percentage.property_a",
        type="rate",
        label="Applicable percentage for IRC Section 1252 farm land (Property A)",
        description="Federal IRC Section 1252 applicable percentage from federal Form 4797 instructions (for farm land held less than 10 years)",
    )
    if applicable_percentage is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    return value(
        round_dollars(line_30a * applicable_percentage),
        evidence=[form_source, skip_source, instr_skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_78",
    type="money",
    mode="calculated",
    provides="section_1252_applicable_percentage_line_30a_property_b",
)
def schedule_d_1_line_30b_section_1252_applicable_pct_amount_property_b(context):
    form_source = embedded(
        "b Applicable percentage multiplied by line 30a. See instructions"
    )
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 30b – Enter 100% of line 30a on line 30b if your property was held for 10 years or longer. If your property was\nheld for less than 10 years, use the same percentage required by federal law.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_30a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_74",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0) or line_30a is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if line_30a <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_9",
        type="date",
    )
    date_sold = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_10",
        type="date",
    )
    if date_acquired is None or date_sold is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    one_day = date("2025-01-02") - date("2025-01-01")
    days_per_year = date("2026-01-01") - date("2025-01-01")
    leap_day_count = 0
    for leap_day in (
        date("1904-02-29"),
        date("1908-02-29"),
        date("1912-02-29"),
        date("1916-02-29"),
        date("1920-02-29"),
        date("1924-02-29"),
        date("1928-02-29"),
        date("1932-02-29"),
        date("1936-02-29"),
        date("1940-02-29"),
        date("1944-02-29"),
        date("1948-02-29"),
        date("1952-02-29"),
        date("1956-02-29"),
        date("1960-02-29"),
        date("1964-02-29"),
        date("1968-02-29"),
        date("1972-02-29"),
        date("1976-02-29"),
        date("1980-02-29"),
        date("1984-02-29"),
        date("1988-02-29"),
        date("1992-02-29"),
        date("1996-02-29"),
        date("2000-02-29"),
        date("2004-02-29"),
        date("2008-02-29"),
        date("2012-02-29"),
        date("2016-02-29"),
        date("2020-02-29"),
        date("2024-02-29"),
        date("2028-02-29"),
        date("2032-02-29"),
        date("2036-02-29"),
    ):
        if date_acquired < leap_day and leap_day <= date_sold:
            leap_day_count = leap_day_count + 1
    ten_years = days_per_year * 10 + one_day * leap_day_count
    if (date_sold - date_acquired) >= ten_years:
        return value(
            line_30a,
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    applicable_percentage = fact(
        context,
        "section_1252_applicable_percentage.property_b",
        type="rate",
        label="Applicable percentage for IRC Section 1252 farm land (Property B)",
        description="Federal IRC Section 1252 applicable percentage from federal Form 4797 instructions (for farm land held less than 10 years)",
    )
    if applicable_percentage is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    return value(
        round_dollars(line_30a * applicable_percentage),
        evidence=[form_source, skip_source, instr_skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_79",
    type="money",
    mode="calculated",
    provides="section_1252_applicable_percentage_line_30a_property_c",
)
def schedule_d_1_line_30b_section_1252_applicable_pct_amount_property_c(context):
    form_source = embedded(
        "b Applicable percentage multiplied by line 30a. See instructions"
    )
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 30b – Enter 100% of line 30a on line 30b if your property was held for 10 years or longer. If your property was\nheld for less than 10 years, use the same percentage required by federal law.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_30a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_75",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0) or line_30a is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if line_30a <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_12",
        type="date",
    )
    date_sold = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_13",
        type="date",
    )
    if date_acquired is None or date_sold is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    one_day = date("2025-01-02") - date("2025-01-01")
    days_per_year = date("2026-01-01") - date("2025-01-01")
    leap_day_count = 0
    for leap_day in (
        date("1904-02-29"),
        date("1908-02-29"),
        date("1912-02-29"),
        date("1916-02-29"),
        date("1920-02-29"),
        date("1924-02-29"),
        date("1928-02-29"),
        date("1932-02-29"),
        date("1936-02-29"),
        date("1940-02-29"),
        date("1944-02-29"),
        date("1948-02-29"),
        date("1952-02-29"),
        date("1956-02-29"),
        date("1960-02-29"),
        date("1964-02-29"),
        date("1968-02-29"),
        date("1972-02-29"),
        date("1976-02-29"),
        date("1980-02-29"),
        date("1984-02-29"),
        date("1988-02-29"),
        date("1992-02-29"),
        date("1996-02-29"),
        date("2000-02-29"),
        date("2004-02-29"),
        date("2008-02-29"),
        date("2012-02-29"),
        date("2016-02-29"),
        date("2020-02-29"),
        date("2024-02-29"),
        date("2028-02-29"),
        date("2032-02-29"),
        date("2036-02-29"),
    ):
        if date_acquired < leap_day and leap_day <= date_sold:
            leap_day_count = leap_day_count + 1
    ten_years = days_per_year * 10 + one_day * leap_day_count
    if (date_sold - date_acquired) >= ten_years:
        return value(
            line_30a,
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    applicable_percentage = fact(
        context,
        "section_1252_applicable_percentage.property_c",
        type="rate",
        label="Applicable percentage for IRC Section 1252 farm land (Property C)",
        description="Federal IRC Section 1252 applicable percentage from federal Form 4797 instructions (for farm land held less than 10 years)",
    )
    if applicable_percentage is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    return value(
        round_dollars(line_30a * applicable_percentage),
        evidence=[form_source, skip_source, instr_skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_80",
    type="money",
    mode="calculated",
    provides="section_1252_applicable_percentage_line_30a_property_d",
)
def schedule_d_1_line_30b_section_1252_applicable_pct_amount_property_d(context):
    form_source = embedded(
        "b Applicable percentage multiplied by line 30a. See instructions"
    )
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Line 30b – Enter 100% of line 30a on line 30b if your property was held for 10 years or longer. If your property was\nheld for less than 10 years, use the same percentage required by federal law.",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_30a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_76",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0) or line_30a is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    if line_30a <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    date_acquired = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_15",
        type="date",
    )
    date_sold = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_16",
        type="date",
    )
    if date_acquired is None or date_sold is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    one_day = date("2025-01-02") - date("2025-01-01")
    days_per_year = date("2026-01-01") - date("2025-01-01")
    leap_day_count = 0
    for leap_day in (
        date("1904-02-29"),
        date("1908-02-29"),
        date("1912-02-29"),
        date("1916-02-29"),
        date("1920-02-29"),
        date("1924-02-29"),
        date("1928-02-29"),
        date("1932-02-29"),
        date("1936-02-29"),
        date("1940-02-29"),
        date("1944-02-29"),
        date("1948-02-29"),
        date("1952-02-29"),
        date("1956-02-29"),
        date("1960-02-29"),
        date("1964-02-29"),
        date("1968-02-29"),
        date("1972-02-29"),
        date("1976-02-29"),
        date("1980-02-29"),
        date("1984-02-29"),
        date("1988-02-29"),
        date("1992-02-29"),
        date("1996-02-29"),
        date("2000-02-29"),
        date("2004-02-29"),
        date("2008-02-29"),
        date("2012-02-29"),
        date("2016-02-29"),
        date("2020-02-29"),
        date("2024-02-29"),
        date("2028-02-29"),
        date("2032-02-29"),
        date("2036-02-29"),
    ):
        if date_acquired < leap_day and leap_day <= date_sold:
            leap_day_count = leap_day_count + 1
    ten_years = days_per_year * 10 + one_day * leap_day_count
    if (date_sold - date_acquired) >= ten_years:
        return value(
            line_30a,
            evidence=[form_source, skip_source, instr_skip_source, instr_source],
        )
    applicable_percentage = fact(
        context,
        "section_1252_applicable_percentage.property_d",
        type="rate",
        label="Applicable percentage for IRC Section 1252 farm land (Property D)",
        description="Federal IRC Section 1252 applicable percentage from federal Form 4797 instructions (for farm land held less than 10 years)",
    )
    if applicable_percentage is None:
        return no_value(
            evidence=[form_source, skip_source, instr_skip_source, instr_source]
        )
    return value(
        round_dollars(line_30a * applicable_percentage),
        evidence=[form_source, skip_source, instr_skip_source, instr_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_81",
    type="money",
    mode="calculated",
    provides="section_1252_recapture_gain_property_a",
)
def schedule_d_1_line_30c_section_1252_recapture_gain_property_a(context):
    form_source = embedded("c Enter the smaller of line 27 or line 30b")
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_30b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_77",
        type="money",
    )
    if line_27 is None or line_30b is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    return value(
        min(line_27, line_30b),
        evidence=[form_source, skip_source, instr_skip_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_82",
    type="money",
    mode="calculated",
    provides="section_1252_recapture_gain_property_b",
)
def schedule_d_1_line_30c_section_1252_recapture_gain_property_b(context):
    form_source = embedded("c Enter the smaller of line 27 or line 30b")
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_30b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_78",
        type="money",
    )
    if line_27 is None or line_30b is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    return value(
        min(line_27, line_30b),
        evidence=[form_source, skip_source, instr_skip_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_83",
    type="money",
    mode="calculated",
    provides="section_1252_recapture_gain_property_c",
)
def schedule_d_1_line_30c_section_1252_recapture_gain_property_c(context):
    form_source = embedded("c Enter the smaller of line 27 or line 30b")
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_30b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_79",
        type="money",
    )
    if line_27 is None or line_30b is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    return value(
        min(line_27, line_30b),
        evidence=[form_source, skip_source, instr_skip_source],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_84",
    type="money",
    mode="calculated",
    provides="section_1252_recapture_gain_property_d",
)
def schedule_d_1_line_30c_section_1252_recapture_gain_property_d(context):
    form_source = embedded("c Enter the smaller of line 27 or line 30b")
    skip_source = embedded(
        "30 If IRC Section 1252 property: Skip section if you did not dispose"
    )
    instr_skip_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0009",
        "Partnerships, skip line 30a through line 30c",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_30b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_80",
        type="money",
    )
    if line_27 is None or line_30b is None or line_27 <= dollars(0):
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        filer_type = "individual_540_540nr"
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
        or semantic_value(context, "total_deductions", type="money") is not None
    ):
        filer_type = "partnership_or_llc_565_568"
    else:
        filer_type = choice(
            context,
            "schedule_d1.filer_entity_type",
            label="Return or entity type filing Schedule D-1",
            options={
                "individual_540_540nr": "Individual (Form 540 or Form 540NR)",
                "partnership_or_llc_565_568": "Partnership or LLC classified as a partnership (Form 565 or Form 568)",
                "s_corporation_100s": "S corporation (Form 100S)",
                "corporation_100_100w": "Corporation (Form 100 or Form 100W)",
                "other": "Other (fiduciary, exempt organization, etc.)",
            },
        )
    if filer_type == "partnership_or_llc_565_568":
        return no_value(evidence=[form_source, skip_source, instr_skip_source])
    return value(
        min(line_27, line_30b),
        evidence=[form_source, skip_source, instr_skip_source],
    )

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_85",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_31a_section_1254_costs_property_a(context):
    section_source = embedded("31 If IRC Section 1254 property:")
    line_source = embedded(
        "a Intangible drilling and development costs deducted after 12/31/76"
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1254":
        return no_value(evidence=[section_source, line_source])
    costs = fact(
        context,
        "section_1254_intangible_drilling_and_development_costs_after_1976.property_a",
        type="money",
        label="Intangible drilling and development costs deducted after 12/31/76 for Property A",
    )
    if costs is None:
        return no_value(evidence=[section_source, line_source])
    return value(costs, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_86",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_31a_section_1254_costs_property_b(context):
    section_source = embedded("31 If IRC Section 1254 property:")
    line_source = embedded(
        "a Intangible drilling and development costs deducted after 12/31/76"
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1254":
        return no_value(evidence=[section_source, line_source])
    costs = fact(
        context,
        "section_1254_intangible_drilling_and_development_costs_after_1976.property_b",
        type="money",
        label="Intangible drilling and development costs deducted after 12/31/76 for Property B",
    )
    if costs is None:
        return no_value(evidence=[section_source, line_source])
    return value(costs, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_87",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_31a_section_1254_costs_property_c(context):
    section_source = embedded("31 If IRC Section 1254 property:")
    line_source = embedded(
        "a Intangible drilling and development costs deducted after 12/31/76"
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1254":
        return no_value(evidence=[section_source, line_source])
    costs = fact(
        context,
        "section_1254_intangible_drilling_and_development_costs_after_1976.property_c",
        type="money",
        label="Intangible drilling and development costs deducted after 12/31/76 for Property C",
    )
    if costs is None:
        return no_value(evidence=[section_source, line_source])
    return value(costs, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_88",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_31a_section_1254_costs_property_d(context):
    section_source = embedded("31 If IRC Section 1254 property:")
    line_source = embedded(
        "a Intangible drilling and development costs deducted after 12/31/76"
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1254":
        return no_value(evidence=[section_source, line_source])
    costs = fact(
        context,
        "section_1254_intangible_drilling_and_development_costs_after_1976.property_d",
        type="money",
        label="Intangible drilling and development costs deducted after 12/31/76 for Property D",
    )
    if costs is None:
        return no_value(evidence=[section_source, line_source])
    return value(costs, evidence=[section_source, line_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_89",
    type="money",
    mode="calculated",
    provides="section_1254_recapture_gain_property_a",
)
def schedule_d_1_line_31b_section_1254_recapture_gain_property_a(context):
    source = embedded("b Enter the smaller of line 27 or line 31a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_31a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_85",
        type="money",
    )
    if line_27 is None or line_31a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_31a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_90",
    type="money",
    mode="calculated",
    provides="section_1254_recapture_gain_property_b",
)
def schedule_d_1_line_31b_section_1254_recapture_gain_property_b(context):
    source = embedded("b Enter the smaller of line 27 or line 31a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_31a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_86",
        type="money",
    )
    if line_27 is None or line_31a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_31a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_91",
    type="money",
    mode="calculated",
    provides="section_1254_recapture_gain_property_c",
)
def schedule_d_1_line_31b_section_1254_recapture_gain_property_c(context):
    source = embedded("b Enter the smaller of line 27 or line 31a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_31a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_87",
        type="money",
    )
    if line_27 is None or line_31a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_31a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_92",
    type="money",
    mode="calculated",
    provides="section_1254_recapture_gain_property_d",
)
def schedule_d_1_line_31b_section_1254_recapture_gain_property_d(context):
    source = embedded("b Enter the smaller of line 27 or line 31a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_31a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_88",
        type="money",
    )
    if line_27 is None or line_31a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_31a), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_93",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_32a_section_1255_payments_excluded_property_a(context):
    section_source = embedded("32 If IRC Section 1255 property:")
    line_source_1 = embedded(
        "a Applicable percentage of payments excluded from income"
    )
    line_source_2 = embedded("under IRC Section 126")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_a",
        label="IRC section classification for Property A",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1255":
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    payments_excluded = fact(
        context,
        "section_1255_applicable_percentage_payments_excluded.property_a",
        type="money",
        label="Applicable percentage of payments excluded from income under IRC Section 126 for Property A",
    )
    if payments_excluded is None:
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    return value(
        payments_excluded,
        evidence=[section_source, line_source_1, line_source_2],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_94",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_32a_section_1255_payments_excluded_property_b(context):
    section_source = embedded("32 If IRC Section 1255 property:")
    line_source_1 = embedded(
        "a Applicable percentage of payments excluded from income"
    )
    line_source_2 = embedded("under IRC Section 126")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_b",
        label="IRC section classification for Property B",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1255":
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    payments_excluded = fact(
        context,
        "section_1255_applicable_percentage_payments_excluded.property_b",
        type="money",
        label="Applicable percentage of payments excluded from income under IRC Section 126 for Property B",
    )
    if payments_excluded is None:
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    return value(
        payments_excluded,
        evidence=[section_source, line_source_1, line_source_2],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_95",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_32a_section_1255_payments_excluded_property_c(context):
    section_source = embedded("32 If IRC Section 1255 property:")
    line_source_1 = embedded(
        "a Applicable percentage of payments excluded from income"
    )
    line_source_2 = embedded("under IRC Section 126")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_c",
        label="IRC section classification for Property C",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1255":
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    payments_excluded = fact(
        context,
        "section_1255_applicable_percentage_payments_excluded.property_c",
        type="money",
        label="Applicable percentage of payments excluded from income under IRC Section 126 for Property C",
    )
    if payments_excluded is None:
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    return value(
        payments_excluded,
        evidence=[section_source, line_source_1, line_source_2],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_96",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_32a_section_1255_payments_excluded_property_d(context):
    section_source = embedded("32 If IRC Section 1255 property:")
    line_source_1 = embedded(
        "a Applicable percentage of payments excluded from income"
    )
    line_source_2 = embedded("under IRC Section 126")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if line_27 is None or line_27 <= dollars(0):
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    irc_section = choice(
        context,
        "recapture_property_irc_section.property_d",
        label="IRC section classification for Property D",
        options={
            "section_1245": "IRC Section 1245 property",
            "section_1250": "IRC Section 1250 property",
            "section_1252": "IRC Section 1252 farm land",
            "section_1254": "IRC Section 1254 property",
            "section_1255": "IRC Section 1255 property",
        },
    )
    if irc_section != "section_1255":
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    payments_excluded = fact(
        context,
        "section_1255_applicable_percentage_payments_excluded.property_d",
        type="money",
        label="Applicable percentage of payments excluded from income under IRC Section 126 for Property D",
    )
    if payments_excluded is None:
        return no_value(evidence=[section_source, line_source_1, line_source_2])
    return value(
        payments_excluded,
        evidence=[section_source, line_source_1, line_source_2],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_97",
    type="money",
    mode="calculated",
    provides="section_1255_recapture_gain_property_a",
)
def schedule_d_1_line_32b_section_1255_recapture_gain_property_a(context):
    source = embedded("b Enter the smaller of line 27 or line 32a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    line_32a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_93",
        type="money",
    )
    if line_27 is None or line_32a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_32a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_98",
    type="money",
    mode="calculated",
    provides="section_1255_recapture_gain_property_b",
)
def schedule_d_1_line_32b_section_1255_recapture_gain_property_b(context):
    source = embedded("b Enter the smaller of line 27 or line 32a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    line_32a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_94",
        type="money",
    )
    if line_27 is None or line_32a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_32a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_99",
    type="money",
    mode="calculated",
    provides="section_1255_recapture_gain_property_c",
)
def schedule_d_1_line_32b_section_1255_recapture_gain_property_c(context):
    source = embedded("b Enter the smaller of line 27 or line 32a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    line_32a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_95",
        type="money",
    )
    if line_27 is None or line_32a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_32a), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_100",
    type="money",
    mode="calculated",
    provides="section_1255_recapture_gain_property_d",
)
def schedule_d_1_line_32b_section_1255_recapture_gain_property_d(context):
    source = embedded("b Enter the smaller of line 27 or line 32a")
    line_27 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    line_32a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_96",
        type="money",
    )
    if line_27 is None or line_32a is None or line_27 <= dollars(0):
        return no_value(evidence=[source])
    return value(min(line_27, line_32a), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_101",
    type="money",
    mode="calculated",
    provides="recapture_property_total_gain_all_properties",
)
def schedule_d_1_line_33_total_gains_all_properties(context):
    source = embedded(
        "33 Total gains for all properties. Add column A through column D of line 27"
    )
    prop_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
    )
    prop_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
    )
    prop_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
    )
    prop_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
    )
    if (
        prop_a_raw is None
        and prop_b_raw is None
        and prop_c_raw is None
        and prop_d_raw is None
    ):
        return no_value(evidence=[source])
    prop_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_33",
        type="money",
        blank="zero",
    )
    prop_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_34",
        type="money",
        blank="zero",
    )
    prop_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_35",
        type="money",
        blank="zero",
    )
    prop_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_36",
        type="money",
        blank="zero",
    )
    return value(prop_a + prop_b + prop_c + prop_d, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_102",
    type="money",
    mode="calculated",
    provides="recapture_property_total_recapture_gain",
)
def schedule_d_1_line_34_total_recapture_gain(context):
    source = embedded(
        "34 Add column A through column D of lines 28b, 29g, 30c, 31b, and 32b. Enter here and on line 13"
    )
    l28b_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_41",
        type="money",
    )
    l28b_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_42",
        type="money",
    )
    l28b_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_43",
        type="money",
    )
    l28b_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_44",
        type="money",
    )
    l29g_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_69",
        type="money",
    )
    l29g_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_70",
        type="money",
    )
    l29g_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_71",
        type="money",
    )
    l29g_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_72",
        type="money",
    )
    l30c_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_81",
        type="money",
    )
    l30c_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_82",
        type="money",
    )
    l30c_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_83",
        type="money",
    )
    l30c_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_84",
        type="money",
    )
    l31b_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_89",
        type="money",
    )
    l31b_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_90",
        type="money",
    )
    l31b_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_91",
        type="money",
    )
    l31b_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_92",
        type="money",
    )
    l32b_a_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_97",
        type="money",
    )
    l32b_b_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_98",
        type="money",
    )
    l32b_c_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_99",
        type="money",
    )
    l32b_d_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_100",
        type="money",
    )
    if (
        l28b_a_raw is None
        and l28b_b_raw is None
        and l28b_c_raw is None
        and l28b_d_raw is None
        and l29g_a_raw is None
        and l29g_b_raw is None
        and l29g_c_raw is None
        and l29g_d_raw is None
        and l30c_a_raw is None
        and l30c_b_raw is None
        and l30c_c_raw is None
        and l30c_d_raw is None
        and l31b_a_raw is None
        and l31b_b_raw is None
        and l31b_c_raw is None
        and l31b_d_raw is None
        and l32b_a_raw is None
        and l32b_b_raw is None
        and l32b_c_raw is None
        and l32b_d_raw is None
    ):
        return no_value(evidence=[source])
    l28b_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_41",
        type="money",
        blank="zero",
    )
    l28b_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_42",
        type="money",
        blank="zero",
    )
    l28b_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_43",
        type="money",
        blank="zero",
    )
    l28b_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_44",
        type="money",
        blank="zero",
    )
    l29g_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_69",
        type="money",
        blank="zero",
    )
    l29g_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_70",
        type="money",
        blank="zero",
    )
    l29g_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_71",
        type="money",
        blank="zero",
    )
    l29g_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_72",
        type="money",
        blank="zero",
    )
    l30c_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_81",
        type="money",
        blank="zero",
    )
    l30c_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_82",
        type="money",
        blank="zero",
    )
    l30c_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_83",
        type="money",
        blank="zero",
    )
    l30c_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_84",
        type="money",
        blank="zero",
    )
    l31b_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_89",
        type="money",
        blank="zero",
    )
    l31b_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_90",
        type="money",
        blank="zero",
    )
    l31b_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_91",
        type="money",
        blank="zero",
    )
    l31b_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_92",
        type="money",
        blank="zero",
    )
    l32b_a = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_97",
        type="money",
        blank="zero",
    )
    l32b_b = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_98",
        type="money",
        blank="zero",
    )
    l32b_c = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_99",
        type="money",
        blank="zero",
    )
    l32b_d = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_100",
        type="money",
        blank="zero",
    )
    total = (
        l28b_a
        + l28b_b
        + l28b_c
        + l28b_d
        + l29g_a
        + l29g_b
        + l29g_c
        + l29g_d
        + l30c_a
        + l30c_b
        + l30c_c
        + l30c_d
        + l31b_a
        + l31b_b
        + l31b_c
        + l31b_d
        + l32b_a
        + l32b_b
        + l32b_c
        + l32b_d
    )
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_103",
    type="money",
    mode="calculated",
    provides="gain_from_line_35_other_than_casualty_and_theft",
)
def schedule_d_1_line_35_gain_other_than_casualty_and_theft(context):
    source = embedded(
        "35 Subtract line 34 from line 33. Enter the portion from other than casualty and theft here and on line 6."
    )
    source_casualty = embedded(
        "Enter the portion from casualty and theft on federal Form 4684, line 33"
    )
    line_33_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_101",
        type="money",
    )
    line_34_raw = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_102",
        type="money",
    )
    if line_33_raw is None and line_34_raw is None:
        return no_value(evidence=[source, source_casualty])
    val_33 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_101",
        type="money",
        blank="zero",
    )
    val_34 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_102",
        type="money",
        blank="zero",
    )
    diff = val_33 - val_34
    if diff <= dollars(0):
        return value(dollars(0), evidence=[source, source_casualty])
    casualty_raw = fact(
        context,
        "line_35_casualty_and_theft_portion",
        type="money",
        label="Portion of line 33 minus line 34 from casualty and theft (federal Form 4684, line 33)",
        description="Portion of the gain on line 33 minus line 34 from casualty and theft that is entered on federal Form 4684, line 33.",
    )
    casualty = casualty_raw if casualty_raw is not None else dollars(0)
    return value(max(diff - casualty, dollars(0)), evidence=[source, source_casualty])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_104",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_36a_expense_deductions(context):
    form_source = embedded(
        "36 Expense deductions or recovery deductions. See instructions"
    )
    col_source = embedded("(a) Expense deductions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0010",
        "Line 36, Column (a) – Enter the IRC Section 179 expense claimed on your California tax return under R&TC Section\n17201 that was deducted when the property was placed in service.",
    )
    amount = fact(
        context,
        "recapture_expense_or_recovery_deductions.expense_deductions",
        type="money",
        label="IRC Section 179 expense deductions claimed when property was placed in service",
        description="IRC Section 179 expense claimed on your California tax return under R&TC Section 17201 that was deducted when the property was placed in service.",
    )
    if amount is None:
        return no_value(evidence=[form_source, col_source, instr_source])
    return value(amount, evidence=[form_source, col_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_105",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_36b_recovery_deductions(context):
    form_source = embedded(
        "36 Expense deductions or recovery deductions. See instructions"
    )
    col_source = embedded("(b) Recovery deductions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_1_instructions.section_0010",
        "Column (b) – Enter the recovery deductions allowable on the property in prior tax years. Any deduction allowable\nunder IRC Section 179 on that property is treated as if that deduction was a recovery deduction under IRC Section\n168.",
    )
    amount = fact(
        context,
        "recapture_expense_or_recovery_deductions.recovery_deductions",
        type="money",
        label="Recovery deductions allowable on the property in prior tax years",
        description="Recovery deductions allowable on the listed property in prior tax years (treating any allowable IRC Section 179 deduction as an IRC Section 168 recovery deduction).",
    )
    if amount is None:
        return no_value(evidence=[form_source, col_source, instr_source])
    return value(amount, evidence=[form_source, col_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_106",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_37_expense_deductions(context):
    deductions = fact(
        context,
        "recapture_depreciation_or_recovery_deductions.expense_deductions",
        type="money",
        label="Depreciation or recovery deductions. See instructions",
    )
    return value(
        deductions,
        evidence=[
            embedded("(a) Expense deductions"),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0010",
                "Line 37, Column (a) – Enter the depreciation allowable on the IRC Section 179 amount from the time it was placed in\nservice (on or after January 1, 1987) to the current year.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_107",
    type="money",
    mode="user_entry",
)
def schedule_d_1_line_37_recovery_deductions(context):
    deductions = fact(
        context,
        "recapture_depreciation_or_recovery_deductions.recovery_deductions",
        type="money",
        label="Depreciation or recovery deductions. See instructions",
    )
    return value(
        deductions,
        evidence=[
            embedded("(b) Recovery deductions"),
            instruction(
                "ca.source_documents.2025_540_d_1_instructions.section_0010",
                "Column (b) – Enter the recovery deductions that would have been allowed if the property had not been predominantly\nused in a qualified business. Figure the deductions from the year it was placed in service to the current year.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_108",
    type="money",
    mode="calculated",
    provides="recapture_amount_expense_deductions",
)
def schedule_d_1_line_38_recapture_amount_expense_deductions(context):
    source = embedded(
        "38 Recapture amount. Subtract line 37 from line 36. See instructions"
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_104",
        type="money",
    )
    line_37 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_106",
        type="money",
    )
    if line_36 is None and line_37 is None:
        return no_value(evidence=[source])
    val_36 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_104",
        type="money",
        blank="zero",
    )
    val_37 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_106",
        type="money",
        blank="zero",
    )
    return value(val_36 - val_37, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d_1.page_2.field_109",
    type="money",
    mode="calculated",
    provides="recapture_amount_recovery_deductions",
)
def schedule_d_1_line_38_recapture_amount_recovery_deductions(context):
    source = embedded(
        "38 Recapture amount. Subtract line 37 from line 36. See instructions"
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_105",
        type="money",
    )
    line_37 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_107",
        type="money",
    )
    if line_36 is None and line_37 is None:
        return no_value(evidence=[source])
    val_36 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_105",
        type="money",
        blank="zero",
    )
    val_37 = field(
        context,
        "ca.source_documents.2025_540_d_1.page_2.field_107",
        type="money",
        blank="zero",
    )
    return value(val_36 - val_37, evidence=[source])
