@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_1", type="text", mode="copied")
def names_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_2", type="text", mode="copied")
def identifying_number_as_shown_on_return(context):
    identifying_number = fact(context, "taxpayer_id", type="text", label="Social Security or employer identification number")
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_3", type="boolean", mode="user_entry")
def corrected_1099r_record_1(context):
    is_corrected = fact(context, "is_corrected.record_1", type="boolean", label="Corrected (1099-R)")
    return value(is_corrected, evidence=[embedded("Corrected (1099-R)")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def recipient_id_record_1(context):
    recipient_id = fact(context, "recipient_id.record_1", type="text", label="Recipient’s identification number for this 1099-R")
    return value(recipient_id, evidence=[embedded("Recipient’s identification"), embedded("number for this 1099-R...................")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def payer_name_and_address_line_1_record_1(context):
    payer_name_address_1 = fact(
        context,
        "payer_name_and_address_line_1.record_1",
        type="text",
        label="Box A Payer’s name and full address (line 1)",
    )
    return value(
        payer_name_address_1,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def payer_name_and_address_line_2_record_1(context):
    payer_name_address_2 = fact(
        context,
        "payer_name_and_address_line_2.record_1",
        type="text",
        label="Box A Payer’s name and full address (line 2)",
    )
    return value(
        payer_name_address_2,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def payer_federal_id_record_1(context):
    payer_fin = fact(
        context,
        "payer_federal_id.record_1",
        type="text",
        label="Box B Payer’s federal identification number",
    )
    return value(
        payer_fin,
        evidence=[
            embedded("Box B Payer’s federal identification number"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_8", type="money", mode="user_entry")
def gross_distribution_amount_record_1(context):
    gross_distribution = fact(
        context,
        "gross_distribution_amount.record_1",
        type="money",
        label="Box 1 Gross distribution",
    )
    return value(gross_distribution, evidence=[embedded("Box 1 Gross distribution")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def taxable_amount_record_1(context):
    taxable_amount = fact(
        context,
        "taxable_amount.record_1",
        type="money",
        label="Box 2a Taxable amount",
    )
    return value(taxable_amount, evidence=[embedded("Box 2a Taxable amount")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_10", type="boolean", mode="user_entry")
def is_taxable_amount_not_determined_record_1(context):
    not_determined = fact(
        context,
        "is_taxable_amount_not_determined.record_1",
        type="boolean",
        label="Box 2b Taxable amount not determined",
    )
    return value(not_determined, evidence=[embedded("Box 2b Taxable amount not determined")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_11", type="boolean", mode="user_entry")
def is_total_distribution_record_1(context):
    total_dist = fact(
        context,
        "is_total_distribution.record_1",
        type="boolean",
        label="Box 2b Total distribution",
    )
    return value(
        total_dist,
        evidence=[
            embedded("Total distribution......................."),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "If the corresponding box on federal\nForm 1099-R is marked, mark an X in the Total distribution box of the\n1099-R record.",
            ),
        ],
    )

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def capital_gain_amount_record_1(context):
    capital_gain = fact(
        context,
        "capital_gain_amount.record_1",
        type="money",
        label="Box 3 Capital gain (included in box 2a)",
    )
    return value(capital_gain, evidence=[embedded("Box 3 Capital gain (included in box 2a)")])

@field_rule(target="ny.source_documents.it1099r_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def distribution_code_record_1(context):
    dist_code = fact(
        context,
        "distribution_code.record_1",
        type="text",
        label="Box 7 Distribution code(s)",
    )
    return value(dist_code, evidence=[embedded("Box 7 Distribution code(s)")])

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def distribution_percentage_whole_record_1(context):
    whole_percent = fact(
        context,
        "distribution_percentage_whole.record_1",
        type="text",
        label="Box 9a Percentage of distribution (whole percent)",
    )
    return value(
        whole_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def distribution_percentage_fraction_record_1(context):
    fraction_percent = fact(
        context,
        "distribution_percentage_fraction.record_1",
        type="text",
        label="Box 9a Percentage of distribution (fractional percent)",
    )
    return value(
        fraction_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def employee_contributions_amount_record_1(context):
    contributions = fact(
        context,
        "employee_contributions_amount.record_1",
        type="money",
        label="Box 9b Employee contributions",
    )
    return value(
        contributions,
        evidence=[embedded("Box 9b Employee contributions")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def amount_allocable_to_irr_within_5_years_record_1(context):
    amount_irr = fact(
        context,
        "amount_allocable_to_irr_within_5_years.record_1",
        type="money",
        label="Box 10 Amount allocable to IRR within 5 years",
    )
    return value(
        amount_irr,
        evidence=[embedded("Box 10 Amount allocable to IRR within 5 years")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def first_year_designated_roth_contributions_record_1(context):
    roth_year = fact(
        context,
        "first_year_designated_roth_contributions.record_1",
        type="text",
        label="Box 11 1st year of desig. Roth contrib.",
    )
    return value(
        roth_year,
        evidence=[embedded("Box 11 1st year of desig. Roth contrib.")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def state_tax_withheld_record_1(context):
    state_tax = fact(
        context,
        "state_tax_withheld.record_1",
        type="money",
        label="Box 14 State tax withheld (for NY State)",
    )
    return value(
        state_tax,
        evidence=[
            embedded("Box 14 State tax withheld (for NY State)"),
            embedded("N Y"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def state_distribution_amount_record_1(context):
    distribution_amount = fact(
        context,
        "state_distribution_amount.record_1",
        type="money",
        label="Box 16 State distribution",
    )
    return value(
        distribution_amount,
        evidence=[
            embedded("Box 16 State distribution"),
            embedded("NY State"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_1_locality_a(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_1_locality_a",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality a",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality a"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_1_locality_b(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_1_locality_b",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality b",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def locality_name_record_1_locality_a(context):
    locality = fact(
        context,
        "locality_name.record_1_locality_a",
        type="text",
        label="Box 18 Locality name Locality a",
    )
    return value(
        locality,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def locality_name_record_1_locality_b(context):
    locality = fact(
        context,
        "locality_name.record_1_locality_b",
        type="text",
        label="Box 18 Locality name Locality b",
    )
    return value(
        locality,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_1_locality_a(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_1_locality_a",
        type="money",
        label="Box 19 Local distribution Locality a",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_1_locality_b(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_1_locality_b",
        type="money",
        label="Box 19 Local distribution Locality b",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def account_number_record_1(context):
    account_num = fact(
        context,
        "account_number.record_1",
        type="text",
        label="Box C Account number",
    )
    return value(
        account_num,
        evidence=[embedded("Box C Account number")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def corrected_1099r_record_2(context):
    is_corrected = fact(
        context,
        "is_corrected.record_2",
        type="boolean",
        label="Corrected (1099-R)",
    )
    return value(is_corrected, evidence=[embedded("Corrected (1099-R)")])

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def recipient_id_record_2(context):
    recipient_id = fact(
        context,
        "recipient_id.record_2",
        type="text",
        label="Recipient’s identification number for this 1099-R",
    )
    return value(
        recipient_id,
        evidence=[
            embedded("Recipient’s identification"),
            embedded("number for this 1099-R..................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def payer_name_and_address_line_1_record_2(context):
    payer_name_address_1 = fact(
        context,
        "payer_name_and_address_line_1.record_2",
        type="text",
        label="Box A Payer’s name and full address (line 1)",
    )
    return value(
        payer_name_address_1,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def payer_name_and_address_line_2_record_2(context):
    payer_name_address_2 = fact(
        context,
        "payer_name_and_address_line_2.record_2",
        type="text",
        label="Box A Payer’s name and full address (line 2)",
    )
    return value(
        payer_name_address_2,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_32",
    type="text",
    mode="user_entry",
)
def payer_federal_id_record_2(context):
    payer_fin = fact(
        context,
        "payer_federal_id.record_2",
        type="text",
        label="Box B Payer’s federal identification number",
    )
    return value(
        payer_fin,
        evidence=[
            embedded("Box B Payer’s federal identification number"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def gross_distribution_amount_record_2(context):
    gross_distribution = fact(
        context,
        "gross_distribution_amount.record_2",
        type="money",
        label="Box 1 Gross distribution",
    )
    return value(
        gross_distribution,
        evidence=[embedded("Box 1 Gross distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def taxable_amount_record_2(context):
    taxable_amount = fact(
        context,
        "taxable_amount.record_2",
        type="money",
        label="Box 2a Taxable amount",
    )
    return value(
        taxable_amount,
        evidence=[embedded("Box 2a Taxable amount")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_35",
    type="boolean",
    mode="user_entry",
)
def is_taxable_amount_not_determined_record_2(context):
    not_determined = fact(
        context,
        "is_taxable_amount_not_determined.record_2",
        type="boolean",
        label="Box 2b Taxable amount not determined",
    )
    return value(
        not_determined,
        evidence=[embedded("Box 2b Taxable amount not determined")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_36",
    type="boolean",
    mode="user_entry",
)
def is_total_distribution_record_2(context):
    total_dist = fact(
        context,
        "is_total_distribution.record_2",
        type="boolean",
        label="Box 2b Total distribution",
    )
    return value(
        total_dist,
        evidence=[
            embedded("Total distribution......................."),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "If the corresponding box on federal\nForm 1099-R is marked, mark an X in the Total distribution box of the\n1099-R record.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def capital_gain_amount_record_2(context):
    capital_gain = fact(
        context,
        "capital_gain_amount.record_2",
        type="money",
        label="Box 3 Capital gain (included in box 2a)",
    )
    return value(
        capital_gain,
        evidence=[embedded("Box 3 Capital gain (included in box 2a)")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def distribution_code_record_2(context):
    dist_code = fact(
        context,
        "distribution_code.record_2",
        type="text",
        label="Box 7 Distribution code(s)",
    )
    return value(
        dist_code,
        evidence=[embedded("Box 7 Distribution code(s)")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_39",
    type="whole_number",
    mode="user_entry",
)
def distribution_percentage_whole_record_2(context):
    whole_percent = fact(
        context,
        "distribution_percentage_whole.record_2",
        type="whole_number",
        label="Box 9a Percentage of distribution (whole percent)",
    )
    return value(
        whole_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_40",
    type="whole_number",
    mode="user_entry",
)
def distribution_percentage_fraction_record_2(context):
    fraction_percent = fact(
        context,
        "distribution_percentage_fraction.record_2",
        type="whole_number",
        label="Box 9a Percentage of distribution (fractional percent)",
    )
    return value(
        fraction_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def employee_contributions_amount_record_2(context):
    contributions = fact(
        context,
        "employee_contributions_amount.record_2",
        type="money",
        label="Box 9b Employee contributions",
    )
    return value(
        contributions,
        evidence=[embedded("Box 9b Employee contributions")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def amount_allocable_to_irr_within_5_years_record_2(context):
    amount_irr = fact(
        context,
        "amount_allocable_to_irr_within_5_years.record_2",
        type="money",
        label="Box 10 Amount allocable to IRR within 5 years",
    )
    return value(
        amount_irr,
        evidence=[embedded("Box 10 Amount allocable to IRR within 5 years")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def first_year_designated_roth_contributions_record_2(context):
    roth_year = fact(
        context,
        "first_year_designated_roth_contributions.record_2",
        type="text",
        label="Box 11 1st year of desig. Roth contrib.",
    )
    return value(
        roth_year,
        evidence=[embedded("Box 11 1st year of desig. Roth contrib.")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def state_tax_withheld_record_2(context):
    state_tax = fact(
        context,
        "state_tax_withheld.record_2",
        type="money",
        label="Box 14 State tax withheld (for NY State)",
    )
    return value(
        state_tax,
        evidence=[
            embedded("Box 14 State tax withheld (for NY State)"),
            embedded("N Y"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_45",
    type="money",
    mode="user_entry",
)
def state_distribution_amount_record_2(context):
    distribution_amount = fact(
        context,
        "state_distribution_amount.record_2",
        type="money",
        label="Box 16 State distribution",
    )
    return value(
        distribution_amount,
        evidence=[
            embedded("Box 16 State distribution"),
            embedded("NY State"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_46",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_2_locality_a(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_2_locality_a",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality a",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality a"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_47",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_2_locality_b(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_2_locality_b",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality b",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def locality_name_record_2_locality_a(context):
    locality = fact(
        context,
        "locality_name.record_2_locality_a",
        type="text",
        label="Box 18 Locality name Locality a",
    )
    return value(
        locality,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_49",
    type="text",
    mode="user_entry",
)
def locality_name_record_2_locality_b(context):
    locality = fact(
        context,
        "locality_name.record_2_locality_b",
        type="text",
        label="Box 18 Locality name Locality b",
    )
    return value(
        locality,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_50",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_2_locality_a(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_2_locality_a",
        type="money",
        label="Box 19 Local distribution Locality a",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_51",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_2_locality_b(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_2_locality_b",
        type="money",
        label="Box 19 Local distribution Locality b",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def account_number_record_2(context):
    account_num = fact(
        context,
        "account_number.record_2",
        type="text",
        label="Box C Account number",
    )
    return value(
        account_num,
        evidence=[embedded("Box C Account number")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_1",
    type="boolean",
    mode="user_entry",
)
def corrected_1099r_record_3(context):
    is_corrected = fact(
        context,
        "is_corrected.record_3",
        type="boolean",
        label="Corrected (1099-R)",
    )
    return value(is_corrected, evidence=[embedded("Corrected (1099-R)")])

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_2",
    type="text",
    mode="user_entry",
)
def recipient_id_record_3(context):
    recipient_id = fact(
        context,
        "recipient_id.record_3",
        type="text",
        label="Recipient’s identification number for this 1099-R",
    )
    return value(
        recipient_id,
        evidence=[
            embedded("Recipient’s identification"),
            embedded("number for this 1099-R..................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_3",
    type="text",
    mode="user_entry",
)
def payer_name_and_address_line_1_record_3(context):
    payer_name_address_1 = fact(
        context,
        "payer_name_and_address_line_1.record_3",
        type="text",
        label="Box A Payer’s name and full address (line 1)",
    )
    return value(
        payer_name_address_1,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_4",
    type="text",
    mode="user_entry",
)
def payer_name_and_address_line_2_record_3(context):
    payer_name_address_2 = fact(
        context,
        "payer_name_and_address_line_2.record_3",
        type="text",
        label="Box A Payer’s name and full address (line 2)",
    )
    return value(
        payer_name_address_2,
        evidence=[
            embedded("Box A Payer’s name and full address"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_5",
    type="text",
    mode="user_entry",
)
def payer_federal_id_record_3(context):
    payer_fin = fact(
        context,
        "payer_federal_id.record_3",
        type="text",
        label="Box B Payer’s federal identification number",
    )
    return value(
        payer_fin,
        evidence=[
            embedded("Box B Payer’s federal identification number"),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "Box A and Box B – Enter the payer’s name and address and\nthe payer’s federal identification number as they appear on the\ncorresponding federal Form 1099-R.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def gross_distribution_amount_record_3(context):
    gross_distribution = fact(
        context,
        "gross_distribution_amount.record_3",
        type="money",
        label="Box 1 Gross distribution",
    )
    return value(
        gross_distribution,
        evidence=[embedded("Box 1 Gross distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def taxable_amount_record_3(context):
    taxable_amount = fact(
        context,
        "taxable_amount.record_3",
        type="money",
        label="Box 2a Taxable amount",
    )
    return value(
        taxable_amount,
        evidence=[embedded("Box 2a Taxable amount")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_8",
    type="boolean",
    mode="user_entry",
)
def is_taxable_amount_not_determined_record_3(context):
    not_determined = fact(
        context,
        "is_taxable_amount_not_determined.record_3",
        type="boolean",
        label="Box 2b Taxable amount not determined",
    )
    return value(
        not_determined,
        evidence=[embedded("Box 2b Taxable amount not determined")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_9",
    type="boolean",
    mode="user_entry",
)
def is_total_distribution_record_3(context):
    total_dist = fact(
        context,
        "is_total_distribution.record_3",
        type="boolean",
        label="Box 2b Total distribution",
    )
    return value(
        total_dist,
        evidence=[
            embedded("Total distribution......................."),
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0005",
                "If the corresponding box on federal\n"
                "Form 1099-R is marked, mark an X in the Total distribution box of the\n"
                "1099-R record.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_10",
    type="money",
    mode="user_entry",
)
def capital_gain_amount_record_3(context):
    capital_gain = fact(
        context,
        "capital_gain_amount.record_3",
        type="money",
        label="Box 3 Capital gain (included in box 2a)",
    )
    return value(
        capital_gain,
        evidence=[embedded("Box 3 Capital gain (included in box 2a)")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_11",
    type="text",
    mode="user_entry",
)
def distribution_code_record_3(context):
    dist_code = fact(
        context,
        "distribution_code.record_3",
        type="text",
        label="Box 7 Distribution code(s)",
    )
    return value(
        dist_code,
        evidence=[embedded("Box 7 Distribution code(s)")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_12",
    type="whole_number",
    mode="user_entry",
)
def distribution_percentage_whole_record_3(context):
    whole_percent = fact(
        context,
        "distribution_percentage_whole.record_3",
        type="whole_number",
        label="Box 9a Percentage of distribution (whole percent)",
    )
    return value(
        whole_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_13",
    type="whole_number",
    mode="user_entry",
)
def distribution_percentage_fraction_record_3(context):
    fraction_percent = fact(
        context,
        "distribution_percentage_fraction.record_3",
        type="whole_number",
        label="Box 9a Percentage of distribution (fractional percent)",
    )
    return value(
        fraction_percent,
        evidence=[embedded("Box 9a Percentage of distribution")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def employee_contributions_amount_record_3(context):
    contributions = fact(
        context,
        "employee_contributions_amount.record_3",
        type="money",
        label="Box 9b Employee contributions",
    )
    return value(
        contributions,
        evidence=[embedded("Box 9b Employee contributions")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def amount_allocable_to_irr_within_5_years_record_3(context):
    amount_irr = fact(
        context,
        "amount_allocable_to_irr_within_5_years.record_3",
        type="money",
        label="Box 10 Amount allocable to IRR within 5 years",
    )
    return value(
        amount_irr,
        evidence=[embedded("Box 10 Amount allocable to IRR within 5 years")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_16",
    type="text",
    mode="user_entry",
)
def first_year_designated_roth_contributions_record_3(context):
    roth_year = fact(
        context,
        "first_year_designated_roth_contributions.record_3",
        type="text",
        label="Box 11 1st year of desig. Roth contrib.",
    )
    return value(
        roth_year,
        evidence=[embedded("Box 11 1st year of desig. Roth contrib.")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry",
)
def state_tax_withheld_record_3(context):
    state_tax = fact(
        context,
        "state_tax_withheld.record_3",
        type="money",
        label="Box 14 State tax withheld (for NY State)",
    )
    return value(
        state_tax,
        evidence=[
            embedded("Box 14 State tax withheld (for NY State)"),
            embedded("N Y"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def state_distribution_amount_record_3(context):
    distribution_amount = fact(
        context,
        "state_distribution_amount.record_3",
        type="money",
        label="Box 16 State distribution",
    )
    return value(
        distribution_amount,
        evidence=[
            embedded("Box 16 State distribution"),
            embedded("NY State"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_19",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_3_locality_a(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_3_locality_a",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality a",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality a"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def local_tax_withheld_record_3_locality_b(context):
    local_tax = fact(
        context,
        "local_tax_withheld.record_3_locality_b",
        type="money",
        label="Box 17 Local tax withheld (NYC or Yonkers) Locality b",
    )
    return value(
        local_tax,
        evidence=[
            embedded("Box 17 Local tax withheld (NYC or Yonkers)"),
            embedded("Locality b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_21",
    type="text",
    mode="user_entry",
)
def locality_name_record_3_locality_a(context):
    locality = fact(
        context,
        "locality_name.record_3_locality_a",
        type="text",
        label="Box 18 Locality name Locality a",
    )
    return value(
        locality,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_22",
    type="text",
    mode="user_entry",
)
def locality_name_record_3_locality_b(context):
    locality = fact(
        context,
        "locality_name.record_3_locality_b",
        type="text",
        label="Box 18 Locality name Locality b",
    )
    return value(
        locality,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_3_locality_a(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_3_locality_a",
        type="money",
        label="Box 19 Local distribution Locality a",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality a")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_24",
    type="money",
    mode="user_entry",
)
def local_distribution_amount_record_3_locality_b(context):
    distribution_amount = fact(
        context,
        "local_distribution_amount.record_3_locality_b",
        type="money",
        label="Box 19 Local distribution Locality b",
    )
    return value(
        distribution_amount,
        evidence=[embedded("Locality b")],
    )

@field_rule(
    target="ny.source_documents.it1099r_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def account_number_record_3(context):
    account_num = fact(
        context,
        "account_number.record_3",
        type="text",
        label="Box C Account number",
    )
    return value(
        account_num,
        evidence=[embedded("Box C Account number")],
    )
