@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_1",
    type="date",
    mode="user_entry",
)
def schedule_r_fiscal_year_begin(context):
    begin_date = fact(
        context,
        "fiscal_year_begin",
        type="date",
        label="Fiscal year beginning date",
        description="Beginning date (mm/dd/yyyy) for fiscal year filers.",
    )
    source = embedded("For calendar year 2025 or fiscal year beginning month (mm/dd/yyyy)")
    if begin_date is None:
        return no_value(evidence=[source])
    return value(begin_date, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_2",
    type="date",
    mode="user_entry",
)
def schedule_r_fiscal_year_end(context):
    end_date = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="Fiscal year ending date",
        description="Ending date (mm/dd/yyyy) for fiscal year filers.",
    )
    source = embedded("and ending (mm/dd/yyyy)")
    if end_date is None:
        return no_value(evidence=[source])
    return value(end_date, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_r_page_1_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name as shown on your California tax return.",
    )
    form_source = embedded("Name as shown on your California tax return.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "Name(s) as shown on your California tax return – Enter the individual or business name in this ﬁeld.",
    )
    if entity_name is None or entity_name == "":
        return no_value(evidence=[form_source, instr_source])
    return value(entity_name, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_r_page_1_entity_id(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number, if assigned.",
    )
    form_source = embedded("SSN, ITIN, FEIN, CA corp no., or CA SOS file no.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "For a business enter the corporation number. If the business does not have a corporation\nnumber, then enter the California Secretary of State (SOS) ﬁle number or federal employer idenﬁcation number\n(FEIN).",
    )
    if sos_file_number is not None and sos_file_number != "":
        return value(sos_file_number, evidence=[form_source, instr_source])
    fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Federal employer identification number (FEIN).",
    )
    if fein is not None and fein != "":
        return value(fein, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])

@field_rule(target="ca.source_documents.2025_100_r.page_1.field_5", type="money", mode="copied")
def line_1a_net_income_after_state_adjustments(context):
    source = embedded("Form 565 and Form 568 filers: Enter the total of line 1 through line 11c from Schedule K (565 or 568) less the total of line 12 through line 13f from Schedule K (565 or 568)")
    corp_source = embedded("Net income (loss) after state adjustments from Form 100 or Form 100W, Side 2, line 17; Form 100S, Side 2, line 14; Form 100X, line 4.")
    llc_amount = semantic_value(context, "schedule_k_total_distributive_income_total_california_law", type="money")
    if llc_amount is not None:
        return value(llc_amount, evidence=[source])
    corp_amount = fact(
        context,
        "net_income_after_state_adjustments",
        type="money",
        label="Net income (loss) after state adjustments",
        description="Net income (loss) after state adjustments from Form 100 or Form 100W, Side 2, line 17; Form 100S, Side 2, line 14; or Form 100X, line 4.",
    )
    if corp_amount is None:
        return no_value(evidence=[corp_source])
    return value(corp_amount, evidence=[corp_source])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_6", type="money", mode="user_entry")
def line_1b_waters_edge_foreign_investment_interest_offset(context):
    line_cite = embedded("Water’s-edge foreign investment interest offset from form FTB 2424, line 17.")
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[line_cite, llc_cite])
    val = fact(
        context,
        "waters_edge_foreign_investment_interest_offset",
        type="money",
        label="Water's-edge foreign investment interest offset",
        description="Water's-edge foreign investment interest offset from form FTB 2424, line 17.",
    )
    return value(val, evidence=[line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_7", type="money", mode="calculated",
            provides="total_net_income_combined")
def line_1c_total_net_income_combined(context):
    src = embedded("c Total. Combine line 1a and line 1b.")
    line_1a = field(context, "ca.source_documents.2025_100_r.page_1.field_5", type="money")
    line_1b = field(context, "ca.source_documents.2025_100_r.page_1.field_6", type="money", blank="zero")
    if line_1a is None:
        return no_value(evidence=[src])
    return value(line_1a + line_1b, evidence=[src])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_8", type="money", mode="user_entry")
def line_2_nonbusiness_dividends(context):
    val = fact(
        context,
        "nonbusiness_dividends",
        type="money",
        label="Nonbusiness dividends included on line 1a",
        description="Dividends included on line 1a and not deducted on Form 100, Side 2, line 11; Form 100W, Side 2, lines 11a/b; or Form 100S, Side 2, lines 9 and 10.",
    )
    return value(val, evidence=[embedded("Dividends included on line 1a and not deducted on Form 100, Side 2, line 11; Form 100W, Side 2, lines 11a/b; or Form 100S, Side 2, lines 9 and 10.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_9", type="money", mode="user_entry")
def line_3_nonbusiness_interest(context):
    val = fact(
        context,
        "nonbusiness_interest",
        type="money",
        label="Nonbusiness interest",
        description="Nonbusiness interest income. Attach schedule.",
    )
    return value(val, evidence=[embedded("Line 3. Interest. Attach schedule.")])

@field_rule(target="ca.source_documents.2025_100_r.page_1.field_10", type="money", mode="copied")
def nonbusiness_rental_income_loss_schedule_r(context):
    val = field(context, "ca.source_documents.2025_100_r.page_4.field_22", type="money")
    citation = embedded("Line 4. Net income (loss) from the rental of property from Schedule R-3, line 3, column (c).")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_11", type="money", mode="user_entry")
def nonbusiness_royalties_schedule_r(context):
    val = fact(
        context,
        "nonbusiness_royalties",
        type="money",
        label="Royalties. Attach schedule",
    )
    return value(val, evidence=[embedded("Line 5. Royalties. Attach schedule.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_12", type="money", mode="copied")
def total_nonbusiness_asset_gain_loss_schedule_r(context):
    val = field(context, "ca.source_documents.2025_100_r.page_4.field_45", type="money")
    citation = embedded("Line 6. Gain (loss) from the sale of assets from Schedule R-4, line 2, column (e).")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_13", type="money", mode="user_entry")
def nonbusiness_gain_loss_sale_partnership_llc_interest_schedule_r(context):
    val = fact(
        context,
        "nonbusiness_gain_loss_sale_partnership_llc_interest",
        type="money",
        label="Gain (loss) from sale of a nonbusiness interest in a partnership or LLC. Attach schedule",
    )
    return value(val, evidence=[embedded("Line 7. Gain (loss) from sale of a nonbusiness interest in a partnership or LLC. Attach schedule.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_14", type="money", mode="user_entry")
def business_income_loss_nonunitary_partnership_llc_schedule_r(context):
    val = fact(
        context,
        "business_income_loss_nonunitary_partnership_llc",
        type="money",
        label="Business income (loss) from nonunitary partnership or LLC",
    )
    return value(val, evidence=[embedded("10 Business income (loss) from nonunitary partnership or LLC")])

@field_rule(target="ca.source_documents.2025_100_r.page_1.field_15", type="money", mode="user_entry")
def business_income_loss_separate_trade_or_business_schedule_r(context):
    val = fact(
        context,
        "business_income_loss_separate_trade_or_business",
        type="money",
        label="Income (loss) from a separate trade or business. Attach supplemental Schedule R",
    )
    return value(val, evidence=[embedded("11 Income (loss) from a separate trade or business.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_16", type="money", mode="user_entry")
def business_income_loss_deferred_prior_years_schedule_r(context):
    val = fact(
        context,
        "business_income_loss_deferred_prior_years",
        type="money",
        label="Business income (loss) deferred from prior years. See General Information L",
    )
    return value(val, evidence=[embedded("12 Business income (loss) deferred from prior years. See General Information L")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_17", type="money", mode="user_entry")
def capital_gain_loss_netting_separate_apportionment_schedule_r(context):
    val = fact(
        context,
        "capital_gain_loss_netting_separate_apportionment",
        type="money",
        label="Capital gain (loss) netting subject to separate apportionment. See General Information M.",
    )
    return value(val, evidence=[embedded("13 Capital gain (loss) netting subject to separate apportionment.")])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_18",
    type="money",
    mode="calculated",
    provides="total_separately_apportionable_business_income_loss",
)
def total_separately_apportionable_business_income_loss_schedule_r(context):
    line_10 = field(context, "ca.source_documents.2025_100_r.page_1.field_14", type="money")
    line_11 = field(context, "ca.source_documents.2025_100_r.page_1.field_15", type="money")
    line_12 = field(context, "ca.source_documents.2025_100_r.page_1.field_16", type="money")
    line_13 = field(context, "ca.source_documents.2025_100_r.page_1.field_17", type="money")
    citation = embedded("14 Total separately apportionable business income (loss). Combine line 10 through line 13")
    if line_10 is None and line_11 is None and line_12 is None and line_13 is None:
        return no_value(evidence=[citation])
    val_10 = field(context, "ca.source_documents.2025_100_r.page_1.field_14", type="money", blank="zero")
    val_11 = field(context, "ca.source_documents.2025_100_r.page_1.field_15", type="money", blank="zero")
    val_12 = field(context, "ca.source_documents.2025_100_r.page_1.field_16", type="money", blank="zero")
    val_13 = field(context, "ca.source_documents.2025_100_r.page_1.field_17", type="money", blank="zero")
    return value(val_10 + val_11 + val_12 + val_13, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_19",
    type="money",
    mode="calculated",
    provides="total_business_income_loss_subject_to_apportionment",
)
def total_business_income_loss_subject_to_apportionment_schedule_r(context):
    line_1c = field(context, "ca.source_documents.2025_100_r.page_1.field_7", type="money")
    citation = embedded("Line 15. Total business income (loss) subject to apportionment for this trade or business, subtract the sum of line 9 and line 14 from line 1c.")
    if line_1c is None:
        return no_value(evidence=[citation])
    line_9 = field(context, "ca.source_documents.2025_100_r.page_1.field_36", type="money", blank="zero")
    line_14 = field(context, "ca.source_documents.2025_100_r.page_1.field_18", type="money", blank="zero")
    return value(line_1c - (line_9 + line_14), evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_20",
    type="money",
    mode="copied",
)
def interest_offset_schedule_r_line_16(context):
    form_source = embedded(
        "16 Interest offset from Schedule R-5, line 7 or line 16 (California domiciliaries only)."
    )
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "Enter on Schedule R, line 16 and line 26, the amount of\ninterest oﬀset from Schedule R-5, line 7 or line 16.",
    )
    llc_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[form_source, llc_source])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[form_source, instr_source])
    r5_line_7 = field(
        context,
        "ca.source_documents.2025_100_r.page_5.field_9",
        type="money",
    )
    if r5_line_7 is None:
        return no_value(evidence=[form_source, instr_source])
    if r5_line_7 <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    r5_line_16 = field(
        context,
        "ca.source_documents.2025_100_r.page_5.field_18",
        type="money",
    )
    if r5_line_16 is None:
        return no_value(evidence=[form_source, instr_source])
    return value(r5_line_16, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_21",
    type="money",
    mode="calculated",
    provides="business_income_loss_combined_subject_to_apportionment",
)
def business_income_loss_combined_subject_to_apportionment_schedule_r(context):
    citation = embedded(
        "17 Business income (loss) for this trade or business subject to apportionment. Combine line 15 and line 16"
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_19",
        type="money",
    )
    if line_15 is None:
        return no_value(evidence=[citation])
    line_16 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_20",
        type="money",
        blank="zero",
    )
    return value(line_15 + line_16, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_22",
    type="money",
    mode="calculated",
    provides="business_income_loss_apportioned_to_ca",
)
def business_income_loss_apportioned_to_ca_schedule_r(context):
    form_source = embedded(
        "b Business income (loss) apportioned to California. Multiply line 17 by line 18a."
    )
    line_18a_source = embedded(
        "18 a Apportionment percentage from Schedule R-1, Part A, line 2 or Part B, line 5"
    )
    part_a_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the apportionment percentage for\nSchedule R-1, Part A, line 2, divide the total sales in column (b) by the total sales in column (a) and multiply the result\nby 100.",
    )
    part_b_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the average apportionment percentage for\nSchedule R-1, Part B, line 5, divide the total percent on line 4 by the number of factors that have amounts in column\n(a).",
    )
    line_17 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_21",
        type="money",
    )
    if line_17 is None:
        return no_value(evidence=[form_source, line_18a_source])
    part_a_sales_total = field(
        context,
        "ca.source_documents.2025_100_r.page_3.field_17",
        type="money",
    )
    if part_a_sales_total is not None and part_a_sales_total > dollars(0):
        part_a_sales_ca = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_18",
            type="money",
            blank="zero",
        )
        rate = max(dollars(0), part_a_sales_ca) / part_a_sales_total
        return value(
            round_dollars(line_17 * rate),
            evidence=[form_source, line_18a_source, part_a_instr],
        )
    factor_sum = 0
    factor_count = 0
    prop_total = field(
        context,
        "ca.source_documents.2025_100_r.page_3.field_35",
        type="money",
    )
    if prop_total is not None and prop_total > dollars(0):
        prop_ca = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_36",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), prop_ca) / prop_total)
        factor_count = factor_count + 1
    payroll_total = field(
        context,
        "ca.source_documents.2025_100_r.page_3.field_39",
        type="money",
    )
    if payroll_total is not None and payroll_total > dollars(0):
        payroll_ca = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_40",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), payroll_ca) / payroll_total)
        factor_count = factor_count + 1
    sales_total = field(
        context,
        "ca.source_documents.2025_100_r.page_3.field_50",
        type="money",
    )
    if sales_total is not None and sales_total > dollars(0):
        sales_ca = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_51",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), sales_ca) / sales_total)
        factor_count = factor_count + 1
    if factor_count > 0:
        rate = factor_sum / factor_count
        return value(
            round_dollars(line_17 * rate),
            evidence=[form_source, line_18a_source, part_b_instr],
        )
    return no_value(evidence=[form_source, line_18a_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_23",
    type="money",
    mode="user_entry",
)
def ca_nonbusiness_dividends_schedule_r_line_19a(context):
    header_source = embedded(
        "19 Dividends and interest income (if taxpayer’s commercial domicile is in California):"
    )
    line_source = embedded("a Dividends included in line 2 above")
    llc_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "Partnership or LLC items of nonbusiness income or loss are considered to be earned by the partner or member.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_source, line_source, llc_source])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_source, line_source])
    line_2 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_8",
        type="money",
    )
    if line_2 is None or line_2 <= dollars(0):
        return no_value(evidence=[header_source, line_source])
    val = fact(
        context,
        "ca_nonbusiness_dividends",
        type="money",
        label="California nonbusiness dividends",
        description="Nonbusiness dividends allocable to California (included in Side 1, line 2, if taxpayer's commercial domicile is in California).",
    )
    if val is None:
        return no_value(evidence=[header_source, line_source])
    return value(val, evidence=[header_source, line_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_24",
    type="money",
    mode="user_entry",
)
def ca_nonbusiness_interest_schedule_r_line_19b(context):
    header_source = embedded(
        "19 Dividends and interest income (if taxpayer’s commercial domicile is in California):"
    )
    line_source = embedded("b Interest included in line 3 above")
    llc_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "Partnership or LLC items of nonbusiness income or loss are considered to be earned by the partner or member.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_source, line_source, llc_source])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_source, line_source])
    line_3 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_9",
        type="money",
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[header_source, line_source])
    val = fact(
        context,
        "ca_nonbusiness_interest",
        type="money",
        label="California nonbusiness interest",
        description="Nonbusiness interest allocable to California (included in Side 1, line 3, if taxpayer's commercial domicile is in California).",
    )
    if val is None:
        return no_value(evidence=[header_source, line_source])
    return value(val, evidence=[header_source, line_source])

@field_rule(target="ca.source_documents.2025_100_r.page_1.field_25", type="money", mode="copied")
def line_20_ca_nonbusiness_rental_income_loss(context):
    citation = embedded("Line 20. Net income (loss) from the rental of property within California from Schedule R-3, line 3, column (b).")
    val = field(context, "ca.source_documents.2025_100_r.page_4.field_21", type="money")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_26", type="money", mode="user_entry")
def line_21_ca_nonbusiness_royalties(context):
    val = fact(
        context,
        "ca_nonbusiness_royalties",
        type="money",
        label="Nonbusiness royalties allocable to California",
        description="Royalties allocable to California (Schedule R, line 21). Attach schedule.",
    )
    return value(val, evidence=[embedded("Line 21. Royalties. Attach schedule.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_27", type="money", mode="copied")
def line_22_ca_nonbusiness_gain_loss_sale_of_assets(context):
    citation = embedded("Line 22. Gain (loss) from the sale of assets within California from Schedule R-4, line 2, total of column (b) and column (d). Combined reporting groups, see General Information M.")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_42", type="money")
    col_d = field(context, "ca.source_documents.2025_100_r.page_4.field_44", type="money")
    if col_b is None and col_d is None:
        return no_value(evidence=[citation])
    b = field(context, "ca.source_documents.2025_100_r.page_4.field_42", type="money", blank="zero")
    d = field(context, "ca.source_documents.2025_100_r.page_4.field_44", type="money", blank="zero")
    return value(b + d, evidence=[citation])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_28", type="money", mode="user_entry")
def line_23_ca_nonbusiness_gain_loss_partnership_llc_interest(context):
    val = fact(
        context,
        "ca_nonbusiness_gain_loss_sale_partnership_llc_interest",
        type="money",
        label="California gain (loss) from sale of a nonbusiness partnership or LLC interest",
        description="Gain (loss) allocable to California from sale of a nonbusiness interest in a partnership or LLC. Attach schedule.",
    )
    return value(val, evidence=[embedded("Line 23. Gain (loss) from sale of a nonbusiness interest in a partnership or LLC. Attach schedule.")])


@field_rule(target="ca.source_documents.2025_100_r.page_1.field_29", type="money", mode="user_entry")
def line_24_ca_miscellaneous_nonbusiness_income_loss(context):
    val = fact(
        context,
        "ca_miscellaneous_nonbusiness_income_loss",
        type="money",
        label="California miscellaneous nonbusiness income (loss)",
        description="Miscellaneous nonbusiness income (loss) allocable to California. Attach schedule.",
    )
    return value(val, evidence=[embedded("Line 24. Miscellaneous nonbusiness income (loss). Attach schedule.")])

@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_30",
    type="money",
    mode="calculated",
    provides="total_ca_nonbusiness_income_loss",
)
def line_25_total_ca_nonbusiness_income_loss(context):
    citation = embedded("Line 25. Total nonbusiness income (loss) allocable to California. Combine line 19a through line 24.")
    skip_src = embedded(
        "Nonbusiness Income (Loss) Allocable to California. If no income (loss) is allocable to California, do not complete\nline 19 through line 26, enter -0- on line 27 and go to Side 2, line 28."
    )
    line_19a = field(context, "ca.source_documents.2025_100_r.page_1.field_23", type="money")
    line_19b = field(context, "ca.source_documents.2025_100_r.page_1.field_24", type="money")
    line_20 = field(context, "ca.source_documents.2025_100_r.page_1.field_25", type="money")
    line_21 = field(context, "ca.source_documents.2025_100_r.page_1.field_26", type="money")
    line_22 = field(context, "ca.source_documents.2025_100_r.page_1.field_27", type="money")
    line_23 = field(context, "ca.source_documents.2025_100_r.page_1.field_28", type="money")
    line_24 = field(context, "ca.source_documents.2025_100_r.page_1.field_29", type="money")
    if (
        line_19a is None
        and line_19b is None
        and line_20 is None
        and line_21 is None
        and line_22 is None
        and line_23 is None
        and line_24 is None
    ):
        return no_value(evidence=[citation, skip_src])
    val_19a = field(context, "ca.source_documents.2025_100_r.page_1.field_23", type="money", blank="zero")
    val_19b = field(context, "ca.source_documents.2025_100_r.page_1.field_24", type="money", blank="zero")
    val_20 = field(context, "ca.source_documents.2025_100_r.page_1.field_25", type="money", blank="zero")
    val_21 = field(context, "ca.source_documents.2025_100_r.page_1.field_26", type="money", blank="zero")
    val_22 = field(context, "ca.source_documents.2025_100_r.page_1.field_27", type="money", blank="zero")
    val_23 = field(context, "ca.source_documents.2025_100_r.page_1.field_28", type="money", blank="zero")
    val_24 = field(context, "ca.source_documents.2025_100_r.page_1.field_29", type="money", blank="zero")
    return value(val_19a + val_19b + val_20 + val_21 + val_22 + val_23 + val_24, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_31",
    type="money",
    mode="calculated",
    provides="interest_offset_allocated_to_ca",
)
def line_26_interest_offset_allocated_to_ca(context):
    form_src = embedded(
        "Line 26. Interest offset from line 16 allocated to income included on line 19a and line 19b (California domiciliary only). See General Information J."
    )
    instr_src = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "Enter on Schedule R, line 16 and line 26, the amount of\ninterest oﬀset from Schedule R-5, line 7 or line 16.",
    )
    line_16 = field(context, "ca.source_documents.2025_100_r.page_1.field_20", type="money")
    if line_16 is None:
        return no_value(evidence=[form_src, instr_src])
    line_19a = field(context, "ca.source_documents.2025_100_r.page_1.field_23", type="money")
    line_19b = field(context, "ca.source_documents.2025_100_r.page_1.field_24", type="money")
    has_19a = line_19a is not None and line_19a != dollars(0)
    has_19b = line_19b is not None and line_19b != dollars(0)
    if not has_19a and not has_19b:
        return no_value(evidence=[form_src, instr_src])
    return value(line_16, evidence=[form_src, instr_src])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_32",
    type="money",
    mode="calculated",
    provides="net_ca_nonbusiness_income_loss",
)
def line_27_net_ca_nonbusiness_income_loss(context):
    sub_src = embedded("Line 27. Net nonbusiness income (loss) allocable to California. Subtract line 26 from line 25.")
    zero_src = embedded(
        "Nonbusiness Income (Loss) Allocable to California. If no income (loss) is allocable to California, do not complete\nline 19 through line 26, enter -0- on line 27 and go to Side 2, line 28."
    )
    line_25 = field(context, "ca.source_documents.2025_100_r.page_1.field_30", type="money")
    if line_25 is None:
        return value(dollars(0), evidence=[zero_src])
    line_26 = field(context, "ca.source_documents.2025_100_r.page_1.field_31", type="money", blank="zero")
    return value(line_25 - line_26, evidence=[sub_src])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_33",
    type="text",
    mode="copied",
)
def line_18a_apportionment_percentage_after_decimal(context):
    line_src = embedded("18 a Apportionment percentage from Schedule R-1, Part A, line 2 or Part B, line 5")
    digits_src = embedded("Line 18A. 4 digits after decimal.")
    part_a_after = field(context, "ca.source_documents.2025_100_r.page_3.field_20", type="text")
    if part_a_after is not None:
        return value(part_a_after, evidence=[line_src, digits_src])
    part_b_after = field(context, "ca.source_documents.2025_100_r.page_3.field_57", type="text")
    if part_b_after is not None:
        return value(part_b_after, evidence=[line_src, digits_src])
    return no_value(evidence=[line_src, digits_src])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_34",
    type="text",
    mode="copied",
)
def line_18a_apportionment_percentage_before_decimal(context):
    citation = embedded(
        "Line 18A. Apportionment percentage from Schedule R-1, Part A, line 2 or Part B, line 5. 3 digits before decimal."
    )
    part_a_before = field(context, "ca.source_documents.2025_100_r.page_3.field_19", type="text")
    if part_a_before is not None:
        return value(part_a_before, evidence=[citation])
    part_b_before = field(context, "ca.source_documents.2025_100_r.page_3.field_56", type="text")
    if part_b_before is not None:
        return value(part_b_before, evidence=[citation])
    return no_value(evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_35",
    type="money",
    mode="user_entry",
)
def line_8_miscellaneous_nonbusiness_income_loss(context):
    val = fact(
        context,
        "miscellaneous_nonbusiness_income_loss",
        type="money",
        label="Miscellaneous nonbusiness income (loss)",
        description="Miscellaneous nonbusiness income (loss) from all sources (Schedule R, Side 1, line 8). Attach schedule.",
    )
    citation = embedded("Line 8. Miscellaneous nonbusiness income (loss). Attach schedule.")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_1.field_36",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_income_loss",
)
def line_9_total_nonbusiness_income_loss(context):
    citation = embedded("Line 9. Total nonbusiness income (loss). Combine line 2 through line 8.")
    line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    line_4 = field(context, "ca.source_documents.2025_100_r.page_1.field_10", type="money")
    line_5 = field(context, "ca.source_documents.2025_100_r.page_1.field_11", type="money")
    line_6 = field(context, "ca.source_documents.2025_100_r.page_1.field_12", type="money")
    line_7 = field(context, "ca.source_documents.2025_100_r.page_1.field_13", type="money")
    line_8 = field(context, "ca.source_documents.2025_100_r.page_1.field_35", type="money")
    if (
        line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
        and line_7 is None
        and line_8 is None
    ):
        return no_value(evidence=[citation])
    val_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money", blank="zero")
    val_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money", blank="zero")
    val_4 = field(context, "ca.source_documents.2025_100_r.page_1.field_10", type="money", blank="zero")
    val_5 = field(context, "ca.source_documents.2025_100_r.page_1.field_11", type="money", blank="zero")
    val_6 = field(context, "ca.source_documents.2025_100_r.page_1.field_12", type="money", blank="zero")
    val_7 = field(context, "ca.source_documents.2025_100_r.page_1.field_13", type="money", blank="zero")
    val_8 = field(context, "ca.source_documents.2025_100_r.page_1.field_35", type="money", blank="zero")
    return value(val_2 + val_3 + val_4 + val_5 + val_6 + val_7 + val_8, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r_page_2_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name as shown on your California tax return.",
    )
    form_source = embedded("Name as shown on your California tax return.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "Name(s) as shown on your California tax return – Enter the individual or business name in this ﬁeld.",
    )
    if entity_name is None or entity_name == "":
        return no_value(evidence=[form_source, instr_source])
    return value(entity_name, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r_page_2_entity_id(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number, if assigned.",
    )
    form_source = embedded("SSN, ITIN, FEIN, CA corp no., or CA SOS file no.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "For a business enter the corporation number. If the business does not have a corporation\nnumber, then enter the California Secretary of State (SOS) ﬁle number or federal employer idenﬁcation number\n(FEIN).",
    )
    if sos_file_number is not None and sos_file_number != "":
        return value(sos_file_number, evidence=[form_source, instr_source])
    fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Federal employer identification number (FEIN).",
    )
    if fein is not None and fein != "":
        return value(fein, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_3",
    type="money",
    mode="user_entry",
)
def line_28_ca_business_income_loss_nonunitary_partnership_llc(context):
    val = fact(
        context,
        "ca_business_income_loss_nonunitary_partnership_llc",
        type="money",
        label="California business income (loss) from a nonunitary partnership or LLC",
        description="California business income (loss) from a nonunitary partnership or LLC (Schedule R, Side 2, line 28).",
    )
    citation = embedded("28 California business income (loss) from a nonunitary partnership or LLC.")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])

@field_rule(target="ca.source_documents.2025_100_r.page_2.field_4", type="money", mode="user_entry")
def ca_business_income_loss_separate_trade_or_business_schedule_r(context):
    val = fact(
        context,
        "ca_business_income_loss_separate_trade_or_business",
        type="money",
        label="California income (loss) from a separate trade or business. Attach supplemental schedule R",
    )
    return value(
        val,
        evidence=[embedded("29 California income (loss) from a separate trade or business. Attach")],
    )


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_5", type="money", mode="user_entry")
def ca_business_income_loss_deferred_prior_years_schedule_r(context):
    val = fact(
        context,
        "ca_business_income_loss_deferred_prior_years",
        type="money",
        label="California business income (loss) deferred from prior years. See General Information L",
    )
    return value(
        val,
        evidence=[embedded("30 California business income (loss) deferred from prior years.")],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_6",
    type="money",
    mode="calculated",
    provides="total_ca_separately_apportioned_business_income_loss",
)
def total_ca_separately_apportioned_business_income_loss_schedule_r(context):
    line_28 = field(context, "ca.source_documents.2025_100_r.page_2.field_3", type="money")
    line_29 = field(context, "ca.source_documents.2025_100_r.page_2.field_4", type="money")
    line_30 = field(context, "ca.source_documents.2025_100_r.page_2.field_5", type="money")
    citation = embedded("31 Total business income (loss) separately apportioned to California. Combine line 28 through line 30.")
    if line_28 is None and line_29 is None and line_30 is None:
        return no_value(evidence=[citation])
    val_28 = field(context, "ca.source_documents.2025_100_r.page_2.field_3", type="money", blank="zero")
    val_29 = field(context, "ca.source_documents.2025_100_r.page_2.field_4", type="money", blank="zero")
    val_30 = field(context, "ca.source_documents.2025_100_r.page_2.field_5", type="money", blank="zero")
    return value(val_28 + val_29 + val_30, evidence=[citation])

@field_rule(target="ca.source_documents.2025_100_r.page_2.field_7", type="money", mode="user_entry")
def line_32a_ordinary_involuntary_conversion_gain_loss(context):
    val = fact(
        context,
        "ordinary_involuntary_conversion_gain_loss",
        type="money",
        label="Ordinary involuntary conversion gain (loss)",
        description="Post-apportioned and allocated ordinary involuntary conversion gain (loss) for Schedule R, line 32a.",
    )
    return value(val, evidence=[embedded("32 a Ordinary involuntary conversion gain (loss)")])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_8", type="money", mode="user_entry")
def line_32b_net_irc_section_1231_gain_loss(context):
    val = fact(
        context,
        "net_irc_section_1231_gain_loss",
        type="money",
        label="Net IRC Section 1231 gain (loss)",
        description="Post-apportioned and allocated net IRC Section 1231 gain (loss) for Schedule R, line 32b.",
    )
    return value(val, evidence=[embedded("b Net IRC Section 1231 gain (loss)")])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_9", type="money", mode="user_entry")
def line_32c_nonrecapture_net_section_1231_loss_prior_years(context):
    val = fact(
        context,
        "nonrecapture_net_irc_section_1231_loss_prior_years",
        type="money",
        label="Nonrecapture net IRC Section 1231 loss from prior years",
        description="Prior-year net IRC Section 1231 losses not yet recaptured, entered as a positive amount.",
    )
    return value(val, evidence=[embedded("c Nonrecapture net IRC Section 1231 loss from prior years")])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_10", type="money", mode="calculated",
            provides="irc_section_1231_gain_recapture_or_loss")
def line_32d_section_1231_recapture_or_loss(context):
    cite = embedded("d If line 32b is a gain, include IRC Section 1231 gain recapture from line 32c up to amount of the gain. If line")
    cite2 = embedded("32b is a loss, enter IRC Section 1231 loss.")
    line_32b = field(context, "ca.source_documents.2025_100_r.page_2.field_8", type="money")
    if line_32b is None:
        return no_value(evidence=[cite, cite2])
    if line_32b > 0:
        line_32c = field(context, "ca.source_documents.2025_100_r.page_2.field_9", type="money", blank="zero")
        return value(min(line_32b, line_32c), evidence=[cite, cite2])
    return value(line_32b, evidence=[cite, cite2])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_11", type="money", mode="calculated",
            provides="net_ordinary_gain_loss")
def line_32e_net_ordinary_gain_loss(context):
    cite = embedded("e Net ordinary gain (loss). Combine line 32a and line 32d")
    line_32a = field(context, "ca.source_documents.2025_100_r.page_2.field_7", type="money")
    line_32d = field(context, "ca.source_documents.2025_100_r.page_2.field_10", type="money")
    if line_32a is None and line_32d is None:
        return no_value(evidence=[cite])
    a = field(context, "ca.source_documents.2025_100_r.page_2.field_7", type="money", blank="zero")
    d = field(context, "ca.source_documents.2025_100_r.page_2.field_10", type="money", blank="zero")
    return value(a + d, evidence=[cite])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_12", type="money", mode="calculated",
            provides="net_gain_loss_sale_capital_assets_and_unrecaptured_section_1231_gain")
def line_32f_net_capital_assets_and_unrecaptured_1231_gain(context):
    cite = embedded("subject to recapture (if line 32b is a gain, subtract line 32d from line 32b)")
    capital = fact(
        context,
        "net_capital_asset_gain_loss_excluding_section_1231",
        type="money",
        label="Net gain (loss) on the sale of capital assets",
        description="Post-apportioned and allocated net gain (loss) on the sale of capital assets, excluding IRC Section 1231 items.",
    )
    line_32b = field(context, "ca.source_documents.2025_100_r.page_2.field_8", type="money")
    if capital is None and line_32b is None:
        return no_value(evidence=[cite])
    total = dollars(0)
    if capital is not None:
        total = total + capital
    if line_32b is not None and line_32b > 0:
        line_32d = field(context, "ca.source_documents.2025_100_r.page_2.field_10", type="money", blank="zero")
        total = total + (line_32b - line_32d)
    return value(total, evidence=[cite])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_13", type="money", mode="user_entry")
def line_32g_prior_year_capital_loss_carryover(context):
    val = fact(
        context,
        "prior_year_capital_loss_carryover",
        type="money",
        label="Total prior year capital loss carryover",
        description="Total capital loss carryover from prior years, entered as a positive amount.",
    )
    return value(val, evidence=[embedded("g Total prior year capital loss carryover")])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_14", type="money", mode="calculated",
            provides="net_capital_gain_loss")
def line_32h_net_capital_gain_loss(context):
    cite = embedded("h Net capital gain (loss). If line 32f is a gain, subtract line 32g from line 32f. If negative, enter 0")
    loss_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0015",
        "If the netting process results in net capital losses, the losses are not deductible in\nthe current year, but may be carried over to subsequent years.",
    )
    line_32f = field(context, "ca.source_documents.2025_100_r.page_2.field_12", type="money")
    if line_32f is None:
        return no_value(evidence=[cite])
    if line_32f > 0:
        line_32g = field(context, "ca.source_documents.2025_100_r.page_2.field_13", type="money", blank="zero")
        return value(max(line_32f - abs(line_32g), dollars(0)), evidence=[cite])
    return value(dollars(0), evidence=[cite, loss_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_2.field_15", type="money", mode="calculated",
            provides="total_post_apportioned_and_allocated_gain_loss_netting")
def line_32i_total_gain_loss_netting(context):
    cite = embedded("i Total post-apportioned and allocated amounts from gain (loss) netting. Combine line 32e and line 32h")
    inst = instruction(
        "ca.source_documents.2025_100r_instructions.section_0015",
        "Enter the total amount of the combined post-apportioned\nand allocated capital gain (loss) on Schedule R, line 32i.",
    )
    line_32e = field(context, "ca.source_documents.2025_100_r.page_2.field_11", type="money")
    line_32h = field(context, "ca.source_documents.2025_100_r.page_2.field_14", type="money")
    if line_32e is None and line_32h is None:
        return no_value(evidence=[cite, inst])
    e = field(context, "ca.source_documents.2025_100_r.page_2.field_11", type="money", blank="zero")
    h = field(context, "ca.source_documents.2025_100_r.page_2.field_14", type="money", blank="zero")
    return value(e + h, evidence=[cite, inst])

@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_16",
    type="money",
    mode="calculated",
    provides="ca_net_income_loss_before_contributions_adjustment",
)
def line_33_ca_net_income_loss_before_contributions_adjustment(context):
    citation = embedded(
        "33 Net income (loss) for California purposes before contributions adjustment. Combine lines 18b, 27, 31, and 32i."
    )
    line_18b = field(context, "ca.source_documents.2025_100_r.page_1.field_22", type="money")
    line_27 = field(context, "ca.source_documents.2025_100_r.page_1.field_32", type="money")
    line_31 = field(context, "ca.source_documents.2025_100_r.page_2.field_6", type="money")
    line_32i = field(context, "ca.source_documents.2025_100_r.page_2.field_15", type="money")
    if line_18b is None and line_27 is None and line_31 is None and line_32i is None:
        return no_value(evidence=[citation])
    val_18b = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_22",
        type="money",
        blank="zero",
    )
    val_27 = field(
        context,
        "ca.source_documents.2025_100_r.page_1.field_32",
        type="money",
        blank="zero",
    )
    val_31 = field(
        context,
        "ca.source_documents.2025_100_r.page_2.field_6",
        type="money",
        blank="zero",
    )
    val_32i = field(
        context,
        "ca.source_documents.2025_100_r.page_2.field_15",
        type="money",
        blank="zero",
    )
    return value(val_18b + val_27 + val_31 + val_32i, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_17",
    type="money",
    mode="copied",
)
def line_34_contributions_adjustment(context):
    citation = embedded("34 Contributions adjustment from Schedule R-6, line 15")
    val = field(context, "ca.source_documents.2025_100_r.page_5.field_34", type="money")
    if val is None:
        return no_value(evidence=[citation])
    return value(val, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_2.field_18",
    type="money",
    mode="calculated",
    provides="ca_net_income_loss",
)
def line_35_ca_net_income_loss(context):
    citation = embedded(
        "35 Net income (loss) for California purposes. Combine line 33 and line 34."
    )
    line_33 = field(context, "ca.source_documents.2025_100_r.page_2.field_16", type="money")
    line_34 = field(context, "ca.source_documents.2025_100_r.page_2.field_17", type="money")
    if line_33 is None and line_34 is None:
        return no_value(evidence=[citation])
    val_33 = field(
        context,
        "ca.source_documents.2025_100_r.page_2.field_16",
        type="money",
        blank="zero",
    )
    val_34 = field(
        context,
        "ca.source_documents.2025_100_r.page_2.field_17",
        type="money",
        blank="zero",
    )
    return value(val_33 + val_34, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r_page_3_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name as shown on your California tax return.",
    )
    form_source = embedded("Name as shown on your California tax return.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "Name(s) as shown on your California tax return – Enter the individual or business name in this ﬁeld.",
    )
    if entity_name is None or entity_name == "":
        return no_value(evidence=[form_source, instr_source])
    return value(entity_name, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r_page_3_entity_id(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number, if assigned.",
    )
    form_source = embedded("SSN, ITIN, FEIN, CA corp no., or CA SOS file no.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "For a business enter the corporation number. If the business does not have a corporation\nnumber, then enter the California Secretary of State (SOS) ﬁle number or federal employer idenﬁcation number\n(FEIN).",
    )
    if sos_file_number is not None and sos_file_number != "":
        return value(sos_file_number, evidence=[form_source, instr_source])
    fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Federal employer identification number (FEIN).",
    )
    if fein is not None and fein != "":
        return value(fein, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])

@field_rule(target="ca.source_documents.2025_100_r.page_3.field_3", type="money", mode="user_entry")
def schedule_r1_part_a_line_1_gross_receipts_everywhere(context):
    field_cite = embedded(
        "Part A. Line 1. Sales: Gross receipts, less returns, and allowances. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "gross_receipts_less_returns_and_allowances_everywhere",
        type="money",
        label="Sales: Gross receipts, less returns, and allowances (within and outside California)",
        description="Total gross receipts from sales of tangible personal property, less returns and allowances, within and outside California (Schedule R-1, Part A, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite])
    return value(val, evidence=[formula_cite, field_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_4", type="money", mode="informational")
def schedule_r1_part_a_line_1a_header(context):
    return no_value(evidence=[embedded("a Sales delivered or shipped to California purchasers.")])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_5", type="money", mode="user_entry")
def schedule_r1_part_a_line_1a_i_ca_sales_shipped_from_outside_ca(context):
    field_cite = embedded(
        "Part A. Line 1. Sales: Gross receipts, less returns, and allowances. Section a 1. Shipped from outside California. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property with a destination in California (except sales to the U.S.\ngovernment) are attributable to California if the property is delivered or shipped to a purchaser within California\nregardless of the freight on board point or other conditions of sale.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_shipped_from_outside_ca",
        type="money",
        label="California sales shipped from outside California",
        description="Sales delivered or shipped to California purchasers from outside California (Schedule R-1, Part A, line 1a(i), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_6", type="money", mode="user_entry")
def schedule_r1_part_a_line_1a_ii_ca_sales_shipped_from_within_ca(context):
    field_cite = embedded(
        "Part A. Line 1. Sales: Gross receipts, less returns, and allowances. Section a 2. Shipped from within California. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property with a destination in California (except sales to the U.S.\ngovernment) are attributable to California if the property is delivered or shipped to a purchaser within California\nregardless of the freight on board point or other conditions of sale.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_shipped_from_within_ca",
        type="money",
        label="California sales shipped from within California",
        description="Sales delivered or shipped to California purchasers from within California (Schedule R-1, Part A, line 1a(ii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_7", type="money", mode="informational")
def schedule_r1_part_a_line_1b_header(context):
    return no_value(evidence=[embedded("b Sales shipped from California to:")])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_8", type="money", mode="user_entry")
def schedule_r1_part_a_line_1b_i_ca_sales_shipped_to_us_government(context):
    field_cite = embedded(
        "Part A. Line 1b. Sales shipped from California to: Section b 1. The United States Government. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property to the U.S. Government are attributable to California if the\nproperty is shipped from California even if the corporation is taxable in the state of destination.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_shipped_to_us_government",
        type="money",
        label="Sales shipped from California to the U.S. Government",
        description="Sales of tangible personal property shipped from California to the United States Government (Schedule R-1, Part A, line 1b(i), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_9", type="money", mode="user_entry")
def schedule_r1_part_a_line_1b_ii_ca_sales_shipped_to_state_not_taxable(context):
    field_cite = embedded(
        "Part A. Line 1b. Sales shipped from California to: Section b 2. Purchasers in a state where the taxpayer is not taxable. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property (except sales to the U.S. Government) which are shipped from\nan oﬃce, store, warehouse, factory, or other place of storage within California are assigned to California unless a\nmember of the seller’s combined reporting group is taxable in the state of destination.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_shipped_to_state_not_taxable",
        type="money",
        label="Sales shipped from California to purchasers in a state where not taxable",
        description="Sales shipped from California to purchasers in a state where the taxpayer is not taxable (Schedule R-1, Part A, line 1b(ii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_10", type="money", mode="user_entry")
def schedule_r1_part_a_line_1c_total_other_gross_receipts_everywhere(context):
    field_cite = embedded(
        "Part A. Line 1c. Total other gross receipts. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from other than tangible personal property are assigned to California using market assignment.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "total_other_gross_receipts_everywhere",
        type="money",
        label="Total other gross receipts (within and outside California)",
        description="Total other gross receipts from other than tangible personal property, within and outside California (Schedule R-1, Part A, line 1c, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_11", type="money", mode="user_entry")
def schedule_r1_part_a_line_1c_i_ca_sales_from_services(context):
    field_cite = embedded(
        "Part A. Line 1c. Total other gross receipts. Section c 1. Sales from services. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "• Sales from services are assigned to California to the extent that the purchaser of the service receives the beneﬁt\nof the service in California.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_from_services",
        type="money",
        label="California sales from services",
        description="Sales from services assigned to California (Schedule R-1, Part A, line 1c(i), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_12", type="money", mode="user_entry")
def schedule_r1_part_a_line_1c_ii_ca_sales_from_intangibles(context):
    field_cite = embedded(
        "Part A. Line 1c. Total other gross receipts. Section c 2. Sales or other income from intangibles. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "• Sales of intangible property are assigned to California to the extent that the intangible property is used in\nCalifornia. For marketable securities, the sales are in California if the customer is in California.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_or_income_from_intangibles",
        type="money",
        label="California sales or other income from intangibles",
        description="Sales or other income from intangible property assigned to California (Schedule R-1, Part A, line 1c(ii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_13", type="money", mode="user_entry")
def schedule_r1_part_a_line_1c_iii_ca_sales_from_rental_leasing_licensing_property(context):
    field_cite = embedded(
        "Part A. Line 1c. Total other gross receipts. Section c 3. Sales from rental, leasing or licensing of tangible or real property. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "• Sales from the sale, lease, rental, or licensing of real property are assigned to California if the real property is\nlocated in California.\n• Sales from the rental, lease, or licensing of tangible personal property are in California if the property is located in\nCalifornia.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_from_rental_leasing_licensing_property",
        type="money",
        label="California sales from rental, leasing, or licensing of tangible or real property",
        description="Sales from rental, leasing, or licensing of tangible or real property assigned to California (Schedule R-1, Part A, line 1c(iii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_14", type="money", mode="user_entry")
def schedule_r1_part_a_line_1c_iv_ca_sales_from_other_gross_receipts(context):
    field_cite = embedded(
        "Part A. Line 1c. Total other gross receipts. Section c 4. Sales from other gross receipts. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from other than tangible personal property are assigned to California using market assignment.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_from_other_gross_receipts",
        type="money",
        label="California sales from other gross receipts",
        description="Sales from other gross receipts assigned to California (Schedule R-1, Part A, line 1c(iv), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_15", type="money", mode="user_entry")
def schedule_r1_part_a_line_1d_sales_from_partnerships_or_llcs_everywhere(context):
    field_cite = embedded(
        "Part A. Line 1d. Sales from partnerships or LLCs treated as partnerships. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "If an apportioning trade or business conducted by a partner or member is unitary with the apportioning trade or\nbusiness of the partnership or LLC (treated as a partnership), the partner or member must add its share of the\npartnership’s or LLC’s sales from business activities conducted within and outside of California to the partner’s or\nmember’s own sales.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "sales_from_partnerships_or_llcs_everywhere",
        type="money",
        label="Sales from partnerships or LLCs treated as partnerships (within and outside California)",
        description="Share of sales from unitary partnerships or LLCs treated as partnerships within and outside California (Schedule R-1, Part A, line 1d, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_16", type="money", mode="user_entry")
def schedule_r1_part_a_line_1d_ca_sales_from_partnerships_or_llcs(context):
    field_cite = embedded(
        "Part A. Line 1d. Sales from partnerships or LLCs treated as partnerships. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "Single-Sales Factor Formula – R&TC Section 25128.7 requires all business income of an apportioning trade or\nbusiness, other than an apportioning trade or business under R&TC Section 25128(b), to apportion its business\nincome to California by multiplying the business income by the sales factor.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "If an apportioning trade or business conducted by a partner or member is unitary with the apportioning trade or\nbusiness of the partnership or LLC (treated as a partnership), the partner or member must add its share of the\npartnership’s or LLC’s sales from business activities conducted within and outside of California to the partner’s or\nmember’s own sales.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_sales_from_partnerships_or_llcs",
        type="money",
        label="California sales from partnerships or LLCs treated as partnerships",
        description="Share of sales from unitary partnerships or LLCs treated as partnerships within California (Schedule R-1, Part A, line 1d, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])

@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_17",
    type="money",
    mode="calculated",
    provides="total_sales_everywhere",
)
def schedule_r1_part_a_total_sales_everywhere(context):
    citation = embedded(
        "Part A. Line 1. Total sales. Column a. Total within and outside California."
    )
    gross_receipts = field(context, "ca.source_documents.2025_100_r.page_3.field_3", type="money")
    other_receipts = field(context, "ca.source_documents.2025_100_r.page_3.field_10", type="money")
    partnership_sales = field(context, "ca.source_documents.2025_100_r.page_3.field_15", type="money")
    if gross_receipts is None and other_receipts is None and partnership_sales is None:
        return no_value(evidence=[citation])
    val_1 = field(context, "ca.source_documents.2025_100_r.page_3.field_3", type="money", blank="zero")
    val_1c = field(context, "ca.source_documents.2025_100_r.page_3.field_10", type="money", blank="zero")
    val_1d = field(context, "ca.source_documents.2025_100_r.page_3.field_15", type="money", blank="zero")
    return value(val_1 + val_1c + val_1d, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_18",
    type="money",
    mode="calculated",
    provides="ca_total_sales",
)
def schedule_r1_part_a_ca_total_sales(context):
    citation = embedded(
        "Part A. Line 1. Total sales. Column b. Total within California."
    )
    line_1a_i = field(context, "ca.source_documents.2025_100_r.page_3.field_5", type="money")
    line_1a_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_6", type="money")
    line_1b_i = field(context, "ca.source_documents.2025_100_r.page_3.field_8", type="money")
    line_1b_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_9", type="money")
    line_1c_i = field(context, "ca.source_documents.2025_100_r.page_3.field_11", type="money")
    line_1c_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_12", type="money")
    line_1c_iii = field(context, "ca.source_documents.2025_100_r.page_3.field_13", type="money")
    line_1c_iv = field(context, "ca.source_documents.2025_100_r.page_3.field_14", type="money")
    line_1d = field(context, "ca.source_documents.2025_100_r.page_3.field_16", type="money")
    if (
        line_1a_i is None
        and line_1a_ii is None
        and line_1b_i is None
        and line_1b_ii is None
        and line_1c_i is None
        and line_1c_ii is None
        and line_1c_iii is None
        and line_1c_iv is None
        and line_1d is None
    ):
        return no_value(evidence=[citation])
    val_1a_i = field(context, "ca.source_documents.2025_100_r.page_3.field_5", type="money", blank="zero")
    val_1a_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_6", type="money", blank="zero")
    val_1b_i = field(context, "ca.source_documents.2025_100_r.page_3.field_8", type="money", blank="zero")
    val_1b_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_9", type="money", blank="zero")
    val_1c_i = field(context, "ca.source_documents.2025_100_r.page_3.field_11", type="money", blank="zero")
    val_1c_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_12", type="money", blank="zero")
    val_1c_iii = field(context, "ca.source_documents.2025_100_r.page_3.field_13", type="money", blank="zero")
    val_1c_iv = field(context, "ca.source_documents.2025_100_r.page_3.field_14", type="money", blank="zero")
    val_1d = field(context, "ca.source_documents.2025_100_r.page_3.field_16", type="money", blank="zero")
    total = (
        val_1a_i
        + val_1a_ii
        + val_1b_i
        + val_1b_ii
        + val_1c_i
        + val_1c_ii
        + val_1c_iii
        + val_1c_iv
        + val_1d
    )
    return value(total, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_19",
    type="text",
    mode="calculated",
    provides="single_sales_factor_apportionment_percentage",
)
def schedule_r1_part_a_line_2_apportionment_percentage_before_decimal(context):
    form_cite = embedded(
        "Part A. Line 2. Apportionment percentage. Divide total sales column b by total sales column a and multiply the result by 100. Enter the result here and on Schedule R, Side 1, line 18a. See General Information H. Column c. Percent within California. Divide column b by Column a. Multiply by 100. Enter 3 digits before decimal."
    )
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the apportionment percentage for\nSchedule R-1, Part A, line 2, divide the total sales in column (b) by the total sales in column (a) and multiply the result\nby 100.",
    )
    col_a = field(context, "ca.source_documents.2025_100_r.page_3.field_17", type="money")
    if col_a is None or col_a <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite])
    col_b = field(context, "ca.source_documents.2025_100_r.page_3.field_18", type="money", blank="zero")
    scale = 100 * 100
    pct = (col_b / col_a) * 100
    scaled_pct = whole_number(round_dollars(dollars(1) * pct * scale) / dollars(1))
    if scaled_pct < 0:
        scaled_pct = 0
    int_part = scaled_pct // scale
    return value(text(int_part), evidence=[form_cite, instr_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_20",
    type="text",
    mode="copied",
)
def schedule_r1_part_a_line_2_apportionment_percentage_after_decimal(context):
    digits_cite = embedded("Part A. Line 2. Column c. Enter 4 digits after the decimal.")
    form_cite = embedded("sales column (a) and multiply the result by 100. Enter the result here")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the apportionment percentage for\nSchedule R-1, Part A, line 2, divide the total sales in column (b) by the total sales in column (a) and multiply the result\nby 100.",
    )
    before_decimal = field(context, "ca.source_documents.2025_100_r.page_3.field_19", type="text")
    col_a = field(context, "ca.source_documents.2025_100_r.page_3.field_17", type="money")
    if before_decimal is None or col_a is None or col_a <= dollars(0):
        return no_value(evidence=[digits_cite, form_cite, instr_cite])
    col_b = field(context, "ca.source_documents.2025_100_r.page_3.field_18", type="money", blank="zero")
    scale = 100 * 100
    pct = (col_b / col_a) * 100
    scaled_pct = whole_number(round_dollars(dollars(1) * pct * scale) / dollars(1))
    if scaled_pct < 0:
        scaled_pct = 0
    int_part = scaled_pct // scale
    frac_part = scaled_pct - (int_part * scale)
    frac_digits = (
        digit(frac_part, 1, 4)
        + digit(frac_part, 2, 4)
        + digit(frac_part, 3, 4)
        + digit(frac_part, 4, 4)
    )
    return value(text(frac_digits), evidence=[digits_cite, form_cite, instr_cite])

@field_rule(target="ca.source_documents.2025_100_r.page_3.field_21", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_inventory_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Use the average yearly value of owned real and tangible personal property used in the business at original cost. See General Information E. Exclude property not connected with the business and the value of construction in progress. Property: Inventory. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_inventory_everywhere",
        type="money",
        label="Inventory (within and outside California)",
        description="Average yearly value at original cost of inventory used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_22", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_inventory(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Use the average yearly value of owned real and tangible personal property used in the business at original cost. See General Information E. Exclude property not connected with the business and the value of construction in progress. Property: Inventory. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_inventory",
        type="money",
        label="Inventory (within California)",
        description="Average yearly value at original cost of inventory used in the business within California (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_23", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_buildings_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Buildings. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_buildings_everywhere",
        type="money",
        label="Buildings (within and outside California)",
        description="Average yearly value at original cost of buildings used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_24", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_buildings(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Buildings. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_buildings",
        type="money",
        label="Buildings (within California)",
        description="Average yearly value at original cost of buildings used in the business within California (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_25", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_machinery_and_equipment_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Machinery and equipment (including delivery equipment). Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_machinery_and_equipment_everywhere",
        type="money",
        label="Machinery and equipment (within and outside California)",
        description="Average yearly value at original cost of machinery and equipment (including delivery equipment) used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_26", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_machinery_and_equipment(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Machinery and equipment (including delivery equipment). Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_machinery_and_equipment",
        type="money",
        label="Machinery and equipment (within California)",
        description="Average yearly value at original cost of machinery and equipment (including delivery equipment) used in the business within California (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_27", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_furniture_and_fixtures_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Furniture and fixtures. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_furniture_and_fixtures_everywhere",
        type="money",
        label="Furniture and fixtures (within and outside California)",
        description="Average yearly value at original cost of furniture and fixtures used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_28", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_furniture_and_fixtures(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Furniture and fixtures. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_furniture_and_fixtures",
        type="money",
        label="Furniture and fixtures (within California)",
        description="Average yearly value at original cost of furniture and fixtures used in the business within California (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_29", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_land_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Land. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_land_everywhere",
        type="money",
        label="Land (within and outside California)",
        description="Average yearly value at original cost of land used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_30", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_land(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Land. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_land",
        type="money",
        label="Land (within California)",
        description="Average yearly value at original cost of land used in the business within California (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_31", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_other_tangible_assets_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Other tangible assets. Attach schedule. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_other_tangible_assets_everywhere",
        type="money",
        label="Other tangible assets (within and outside California)",
        description="Average yearly value at original cost of other tangible assets used in the business within and outside California (Schedule R-1, Part B, line 1, column (a)). Attach schedule.",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_32", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_other_tangible_assets(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Other tangible assets. Attach schedule. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    prop_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The numerator is the average value of real and tangible personal property owned or\nrented and used in California during the taxable year to produce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_other_tangible_assets",
        type="money",
        label="Other tangible assets (within California)",
        description="Average yearly value at original cost of other tangible assets used in the business within California (Schedule R-1, Part B, line 1, column (b)). Attach schedule.",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, prop_cite])
    return value(val, evidence=[formula_cite, field_cite, prop_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_33", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_property_rented_used_in_business_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Rented property used in the business. See General Information E. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    rent_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "Rented property is valued at eight times the net annual rental rate. The net annual rental rate for any item of rented\nproperty is the total annual rents paid for the property, less the aggregate annual subrental rates paid by subtenants if\nthe subrents constitute nonbusiness income. Subrents are not deducted when the subrents constitute business\nincome.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "property_rented_used_in_business_everywhere",
        type="money",
        label="Rented property used in the business (within and outside California)",
        description="Rented property used in the business within and outside California, valued at eight times the net annual rental rate per General Information E (Schedule R-1, Part B, line 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, rent_cite])
    return value(val, evidence=[formula_cite, field_cite, rent_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_34", type="money", mode="user_entry")
def schedule_r1_part_b_line_1_ca_property_rented_used_in_business(context):
    field_cite = embedded(
        "Part B. Line 1. Property: Rented property used in the business. See General Information E. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    rent_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "Rented property is valued at eight times the net annual rental rate. The net annual rental rate for any item of rented\nproperty is the total annual rents paid for the property, less the aggregate annual subrental rates paid by subtenants if\nthe subrents constitute nonbusiness income. Subrents are not deducted when the subrents constitute business\nincome.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_property_rented_used_in_business",
        type="money",
        label="Rented property used in the business (within California)",
        description="Rented property used in the business within California, valued at eight times the net annual rental rate per General Information E (Schedule R-1, Part B, line 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, rent_cite])
    return value(val, evidence=[formula_cite, field_cite, rent_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_35",
    type="money",
    mode="calculated",
    provides="total_property_everywhere",
)
def schedule_r1_part_b_line_1_total_property_everywhere(context):
    field_cite = embedded(
        "Part B. Line 1. Total Property. Column a. Total within and outside California."
    )
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0007",
        "The denominator is the average\nvalue of all the corporation’s real and tangible personal property owned or rented and used during the taxable year to\nproduce business income.",
    )
    inventory = field(context, "ca.source_documents.2025_100_r.page_3.field_21", type="money")
    buildings = field(context, "ca.source_documents.2025_100_r.page_3.field_23", type="money")
    machinery = field(context, "ca.source_documents.2025_100_r.page_3.field_25", type="money")
    furniture = field(context, "ca.source_documents.2025_100_r.page_3.field_27", type="money")
    land = field(context, "ca.source_documents.2025_100_r.page_3.field_29", type="money")
    other_assets = field(context, "ca.source_documents.2025_100_r.page_3.field_31", type="money")
    rented = field(context, "ca.source_documents.2025_100_r.page_3.field_33", type="money")
    if (
        inventory is None
        and buildings is None
        and machinery is None
        and furniture is None
        and land is None
        and other_assets is None
        and rented is None
    ):
        return no_value(evidence=[field_cite, instr_cite])
    val_inventory = field(context, "ca.source_documents.2025_100_r.page_3.field_21", type="money", blank="zero")
    val_buildings = field(context, "ca.source_documents.2025_100_r.page_3.field_23", type="money", blank="zero")
    val_machinery = field(context, "ca.source_documents.2025_100_r.page_3.field_25", type="money", blank="zero")
    val_furniture = field(context, "ca.source_documents.2025_100_r.page_3.field_27", type="money", blank="zero")
    val_land = field(context, "ca.source_documents.2025_100_r.page_3.field_29", type="money", blank="zero")
    val_other_assets = field(context, "ca.source_documents.2025_100_r.page_3.field_31", type="money", blank="zero")
    val_rented = field(context, "ca.source_documents.2025_100_r.page_3.field_33", type="money", blank="zero")
    total = (
        val_inventory
        + val_buildings
        + val_machinery
        + val_furniture
        + val_land
        + val_other_assets
        + val_rented
    )
    return value(total, evidence=[field_cite, instr_cite])

@field_rule(target="ca.source_documents.2025_100_r.page_3.field_36", type="money", mode="calculated",
            provides="ca_total_property")
def total_property_within_ca_schedule_r1(context):
    cite_total = embedded("Total property")
    cite_col = embedded("Total within California")
    f22 = field(context, "ca.source_documents.2025_100_r.page_3.field_22", type="money")
    f24 = field(context, "ca.source_documents.2025_100_r.page_3.field_24", type="money")
    f26 = field(context, "ca.source_documents.2025_100_r.page_3.field_26", type="money")
    f28 = field(context, "ca.source_documents.2025_100_r.page_3.field_28", type="money")
    f30 = field(context, "ca.source_documents.2025_100_r.page_3.field_30", type="money")
    f32 = field(context, "ca.source_documents.2025_100_r.page_3.field_32", type="money")
    f34 = field(context, "ca.source_documents.2025_100_r.page_3.field_34", type="money")
    if (f22 is None and f24 is None and f26 is None and f28 is None
            and f30 is None and f32 is None and f34 is None):
        return no_value(evidence=[cite_total, cite_col])
    total = (
        field(context, "ca.source_documents.2025_100_r.page_3.field_22", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_24", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_26", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_28", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_30", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_32", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_3.field_34", type="money", blank="zero")
    )
    return value(total, evidence=[cite_total, cite_col])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_37", type="text", mode="calculated",
            provides="ca_property_percentage")
def property_percentage_before_decimal_schedule_r1(context):
    cite = embedded("[(b) ÷ (a)] x 100")
    cite_col = embedded("Percent within California")
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is None or prop_a <= 0:
        return no_value(evidence=[cite, cite_col])
    prop_b = field(context, "ca.source_documents.2025_100_r.page_3.field_36", type="money", blank="zero")
    ratio = prop_b / prop_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 1, 7) + digit(n, 2, 7) + digit(n, 3, 7)
    return value(text(result), evidence=[cite, cite_col])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_38", type="text", mode="calculated",
            provides="ca_property_percentage_decimal")
def property_percentage_after_decimal_schedule_r1(context):
    cite = embedded("[(b) ÷ (a)] x 100")
    cite_total = embedded("Total property")
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is None or prop_a <= 0:
        return no_value(evidence=[cite, cite_total])
    prop_b = field(context, "ca.source_documents.2025_100_r.page_3.field_36", type="money", blank="zero")
    ratio = prop_b / prop_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 4, 7) + digit(n, 5, 7) + digit(n, 6, 7) + digit(n, 7, 7)
    return value(text(result), evidence=[cite, cite_total])

@field_rule(target="ca.source_documents.2025_100_r.page_3.field_39", type="money", mode="user_entry")
def schedule_r1_part_b_line_2_total_payroll_everywhere(context):
    field_cite = embedded(
        "Part B. Line 2. Payroll: Use employee wages, salaries, commissions, and other compensation related to business income. See General Information F. Total payroll. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    payroll_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0008",
        "The denominator is the total compensation paid during the taxable year to produce\nbusiness income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "total_payroll_everywhere",
        type="money",
        label="Total payroll (within and outside California)",
        description="Total employee wages, salaries, commissions, and other compensation paid during the taxable year to produce business income within and outside California (Schedule R-1, Part B, line 2, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, payroll_cite])
    return value(val, evidence=[formula_cite, field_cite, payroll_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_40", type="money", mode="user_entry")
def schedule_r1_part_b_line_2_ca_total_payroll(context):
    field_cite = embedded(
        "Part B. Line 2. Payroll: Use employee wages, salaries, commissions, and other compensation related to business income. See General Information F. Total payroll. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    payroll_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0008",
        "The numerator is the compensation paid in California during the taxable year to\nproduce business income.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "ca_total_payroll",
        type="money",
        label="Total payroll (within California)",
        description="Employee wages, salaries, commissions, and other compensation paid in California during the taxable year to produce business income (Schedule R-1, Part B, line 2, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, payroll_cite])
    return value(val, evidence=[formula_cite, field_cite, payroll_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_41",
    type="text",
    mode="calculated",
    provides="ca_payroll_percentage",
)
def schedule_r1_part_b_line_2_payroll_percentage_before_decimal(context):
    cite_label = embedded(
        "Part B. Line 2. Total payroll. Column c. Percent within California. Divide column b by column a. Multiply by 100. Enter 3 digits before decimal."
    )
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is None or payroll_a <= dollars(0):
        return no_value(evidence=[cite_label, cite_formula])
    payroll_b = field(context, "ca.source_documents.2025_100_r.page_3.field_40", type="money", blank="zero")
    ratio = payroll_b / payroll_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 1, 7) + digit(n, 2, 7) + digit(n, 3, 7)
    return value(text(result), evidence=[cite_label, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_42",
    type="text",
    mode="calculated",
    provides="ca_payroll_percentage_decimal",
)
def schedule_r1_part_b_line_2_payroll_percentage_after_decimal(context):
    cite_label = embedded("Part B. Line 2. Total payroll. Column c. Enter 4 digits after decimal.")
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is None or payroll_a <= dollars(0):
        return no_value(evidence=[cite_label, cite_formula])
    payroll_b = field(context, "ca.source_documents.2025_100_r.page_3.field_40", type="money", blank="zero")
    ratio = payroll_b / payroll_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 4, 7) + digit(n, 5, 7) + digit(n, 6, 7) + digit(n, 7, 7)
    return value(text(result), evidence=[cite_label, cite_formula])

@field_rule(target="ca.source_documents.2025_100_r.page_3.field_43", type="money", mode="user_entry")
def schedule_r1_part_b_line_3_gross_receipts_everywhere(context):
    field_cite = embedded(
        "Part B. Line 3. Sales: Gross receipts, less returns, and allowances. See General Information G and Specific Instructions. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    sales_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "The denominator is the total gross receipts derived during the taxable year\nfrom transactions and activities everywhere in the regular course of the corporation’s trade or business.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_gross_receipts_less_returns_and_allowances_everywhere",
        type="money",
        label="Sales: Gross receipts, less returns, and allowances (within and outside California)",
        description="Total gross receipts from sales of tangible personal property, less returns and allowances, within and outside California for the three-factor formula (Schedule R-1, Part B, line 3, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, sales_cite])
    return value(val, evidence=[formula_cite, field_cite, sales_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_44", type="money", mode="user_entry")
def schedule_r1_part_b_line_3a_i_ca_sales_shipped_from_outside_ca(context):
    field_cite = embedded(
        "Part B. Line 3a. Sales delivered or shipped to California purchasers. Section a 1. Shipped from outside California. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    part_b_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0021",
        "See the instructions in Part A for Line 1a and Line 1b.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property with a destination in California (except sales to the U.S.\ngovernment) are attributable to California if the property is delivered or shipped to a purchaser within California\nregardless of the freight on board point or other conditions of sale.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_ca_sales_shipped_from_outside_ca",
        type="money",
        label="California sales shipped from outside California (three-factor formula)",
        description="Sales delivered or shipped to California purchasers from outside California for the three-factor formula (Schedule R-1, Part B, line 3a(i), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, part_b_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, part_b_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_45", type="money", mode="user_entry")
def schedule_r1_part_b_line_3a_ii_ca_sales_shipped_from_within_ca(context):
    field_cite = embedded(
        "Part B. Line 3a. Sales delivered or shipped to California purchasers. Section a 2. Shipped from within California. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    part_b_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0021",
        "See the instructions in Part A for Line 1a and Line 1b.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property with a destination in California (except sales to the U.S.\ngovernment) are attributable to California if the property is delivered or shipped to a purchaser within California\nregardless of the freight on board point or other conditions of sale.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_ca_sales_shipped_from_within_ca",
        type="money",
        label="California sales shipped from within California (three-factor formula)",
        description="Sales delivered or shipped to California purchasers from within California for the three-factor formula (Schedule R-1, Part B, line 3a(ii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, part_b_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, part_b_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_46", type="money", mode="user_entry")
def schedule_r1_part_b_line_3b_i_ca_sales_shipped_to_us_government(context):
    field_cite = embedded(
        "Part B. Line 3b. Sales shipped from California to: Section b 1. The United States Government. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    part_b_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0021",
        "See the instructions in Part A for Line 1a and Line 1b.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property to the U.S. Government are attributable to California if the\nproperty is shipped from California even if the corporation is taxable in the state of destination.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_ca_sales_shipped_to_us_government",
        type="money",
        label="Sales shipped from California to the U.S. Government (three-factor formula)",
        description="Sales of tangible personal property shipped from California to the United States Government for the three-factor formula (Schedule R-1, Part B, line 3b(i), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, part_b_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, part_b_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_47", type="money", mode="user_entry")
def schedule_r1_part_b_line_3b_ii_ca_sales_shipped_to_state_not_taxable(context):
    field_cite = embedded(
        "Part B. Line 3b. Sales shipped from California to: Section b 2. Purchasers in a state where the taxpayer is not taxable. Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    part_b_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0021",
        "See the instructions in Part A for Line 1a and Line 1b.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from sales of tangible personal property (except sales to the U.S. Government) which are shipped from\nan oﬃce, store, warehouse, factory, or other place of storage within California are assigned to California unless a\nmember of the seller’s combined reporting group is taxable in the state of destination.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_ca_sales_shipped_to_state_not_taxable",
        type="money",
        label="Sales shipped from California to purchasers in a state where not taxable (three-factor formula)",
        description="Sales shipped from California to purchasers in a state where the taxpayer is not taxable for the three-factor formula (Schedule R-1, Part B, line 3b(ii), column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, part_b_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, part_b_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_48", type="money", mode="user_entry")
def schedule_r1_part_b_line_3c_total_other_gross_receipts_everywhere(context):
    field_cite = embedded(
        "Part B. Line 3c. Total other gross receipts. Column a. Total within and outside California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from other than tangible personal property are assigned to California using market assignment.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_total_other_gross_receipts_everywhere",
        type="money",
        label="Total other gross receipts (within and outside California, three-factor formula)",
        description="Total other gross receipts from other than tangible personal property within and outside California for the three-factor formula (Schedule R-1, Part B, line 3c, column (a)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(target="ca.source_documents.2025_100_r.page_3.field_49", type="money", mode="user_entry")
def schedule_r1_part_b_line_3c_ca_total_other_gross_receipts(context):
    field_cite = embedded(
        "Part B. Line 3c. Total other gross receipts.  Column b. Total within California."
    )
    formula_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0002",
        "R&TC Section 25128.7 requires all business income of an apportioning trade or business, other than an apportioning\ntrade or business under R&TC Section 25128(b), to apportion its business income to California using the single-sales\nfactor formula.",
    )
    line_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0020",
        "Gross receipts from other than tangible personal property are assigned to California using market assignment.",
    )
    uses_three_factor = fact(
        context,
        "uses_three_factor_formula",
        type="boolean",
        label="Does the apportioning trade or business use the three-factor formula?",
        description="Whether the apportioning trade or business derives more than 50% of its gross business receipts from qualified agricultural or extractive business activities under R&TC Section 25128(b) and therefore uses the three-factor formula (Schedule R-1, Part B) instead of the single-sales factor formula (Part A).",
    )
    if not uses_three_factor:
        return no_value(evidence=[formula_cite, field_cite])
    val = fact(
        context,
        "three_factor_ca_total_other_gross_receipts",
        type="money",
        label="Total other gross receipts (within California, three-factor formula)",
        description="Total other gross receipts from other than tangible personal property assigned to California for the three-factor formula (Schedule R-1, Part B, line 3c, column (b)).",
    )
    if val is None:
        return no_value(evidence=[formula_cite, field_cite, line_cite])
    return value(val, evidence=[formula_cite, field_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_50",
    type="money",
    mode="calculated",
    provides="three_factor_total_sales_everywhere",
)
def schedule_r1_part_b_line_3_total_sales_everywhere(context):
    field_cite = embedded(
        "Part B. Line 3. Total sales. Column a. Total within and outside California."
    )
    sales_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "The denominator is the total gross receipts derived during the taxable year\nfrom transactions and activities everywhere in the regular course of the corporation’s trade or business.",
    )
    gross_receipts = field(context, "ca.source_documents.2025_100_r.page_3.field_43", type="money")
    other_receipts = field(context, "ca.source_documents.2025_100_r.page_3.field_48", type="money")
    if gross_receipts is None and other_receipts is None:
        return no_value(evidence=[field_cite, sales_cite])
    val_3 = field(context, "ca.source_documents.2025_100_r.page_3.field_43", type="money", blank="zero")
    val_3c = field(context, "ca.source_documents.2025_100_r.page_3.field_48", type="money", blank="zero")
    return value(val_3 + val_3c, evidence=[field_cite, sales_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_51",
    type="money",
    mode="calculated",
    provides="three_factor_ca_total_sales",
)
def schedule_r1_part_b_line_3_ca_total_sales(context):
    field_cite = embedded(
        "Part B. Line 3. Total sales. Column b. Total within California."
    )
    sales_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0009",
        "The numerator is the total gross receipts attributable to California which produced\nbusiness income during the taxable year.",
    )
    line_3a_i = field(context, "ca.source_documents.2025_100_r.page_3.field_44", type="money")
    line_3a_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_45", type="money")
    line_3b_i = field(context, "ca.source_documents.2025_100_r.page_3.field_46", type="money")
    line_3b_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_47", type="money")
    line_3c = field(context, "ca.source_documents.2025_100_r.page_3.field_49", type="money")
    if (
        line_3a_i is None
        and line_3a_ii is None
        and line_3b_i is None
        and line_3b_ii is None
        and line_3c is None
    ):
        return no_value(evidence=[field_cite, sales_cite])
    val_3a_i = field(context, "ca.source_documents.2025_100_r.page_3.field_44", type="money", blank="zero")
    val_3a_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_45", type="money", blank="zero")
    val_3b_i = field(context, "ca.source_documents.2025_100_r.page_3.field_46", type="money", blank="zero")
    val_3b_ii = field(context, "ca.source_documents.2025_100_r.page_3.field_47", type="money", blank="zero")
    val_3c = field(context, "ca.source_documents.2025_100_r.page_3.field_49", type="money", blank="zero")
    total = val_3a_i + val_3a_ii + val_3b_i + val_3b_ii + val_3c
    return value(total, evidence=[field_cite, sales_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_52",
    type="text",
    mode="calculated",
    provides="three_factor_ca_sales_percentage",
)
def schedule_r1_part_b_line_3_sales_percentage_before_decimal(context):
    cite_label = embedded(
        "Part B. Line 3. Total sales. Column c. Percent within California. Divide column b by Column a. Multiply by 100. Enter 3 digits before decimal."
    )
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is None or sales_a <= dollars(0):
        return no_value(evidence=[cite_label, cite_formula])
    sales_b = field(context, "ca.source_documents.2025_100_r.page_3.field_51", type="money", blank="zero")
    ratio = sales_b / sales_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 1, 7) + digit(n, 2, 7) + digit(n, 3, 7)
    return value(text(result), evidence=[cite_label, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_53",
    type="text",
    mode="calculated",
    provides="three_factor_ca_sales_percentage_decimal",
)
def schedule_r1_part_b_line_3_sales_percentage_after_decimal(context):
    cite_label = embedded("Part B. Line 3. Total sales. Column c. Enter 4 digits after decimal.")
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is None or sales_a <= dollars(0):
        return no_value(evidence=[cite_label, cite_formula])
    sales_b = field(context, "ca.source_documents.2025_100_r.page_3.field_51", type="money", blank="zero")
    ratio = sales_b / sales_a
    scaled = round_dollars(dollars(ratio * 100 * 100 * 100)) / dollars(1)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 4, 7) + digit(n, 5, 7) + digit(n, 6, 7) + digit(n, 7, 7)
    return value(text(result), evidence=[cite_label, cite_formula])

@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_54",
    type="text",
    mode="calculated",
    provides="three_factor_total_percentage",
)
def schedule_r1_part_b_line_4_total_percentage_before_decimal(context):
    cite_label = embedded(
        "Part B. Line 4. Total percent. Add the percentages in column c. Column c. Percent within California. Divide column b by column a. Multiplied by 100. Enter 3 digits before decimal."
    )
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    factor_sum = 0
    factor_count = 0
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is not None and prop_a > dollars(0):
        prop_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_36",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is not None and payroll_a > dollars(0):
        payroll_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_40",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), payroll_b) / payroll_a)
        factor_count = factor_count + 1
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is not None and sales_a > dollars(0):
        sales_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_51",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_label, cite_formula])
    scaled = round_rate(factor_sum * 100 * 100 * 100, 0)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 1, 7) + digit(n, 2, 7) + digit(n, 3, 7)
    return value(text(result), evidence=[cite_label, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_55",
    type="text",
    mode="calculated",
    provides="three_factor_total_percentage_decimal",
)
def schedule_r1_part_b_line_4_total_percentage_after_decimal(context):
    cite_label = embedded("Part B. Line 4. Total Percent. Column c. Enter 4 digits after decimal.")
    cite_line = embedded("4 Total percent. Add the percentages in column (c).")
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    factor_sum = 0
    factor_count = 0
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is not None and prop_a > dollars(0):
        prop_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_36",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is not None and payroll_a > dollars(0):
        payroll_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_40",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), payroll_b) / payroll_a)
        factor_count = factor_count + 1
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is not None and sales_a > dollars(0):
        sales_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_51",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_label, cite_line, cite_formula])
    scaled = round_rate(factor_sum * 100 * 100 * 100, 0)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 4, 7) + digit(n, 5, 7) + digit(n, 6, 7) + digit(n, 7, 7)
    return value(text(result), evidence=[cite_label, cite_line, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_56",
    type="text",
    mode="calculated",
    provides="three_factor_apportionment_percentage",
)
def schedule_r1_part_b_line_5_apportionment_percentage_before_decimal(context):
    cite_label = embedded(
        "Part B. Line 5. Apportionment percentage. Divide line 4 by 3, enter the result here and on Schedule R, Side 1, line 18a. See General Information H. Column c. Percent within California. Divide column b by column a. Multiply by 100. Enter 3 digits before decimal."
    )
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the average apportionment percentage for\nSchedule R-1, Part B, line 5, divide the total percent on line 4 by the number of factors that have amounts in column\n(a). For agricultural and extractive business activities, the denominator is three (property, payroll, and sales). Those\nfactors with zero balances in the totals of both column (a) and column (b) will not be included in the fraction.",
    )
    factor_sum = 0
    factor_count = 0
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is not None and prop_a > dollars(0):
        prop_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_36",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is not None and payroll_a > dollars(0):
        payroll_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_40",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), payroll_b) / payroll_a)
        factor_count = factor_count + 1
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is not None and sales_a > dollars(0):
        sales_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_51",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_label, cite_formula, instr_cite])
    avg_ratio = factor_sum / factor_count
    scaled = round_rate(avg_ratio * 100 * 100 * 100, 0)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 1, 7) + digit(n, 2, 7) + digit(n, 3, 7)
    return value(text(result), evidence=[cite_label, cite_formula, instr_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_3.field_57",
    type="text",
    mode="calculated",
    provides="three_factor_apportionment_percentage_decimal",
)
def schedule_r1_part_b_line_5_apportionment_percentage_after_decimal(context):
    cite_label = embedded(
        "Part B. Line 5. Apportionment percentage. Column c. Enter 4 digits after the decimal."
    )
    cite_formula = embedded("[(b) ÷ (a)] x 100")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the average apportionment percentage for\nSchedule R-1, Part B, line 5, divide the total percent on line 4 by the number of factors that have amounts in column\n(a). For agricultural and extractive business activities, the denominator is three (property, payroll, and sales). Those\nfactors with zero balances in the totals of both column (a) and column (b) will not be included in the fraction.",
    )
    factor_sum = 0
    factor_count = 0
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    if prop_a is not None and prop_a > dollars(0):
        prop_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_36",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    payroll_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    if payroll_a is not None and payroll_a > dollars(0):
        payroll_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_40",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), payroll_b) / payroll_a)
        factor_count = factor_count + 1
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    if sales_a is not None and sales_a > dollars(0):
        sales_b = field(
            context,
            "ca.source_documents.2025_100_r.page_3.field_51",
            type="money",
            blank="zero",
        )
        factor_sum = factor_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_label, cite_formula, instr_cite])
    avg_ratio = factor_sum / factor_count
    scaled = round_rate(avg_ratio * 100 * 100 * 100, 0)
    n = whole_number(scaled)
    if n < 0:
        n = 0
    result = digit(n, 4, 7) + digit(n, 5, 7) + digit(n, 6, 7) + digit(n, 7, 7)
    return value(text(result), evidence=[cite_label, cite_formula, instr_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r_page_4_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name as shown on your California tax return.",
    )
    form_source = embedded("Name as shown on your California tax return.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "Name(s) as shown on your California tax return – Enter the individual or business name in this ﬁeld.",
    )
    if entity_name is None or entity_name == "":
        return no_value(evidence=[form_source, instr_source])
    return value(entity_name, evidence=[form_source, instr_source])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r_page_4_entity_id(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number, if assigned.",
    )
    form_source = embedded("SSN, ITIN, FEIN, CA corp no., or CA SOS file no.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "For a business enter the corporation number. If the business does not have a corporation\nnumber, then enter the California Secretary of State (SOS) ﬁle number or federal employer idenﬁcation number\n(FEIN).",
    )
    if sos_file_number is not None and sos_file_number != "":
        return value(sos_file_number, evidence=[form_source, instr_source])
    fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Federal employer identification number (FEIN).",
    )
    if fein is not None and fein != "":
        return value(fein, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_3",
    type="text",
    mode="user_entry",
)
def schedule_r2_line_1_nature_and_location_of_ca_business_activities(context):
    citation = embedded(
        "1Describe briefly the nature and location(s) of the California business activities."
    )
    activities = fact(
        context,
        "nature_and_location_of_ca_business_activities",
        type="text",
        label="Nature and location(s) of California business activities",
        description="Brief description of the nature and location(s) of the California business activities (Schedule R-2, line 1).",
    )
    if activities is None or activities == "":
        return no_value(evidence=[citation])
    return value(activities, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_4",
    type="text",
    mode="user_entry",
)
def schedule_r2_line_2_joint_ventures_partnerships_llcs_line_1(context):
    citation = embedded(
        "2  State the exact title and principal business activity of all joint ventures, partnerships, or LLCs in which the corporation has an interest."
    )
    line_1_cite = embedded(
        "Line 2. State the exact title and principal business activity of all joint ventures, partnerships, or LLCs in which the corporation has an interest. Line 1 of 2."
    )
    description_line_1 = fact(
        context,
        "joint_ventures_partnerships_llcs_interest_description.line_1",
        type="text",
        label="Joint ventures, partnerships, or LLCs (line 1)",
        description="Exact title and principal business activity of all joint ventures, partnerships, or LLCs in which the corporation has an interest (Schedule R-2, line 2, line 1 of 2).",
    )
    if description_line_1 is None or description_line_1 == "":
        return no_value(evidence=[citation, line_1_cite])
    return value(description_line_1, evidence=[citation, line_1_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_5",
    type="text",
    mode="user_entry",
)
def schedule_r2_line_2_joint_ventures_partnerships_llcs_line_2(context):
    citation = embedded(
        "2  State the exact title and principal business activity of all joint ventures, partnerships, or LLCs in which the corporation has an interest."
    )
    line_2_cite = embedded("Line 2. Line 2 of 2.")
    description_line_2 = fact(
        context,
        "joint_ventures_partnerships_llcs_interest_description.line_2",
        type="text",
        label="Joint ventures, partnerships, or LLCs (line 2)",
        description="Continuation of exact title and principal business activity of all joint ventures, partnerships, or LLCs in which the corporation has an interest (Schedule R-2, line 2, line 2 of 2).",
    )
    if description_line_2 is None or description_line_2 == "":
        return no_value(evidence=[citation, line_2_cite])
    return value(description_line_2, evidence=[citation, line_2_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_6",
    type="text",
    mode="user_entry",
)
def schedule_r2_line_3_us_gov_sales_not_included_explanation(context):
    question_cite = embedded(
        "3  Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California where"
    )
    explain_cite = embedded(
        "the  purchaser is the U.S. Government? □ Yes □ No If “No,” explain."
    )
    line_3_no = field(
        context,
        "ca.source_documents.2025_100_r.page_4.field_49",
        type="choice",
    )
    if line_3_no != "no":
        return no_value(evidence=[question_cite, explain_cite])
    explanation = fact(
        context,
        "sales_shipped_to_us_gov_not_included_explanation",
        type="text",
        label="Explanation for U.S. Government sales not included",
        description="Explanation of why the California sales figure does not include all sales shipped from California where the purchaser is the U.S. Government (Schedule R-2, line 3).",
    )
    if explanation is None or explanation == "":
        return no_value(evidence=[question_cite, explain_cite])
    return value(explanation, evidence=[question_cite, explain_cite])

@field_rule(target="ca.source_documents.2025_100_r.page_4.field_7", type="text", mode="user_entry")
def schedule_r2_line_4_nontaxable_state_sales_not_included_explanation(context):
    cite_question = embedded(
        "which the taxpayer is not subject to tax? See General Information G and Specific Instructions. □ Yes □ No If “No,” explain."
    )
    cite_line = embedded('Line 4. If "No," explain.')
    line_4_no = field(context, "ca.source_documents.2025_100_r.page_4.field_51", type="choice")
    if line_4_no != "no":
        return no_value(evidence=[cite_question, cite_line])
    val = fact(
        context,
        "sales_shipped_to_non_taxable_states_not_included_explanation",
        type="text",
        label="Explanation if sales to non-taxable states are not all included",
        description="Explain why the California sales figure on Schedule R-1 does not include all sales shipped from California to states in which the taxpayer is not subject to tax.",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line])
    return value(val, evidence=[cite_question, cite_line])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_8", type="text", mode="user_entry")
def schedule_r2_line_6_inconsistent_state_treatment_explanation(context):
    cite_question = embedded(
        "treated consistently on all state tax returns filed by the taxpayer? □ Yes □ No If “No,” explain."
    )
    cite_line = embedded("Line 6. If “No,” explain.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0011",
        "On Schedule R-2, line 6, explain (with references to the laws or regulations of the other\nstate) any inconsistencies in the determination of nonbusiness income and in the factors due to a diﬀerence in state\nlaws or regulations. Show the amount of inconsistency on a state-by-state basis.",
    )
    line_6_no = field(context, "ca.source_documents.2025_100_r.page_4.field_60", type="choice")
    if line_6_no != "no":
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    val = fact(
        context,
        "nonbusiness_items_inconsistent_treatment_explanation",
        type="text",
        label="Explanation of inconsistent treatment across state tax returns",
        description="Explain any inconsistencies in nonbusiness items or apportionment factor items across state tax returns filed by the taxpayer, showing state-by-state amounts and references to the other state's laws or regulations.",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    return value(val, evidence=[cite_question, cite_line, cite_instr])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_9", type="text", mode="user_entry")
def schedule_r2_line_7_apportionment_method_change_explanation_line_1(context):
    cite_question = embedded("tax returns? See General Information I. □ Yes □ No If “Yes,” explain.")
    cite_line = embedded("Line 7. If “Yes,” explain. Line 1 of 2.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0011",
        "Corporations that changed the way the following items were treated in prior year tax returns, must disclose the nature\n\nand extent of these changes on Schedule R-2, lines 5b and 7.",
    )
    line_7_yes = field(context, "ca.source_documents.2025_100_r.page_4.field_57", type="choice")
    if line_7_yes != "yes":
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    val = fact(
        context,
        "income_apportionment_method_change_explanation.line_1",
        type="text",
        label="Explanation of apportionment or allocation method change (line 1)",
        description="Explain changes from prior year tax returns in how income is apportioned or allocated to California (line 1 of 2).",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    return value(val, evidence=[cite_question, cite_line, cite_instr])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_10", type="text", mode="user_entry")
def schedule_r2_line_7_apportionment_method_change_explanation_line_2(context):
    cite_question = embedded("tax returns? See General Information I.□ Yes □ No If “Yes,” explain.")
    cite_line = embedded("Line 7. Line 2 of 2.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0011",
        "Corporations that changed the way the following items were treated in prior year tax returns, must disclose the nature\n\nand extent of these changes on Schedule R-2, lines 5b and 7.",
    )
    line_7_yes = field(context, "ca.source_documents.2025_100_r.page_4.field_57", type="choice")
    if line_7_yes != "yes":
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    val = fact(
        context,
        "income_apportionment_method_change_explanation.line_2",
        type="text",
        label="Explanation of apportionment or allocation method change (line 2)",
        description="Explain changes from prior year tax returns in how income is apportioned or allocated to California (line 2 of 2).",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    return value(val, evidence=[cite_question, cite_line, cite_instr])

@field_rule(target="ca.source_documents.2025_100_r.page_4.field_11", type="text", mode="user_entry")
def schedule_r2_line_8_immune_sales_activity_explanation_line_1(context):
    cite_question = embedded(
        "□ Yes □ No If “No,” indicate the name of the selling member and the nature of the sales activity believed to be immune."
    )
    cite_line = embedded(
        "Line 8. If “No,” indicate the name of the selling member and the nature of the sales activity believed to be immune. Line 1 of 2."
    )
    line_8_no = field(context, "ca.source_documents.2025_100_r.page_4.field_62", type="choice")
    if line_8_no != "no":
        return no_value(evidence=[cite_question, cite_line])
    val = fact(
        context,
        "sales_shipped_to_ca_destinations_immune_activity_explanation.line_1",
        type="text",
        label="Selling member and immune sales activity explanation (line 1)",
        description="Indicate the name of the selling member and the nature of the sales activity believed to be immune for California destination sales excluded from Schedule R-1 (line 1 of 2).",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line])
    return value(val, evidence=[cite_question, cite_line])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_12", type="text", mode="user_entry")
def schedule_r2_line_8_immune_sales_activity_explanation_line_2(context):
    cite_question = embedded(
        "If “No,” indicate the name of the selling member and the nature of the sales activity believed to be immune."
    )
    cite_line = embedded("Line 8. Line 2 of 2.")
    line_8_no = field(context, "ca.source_documents.2025_100_r.page_4.field_62", type="choice")
    if line_8_no != "no":
        return no_value(evidence=[cite_question, cite_line])
    val = fact(
        context,
        "sales_shipped_to_ca_destinations_immune_activity_explanation.line_2",
        type="text",
        label="Selling member and immune sales activity explanation (line 2)",
        description="Indicate the name of the selling member and the nature of the sales activity believed to be immune for California destination sales excluded from Schedule R-1 (line 2 of 2).",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line])
    return value(val, evidence=[cite_question, cite_line])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_13", type="text", mode="user_entry")
def schedule_r2_line_9_ultimate_destination_ca_sales_not_included_explanation(context):
    cite_question = embedded(
        "California which have an ultimate destination in California? □ Yes □ No If “No,” explain."
    )
    cite_line = embedded("Line 9. If “No,” explain.")
    line_9_no = field(context, "ca.source_documents.2025_100_r.page_4.field_63", type="choice")
    if line_9_no != "no":
        return no_value(evidence=[cite_question, cite_line])
    val = fact(
        context,
        "sales_delivered_outside_ca_ultimate_destination_ca_not_included_explanation",
        type="text",
        label="Explanation if sales with an ultimate California destination are not all included",
        description="Explain why the California sales figure on Schedule R-1 does not include all sales delivered to customers outside California which have an ultimate destination in California.",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line])
    return value(val, evidence=[cite_question, cite_line])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_14",
    type="money",
    mode="user_entry",
)
def nonbusiness_rental_income_outside_ca_schedule_r3(context):
    val = fact(
        context,
        "nonbusiness_rental_income_outside_ca",
        type="money",
        label="1 Income from rents (a) Total outside California",
    )
    return value(
        val,
        evidence=[
            embedded("1  Income from rents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("(a)  Total outside"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_15",
    type="money",
    mode="user_entry",
)
def ca_nonbusiness_rental_income_schedule_r3(context):
    val = fact(
        context,
        "ca_nonbusiness_rental_income",
        type="money",
        label="1 Income from rents (b) Total within California",
    )
    return value(
        val,
        evidence=[
            embedded("1  Income from rents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("(b)  Total within"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_16",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_rental_income",
)
def total_nonbusiness_rental_income_schedule_r3(context):
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_14", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_15", type="money")
    citation = embedded("1  Income from rents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .")
    if col_a is None and col_b is None:
        return no_value(evidence=[citation])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_14", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_15", type="money", blank="zero")
    return value(val_a + val_b, evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_17",
    type="money",
    mode="user_entry",
)
def nonbusiness_rental_deductions_outside_ca_schedule_r3(context):
    val = fact(
        context,
        "nonbusiness_rental_deductions_outside_ca",
        type="money",
        label="2 Rental deductions. (a) Total outside California",
    )
    return value(
        val,
        evidence=[
            embedded("2  Rental deductions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("(a)  Total outside"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_18",
    type="money",
    mode="user_entry",
)
def ca_nonbusiness_rental_deductions_schedule_r3(context):
    val = fact(
        context,
        "ca_nonbusiness_rental_deductions",
        type="money",
        label="2 Rental deductions. (b) Total within California",
    )
    return value(
        val,
        evidence=[
            embedded("2  Rental deductions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("(b)  Total within"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_19",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_rental_deductions",
)
def total_nonbusiness_rental_deductions_schedule_r3(context):
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_17", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_18", type="money")
    citation = embedded("2  Rental deductions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .")
    if col_a is None and col_b is None:
        return no_value(evidence=[citation])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_17", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_18", type="money", blank="zero")
    return value(val_a + val_b, evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_20",
    type="money",
    mode="calculated",
    provides="nonbusiness_rental_income_loss_outside_ca",
)
def nonbusiness_rental_income_loss_outside_ca_schedule_r3(context):
    line_1a = field(context, "ca.source_documents.2025_100_r.page_4.field_14", type="money")
    line_2a = field(context, "ca.source_documents.2025_100_r.page_4.field_17", type="money")
    citation = embedded(
        "Line 3. Net income (loss) from rents. Subtract line 2 from line 1. Enter the result here and enter column (c) on Side 1, line 4; enter column (b) on Side 1, line 20. Column (A). Total outside California."
    )
    if line_1a is None and line_2a is None:
        return no_value(evidence=[citation])
    val_1a = field(context, "ca.source_documents.2025_100_r.page_4.field_14", type="money", blank="zero")
    val_2a = field(context, "ca.source_documents.2025_100_r.page_4.field_17", type="money", blank="zero")
    return value(val_1a - val_2a, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_21",
    type="money",
    mode="calculated",
    provides="ca_nonbusiness_rental_income_loss",
)
def ca_nonbusiness_rental_income_loss_schedule_r3(context):
    line_1b = field(context, "ca.source_documents.2025_100_r.page_4.field_15", type="money")
    line_2b = field(context, "ca.source_documents.2025_100_r.page_4.field_18", type="money")
    citation = embedded(
        "Line 3. Net income (loss) from rents. Subtract line 2 from line 1. Enter the result here and enter column (c) on Side 1, line 4; enter column (b) on Side 1, line 20. Column (B). Total within California."
    )
    if line_1b is None and line_2b is None:
        return no_value(evidence=[citation])
    val_1b = field(context, "ca.source_documents.2025_100_r.page_4.field_15", type="money", blank="zero")
    val_2b = field(context, "ca.source_documents.2025_100_r.page_4.field_18", type="money", blank="zero")
    return value(val_1b - val_2b, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_22",
    type="money",
    mode="calculated",
    provides="nonbusiness_rental_income_loss",
)
def nonbusiness_rental_income_loss_schedule_r3(context):
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_20", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_21", type="money")
    citation = embedded(
        "Line 3. Net income (loss) from rents. Subtract line 2 from line 1. Enter the result here and enter column (c) on Side 1, line 4; enter column (b) on Side 1, line 20. Column (C). Total outside and within California (a) + (b)."
    )
    if col_a is None and col_b is None:
        return no_value(evidence=[citation])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_20", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_21", type="money", blank="zero")
    return value(val_a + val_b, evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_23",
    type="text",
    mode="user_entry",
)
def schedule_r4_line_1_row_1_property_description(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded("Schedule R-4 Line 1 . Row 1 . Description of property sold.")
    description = fact(
        context,
        "nonbusiness_asset_description.property_1",
        type="text",
        label="Property 1 description",
        description="Description of the first nonbusiness property sold (Schedule R-4, line 1, row 1).",
    )
    if description is None or description == "":
        return no_value(evidence=[cite_header, cite_field])
    return value(description, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_24",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_1_tangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 1. Column 2. Real estate and other tangible assets. Column (A). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_tangible_asset_gain_loss_outside_ca.property_1",
        type="money",
        label="Property 1 tangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets outside California for property 1 (Schedule R-4, line 1, row 1, column (a)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_25",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_1_tangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 1. Column 2. Real estate and other tangible assets. Column (B). Gain (loss) from within California."
    )
    val = fact(
        context,
        "ca_nonbusiness_tangible_asset_gain_loss.property_1",
        type="money",
        label="Property 1 tangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets within California for property 1 (Schedule R-4, line 1, row 1, column (b)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_26",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_1_intangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 1. Column 3. Intangible assets. Column (C). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_intangible_asset_gain_loss_outside_ca.property_1",
        type="money",
        label="Property 1 intangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness intangible assets outside California for property 1 (Schedule R-4, line 1, row 1, column (c)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_27",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_1_intangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 1. Column 3. Intangible assets. Column (D). Gain (loss) from within California."
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "For purposes of Schedule R-4, partnerships or LLCs should not allocate nonbusiness income from intangibles.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[cite_header, cite_field, llc_cite])
    val = fact(
        context,
        "ca_nonbusiness_intangible_asset_gain_loss.property_1",
        type="money",
        label="Property 1 intangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness intangible assets within California for property 1 (Schedule R-4, line 1, row 1, column (d)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_28",
    type="money",
    mode="calculated",
    provides="nonbusiness_asset_gain_loss_total_row_1",
)
def schedule_r4_line_1_row_1_total_gain_loss(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_col = embedded("(e)")
    cite_formula = embedded("(a)+(b)+(c)+(d)")
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_24", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_25", type="money")
    col_c = field(context, "ca.source_documents.2025_100_r.page_4.field_26", type="money")
    col_d = field(context, "ca.source_documents.2025_100_r.page_4.field_27", type="money")
    if col_a is None and col_b is None and col_c is None and col_d is None:
        return no_value(evidence=[cite_header, cite_col, cite_formula])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_24", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_25", type="money", blank="zero")
    val_c = field(context, "ca.source_documents.2025_100_r.page_4.field_26", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_100_r.page_4.field_27", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[cite_header, cite_col, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_29",
    type="text",
    mode="user_entry",
)
def schedule_r4_line_1_row_2_property_description(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded("Line 1 . Row 2 . Description of property sold.")
    description = fact(
        context,
        "nonbusiness_asset_description.property_2",
        type="text",
        label="Property 2 description",
        description="Description of the second nonbusiness property sold (Schedule R-4, line 1, row 2).",
    )
    if description is None or description == "":
        return no_value(evidence=[cite_header, cite_field])
    return value(description, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_30",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_2_tangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 2. Column 2. Real estate and other tangible assets. Column (A). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_tangible_asset_gain_loss_outside_ca.property_2",
        type="money",
        label="Property 2 tangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets outside California for property 2 (Schedule R-4, line 1, row 2, column (a)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_31",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_2_tangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 2. Column 2. Real estate and other tangible assets. Column (B). Gain (loss) from within California."
    )
    val = fact(
        context,
        "ca_nonbusiness_tangible_asset_gain_loss.property_2",
        type="money",
        label="Property 2 tangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets within California for property 2 (Schedule R-4, line 1, row 2, column (b)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_32",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_2_intangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 2. Column 3. Intangible assets. Column (C). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_intangible_asset_gain_loss_outside_ca.property_2",
        type="money",
        label="Property 2 intangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness intangible assets outside California for property 2 (Schedule R-4, line 1, row 2, column (c)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_33",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_2_intangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 2. Column 3. Intangible assets. Column (D). Gain (loss) from within California."
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "For purposes of Schedule R-4, partnerships or LLCs should not allocate nonbusiness income from intangibles.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[cite_header, cite_field, llc_cite])
    val = fact(
        context,
        "ca_nonbusiness_intangible_asset_gain_loss.property_2",
        type="money",
        label="Property 2 intangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness intangible assets within California for property 2 (Schedule R-4, line 1, row 2, column (d)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_34",
    type="money",
    mode="calculated",
    provides="nonbusiness_asset_gain_loss_total_row_2",
)
def schedule_r4_line_1_row_2_total_gain_loss(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_col = embedded("(e)")
    cite_formula = embedded("(a)+(b)+(c)+(d)")
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_30", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_31", type="money")
    col_c = field(context, "ca.source_documents.2025_100_r.page_4.field_32", type="money")
    col_d = field(context, "ca.source_documents.2025_100_r.page_4.field_33", type="money")
    if col_a is None and col_b is None and col_c is None and col_d is None:
        return no_value(evidence=[cite_header, cite_col, cite_formula])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_30", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_31", type="money", blank="zero")
    val_c = field(context, "ca.source_documents.2025_100_r.page_4.field_32", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_100_r.page_4.field_33", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[cite_header, cite_col, cite_formula])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_35",
    type="text",
    mode="user_entry",
)
def schedule_r4_line_1_row_3_property_description(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded("Line 1 . Row 3 . Description of property sold.")
    description = fact(
        context,
        "nonbusiness_asset_description.property_3",
        type="text",
        label="Property 3 description",
        description="Description of the third nonbusiness property sold (Schedule R-4, line 1, row 3).",
    )
    if description is None or description == "":
        return no_value(evidence=[cite_header, cite_field])
    return value(description, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_36",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_3_tangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 3. Column 2. Real estate and other tangible assets. Column (A). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_tangible_asset_gain_loss_outside_ca.property_3",
        type="money",
        label="Property 3 tangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets outside California for property 3 (Schedule R-4, line 1, row 3, column (a)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_37",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_3_tangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 3. Column 2. Real estate and other tangible assets. Column (B). Gain (loss) from within California."
    )
    val = fact(
        context,
        "ca_nonbusiness_tangible_asset_gain_loss.property_3",
        type="money",
        label="Property 3 tangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness real estate or other tangible assets within California for property 3 (Schedule R-4, line 1, row 3, column (b)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_38",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_3_intangible_gain_loss_outside_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 3. Column 3. Intangible assets. Column (C). Gain (loss) from outside California."
    )
    val = fact(
        context,
        "nonbusiness_intangible_asset_gain_loss_outside_ca.property_3",
        type="money",
        label="Property 3 intangible asset gain (loss) outside California",
        description="Gain (loss) from the sale of nonbusiness intangible assets outside California for property 3 (Schedule R-4, line 1, row 3, column (c)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_39",
    type="money",
    mode="user_entry",
)
def schedule_r4_line_1_row_3_intangible_gain_loss_within_ca(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_field = embedded(
        "Line 1. Row 3. Column 3. Intangible assets. Column (D). Gain (loss) from within California."
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "For purposes of Schedule R-4, partnerships or LLCs should not allocate nonbusiness income from intangibles.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[cite_header, cite_field, llc_cite])
    val = fact(
        context,
        "ca_nonbusiness_intangible_asset_gain_loss.property_3",
        type="money",
        label="Property 3 intangible asset gain (loss) within California",
        description="Gain (loss) from the sale of nonbusiness intangible assets within California for property 3 (Schedule R-4, line 1, row 3, column (d)).",
    )
    if val is None:
        return no_value(evidence=[cite_header, cite_field])
    return value(val, evidence=[cite_header, cite_field])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_40",
    type="money",
    mode="calculated",
    provides="nonbusiness_asset_gain_loss_total_row_3",
)
def schedule_r4_line_1_row_3_total_gain_loss(context):
    cite_header = embedded("Schedule R-4  Gain (Loss) from the Sale of Nonbusiness Assets")
    cite_col = embedded("(e)")
    cite_formula = embedded("(a)+(b)+(c)+(d)")
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_36", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_37", type="money")
    col_c = field(context, "ca.source_documents.2025_100_r.page_4.field_38", type="money")
    col_d = field(context, "ca.source_documents.2025_100_r.page_4.field_39", type="money")
    if col_a is None and col_b is None and col_c is None and col_d is None:
        return no_value(evidence=[cite_header, cite_col, cite_formula])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_36", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_37", type="money", blank="zero")
    val_c = field(context, "ca.source_documents.2025_100_r.page_4.field_38", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_100_r.page_4.field_39", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[cite_header, cite_col, cite_formula])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_41",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_tangible_asset_gain_loss_outside_ca",
)
def total_nonbusiness_tangible_asset_gain_loss_outside_ca_schedule_r4(context):
    row_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_24", type="money")
    row_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_30", type="money")
    row_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_36", type="money")
    citation = embedded("2 Total gain (loss)")
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[citation])
    val_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_24", type="money", blank="zero")
    val_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_30", type="money", blank="zero")
    val_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_36", type="money", blank="zero")
    return value(val_1 + val_2 + val_3, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_42",
    type="money",
    mode="calculated",
    provides="total_ca_nonbusiness_tangible_asset_gain_loss",
)
def total_ca_nonbusiness_tangible_asset_gain_loss_schedule_r4(context):
    row_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_25", type="money")
    row_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_31", type="money")
    row_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_37", type="money")
    citation = embedded("2 Total gain (loss)")
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[citation])
    val_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_25", type="money", blank="zero")
    val_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_31", type="money", blank="zero")
    val_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_37", type="money", blank="zero")
    return value(val_1 + val_2 + val_3, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_43",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_intangible_asset_gain_loss_outside_ca",
)
def total_nonbusiness_intangible_asset_gain_loss_outside_ca_schedule_r4(context):
    row_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_26", type="money")
    row_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_32", type="money")
    row_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_38", type="money")
    citation = embedded("2 Total gain (loss)")
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[citation])
    val_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_26", type="money", blank="zero")
    val_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_32", type="money", blank="zero")
    val_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_38", type="money", blank="zero")
    return value(val_1 + val_2 + val_3, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_44",
    type="money",
    mode="calculated",
    provides="total_ca_nonbusiness_intangible_asset_gain_loss",
)
def total_ca_nonbusiness_intangible_asset_gain_loss_schedule_r4(context):
    row_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_27", type="money")
    row_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_33", type="money")
    row_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_39", type="money")
    citation = embedded("2 Total gain (loss)")
    if row_1 is None and row_2 is None and row_3 is None:
        return no_value(evidence=[citation])
    val_1 = field(context, "ca.source_documents.2025_100_r.page_4.field_27", type="money", blank="zero")
    val_2 = field(context, "ca.source_documents.2025_100_r.page_4.field_33", type="money", blank="zero")
    val_3 = field(context, "ca.source_documents.2025_100_r.page_4.field_39", type="money", blank="zero")
    return value(val_1 + val_2 + val_3, evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_45",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_asset_gain_loss",
)
def total_nonbusiness_asset_gain_loss_line_2_schedule_r4(context):
    col_a = field(context, "ca.source_documents.2025_100_r.page_4.field_41", type="money")
    col_b = field(context, "ca.source_documents.2025_100_r.page_4.field_42", type="money")
    col_c = field(context, "ca.source_documents.2025_100_r.page_4.field_43", type="money")
    col_d = field(context, "ca.source_documents.2025_100_r.page_4.field_44", type="money")
    citation = embedded("(a)+(b)+(c)+(d)")
    if col_a is None and col_b is None and col_c is None and col_d is None:
        return no_value(evidence=[citation])
    val_a = field(context, "ca.source_documents.2025_100_r.page_4.field_41", type="money", blank="zero")
    val_b = field(context, "ca.source_documents.2025_100_r.page_4.field_42", type="money", blank="zero")
    val_c = field(context, "ca.source_documents.2025_100_r.page_4.field_43", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_100_r.page_4.field_44", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[citation])

@field_rule(target="ca.source_documents.2025_100_r.page_4.field_46", type="text", mode="user_entry")
def schedule_r2_line_5a_reasonable_approximation_description(context):
    cite_question = embedded(
        "5a Did the taxpayer use reasonable approximation to assign sales under Schedule R-1, Part A, line 1c (i)-(iv)?"
    )
    cite_line = embedded("Line 5a.  If “Yes,” provide a brief description.")
    line_5a_yes = field(context, "ca.source_documents.2025_100_r.page_4.field_52", type="choice")
    if line_5a_yes != "yes":
        return no_value(evidence=[cite_question, cite_line])
    val = fact(
        context,
        "reasonable_approximation_sales_assignment_description",
        type="text",
        label="Brief description of reasonable approximation method used to assign sales",
        description="Provide a brief description of the reasonable approximation method used to assign sales under Schedule R-1, Part A, line 1c(i)-(iv).",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line])
    return value(val, evidence=[cite_question, cite_line])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_47", type="text", mode="user_entry")
def schedule_r2_line_5b_reasonable_approximation_method_change_description(context):
    cite_question = embedded(
        "b Did the taxpayer change reasonable approximation method to assign sales from the last tax return filed?"
    )
    cite_line = embedded("Line 5b.  If “Yes,” provide a brief description of the new method.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0011",
        "Corporations that changed the way the following items were treated in prior year tax returns, must disclose the nature\n\nand extent of these changes on Schedule R-2, lines 5b and 7.",
    )
    line_5b_yes = field(context, "ca.source_documents.2025_100_r.page_4.field_54", type="choice")
    if line_5b_yes != "yes":
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    val = fact(
        context,
        "reasonable_approximation_method_change_description",
        type="text",
        label="Brief description of the new reasonable approximation method",
        description="Provide a brief description of the new reasonable approximation method used to assign sales from the last tax return filed.",
    )
    if val is None:
        return no_value(evidence=[cite_question, cite_line, cite_instr])
    return value(val, evidence=[cite_question, cite_line, cite_instr])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_48", type="choice", mode="choice")
def schedule_r2_line_3_us_gov_sales_included_yes(context):
    cite_question = embedded(
        "Line 3. Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California where the purchaser is the U.S. Government?"
    )
    cite_options = embedded("the purchaser is the U.S. Government? □ Yes □ No If “No,” explain.")
    selection = choice(
        context,
        "sales_shipped_to_us_gov_included",
        label="Include all sales shipped from California to the U.S. Government?",
        description="Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California where the purchaser is the U.S. Government?",
        options={"yes": "Yes", "no": "No"},
    )
    if selection == "yes":
        return value("yes", evidence=[cite_question, cite_options])
    return no_value(evidence=[cite_question, cite_options])


@field_rule(target="ca.source_documents.2025_100_r.page_4.field_49", type="choice", mode="choice")
def schedule_r2_line_3_us_gov_sales_included_no(context):
    cite_question = embedded(
        "Line 3. Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California where the purchaser is the U.S. Government?"
    )
    cite_options = embedded("the purchaser is the U.S. Government? □ Yes □ No If “No,” explain.")
    selection = choice(
        context,
        "sales_shipped_to_us_gov_included",
        label="Include all sales shipped from California to the U.S. Government?",
        description="Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California where the purchaser is the U.S. Government?",
        options={"yes": "Yes", "no": "No"},
    )
    if selection == "no":
        return value("no", evidence=[cite_question, cite_options])
    return no_value(evidence=[cite_question, cite_options])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_50",
    type="choice",
    mode="choice",
)
def sales_shipped_to_non_taxable_states_included_yes_schedule_r2(context):
    ans = choice(
        context,
        "sales_shipped_to_non_taxable_states_included",
        label="4 Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California to states in which the taxpayer is not subject to tax?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 4. Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California to states in which the taxpayer is not subject to tax? See General Information G and Specific Instructions."
    )
    if ans == "yes":
        return value("yes", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_51",
    type="choice",
    mode="choice",
)
def sales_shipped_to_non_taxable_states_included_no_schedule_r2(context):
    ans = choice(
        context,
        "sales_shipped_to_non_taxable_states_included",
        label="4 Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California to states in which the taxpayer is not subject to tax?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 4. Does the California sales figure on Schedule R-1 (or a comparable schedule in a combined report) include all sales shipped from California to states in which the taxpayer is not subject to tax? See General Information G and Specific Instructions."
    )
    if ans == "no":
        return value("no", evidence=[citation])
    return no_value(evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_52",
    type="choice",
    mode="choice",
)
def reasonable_approximation_used_yes_schedule_r2(context):
    ans = choice(
        context,
        "reasonable_approximation_used",
        label="5a Did the taxpayer use reasonable approximation to assign sales under Schedule R-1, Part A, line 1c (i)-(iv)?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 5a. Did the taxpayer use reasonable approximation to assign sales under Schedule R-1, Part A, line 1c (i)-(iv)?"
    )
    if ans == "yes":
        return value("yes", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_53",
    type="choice",
    mode="choice",
)
def reasonable_approximation_used_no_schedule_r2(context):
    ans = choice(
        context,
        "reasonable_approximation_used",
        label="5a Did the taxpayer use reasonable approximation to assign sales under Schedule R-1, Part A, line 1c (i)-(iv)?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 5a. Did the taxpayer use reasonable approximation to assign sales under Schedule R-1, Part A, line 1c (i)-(iv)?"
    )
    if ans == "no":
        return value("no", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_54",
    type="choice",
    mode="choice",
)
def reasonable_approximation_method_changed_yes_schedule_r2(context):
    ans = choice(
        context,
        "reasonable_approximation_method_changed",
        label="5b Did the taxpayer change reasonable approximation method to assign sales from the last tax return filed?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 5b. Did the taxpayer change reasonable approximation method to assign sales from the last tax return filed? See Specific Instructions."
    )
    if ans == "yes":
        return value("yes", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_55",
    type="choice",
    mode="choice",
)
def reasonable_approximation_method_changed_no_schedule_r2(context):
    ans = choice(
        context,
        "reasonable_approximation_method_changed",
        label="5b Did the taxpayer change reasonable approximation method to assign sales from the last tax return filed?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 5b. Did the taxpayer change reasonable approximation method to assign sales from the last tax return filed? See Specific Instructions."
    )
    if ans == "no":
        return value("no", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_56",
    type="choice",
    mode="choice",
)
def nonbusiness_and_factor_items_treated_consistently_yes_schedule_r2(context):
    ans = choice(
        context,
        "nonbusiness_and_factor_items_treated_consistently",
        label="6 Are the nonbusiness items reported on Schedule R, Side 1, line 2 through line 8, and the apportionment factor items reported on Schedule R-1 treated consistently on all state tax returns filed by the taxpayer?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 6. Are the nonbusiness items reported on Schedule R, Side 1, line 2 through line 8, and the apportionment factor items reported on Schedule R-1 treated consistently on all state tax returns filed by the taxpayer?"
    )
    if ans == "yes":
        return value("yes", evidence=[citation])
    return no_value(evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_57",
    type="choice",
    mode="choice",
)
def income_apportionment_method_changed_yes_schedule_r2(context):
    ans = choice(
        context,
        "income_apportionment_method_changed",
        label="7 Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year tax returns? See General Information I.",
        options={"no": "No", "yes": "Yes"},
    )
    citation_1 = embedded(
        "7Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year"
    )
    citation_2 = embedded(
        "Line 7. Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year tax returns?\u2002See General Information I."
    )
    if ans == "yes":
        return value("yes", evidence=[citation_1, citation_2])
    return no_value(evidence=[citation_1, citation_2])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_58",
    type="choice",
    mode="choice",
)
def sales_shipped_to_ca_destinations_included_yes_schedule_r2(context):
    ans = choice(
        context,
        "sales_shipped_to_ca_destinations_included",
        label="8 Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?",
        options={"no": "No", "yes": "Yes"},
    )
    citation_1 = embedded(
        "Line 8. Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?"
    )
    citation_2 = embedded(
        "8Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?"
    )
    if ans == "yes":
        return value("yes", evidence=[citation_1, citation_2])
    return no_value(evidence=[citation_1, citation_2])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_59",
    type="choice",
    mode="choice",
)
def sales_delivered_outside_ca_ultimate_destination_ca_included_yes_schedule_r2(context):
    ans = choice(
        context,
        "sales_delivered_outside_ca_ultimate_destination_ca_included",
        label="9 Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales delivered to customers outside California which have an ultimate destination in California?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 9. Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales delivered to customers outside California which have an ultimate destination in California?"
    )
    if ans == "yes":
        return value("yes", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_60",
    type="choice",
    mode="choice",
)
def nonbusiness_and_factor_items_treated_consistently_no_schedule_r2(context):
    ans = choice(
        context,
        "nonbusiness_and_factor_items_treated_consistently",
        label="6 Are the nonbusiness items reported on Schedule R, Side 1, line 2 through line 8, and the apportionment factor items reported on Schedule R-1 treated consistently on all state tax returns filed by the taxpayer?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 6. Are the nonbusiness items reported on Schedule R, Side 1, line 2 through line 8, and the apportionment factor items reported on Schedule R-1 treated consistently on all state tax returns filed by the taxpayer?"
    )
    if ans == "no":
        return value("no", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_61",
    type="choice",
    mode="choice",
)
def income_apportionment_method_changed_no_schedule_r2(context):
    ans = choice(
        context,
        "income_apportionment_method_changed",
        label="7 Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year tax returns? See General Information I.",
        options={"no": "No", "yes": "Yes"},
    )
    citation_1 = embedded(
        "7Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year"
    )
    citation_2 = embedded(
        "Line 7. Has this corporation or any member of its combined unitary group changed the way income is apportioned or allocated to California from prior year tax returns?\u2002See General Information I."
    )
    if ans == "no":
        return value("no", evidence=[citation_1, citation_2])
    return no_value(evidence=[citation_1, citation_2])

@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_62",
    type="choice",
    mode="choice",
)
def sales_shipped_to_ca_destinations_included_no_schedule_r2(context):
    ans = choice(
        context,
        "sales_shipped_to_ca_destinations_included",
        label="8 Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?",
        options={"no": "No", "yes": "Yes"},
    )
    citation_1 = embedded(
        "Line 8. Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?"
    )
    citation_2 = embedded(
        "8Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales shipped to California destinations?"
    )
    if ans == "no":
        return value("no", evidence=[citation_1, citation_2])
    return no_value(evidence=[citation_1, citation_2])


@field_rule(
    target="ca.source_documents.2025_100_r.page_4.field_63",
    type="choice",
    mode="choice",
)
def sales_delivered_outside_ca_ultimate_destination_ca_included_no_schedule_r2(context):
    ans = choice(
        context,
        "sales_delivered_outside_ca_ultimate_destination_ca_included",
        label="9 Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales delivered to customers outside California which have an ultimate destination in California?",
        options={"no": "No", "yes": "Yes"},
    )
    citation = embedded(
        "Line 9. Does the California sales figure on Schedule R-1 (or comparable schedule in a combined report) include all sales delivered to customers outside California which have an ultimate destination in California?"
    )
    if ans == "no":
        return value("no", evidence=[citation])
    return no_value(evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r_page_5_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name as shown on your California tax return.",
    )
    form_source = embedded("Name as shown on your California tax return.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "Name(s) as shown on your California tax return – Enter the individual or business name in this ﬁeld.",
    )
    if entity_name is None or entity_name == "":
        return no_value(evidence=[form_source, instr_source])
    return value(entity_name, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r_page_5_entity_id(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number, if assigned.",
    )
    form_source = embedded("SSN, ITIN, FEIN, CA corp no., or CA SOS file no.")
    instr_source = instruction(
        "ca.source_documents.2025_100r_instructions.section_0019",
        "For a business enter the corporation number. If the business does not have a corporation\nnumber, then enter the California Secretary of State (SOS) ﬁle number or federal employer idenﬁcation number\n(FEIN).",
    )
    if sos_file_number is not None and sos_file_number != "":
        return value(sos_file_number, evidence=[form_source, instr_source])
    fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Federal employer identification number (FEIN).",
    )
    if fein is not None and fein != "":
        return value(fein, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_3",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_1_total_interest_expense_deducted(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded("1 Total interest expense deducted")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = line_2 is not None and line_2 != dollars(0)
    has_line_3 = line_3 is not None and line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    val = fact(
        context,
        "total_interest_expense_deducted",
        type="money",
        label="Total interest expense deducted",
        description="Total interest expense deducted (Schedule R-5, line 1).",
    )
    if val is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(val, evidence=[header_cite, line_cite])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_4",
    type="money",
    mode="copied",
)
def schedule_r5_line_2_waters_edge_foreign_investment_interest_offset(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded("2 Water’s-edge foreign investment interest offset from Side 1, line 1b")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    line_1b = field(context, "ca.source_documents.2025_100_r.page_1.field_6", type="money")
    if line_1b is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(line_1b, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_5",
    type="money",
    mode="calculated",
    provides="interest_expense_less_waters_edge_offset",
)
def schedule_r5_line_3_balance(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded("3 Balance. Subtract line 2 from line 1")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    line_1_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_3", type="money")
    line_2_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_4", type="money")
    if line_1_raw is None and line_2_raw is None:
        return no_value(evidence=[header_cite, line_cite])
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_3", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_100_r.page_5.field_4", type="money", blank="zero")
    return value(line_1 - line_2, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_6",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_4_total_interest_income(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded(
        "Line 4. Total interest income (Form 100 or Form 100W, Side 1, line 4 and Schedule F, line 5a and line 5b; or Form 100S, Side 1, line 3 and interest income included on Schedule F, line 5 or Schedule K, line 4)."
    )
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    val = fact(
        context,
        "total_interest_income",
        type="money",
        label="Total interest income",
        description="Total interest income (Form 100 or Form 100W, Side 1, line 4 and Schedule F, line 5a and line 5b; or Form 100S, Side 1, line 3 and interest income included on Schedule F, line 5 or Schedule K, line 4).",
    )
    if val is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(val, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_7",
    type="money",
    mode="copied",
)
def schedule_r5_line_5_nonbusiness_interest_income(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded("5 Nonbusiness interest income from Side 1, line 3")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    if side_1_line_3 is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(side_1_line_3, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_8",
    type="money",
    mode="calculated",
    provides="business_interest_income",
)
def schedule_r5_line_6_business_interest_income(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded("6 Business interest income. Subtract line 5 from line 4")
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    line_4_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_6", type="money")
    line_5_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_7", type="money")
    if line_4_raw is None and line_5_raw is None:
        return no_value(evidence=[header_cite, line_cite])
    line_4 = field(context, "ca.source_documents.2025_100_r.page_5.field_6", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_100_r.page_5.field_7", type="money", blank="zero")
    return value(line_4 - line_5, evidence=[header_cite, line_cite])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_9",
    type="money",
    mode="calculated",
    provides="excess_interest_expense_over_business_interest_income",
)
def schedule_r5_line_7_excess_interest_expense(context):
    header_cite = embedded(
        "Schedule R-5   Computation of Interest Offset. Complete only if there are entries on line 2 and/or line 3 of Schedule R and if Schedule R-1 is\nrequired. See General Information J. (California domiciliary only)"
    )
    line_cite = embedded(
        "7 Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3,\nenter -0- here and on Side 1, line 16, and do not complete the rest of this schedule"
    )
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0012",
        "If no dividend or interest income is classiﬁed as nonbusiness income on Schedule R, line 2 and line 3, it is not\nnecessary to complete Schedule R-5.",
    )
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    is_ca_domiciliary = fact(
        context,
        "commercial_domicile_in_california",
        type="boolean",
        label="Commercial domicile in California",
        description="Is the taxpayer's commercial domicile in California?",
    )
    if not is_ca_domiciliary:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    side_1_line_2 = field(context, "ca.source_documents.2025_100_r.page_1.field_8", type="money")
    side_1_line_3 = field(context, "ca.source_documents.2025_100_r.page_1.field_9", type="money")
    has_line_2 = side_1_line_2 is not None and side_1_line_2 != dollars(0)
    has_line_3 = side_1_line_3 is not None and side_1_line_3 != dollars(0)
    if not has_line_2 and not has_line_3:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    line_3_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_5", type="money")
    line_6_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_8", type="money")
    if line_3_raw is None and line_6_raw is None:
        return no_value(evidence=[header_cite, line_cite])
    line_3 = field(context, "ca.source_documents.2025_100_r.page_5.field_5", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_100_r.page_5.field_8", type="money", blank="zero")
    if line_6 > line_3:
        return value(dollars(0), evidence=[header_cite, line_cite])
    return value(line_3 - line_6, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_10",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_8_total_dividend_income(context):
    line_7_cite = embedded(
        "7 Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3,\nenter -0- here and on Side 1, line 16, and do not complete the rest of this schedule"
    )
    line_cite = embedded("8 Total dividend income.")
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[line_7_cite, line_cite])
    val = fact(
        context,
        "total_dividend_income",
        type="money",
        label="Total dividend income",
        description="Total dividend income (Schedule R-5, line 8).",
    )
    if val is None:
        return no_value(evidence=[line_7_cite, line_cite])
    return value(val, evidence=[line_7_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_11",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_9_deducted_dividends(context):
    line_7_cite = embedded(
        "7 Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3,\nenter -0- here and on Side 1, line 16, and do not complete the rest of this schedule"
    )
    line_cite = embedded(
        "Line 9. Deducted dividends from Form 100, Side 2, lines 10 and 11; Form 100W, Side 2, lines 10 and 11a/b; or Form 100S, Side 2, lines 9 and 10."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[line_7_cite, line_cite])
    val = fact(
        context,
        "deducted_dividends",
        type="money",
        label="Deducted dividends",
        description="Deducted dividends from Form 100, Side 2, lines 10 and 11; Form 100W, Side 2, lines 10 and 11a/b; or Form 100S, Side 2, lines 9 and 10 (Schedule R-5, line 9).",
    )
    if val is None:
        return no_value(evidence=[line_7_cite, line_cite])
    return value(val, evidence=[line_7_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_12",
    type="money",
    mode="calculated",
    provides="net_dividend_income",
)
def schedule_r5_line_10_net_dividend_income(context):
    line_7_cite = embedded(
        "7 Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3,\nenter -0- here and on Side 1, line 16, and do not complete the rest of this schedule"
    )
    line_cite = embedded("10 Net dividend income. Subtract line 9 from line 8")
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[line_7_cite, line_cite])
    line_8_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_10", type="money")
    line_9_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_11", type="money")
    if line_8_raw is None and line_9_raw is None:
        return no_value(evidence=[line_7_cite, line_cite])
    line_8 = field(context, "ca.source_documents.2025_100_r.page_5.field_10", type="money", blank="zero")
    line_9 = field(context, "ca.source_documents.2025_100_r.page_5.field_11", type="money", blank="zero")
    return value(line_8 - line_9, evidence=[line_7_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_13",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_11_business_dividend_income(context):
    line_7_cite = embedded(
        "7 Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3,\nenter -0- here and on Side 1, line 16, and do not complete the rest of this schedule"
    )
    line_cite = embedded("11 Business dividend income")
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[line_7_cite, line_cite])
    val = fact(
        context,
        "business_dividend_income",
        type="money",
        label="Business dividend income",
        description="Business dividend income (Schedule R-5, line 11).",
    )
    if val is None:
        return no_value(evidence=[line_7_cite, line_cite])
    return value(val, evidence=[line_7_cite, line_cite])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_14",
    type="money",
    mode="user_entry",
)
def schedule_r5_line_12_deducted_dividends_attributable_to_business(context):
    cite_form = embedded(
        "Line 12. Deducted dividends from Form 100, Side 2, lines 10 and 11; Form 100W, Side 2, lines 10 and 11a/b; or Form 100S, Side 2, lines 9 and 10, attributable to business dividend income."
    )
    cite_gate = embedded(
        "Line 7. Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3, enter 0 here and on Side 1, line 16, and do not complete the rest of this schedule."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[cite_form, cite_gate])
    val = fact(
        context,
        "deducted_dividends_attributable_to_business",
        type="money",
        label="Deducted dividends attributable to business dividend income",
        description="Deducted dividends from Form 100, Side 2, lines 10 and 11; Form 100W, Side 2, lines 10 and 11a/b; or Form 100S, Side 2, lines 9 and 10, attributable to business dividend income.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(val, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_15",
    type="money",
    mode="calculated",
    provides="net_business_dividend_income",
)
def schedule_r5_line_13_net_business_dividend_income(context):
    cite_form = embedded("Line 13. Net business dividend income. Subtract line 12 from line 11.")
    cite_gate = embedded(
        "Line 7. Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3, enter 0 here and on Side 1, line 16, and do not complete the rest of this schedule."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[cite_form, cite_gate])
    line_11 = field(context, "ca.source_documents.2025_100_r.page_5.field_13", type="money")
    line_12 = field(context, "ca.source_documents.2025_100_r.page_5.field_14", type="money")
    if line_11 is None and line_12 is None:
        return no_value(evidence=[cite_form, cite_gate])
    val_11 = field(context, "ca.source_documents.2025_100_r.page_5.field_13", type="money", blank="zero")
    val_12 = field(context, "ca.source_documents.2025_100_r.page_5.field_14", type="money", blank="zero")
    return value(val_11 - val_12, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_16",
    type="money",
    mode="calculated",
    provides="net_nonbusiness_dividend_income",
)
def schedule_r5_line_14_net_nonbusiness_dividend_income(context):
    cite_form = embedded("Line 14. Net nonbusiness dividend income. Subtract line 13 from line 10.")
    cite_gate = embedded(
        "Line 7. Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3, enter 0 here and on Side 1, line 16, and do not complete the rest of this schedule."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[cite_form, cite_gate])
    line_10 = field(context, "ca.source_documents.2025_100_r.page_5.field_12", type="money")
    line_13 = field(context, "ca.source_documents.2025_100_r.page_5.field_15", type="money")
    if line_10 is None and line_13 is None:
        return no_value(evidence=[cite_form, cite_gate])
    val_10 = field(context, "ca.source_documents.2025_100_r.page_5.field_12", type="money", blank="zero")
    val_13 = field(context, "ca.source_documents.2025_100_r.page_5.field_15", type="money", blank="zero")
    return value(val_10 - val_13, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_17",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_interest_and_dividend_income",
)
def schedule_r5_line_15_total_nonbusiness_interest_and_dividend_income(context):
    cite_form = embedded(
        "Line 15. Total nonbusiness interest and dividend income. Add line 5 and line 14."
    )
    cite_gate = embedded(
        "Line 7. Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3, enter 0 here and on Side 1, line 16, and do not complete the rest of this schedule."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[cite_form, cite_gate])
    line_5 = field(context, "ca.source_documents.2025_100_r.page_5.field_7", type="money")
    line_14 = field(context, "ca.source_documents.2025_100_r.page_5.field_16", type="money")
    if line_5 is None and line_14 is None:
        return no_value(evidence=[cite_form, cite_gate])
    val_5 = field(context, "ca.source_documents.2025_100_r.page_5.field_7", type="money", blank="zero")
    val_14 = field(context, "ca.source_documents.2025_100_r.page_5.field_16", type="money", blank="zero")
    return value(val_5 + val_14, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_18",
    type="money",
    mode="calculated",
    provides="interest_offset_schedule_r5",
)
def schedule_r5_line_16_interest_offset(context):
    cite_form = embedded(
        "Line 16. Enter the lesser of line 7 or line 15. Enter here and on Side 1, line 16."
    )
    cite_gate = embedded(
        "Line 7. Excess interest expense over business interest income. Subtract line 6 from line 3. If line 6 exceeds line 3, enter 0 here and on Side 1, line 16, and do not complete the rest of this schedule."
    )
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_9", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[cite_form, cite_gate])
    line_15 = field(context, "ca.source_documents.2025_100_r.page_5.field_17", type="money")
    if line_15 is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(min(line_7, line_15), evidence=[cite_form, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_19",
    type="money",
    mode="user_entry",
)
def schedule_r6_line_1_total_contributions_paid(context):
    header_cite = embedded("Schedule R-6 Contributions Adjustment. See General Information N.")
    line_cite = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[header_cite, line_cite, llc_cite])
    val = fact(
        context,
        "total_contributions_paid",
        type="money",
        label="Total contributions paid (current year and carryover amount)",
        description="Total charitable contributions paid in the current year plus carryover amount (Schedule R-6, line 1).",
    )
    if val is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(val, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_20",
    type="money",
    mode="copied",
)
def schedule_r6_line_2_net_income_after_state_adjustments(context):
    header_cite = embedded("Schedule R-6 Contributions Adjustment. See General Information N.")
    line_cite = embedded("Line 2. Net income (loss) after state adjustments from Side 1, line 1c.")
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[header_cite, line_cite])
    side_1_line_1c = field(context, "ca.source_documents.2025_100_r.page_1.field_7", type="money")
    if side_1_line_1c is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(side_1_line_1c, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_21",
    type="money",
    mode="user_entry",
)
def schedule_r6_line_3_deductible_dividends_and_other_adjustments(context):
    header_cite = embedded("Schedule R-6 Contributions Adjustment. See General Information N.")
    line_cite = embedded(
        "Line 3. Portion of dividends deductible under R&TC Sections 24410 and 24411 from Form 100, Side 2, line 11; Form 100W, lines 11a/b; or Form 100S, lines 9 and 10), and other adjustments. See General Information N."
    )
    instr_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "For purposes of the charitable contribution limitation, net income is to be computed without regard to deductions for\nitems included in Art. 2, Ch. 7, of the Corporation Tax Law (other than organizational expenses). Such adjustments\nshould be included on Schedule R-6, line 3.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    val = fact(
        context,
        "deductible_dividends_under_rtc_24410_24411",
        type="money",
        label="Deductible dividends under R&TC Sections 24410 and 24411 and other adjustments",
        description="Portion of dividends deductible under R&TC Sections 24410 and 24411 (from Form 100, Side 2, line 11; Form 100W, lines 11a/b; or Form 100S, lines 9 and 10) and other adjustments per General Information N (Schedule R-6, line 3).",
    )
    if val is None:
        return no_value(evidence=[header_cite, line_cite, instr_cite])
    return value(val, evidence=[header_cite, line_cite, instr_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_22",
    type="money",
    mode="user_entry",
)
def schedule_r6_line_4_contributions_deducted(context):
    header_cite = embedded("Schedule R-6 Contributions Adjustment. See General Information N.")
    line_cite = embedded("Line 4. Contributions deducted on Form 100, Form 100W, or Form 100S.")
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[header_cite, line_cite])
    val = fact(
        context,
        "contributions_deducted",
        type="money",
        label="Contributions deducted on Form 100, Form 100W, or Form 100S",
        description="Charitable contributions deducted on Form 100, Form 100W, or Form 100S (Schedule R-6, line 4).",
    )
    if val is None:
        return no_value(evidence=[header_cite, line_cite])
    return value(val, evidence=[header_cite, line_cite])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_23",
    type="money",
    mode="calculated",
    provides="total_net_income_and_contributions_adjustments",
)
def schedule_r6_line_5_total_net_income_and_contributions_adjustments(context):
    header_cite = embedded("Schedule R-6 Contributions Adjustment. See General Information N.")
    line_cite = embedded("Line 5. Total. Add line 2 through line 4. If zero or less, enter 0.")
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[header_cite, line_cite])
    line_2_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_20", type="money")
    line_3_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_21", type="money")
    line_4_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_22", type="money")
    if line_2_raw is None and line_3_raw is None and line_4_raw is None:
        return no_value(evidence=[header_cite, line_cite])
    line_2 = field(context, "ca.source_documents.2025_100_r.page_5.field_20", type="money", blank="zero")
    line_3 = field(context, "ca.source_documents.2025_100_r.page_5.field_21", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_100_r.page_5.field_22", type="money", blank="zero")
    total = line_2 + line_3 + line_4
    return value(max(total, dollars(0)), evidence=[header_cite, line_cite])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_24",
    type="money",
    mode="calculated",
    provides="ten_percent_of_contributions_base",
)
def schedule_r6_line_6_ten_percent_of_contributions_base(context):
    cite_form = embedded("Line 6. Multiply line 5 by 10% (.10).")
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_5 = field(context, "ca.source_documents.2025_100_r.page_5.field_23", type="money")
    if line_5 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(round_dollars(line_5 * 0.10), evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_25",
    type="money",
    mode="copied",
)
def schedule_r6_line_7_ca_net_income_before_contributions_adjustment(context):
    cite_form = embedded(
        "Line 7. Net income (loss) for state purposes before contributions adjustment from Side 2, line 33."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    val = field(context, "ca.source_documents.2025_100_r.page_2.field_16", type="money")
    if val is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(val, evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_26",
    type="money",
    mode="calculated",
    provides="apportioned_business_dividends_deductible",
)
def schedule_r6_line_8_apportioned_business_dividends_deductible(context):
    cite_form = embedded(
        "Line 8. Business dividends deductible on line 3 multiplied by the average apportionment percentage from Schedule R-1, Part A, line 2 or Part B, line 5."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    part_a_inst = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the apportionment percentage for\nSchedule R-1, Part A, line 2, divide the total sales in column (b) by the total sales in column (a) and multiply the result\nby 100.",
    )
    part_b_inst = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the average apportionment percentage for\nSchedule R-1, Part B, line 5, divide the total percent on line 4 by the number of factors that have amounts in column\n(a).",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_3 = field(context, "ca.source_documents.2025_100_r.page_5.field_21", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    business_dividends = fact(
        context,
        "deductible_business_dividends_schedule_r6_line_3",
        type="money",
        label="Business dividends deductible on Schedule R-6, line 3",
        description="Portion of Schedule R-6, line 3 deductible dividends (R&TC Sections 24410 and 24411) and other adjustments attributable to business income.",
    )
    if business_dividends is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    part_a_col_a = field(context, "ca.source_documents.2025_100_r.page_3.field_17", type="money")
    part_a_col_b = field(context, "ca.source_documents.2025_100_r.page_3.field_18", type="money", blank="zero")
    if part_a_col_a is not None and part_a_col_a > dollars(0):
        rate = max(dollars(0), part_a_col_b) / part_a_col_a
        return value(
            round_dollars(business_dividends * rate),
            evidence=[cite_form, cite_line_1, cite_instr, part_a_inst],
        )
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    prop_b = field(context, "ca.source_documents.2025_100_r.page_3.field_36", type="money", blank="zero")
    pay_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    pay_b = field(context, "ca.source_documents.2025_100_r.page_3.field_40", type="money", blank="zero")
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    sales_b = field(context, "ca.source_documents.2025_100_r.page_3.field_51", type="money", blank="zero")
    factor_ratio_sum = 0
    factor_count = 0
    if prop_a is not None and prop_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    if pay_a is not None and pay_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), pay_b) / pay_a)
        factor_count = factor_count + 1
    if sales_a is not None and sales_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    rate = factor_ratio_sum / factor_count
    return value(
        round_dollars(business_dividends * rate),
        evidence=[cite_form, cite_line_1, cite_instr, part_b_inst],
    )


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_27",
    type="money",
    mode="user_entry",
)
def schedule_r6_line_9_deductible_dividends_attributable_to_ca_nonbusiness_dividends(context):
    cite_form = embedded(
        "Line 9. Amount of line 3 attributable to nonbusiness dividends reported on Side 1, line 19a."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_3 = field(context, "ca.source_documents.2025_100_r.page_5.field_21", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    val = fact(
        context,
        "deductible_dividends_attributable_to_ca_nonbusiness_dividends",
        type="money",
        label="Amount of line 3 attributable to California nonbusiness dividends (Side 1, line 19a)",
        description="Amount of Schedule R-6, line 3 attributable to nonbusiness dividends reported on Schedule R, Side 1, line 19a.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(val, evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_28",
    type="money",
    mode="calculated",
    provides="apportioned_contributions_deducted",
)
def schedule_r6_line_10_apportioned_contributions_deducted(context):
    cite_form = embedded(
        "Line 10. Contributions deducted (from line 4 above) multiplied by the average apportionment percentage from Schedule R-1, Part A, line 2 or Part B, line 5."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    part_a_inst = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the apportionment percentage for\nSchedule R-1, Part A, line 2, divide the total sales in column (b) by the total sales in column (a) and multiply the result\nby 100.",
    )
    part_b_inst = instruction(
        "ca.source_documents.2025_100r_instructions.section_0010",
        "When computing the average apportionment percentage for\nSchedule R-1, Part B, line 5, divide the total percent on line 4 by the number of factors that have amounts in column\n(a).",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_4 = field(context, "ca.source_documents.2025_100_r.page_5.field_22", type="money")
    if line_4 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    part_a_col_a = field(context, "ca.source_documents.2025_100_r.page_3.field_17", type="money")
    part_a_col_b = field(context, "ca.source_documents.2025_100_r.page_3.field_18", type="money", blank="zero")
    if part_a_col_a is not None and part_a_col_a > dollars(0):
        rate = max(dollars(0), part_a_col_b) / part_a_col_a
        return value(
            round_dollars(line_4 * rate),
            evidence=[cite_form, cite_line_1, cite_instr, part_a_inst],
        )
    prop_a = field(context, "ca.source_documents.2025_100_r.page_3.field_35", type="money")
    prop_b = field(context, "ca.source_documents.2025_100_r.page_3.field_36", type="money", blank="zero")
    pay_a = field(context, "ca.source_documents.2025_100_r.page_3.field_39", type="money")
    pay_b = field(context, "ca.source_documents.2025_100_r.page_3.field_40", type="money", blank="zero")
    sales_a = field(context, "ca.source_documents.2025_100_r.page_3.field_50", type="money")
    sales_b = field(context, "ca.source_documents.2025_100_r.page_3.field_51", type="money", blank="zero")
    factor_ratio_sum = 0
    factor_count = 0
    if prop_a is not None and prop_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), prop_b) / prop_a)
        factor_count = factor_count + 1
    if pay_a is not None and pay_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), pay_b) / pay_a)
        factor_count = factor_count + 1
    if sales_a is not None and sales_a > dollars(0):
        factor_ratio_sum = factor_ratio_sum + (max(dollars(0), sales_b) / sales_a)
        factor_count = factor_count + 1
    if factor_count == 0:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    rate = factor_ratio_sum / factor_count
    return value(
        round_dollars(line_4 * rate),
        evidence=[cite_form, cite_line_1, cite_instr, part_b_inst],
    )

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_29",
    type="money",
    mode="calculated",
    provides="total_ca_income_and_contributions_adjustments",
)
def schedule_r6_line_11_total_ca_income_and_contributions_adjustments(context):
    cite_form = embedded("Line 11. Total. Add line 7 through line 10. If zero or less, enter 0.")
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_25", type="money")
    line_8 = field(context, "ca.source_documents.2025_100_r.page_5.field_26", type="money")
    line_9 = field(context, "ca.source_documents.2025_100_r.page_5.field_27", type="money")
    line_10 = field(context, "ca.source_documents.2025_100_r.page_5.field_28", type="money")
    if line_7 is None and line_8 is None and line_9 is None and line_10 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    val_7 = field(context, "ca.source_documents.2025_100_r.page_5.field_25", type="money", blank="zero")
    val_8 = field(context, "ca.source_documents.2025_100_r.page_5.field_26", type="money", blank="zero")
    val_9 = field(context, "ca.source_documents.2025_100_r.page_5.field_27", type="money", blank="zero")
    val_10 = field(context, "ca.source_documents.2025_100_r.page_5.field_28", type="money", blank="zero")
    total = val_7 + val_8 + val_9 + val_10
    return value(max(total, dollars(0)), evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_30",
    type="money",
    mode="calculated",
    provides="ten_percent_of_ca_contributions_base",
)
def schedule_r6_line_12_ten_percent_of_ca_contributions_base(context):
    cite_form = embedded("Line 12. Multiply line 11 by 10% (.10).")
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_11 = field(context, "ca.source_documents.2025_100_r.page_5.field_29", type="money")
    if line_11 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(round_dollars(line_11 * 0.10), evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_31",
    type="money",
    mode="copied",
)
def schedule_r6_line_13_apportioned_contributions_deducted(context):
    cite_form = embedded("Contributions Adjustment. Line 13. Enter the amount shown on line 10.")
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    val = field(context, "ca.source_documents.2025_100_r.page_5.field_28", type="money")
    if val is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(val, evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_32",
    type="money",
    mode="calculated",
    provides="allowable_contributions_equal_or_exceeds_limit",
)
def schedule_r6_line_14a_allowable_contributions_equal_or_exceeds_limit(context):
    cite_form = embedded(
        "Line 14. Amount of contributions allowable: 2 items. 14a. If line 1 equals or exceeds line 6, enter the lesser of line 1 or line 12."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_6 = field(context, "ca.source_documents.2025_100_r.page_5.field_24", type="money")
    if line_6 is None or line_1 < line_6:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_12 = field(context, "ca.source_documents.2025_100_r.page_5.field_30", type="money")
    if line_12 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    return value(min(line_1, line_12), evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_33",
    type="money",
    mode="calculated",
    provides="allowable_contributions_less_than_limit",
)
def schedule_r6_line_14b_allowable_contributions_less_than_limit(context):
    cite_form = embedded(
        "Line 14 b. If line 1 is less than line 6, divide line 11 by line 5. Then multiply line 1 by the result and enter here."
    )
    cite_line_1 = embedded("Line 1. Total contributions paid (current year and carryover amount).")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_6 = field(context, "ca.source_documents.2025_100_r.page_5.field_24", type="money")
    if line_6 is None or line_1 >= line_6:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_5 = field(context, "ca.source_documents.2025_100_r.page_5.field_23", type="money")
    line_11 = field(context, "ca.source_documents.2025_100_r.page_5.field_29", type="money")
    if line_5 is None or line_5 <= dollars(0) or line_11 is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    ratio = line_11 / line_5
    return value(round_dollars(line_1 * ratio), evidence=[cite_form, cite_line_1, cite_instr])

@field_rule(
    target="ca.source_documents.2025_100_r.page_5.field_34",
    type="money",
    mode="calculated",
    provides="contributions_adjustment",
)
def schedule_r6_line_15_contributions_adjustment(context):
    cite_form = embedded(
        "Line 15. Contributions adjustment. Subtract line 14a or line 14b from line 13. Enter here and on Side 2, line 34. If the result is a negative amount, enter in brackets."
    )
    cite_line_1 = embedded("1 Total contributions paid (current year and carryover amount)")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0016",
        "Use Schedule R-6 to compute deductible contributions for state purposes.",
    )
    line_1 = field(context, "ca.source_documents.2025_100_r.page_5.field_19", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_13_raw = field(context, "ca.source_documents.2025_100_r.page_5.field_31", type="money")
    line_14a = field(context, "ca.source_documents.2025_100_r.page_5.field_32", type="money")
    line_14b = field(context, "ca.source_documents.2025_100_r.page_5.field_33", type="money")
    if line_13_raw is None and line_14a is None and line_14b is None:
        return no_value(evidence=[cite_form, cite_line_1, cite_instr])
    line_13 = field(
        context,
        "ca.source_documents.2025_100_r.page_5.field_31",
        type="money",
        blank="zero",
    )
    if line_14a is not None:
        allowable = line_14a
    elif line_14b is not None:
        allowable = line_14b
    else:
        allowable = dollars(0)
    return value(line_13 - allowable, evidence=[cite_form, cite_line_1, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r7_header_key_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Name of corporation filing the single group return (key corporation*)")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_form, cite_instr])
    corp_name = fact(
        context,
        "key_corporation_name",
        type="text",
        label="Name of corporation filing the single group return (key corporation)",
        description="Legal name (as filed with the California SOS) of the key corporation filing the single group return on Schedule R-7.",
    )
    if corp_name is None or corp_name == "":
        return no_value(evidence=[cite_form, cite_instr])
    return value(corp_name, evidence=[cite_form, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r7_header_key_corporation_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("California corporation number")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_form, cite_instr])
    corp_number = fact(
        context,
        "key_corporation_ca_corp_number",
        type="text",
        label="California corporation number (key corporation)",
        description="California corporation number assigned by the California SOS or FTB for the key corporation filing the single group return.",
    )
    if corp_number is None or corp_number == "":
        return no_value(evidence=[cite_form, cite_instr])
    return value(corp_number, evidence=[cite_form, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_3",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_key_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Section A Electing taxpayer corporation (Enter the legal name that is filed with the California SOS. Do not use abbreviations unless the abbreviation is part of the legal name.) Row 1. California key corporation name."
    )
    cite_note = embedded("The first corporation listed should be the “key corporation.”")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_form, cite_note, cite_instr])
    corp_name = fact(
        context,
        "key_corporation_name",
        type="text",
        label="Name of corporation filing the single group return (key corporation)",
        description="Legal name (as filed with the California SOS) of the key corporation filing the single group return on Schedule R-7.",
    )
    if corp_name is None or corp_name == "":
        return no_value(evidence=[cite_form, cite_note, cite_instr])
    return value(corp_name, evidence=[cite_form, cite_note, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_4",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_row = embedded("Row 1. Checkbox A.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    is_registered = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_1",
        type="boolean",
        label="Key corporation (Row 1) incorporated, organized, qualified, or registered in California",
        description="Check box A if the electing key corporation (Part I, Section A, Row 1) is incorporated, organized, qualified, or registered to do business in California.",
    )
    if is_registered is None:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    return value(is_registered, evidence=[cite_box, cite_row, cite_instr])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_5",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_box = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing\nbusiness in California."
    )
    cite_row = embedded("Row 1. Checkbox B.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    has_ca_presence = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_1",
        type="boolean",
        label="Key corporation (Row 1) has CA property, payroll, sales, or source income but is not doing business in CA",
        description="Check box B if the electing key corporation (Part I, Section A, Row 1) has any property, payroll, sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if has_ca_presence is None:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    return value(has_ca_presence, evidence=[cite_box, cite_row, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_6",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_row = embedded("Row 1. Checkbox C.")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    is_new_member = fact(
        context,
        "is_new_electing_member.row_1",
        type="boolean",
        label="Key corporation (Row 1) is a new electing member for this current group",
        description="Check box C if the electing key corporation (Part I, Section A, Row 1) is a new electing member for this current group.",
    )
    if is_new_member is None:
        return no_value(evidence=[cite_box, cite_row, cite_instr])
    return value(is_new_member, evidence=[cite_box, cite_row, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_7",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_key_corp_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_field = embedded("Row 1. California corporation number")
    cite_note = embedded(
        "Enter the California corporation number if one was assigned by the California Secretary of State (SOS) or the Franchise Tax Board (FTB)."
    )
    cite_key = embedded("The first corporation listed should be the “key corporation.”")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_field, cite_note, cite_key, cite_instr])
    corp_number = fact(
        context,
        "key_corporation_ca_corp_number",
        type="text",
        label="California corporation number (key corporation)",
        description="California corporation number assigned by the California SOS or FTB for the key corporation filing the single group return.",
    )
    if corp_number is None or corp_number == "":
        return no_value(evidence=[cite_field, cite_note, cite_key, cite_instr])
    return value(corp_number, evidence=[cite_field, cite_note, cite_key, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_8",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_field = embedded("FEIN")
    cite_key = embedded("The first corporation listed should be the “key corporation.”")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_field, cite_key, cite_instr])
    fein_val = fact(
        context,
        "electing_taxpayer_fein.row_1",
        type="text",
        label="Key corporation (Row 1) FEIN",
        description="Federal Employer Identification Number (FEIN) of the electing key corporation (Part I, Section A, Row 1).",
    )
    if fein_val is None or fein_val == "":
        return no_value(evidence=[cite_field, cite_key, cite_instr])
    return value(fein_val, evidence=[cite_field, cite_key, cite_instr])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_9",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_1_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_field = embedded("Row 1. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_instr = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "As a convenience for taxpayers, a group of unitary corporate taxpayers may elect to ﬁle a single group return. The\nelection applies only to those members of a unitary group which are taxpayers (i.e., are themselves subject to the\nCalifornia income or franchise tax). Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer. (See Cal. Code Regs., tit. 18 section 25106.5-11).",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    electing_group_return = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Electing to file a single group return on Schedule R-7",
        description="Whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not electing_group_return:
        return no_value(evidence=[cite_field, cite_col, cite_instr, cite_tax])
    self_assessed_tax = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_1",
        type="money",
        label="Key corporation (Row 1) total self-assessed tax",
        description="Total self-assessed California tax liability of the electing key corporation (Part I, Section A, Row 1).",
    )
    if self_assessed_tax is None:
        return no_value(evidence=[cite_field, cite_col, cite_instr, cite_tax])
    return value(self_assessed_tax, evidence=[cite_field, cite_col, cite_instr, cite_tax])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_10",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_2",
        type="text",
        label="Electing taxpayer corporation name (row 2)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 2.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_11",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2 . Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_2",
        type="boolean",
        label="Electing member (row 2) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 2 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_12",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2 . Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_2",
        type="boolean",
        label="Electing member (row 2) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 2 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_13",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2 . Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_2",
        type="boolean",
        label="Electing member (row 2) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 2 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_14",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2 . California\n corporation number\n (if one is assigned). Enter 12 digits.")
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_2",
        type="text",
        label="Electing member (row 2) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 2.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_15",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2 . F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_2",
        type="text",
        label="Electing member (row 2) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 2.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_16",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_2_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 2. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_2",
        type="money",
        label="Electing member (row 2) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 2.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_17",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_3",
        type="text",
        label="Electing taxpayer corporation name (row 3)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 3.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_18",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 3 . Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_3",
        type="boolean",
        label="Electing member (row 3) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 3 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_19",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 3. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_3",
        type="boolean",
        label="Electing member (row 3) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 3 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_20",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 3. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_3",
        type="boolean",
        label="Electing member (row 3) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 3 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_21",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 3. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_3",
        type="text",
        label="Electing member (row 3) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 3.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_22",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 3. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_3",
        type="text",
        label="Electing member (row 3) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 3.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_23",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_3_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 3. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_3",
        type="money",
        label="Electing member (row 3) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 3.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_24",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_4",
        type="text",
        label="Electing taxpayer corporation name (row 4)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 4.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_25",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 4. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_4",
        type="boolean",
        label="Electing member (row 4) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 4 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_26",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 4. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_4",
        type="boolean",
        label="Electing member (row 4) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 4 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_27",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 4. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_4",
        type="boolean",
        label="Electing member (row 4) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 4 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_28",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 4. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_4",
        type="text",
        label="Electing member (row 4) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 4.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_29",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 4. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_4",
        type="text",
        label="Electing member (row 4) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 4.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_30",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_4_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 4. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_4",
        type="money",
        label="Electing member (row 4) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 4.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_31",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_5",
        type="text",
        label="Electing taxpayer corporation name (row 5)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 5.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_32",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 5. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_5",
        type="boolean",
        label="Electing member (row 5) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 5 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_33",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 5. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_5",
        type="boolean",
        label="Electing member (row 5) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 5 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_34",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 5. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_5",
        type="boolean",
        label="Electing member (row 5) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 5 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_35",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 5. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_5",
        type="text",
        label="Electing member (row 5) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 5.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_36",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 5. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_5",
        type="text",
        label="Electing member (row 5) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 5.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_37",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_5_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 5. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_5",
        type="money",
        label="Electing member (row 5) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 5.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_38",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_6",
        type="text",
        label="Electing taxpayer corporation name (row 6)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 6.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_39",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 6. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_6",
        type="boolean",
        label="Electing member (row 6) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 6 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_40",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 6. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_6",
        type="boolean",
        label="Electing member (row 6) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 6 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_41",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 6. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_6",
        type="boolean",
        label="Electing member (row 6) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 6 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_42",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 6. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_6",
        type="text",
        label="Electing member (row 6) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 6.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_43",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 6. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_6",
        type="text",
        label="Electing member (row 6) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 6.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_44",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_6_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 6. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_6",
        type="money",
        label="Electing member (row 6) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 6.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_45",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_7",
        type="text",
        label="Electing taxpayer corporation name (row 7)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 7.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_46",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 7. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_7",
        type="boolean",
        label="Electing member (row 7) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 7 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_47",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 7. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_7",
        type="boolean",
        label="Electing member (row 7) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 7 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_48",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 7. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_7",
        type="boolean",
        label="Electing member (row 7) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 7 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_49",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 7. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_7",
        type="text",
        label="Electing member (row 7) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 7.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_50",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 7. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_7",
        type="text",
        label="Electing member (row 7) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 7.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_51",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_7_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 7. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_7",
        type="money",
        label="Electing member (row 7) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 7.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_52",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_8",
        type="text",
        label="Electing taxpayer corporation name (row 8)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 8.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_53",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 8. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_8",
        type="boolean",
        label="Electing member (row 8) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 8 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_54",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 8. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_8",
        type="boolean",
        label="Electing member (row 8) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 8 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_55",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 8. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_8",
        type="boolean",
        label="Electing member (row 8) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 8 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_56",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 8. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_8",
        type="text",
        label="Electing member (row 8) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 8.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_57",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 8. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_8",
        type="text",
        label="Electing member (row 8) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 8.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_58",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_8_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 8. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_8",
        type="money",
        label="Electing member (row 8) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 8.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_59",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_9",
        type="text",
        label="Electing taxpayer corporation name (row 9)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 9.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_60",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 9. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_9",
        type="boolean",
        label="Electing member (row 9) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 9 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_61",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 9. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_9",
        type="boolean",
        label="Electing member (row 9) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 9 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_62",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 9. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_9",
        type="boolean",
        label="Electing member (row 9) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 9 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_63",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 9. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_9",
        type="text",
        label="Electing member (row 9) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 9.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_64",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 9. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_9",
        type="text",
        label="Electing member (row 9) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 9.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_65",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_9_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 9. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_9",
        type="money",
        label="Electing member (row 9) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 9.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_66",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 10. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_10",
        type="money",
        label="Electing member (row 10) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 10.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_67",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 10. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_10",
        type="text",
        label="Electing member (row 10) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 10.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_68",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 10. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_10",
        type="text",
        label="Electing member (row 10) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 10.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_69",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 10. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_10",
        type="boolean",
        label="Electing member (row 10) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 10 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_70",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 10. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_10",
        type="boolean",
        label="Electing member (row 10) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 10 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_71",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 10. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_10",
        type="boolean",
        label="Electing member (row 10) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 10 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_72",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_10_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_10",
        type="text",
        label="Electing taxpayer corporation name (row 10)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 10.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_73",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_11",
        type="text",
        label="Electing taxpayer corporation name (row 11)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 11.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_74",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 11. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_11",
        type="boolean",
        label="Electing member (row 11) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 11 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_75",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 11. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_11",
        type="boolean",
        label="Electing member (row 11) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 11 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_76",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 11. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_11",
        type="boolean",
        label="Electing member (row 11) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 11 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_77",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 11. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_11",
        type="text",
        label="Electing member (row 11) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 11.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_78",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 11. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_11",
        type="text",
        label="Electing member (row 11) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 11.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_79",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_11_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 11. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_11",
        type="money",
        label="Electing member (row 11) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 11.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_80",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_12",
        type="text",
        label="Electing taxpayer corporation name (row 12)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 12.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_81",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 12. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_12",
        type="boolean",
        label="Electing member (row 12) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 12 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_82",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 12. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_12",
        type="boolean",
        label="Electing member (row 12) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 12 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_83",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 12. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_12",
        type="boolean",
        label="Electing member (row 12) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 12 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_84",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 12. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_12",
        type="text",
        label="Electing member (row 12) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 12.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_85",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 12. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_12",
        type="text",
        label="Electing member (row 12) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 12.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_86",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_12_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 12. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_12",
        type="money",
        label="Electing member (row 12) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 12.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_87",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 13. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_13",
        type="money",
        label="Electing member (row 13) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 13.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_88",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 13. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_13",
        type="text",
        label="Electing member (row 13) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 13.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_89",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 13. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_13",
        type="text",
        label="Electing member (row 13) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 13.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_90",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 13. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_13",
        type="boolean",
        label="Electing member (row 13) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 13 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_91",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 13. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_13",
        type="boolean",
        label="Electing member (row 13) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 13 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_92",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 13. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_13",
        type="boolean",
        label="Electing member (row 13) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 13 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_93",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_13_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_13",
        type="text",
        label="Electing taxpayer corporation name (row 13)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 13.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_94",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_14",
        type="text",
        label="Electing taxpayer corporation name (row 14)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 14.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_95",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 14. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_14",
        type="boolean",
        label="Electing member (row 14) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 14 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_96",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 14. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_14",
        type="boolean",
        label="Electing member (row 14) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 14 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_97",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 14. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_14",
        type="boolean",
        label="Electing member (row 14) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 14 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_98",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 14. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_14",
        type="text",
        label="Electing member (row 14) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 14.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_99",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 14. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_14",
        type="text",
        label="Electing member (row 14) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 14.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_100",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_14_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 14. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_14",
        type="money",
        label="Electing member (row 14) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 14.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_101",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 15. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_15",
        type="money",
        label="Electing member (row 15) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 15.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_102",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 15. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_15",
        type="text",
        label="Electing member (row 15) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 15.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_103",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 15. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_15",
        type="text",
        label="Electing member (row 15) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 15.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_104",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 15. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_15",
        type="boolean",
        label="Electing member (row 15) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 15 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_105",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 15. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_15",
        type="boolean",
        label="Electing member (row 15) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 15 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_106",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 15. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_15",
        type="boolean",
        label="Electing member (row 15) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 15 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_107",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_15_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_15",
        type="text",
        label="Electing taxpayer corporation name (row 15)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 15.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_108",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_16",
        type="text",
        label="Electing taxpayer corporation name (row 16)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 16.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_109",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 16. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_16",
        type="boolean",
        label="Electing member (row 16) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 16 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_110",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 16. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_16",
        type="boolean",
        label="Electing member (row 16) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 16 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_111",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 16. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_16",
        type="boolean",
        label="Electing member (row 16) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 16 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_112",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 16. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_16",
        type="text",
        label="Electing member (row 16) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 16.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_113",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 16. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_16",
        type="text",
        label="Electing member (row 16) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 16.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_114",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_16_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 16. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_16",
        type="money",
        label="Electing member (row 16) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 16.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_115",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_17",
        type="text",
        label="Electing taxpayer corporation name (row 17)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 17.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_116",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 17. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_17",
        type="boolean",
        label="Electing member (row 17) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 17 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_117",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 17. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_17",
        type="boolean",
        label="Electing member (row 17) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 17 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_118",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 17. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_17",
        type="boolean",
        label="Electing member (row 17) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 17 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_119",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 17. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_17",
        type="text",
        label="Electing member (row 17) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 17.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_120",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 17. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_17",
        type="text",
        label="Electing member (row 17) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 17.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_121",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_17_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 17. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_17",
        type="money",
        label="Electing member (row 17) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 17.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_122",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_18",
        type="text",
        label="Electing taxpayer corporation name (row 18)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 18.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_123",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 18. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_18",
        type="boolean",
        label="Electing member (row 18) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 18 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_124",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 18. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_18",
        type="boolean",
        label="Electing member (row 18) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 18 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_125",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 18. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_18",
        type="boolean",
        label="Electing member (row 18) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 18 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_126",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 18. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_18",
        type="text",
        label="Electing member (row 18) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 18.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_127",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 18. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_18",
        type="text",
        label="Electing member (row 18) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 18.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_128",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_18_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 18. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_18",
        type="money",
        label="Electing member (row 18) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 18.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_129",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_19",
        type="text",
        label="Electing taxpayer corporation name (row 19)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 19.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_130",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 19. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_19",
        type="boolean",
        label="Electing member (row 19) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 19 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_131",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 19. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_19",
        type="boolean",
        label="Electing member (row 19) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 19 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_132",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 19. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_19",
        type="boolean",
        label="Electing member (row 19) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 19 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_133",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 19. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_19",
        type="text",
        label="Electing member (row 19) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 19.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_134",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 19. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_19",
        type="text",
        label="Electing member (row 19) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 19.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_135",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_19_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 19. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_19",
        type="money",
        label="Electing member (row 19) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 19.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_136",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 20. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_20",
        type="money",
        label="Electing member (row 20) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 20.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_137",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 20. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_20",
        type="text",
        label="Electing member (row 20) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 20.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_138",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 20. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_20",
        type="text",
        label="Electing member (row 20) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 20.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_139",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 20. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_20",
        type="boolean",
        label="Electing member (row 20) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 20 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_140",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 20. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_20",
        type="boolean",
        label="Electing member (row 20) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 20 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_141",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 20. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_20",
        type="boolean",
        label="Electing member (row 20) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 20 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_142",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_20_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_20",
        type="text",
        label="Electing taxpayer corporation name (row 20)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 20.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_143",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_electing_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_name = embedded("Electing taxpayer corporation")
    cite_legal = embedded("(Enter the legal name that is filed with the California SOS.")
    cite_abbr = embedded("Do not use abbreviations unless the abbreviation")
    cite_part = embedded("is part of the legal name.)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    val = fact(
        context,
        "electing_taxpayer_corporation_name.row_21",
        type="text",
        label="Electing taxpayer corporation name (row 21)",
        description="Legal name filed with the California SOS for the electing taxpayer corporation listed in Schedule R-7, Part I, Section A, row 21.",
    )
    if val is None:
        return no_value(evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])
    return value(val, evidence=[cite_name, cite_legal, cite_abbr, cite_part, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_144",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_checkbox_a(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 21. Checkbox A.")
    cite_box = embedded(
        "Check box A if the electing member is incorporated, organized, qualified, or registered to do business in California."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_incorporated_organized_qualified_or_registered_in_ca.row_21",
        type="boolean",
        label="Electing member (row 21) is incorporated, organized, qualified, or registered to do business in California",
        description="Check box A if the electing member in Schedule R-7, Part I, Section A, row 21 is incorporated, organized, qualified, or registered to do business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_145",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_checkbox_b(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 21. Checkbox B.")
    cite_box_1 = embedded(
        "Check box B if the electing member has any property, payroll, sales in California, or derives income from sources within California, but is not doing"
    )
    cite_box_2 = embedded("business in California.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    val = fact(
        context,
        "has_property_payroll_sales_or_income_in_ca_not_doing_business.row_21",
        type="boolean",
        label="Electing member (row 21) has CA property, payroll, sales, or CA-source income but is not doing business in CA",
        description="Check box B if the electing member in Schedule R-7, Part I, Section A, row 21 has any property, payroll, or sales in California, or derives income from sources within California, but is not doing business in California.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])
    return value(val, evidence=[cite_row, cite_box_1, cite_box_2, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_146",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_checkbox_c(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 21. Checkbox C.")
    cite_box = embedded(
        "Check box C if the corporation is a new electing member for this current group."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    val = fact(
        context,
        "is_new_electing_member.row_21",
        type="boolean",
        label="Electing member (row 21) is a new electing member for this current group",
        description="Check box C if the corporation in Schedule R-7, Part I, Section A, row 21 is a new electing member for this current group.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_box, cite_gate])
    return value(val, evidence=[cite_row, cite_box, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_147",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded(
        "Row 21. California\n corporation number\n (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_ca_corporation_number.row_21",
        type="text",
        label="Electing member (row 21) California corporation number",
        description="California corporation number (if one is assigned) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 21.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_note, cite_gate])
    return value(val, evidence=[cite_row, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_148",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 21. F E I N")
    cite_form = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    val = fact(
        context,
        "electing_taxpayer_fein.row_21",
        type="text",
        label="Electing member (row 21) FEIN",
        description="Federal Employer Identification Number (FEIN) for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 21.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_form, cite_gate])
    return value(val, evidence=[cite_row, cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_149",
    type="money",
    mode="user_entry",
)
def schedule_r7_part_i_section_a_row_21_total_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_row = embedded("Row 21. Total self-assessed tax.")
    cite_col = embedded("Total self-assessed tax")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_tax = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Tax Liability of Electing Members – Show the total tax liability for each electing corporation on Schedule R-7 in the\n“Total self-assessed tax” column.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    val = fact(
        context,
        "electing_taxpayer_total_self_assessed_tax.row_21",
        type="money",
        label="Electing member (row 21) total self-assessed tax",
        description="Total self-assessed California tax liability for the electing taxpayer corporation in Schedule R-7, Part I, Section A, row 21.",
    )
    if val is None:
        return no_value(evidence=[cite_row, cite_col, cite_gate, cite_tax])
    return value(val, evidence=[cite_row, cite_col, cite_gate, cite_tax])

@field_rule(
    target="ca.source_documents.2025_100_r.page_6.field_150",
    type="money",
    mode="calculated",
    provides="total_group_self_assessed_tax",
)
def schedule_r7_part_i_section_a_total_group_self_assessed_tax(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Total group self-assessed tax.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_agg = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The\ntax liabilities of each of the electing taxpayer group members are then separately identiﬁed, aggregated, and reported\non the group return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate, cite_agg])
    raw_1 = field(context, "ca.source_documents.2025_100_r.page_6.field_9", type="money")
    raw_2 = field(context, "ca.source_documents.2025_100_r.page_6.field_16", type="money")
    raw_3 = field(context, "ca.source_documents.2025_100_r.page_6.field_23", type="money")
    raw_4 = field(context, "ca.source_documents.2025_100_r.page_6.field_30", type="money")
    raw_5 = field(context, "ca.source_documents.2025_100_r.page_6.field_37", type="money")
    raw_6 = field(context, "ca.source_documents.2025_100_r.page_6.field_44", type="money")
    raw_7 = field(context, "ca.source_documents.2025_100_r.page_6.field_51", type="money")
    raw_8 = field(context, "ca.source_documents.2025_100_r.page_6.field_58", type="money")
    raw_9 = field(context, "ca.source_documents.2025_100_r.page_6.field_65", type="money")
    raw_10 = field(context, "ca.source_documents.2025_100_r.page_6.field_66", type="money")
    raw_11 = field(context, "ca.source_documents.2025_100_r.page_6.field_79", type="money")
    raw_12 = field(context, "ca.source_documents.2025_100_r.page_6.field_86", type="money")
    raw_13 = field(context, "ca.source_documents.2025_100_r.page_6.field_87", type="money")
    raw_14 = field(context, "ca.source_documents.2025_100_r.page_6.field_100", type="money")
    raw_15 = field(context, "ca.source_documents.2025_100_r.page_6.field_101", type="money")
    raw_16 = field(context, "ca.source_documents.2025_100_r.page_6.field_114", type="money")
    raw_17 = field(context, "ca.source_documents.2025_100_r.page_6.field_121", type="money")
    raw_18 = field(context, "ca.source_documents.2025_100_r.page_6.field_128", type="money")
    raw_19 = field(context, "ca.source_documents.2025_100_r.page_6.field_135", type="money")
    raw_20 = field(context, "ca.source_documents.2025_100_r.page_6.field_136", type="money")
    raw_21 = field(context, "ca.source_documents.2025_100_r.page_6.field_149", type="money")
    if (
        raw_1 is None
        and raw_2 is None
        and raw_3 is None
        and raw_4 is None
        and raw_5 is None
        and raw_6 is None
        and raw_7 is None
        and raw_8 is None
        and raw_9 is None
        and raw_10 is None
        and raw_11 is None
        and raw_12 is None
        and raw_13 is None
        and raw_14 is None
        and raw_15 is None
        and raw_16 is None
        and raw_17 is None
        and raw_18 is None
        and raw_19 is None
        and raw_20 is None
        and raw_21 is None
    ):
        return no_value(evidence=[cite_form, cite_gate, cite_agg])
    total = (
        field(context, "ca.source_documents.2025_100_r.page_6.field_9", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_16", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_23", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_30", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_37", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_44", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_51", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_58", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_65", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_66", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_79", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_86", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_87", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_100", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_101", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_114", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_121", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_128", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_135", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_136", type="money", blank="zero")
        + field(context, "ca.source_documents.2025_100_r.page_6.field_149", type="money", blank="zero")
    )
    return value(total, evidence=[cite_form, cite_gate, cite_agg])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_1",
    type="text",
    mode="user_entry",
)
def schedule_r7_page_7_key_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Name of corporation filing the single group return (key corporation*).")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate, cite_key])
    val = fact(
        context,
        "key_corporation_name",
        type="text",
        label="Name of corporation filing the single group return (key corporation)",
        description="Name of the key corporation filing the single group return on Schedule R-7.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate, cite_key])
    return value(val, evidence=[cite_form, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_2",
    type="text",
    mode="user_entry",
)
def schedule_r7_page_7_key_corporation_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("California corporation number")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    cite_key = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "The designated key corporation makes the election on behalf of itself and the electing taxpayer members by\ncompleting Schedule R-7 and attaching the schedule to the return.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate, cite_key])
    val = fact(
        context,
        "key_corporation_ca_corp_number",
        type="text",
        label="Key corporation California corporation number",
        description="12-digit California corporation number of the key corporation filing the single group return on Schedule R-7.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate, cite_key])
    return value(val, evidence=[cite_form, cite_gate, cite_key])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_3",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_1_taxpayer_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Part I Row 1 . Taxpayer’s name (Enter the legal name that is filed with the California Secretary of State)."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_name.row_1",
        type="text",
        label="Taxpayer no longer included in group return — name (row 1)",
        description="Legal name filed with the California SOS for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 1).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(val, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_4",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_1_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . California corporation number (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_ca_corporation_number.row_1",
        type="text",
        label="Taxpayer no longer included in group return — California corporation number (row 1)",
        description="California corporation number (if one is assigned) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 1).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    return value(val, evidence=[cite_form, cite_note, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_5",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_1_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 1 . Federal Employer Identification Number (FEIN).")
    cite_fein = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_fein.row_1",
        type="text",
        label="Taxpayer no longer included in group return — FEIN (row 1)",
        description="Federal Employer Identification Number (FEIN) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 1).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    return value(val, evidence=[cite_form, cite_fein, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_6",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_1_effective_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Effective date. (mm/dd/yyyy). Enter date as a 2 digit month/2 digit day/4 digit year."
    )
    cite_date = embedded("Effective date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_effective_date.row_1",
        type="date",
        label="Taxpayer no longer included in group return — effective date (row 1)",
        description="Effective date (mm/dd/yyyy) the taxpayer is no longer included in the single group return (Schedule R-7, Part I, Section B, row 1).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    return value(val, evidence=[cite_form, cite_date, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_7",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_2_taxpayer_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Taxpayer’s name (Enter the legal name that is filed with the California Secretary of State)."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_name.row_2",
        type="text",
        label="Taxpayer no longer included in group return — name (row 2)",
        description="Legal name filed with the California SOS for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 2).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(val, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_8",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_2_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . California corporation number (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_ca_corporation_number.row_2",
        type="text",
        label="Taxpayer no longer included in group return — California corporation number (row 2)",
        description="California corporation number (if one is assigned) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 2).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    return value(val, evidence=[cite_form, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_9",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_2_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 2 . F E I N")
    cite_fein = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_fein.row_2",
        type="text",
        label="Taxpayer no longer included in group return — FEIN (row 2)",
        description="Federal Employer Identification Number (FEIN) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 2).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    return value(val, evidence=[cite_form, cite_fein, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_10",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_2_effective_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Effective date. (mm/dd/yyyy). Enter date as a 2 digit month/2 digit day/4 digit year."
    )
    cite_date = embedded("Effective date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_effective_date.row_2",
        type="date",
        label="Taxpayer no longer included in group return — effective date (row 2)",
        description="Effective date (mm/dd/yyyy) the taxpayer is no longer included in the single group return (Schedule R-7, Part I, Section B, row 2).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    return value(val, evidence=[cite_form, cite_date, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_11",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_3_taxpayer_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Taxpayer’s name (Enter the legal name that is filed with the California Secretary of State)."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_name.row_3",
        type="text",
        label="Taxpayer no longer included in group return — name (row 3)",
        description="Legal name filed with the California SOS for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 3).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(val, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_12",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_3_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . California corporation number (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_ca_corporation_number.row_3",
        type="text",
        label="Taxpayer no longer included in group return — California corporation number (row 3)",
        description="California corporation number (if one is assigned) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 3).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    return value(val, evidence=[cite_form, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_13",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_3_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 3 . F E I N")
    cite_fein = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_fein.row_3",
        type="text",
        label="Taxpayer no longer included in group return — FEIN (row 3)",
        description="Federal Employer Identification Number (FEIN) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 3).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    return value(val, evidence=[cite_form, cite_fein, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_14",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_3_effective_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Effective date. (mm/dd/yyyy). Enter date as a 2 digit month/2 digit day/4 digit year."
    )
    cite_date = embedded("Effective date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_effective_date.row_3",
        type="date",
        label="Taxpayer no longer included in group return — effective date (row 3)",
        description="Effective date (mm/dd/yyyy) the taxpayer is no longer included in the single group return (Schedule R-7, Part I, Section B, row 3).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    return value(val, evidence=[cite_form, cite_date, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_15",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_4_taxpayer_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Taxpayer’s name (Enter the legal name that is filed with the California Secretary of State)."
    )
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_name.row_4",
        type="text",
        label="Taxpayer no longer included in group return — name (row 4)",
        description="Legal name filed with the California SOS for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 4).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_gate])
    return value(val, evidence=[cite_form, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_16",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_4_ca_corp_number(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . California corporation number (if one is assigned). Enter 12 digits."
    )
    cite_note = embedded("(if one is assigned)")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_ca_corporation_number.row_4",
        type="text",
        label="Taxpayer no longer included in group return — California corporation number (row 4)",
        description="California corporation number (if one is assigned) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 4).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_note, cite_gate])
    return value(val, evidence=[cite_form, cite_note, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_17",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_4_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 4 . F E I N")
    cite_fein = embedded("FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_fein.row_4",
        type="text",
        label="Taxpayer no longer included in group return — FEIN (row 4)",
        description="Federal Employer Identification Number (FEIN) for the taxpayer no longer included in the single group return (Schedule R-7, Part I, Section B, row 4).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_fein, cite_gate])
    return value(val, evidence=[cite_form, cite_fein, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_18",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_i_section_b_row_4_effective_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Effective date. (mm/dd/yyyy). Enter date as a 2 digit month/2 digit day/4 digit year."
    )
    cite_date = embedded("Effective date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    val = fact(
        context,
        "no_longer_included_taxpayer_effective_date.row_4",
        type="date",
        label="Taxpayer no longer included in group return — effective date (row 4)",
        description="Effective date (mm/dd/yyyy) the taxpayer is no longer included in the single group return (Schedule R-7, Part I, Section B, row 4).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_date, cite_gate])
    return value(val, evidence=[cite_form, cite_date, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_19",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_1_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Part II Row 1 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_1",
        type="text",
        label="Other affiliated corporation name (row 1)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 1).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_20",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_1_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_1",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 1)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 1.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_21",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_1_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 1 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_1",
        label="Is this affiliated corporation (row 1) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 1 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_22",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_1_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 1 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_1",
        label="Is this affiliated corporation (row 1) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 1 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_23",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_1_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_1",
        label="Does this affiliated corporation (row 1) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 1 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_24",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_1_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_1",
        label="Does this affiliated corporation (row 1) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 1 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_25",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_1_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Was this corporation acquired or disposed of during the year?  Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_1",
        type="boolean",
        label="Was this affiliated corporation (row 1) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 1 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_26",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_1_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_1",
        type="boolean",
        label="Was this affiliated corporation (row 1) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 1 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_27",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_1_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 1 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("acquired or disposed of")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_1",
        type="date",
        label="Date affiliated corporation (row 1) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 1 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_28",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_2_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 2 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_2",
        type="text",
        label="Other affiliated corporation name (row 2)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 2).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_29",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_2_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_2",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 2)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 2.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_30",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_2_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 2 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_2",
        label="Is this affiliated corporation (row 2) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 2 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_31",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_2_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 2 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_2",
        label="Is this affiliated corporation (row 2) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 2 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_32",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_2_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_2",
        label="Does this affiliated corporation (row 2) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 2 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_33",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_2_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_2",
        label="Does this affiliated corporation (row 2) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 2 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_34",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_2_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Was this corporation acquired or disposed of during the year? Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_2",
        type="boolean",
        label="Was this affiliated corporation (row 2) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 2 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_35",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_2_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_2",
        type="boolean",
        label="Was this affiliated corporation (row 2) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 2 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_36",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_2_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 2 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("acquired or disposed of")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_2",
        type="date",
        label="Date affiliated corporation (row 2) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 2 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_37",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_3_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 3 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_3",
        type="text",
        label="Other affiliated corporation name (row 3)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 3).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_38",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_3_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_3",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 3)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 3.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_39",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_3_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 3 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_3",
        label="Is this affiliated corporation (row 3) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 3 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_40",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_3_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 3 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_3",
        label="Is this affiliated corporation (row 3) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 3 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_41",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_3_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_3",
        label="Does this affiliated corporation (row 3) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 3 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_42",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_3_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_3",
        label="Does this affiliated corporation (row 3) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 3 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_43",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_3_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Was this corporation acquired or disposed of during the year? Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_3",
        type="boolean",
        label="Was this affiliated corporation (row 3) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 3 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_44",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_3_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_3",
        type="boolean",
        label="Was this affiliated corporation (row 3) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 3 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_45",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_3_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 3 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("acquired or disposed of")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_3",
        type="date",
        label="Date affiliated corporation (row 3) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 3 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_46",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_4_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 4 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_4",
        type="text",
        label="Other affiliated corporation name (row 4)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 4).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_47",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_4_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_4",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 4)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 4.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_48",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_4_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 4 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_4",
        label="Is this affiliated corporation (row 4) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 4 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_49",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_4_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 4 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_4",
        label="Is this affiliated corporation (row 4) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 4 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_50",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_4_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_4",
        label="Does this affiliated corporation (row 4) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 4 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_51",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_4_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Does this corporation file a California tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_4",
        label="Does this affiliated corporation (row 4) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 4 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_52",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_4_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Was this corporation acquired or disposed of during the year? Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_4",
        type="boolean",
        label="Was this affiliated corporation (row 4) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 4 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_53",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_4_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_4",
        type="boolean",
        label="Was this affiliated corporation (row 4) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 4 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_54",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_4_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 4 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("Date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_4",
        type="date",
        label="Date affiliated corporation (row 4) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 4 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_55",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_5_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 5 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_5",
        type="text",
        label="Other affiliated corporation name (row 5)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 5).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_56",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_5_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_5",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 5)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 5.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_57",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_5_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 5 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_5",
        label="Is this affiliated corporation (row 5) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 5 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_58",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_5_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 5 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_5",
        label="Is this affiliated corporation (row 5) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 5 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_59",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_5_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . Does this corporation file a California  tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_5",
        label="Does this affiliated corporation (row 5) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 5 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_60",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_5_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . Does this corporation file a California  tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_5",
        label="Does this affiliated corporation (row 5) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 5 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_61",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_5_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . Was this corporation acquired or disposed of during the year? Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_5",
        type="boolean",
        label="Was this affiliated corporation (row 5) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 5 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_62",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_5_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_5",
        type="boolean",
        label="Was this affiliated corporation (row 5) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 5 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_63",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_5_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 5 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("Date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_5",
        type="date",
        label="Date affiliated corporation (row 5) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 5 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_64",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_6_affiliate_corporation_name(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 6 . Affiliate corporation’s name.")
    cite_col = embedded("Affiliate corporation’s name")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_corporation_name.row_6",
        type="text",
        label="Other affiliated corporation name (row 6)",
        description="Name of the affiliated corporation not listed in Part I, Section A (Schedule R-7, Part II, row 6).",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_65",
    type="text",
    mode="user_entry",
)
def schedule_r7_part_ii_row_6_ca_corp_number_or_fein(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . California corporation number (if applicable) or Federal Employer Identification Number."
    )
    cite_col = embedded("(if applicable) or FEIN")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_ca_corp_number_or_fein.row_6",
        type="text",
        label="Other affiliated corporation California corporation number or FEIN (row 6)",
        description="California corporation number (if applicable) or FEIN for the affiliated corporation listed in Schedule R-7, Part II, row 6.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_66",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_6_is_unitary_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 6 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_6",
        label="Is this affiliated corporation (row 6) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 6 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_67",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_6_is_unitary_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded("Row 6 . Is this corporation unitary with the electing group?")
    cite_col = embedded("unitary with the")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_is_unitary_with_electing_group.row_6",
        label="Is this affiliated corporation (row 6) unitary with the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 6 is unitary with the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_68",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_6_different_fiscal_year_yes(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . Does this corporation file a California  tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_6",
        label="Does this affiliated corporation (row 6) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 6 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_69",
    type="choice",
    mode="choice",
)
def schedule_r7_part_ii_row_6_different_fiscal_year_no(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . Does this corporation file a California  tax return on a different fiscal year than the electing group?"
    )
    cite_col = embedded("return on a different")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    ans = choice(
        context,
        "other_affiliate_different_fiscal_year.row_6",
        label="Does this affiliated corporation (row 6) file a California tax return on a different fiscal year than the electing group?",
        description="Indicate whether the affiliated corporation listed in Schedule R-7, Part II, row 6 files a California tax return on a different fiscal year than the electing group.",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[cite_form, cite_col, cite_gate])
    return no_value(evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_70",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_6_acquired_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . Was this corporation acquired or disposed of during the year? Check if Acquired."
    )
    cite_col = embedded("Acq.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_during_year.row_6",
        type="boolean",
        label="Was this affiliated corporation (row 6) acquired during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 6 was acquired during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])

@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_71",
    type="boolean",
    mode="user_entry",
)
def schedule_r7_part_ii_row_6_disposed_during_year(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . Was this corporation acquired or disposed of during the year?  Check if Disposed."
    )
    cite_col = embedded("Dis.")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_disposed_during_year.row_6",
        type="boolean",
        label="Was this affiliated corporation (row 6) disposed of during the year?",
        description="Check if the affiliated corporation listed in Schedule R-7, Part II, row 6 was disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])


@field_rule(
    target="ca.source_documents.2025_100_r.page_7.field_72",
    type="date",
    mode="user_entry",
)
def schedule_r7_part_ii_row_6_acquired_or_disposed_date(context):
    llc_cite = instruction(
        "ca.source_documents.2025_100r_instructions.section_0005",
        "the partnership or LLC apportions its business income separately, using\nSchedules R, R-1, R-2, R-3, and R-4 only.",
    )
    form_568_income = semantic_value(
        context,
        "schedule_k_total_distributive_income_total_california_law",
        type="money",
    )
    if form_568_income is not None:
        return no_value(evidence=[llc_cite])
    cite_form = embedded(
        "Row 6 . Date. (mm/dd/yyyy). Enter date as 2 digit month/2 digit day/4 digit year."
    )
    cite_col = embedded("Date")
    cite_gate = instruction(
        "ca.source_documents.2025_100r_instructions.section_0018",
        "Do not complete the Schedule R-7 for unitary groups that have only one California\ntaxpayer.",
    )
    is_electing_group = fact(
        context,
        "electing_group_return_schedule_r7",
        type="boolean",
        label="Is a unitary group with more than one California corporate taxpayer electing to file a single group return (Schedule R-7)?",
        description="Indicate whether a unitary group with more than one California corporate taxpayer is electing to file a single group return on Schedule R-7.",
    )
    if not is_electing_group:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    val = fact(
        context,
        "other_affiliate_acquired_or_disposed_date.row_6",
        type="date",
        label="Date affiliated corporation (row 6) was acquired or disposed of",
        description="Date (mm/dd/yyyy) the affiliated corporation listed in Schedule R-7, Part II, row 6 was acquired or disposed of during the year.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_col, cite_gate])
    return value(val, evidence=[cite_form, cite_col, cite_gate])
