@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on return")
    return value(name, evidence=[embedded("Names as shown on return")])

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_id(context):
    identifying_number = fact(
        context,
        "taxpayer_id",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_3", type="money", mode="copied")
def resident_credit_wages_nys(context):
    wages = fact(
        context,
        "resident_credit_wages_salaries_tips_nys",
        type="money",
        label="1 Wages, salaries, tips, etc. Amount reported on New York State return",
    )
    return value(
        wages,
        evidence=[
            embedded("1 Wages, salaries, tips, etc.................................................   1"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_4", type="money", mode="user_entry")
def resident_credit_wages_taxed_other(context):
    wages = fact(
        context,
        "resident_credit_wages_salaries_tips_taxed_other",
        type="money",
        label="1 Wages, salaries, tips, etc. Amount sourced to and taxed by other taxing authority",
    )
    return value(
        wages,
        evidence=[
            embedded("1 Wages, salaries, tips, etc.................................................   1"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_5", type="money", mode="copied")
def resident_credit_taxable_interest_nys(context):
    taxable_interest = fact(
        context,
        "resident_credit_taxable_interest_nys",
        type="money",
        label="2 Taxable interest income Amount reported on New York State return",
    )
    return value(
        taxable_interest,
        evidence=[
            embedded("2 Taxable interest income...................................................   2"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_6", type="money", mode="user_entry")
def resident_credit_taxable_interest_taxed_other(context):
    taxable_interest = fact(
        context,
        "resident_credit_taxable_interest_taxed_other",
        type="money",
        label="2 Taxable interest income Amount sourced to and taxed by other taxing authority",
    )
    return value(
        taxable_interest,
        evidence=[
            embedded("2 Taxable interest income...................................................   2"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_7", type="money", mode="copied")
def resident_credit_ordinary_dividends_nys(context):
    ordinary_dividends = fact(
        context,
        "resident_credit_ordinary_dividends_nys",
        type="money",
        label="3 Ordinary dividends Amount reported on New York State return",
    )
    return value(
        ordinary_dividends,
        evidence=[
            embedded("3 Ordinary dividends...........................................................   3"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_8", type="money", mode="user_entry")
def resident_credit_ordinary_dividends_taxed_other(context):
    ordinary_dividends = fact(
        context,
        "resident_credit_ordinary_dividends_taxed_other",
        type="money",
        label="3 Ordinary dividends Amount sourced to and taxed by other taxing authority",
    )
    return value(
        ordinary_dividends,
        evidence=[
            embedded("3 Ordinary dividends...........................................................   3"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_9", type="money", mode="copied")
def resident_credit_taxable_refunds_nys(context):
    refunds = fact(
        context,
        "resident_credit_taxable_refunds_credits_offsets_nys",
        type="money",
        label="4 Taxable refunds, credits, or offsets of state and local income taxes Amount reported on New York State return",
    )
    return value(
        refunds,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes................................................................"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def resident_credit_taxable_refunds_taxed_other(context):
    refunds = fact(
        context,
        "resident_credit_taxable_refunds_credits_offsets_taxed_other",
        type="money",
        label="4 Taxable refunds, credits, or offsets of state and local income taxes Amount sourced to and taxed by other taxing authority",
    )
    return value(
        refunds,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes................................................................"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_11", type="money", mode="copied")
def resident_credit_alimony_nys(context):
    alimony = fact(
        context,
        "resident_credit_alimony_received_nys",
        type="money",
        label="5 Alimony received Amount reported on New York State return",
    )
    return value(
        alimony,
        evidence=[
            embedded("5 Alimony received"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def resident_credit_alimony_taxed_other(context):
    alimony = fact(
        context,
        "resident_credit_alimony_received_taxed_other",
        type="money",
        label="5 Alimony received Amount sourced to and taxed by other taxing authority",
    )
    return value(
        alimony,
        evidence=[
            embedded("5 Alimony received"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_13", type="money", mode="copied")
def resident_credit_business_income_nys(context):
    business_income = fact(
        context,
        "resident_credit_business_income_loss_nys",
        type="money",
        label="6 Business income or loss Amount reported on New York State return",
    )
    return value(
        business_income,
        evidence=[
            embedded("6 Business income or loss.................................................. 6"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_14", type="money", mode="user_entry")
def resident_credit_business_income_taxed_other(context):
    business_income = fact(
        context,
        "resident_credit_business_income_loss_taxed_other",
        type="money",
        label="6 Business income or loss Amount sourced to and taxed by other taxing authority",
    )
    return value(
        business_income,
        evidence=[
            embedded("6 Business income or loss.................................................. 6"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_15", type="money", mode="copied")
def resident_credit_capital_gain_nys(context):
    capital_gain = fact(
        context,
        "resident_credit_capital_gain_loss_nys",
        type="money",
        label="7 Capital gain or loss Amount reported on New York State return",
    )
    return value(
        capital_gain,
        evidence=[
            embedded("7 Capital gain or loss.......................................................... 7"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def resident_credit_capital_gain_taxed_other(context):
    capital_gain = fact(
        context,
        "resident_credit_capital_gain_loss_taxed_other",
        type="money",
        label="7 Capital gain or loss Amount sourced to and taxed by other taxing authority",
    )
    return value(
        capital_gain,
        evidence=[
            embedded("7 Capital gain or loss.......................................................... 7"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_17", type="money", mode="copied")
def resident_credit_other_gains_losses_nys(context):
    other_gains_losses = fact(
        context,
        "resident_credit_other_gains_losses_nys",
        type="money",
        label="8 Other gains or losses Amount reported on New York State return",
    )
    return value(
        other_gains_losses,
        evidence=[
            embedded("8 Other gains or losses....................................................... 8"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_18", type="money", mode="user_entry")
def resident_credit_other_gains_losses_taxed_other(context):
    other_gains_losses = fact(
        context,
        "resident_credit_other_gains_losses_taxed_other",
        type="money",
        label="8 Other gains or losses Amount sourced to and taxed by other taxing authority",
    )
    return value(
        other_gains_losses,
        evidence=[
            embedded("8 Other gains or losses....................................................... 8"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_19", type="money", mode="copied")
def resident_credit_taxable_ira_distributions_nys(context):
    ira_distributions = fact(
        context,
        "resident_credit_taxable_ira_distributions_nys",
        type="money",
        label="9 Taxable amount of IRA distributions Amount reported on New York State return",
    )
    return value(
        ira_distributions,
        evidence=[
            embedded("9 Taxable amount of IRA distributions................................ 9"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def resident_credit_taxable_ira_distributions_taxed_other(context):
    ira_distributions = fact(
        context,
        "resident_credit_taxable_ira_distributions_taxed_other",
        type="money",
        label="9 Taxable amount of IRA distributions Amount sourced to and taxed by other taxing authority",
    )
    return value(
        ira_distributions,
        evidence=[
            embedded("9 Taxable amount of IRA distributions................................ 9"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_21", type="money", mode="copied")
def resident_credit_taxable_pensions_annuities_nys(context):
    pensions = fact(
        context,
        "resident_credit_taxable_pensions_annuities_nys",
        type="money",
        label="10 Taxable amount of pensions and annuities Amount reported on New York State return",
    )
    return value(
        pensions,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities...................... 10"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_22", type="money", mode="user_entry")
def resident_credit_taxable_pensions_annuities_taxed_other(context):
    pensions = fact(
        context,
        "resident_credit_taxable_pensions_annuities_taxed_other",
        type="money",
        label="10 Taxable amount of pensions and annuities Amount sourced to and taxed by other taxing authority",
    )
    return value(
        pensions,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities...................... 10"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_23", type="money", mode="copied")
def resident_credit_rental_royalties_partnerships_etc_nys(context):
    rental_royalties = fact(
        context,
        "resident_credit_rental_royalties_partnerships_etc_nys",
        type="money",
        label="11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. Amount reported on New York State return",
    )
    return value(
        rental_royalties,
        evidence=[
            embedded("11 Rental real estate, royalties, partnerships,"),
            embedded("S corporations, trusts, etc............................................ 11"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def resident_credit_rental_royalties_partnerships_etc_taxed_other(context):
    rental_royalties = fact(
        context,
        "resident_credit_rental_royalties_partnerships_etc_taxed_other",
        type="money",
        label="11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. Amount sourced to and taxed by other taxing authority",
    )
    return value(
        rental_royalties,
        evidence=[
            embedded("11 Rental real estate, royalties, partnerships,"),
            embedded("S corporations, trusts, etc............................................ 11"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_25", type="money", mode="copied")
def resident_credit_farm_income_loss_nys(context):
    farm_income = fact(
        context,
        "resident_credit_farm_income_loss_nys",
        type="money",
        label="12 Farm income or loss Amount reported on New York State return",
    )
    return value(
        farm_income,
        evidence=[
            embedded("12 Farm income or loss........................................................ 12"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def resident_credit_farm_income_loss_taxed_other(context):
    farm_income = fact(
        context,
        "resident_credit_farm_income_loss_taxed_other",
        type="money",
        label="12 Farm income or loss Amount sourced to and taxed by other taxing authority",
    )
    return value(
        farm_income,
        evidence=[
            embedded("12 Farm income or loss........................................................ 12"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_27", type="money", mode="copied")
def resident_credit_unemployment_compensation_nys(context):
    unemployment = fact(
        context,
        "resident_credit_unemployment_compensation_nys",
        type="money",
        label="13 Unemployment compensation Amount reported on New York State return",
    )
    return value(
        unemployment,
        evidence=[
            embedded("13 Unemployment compensation......................................... 13"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_28", type="money", mode="user_entry")
def resident_credit_unemployment_compensation_taxed_other(context):
    unemployment = fact(
        context,
        "resident_credit_unemployment_compensation_taxed_other",
        type="money",
        label="13 Unemployment compensation Amount sourced to and taxed by other taxing authority",
    )
    return value(
        unemployment,
        evidence=[
            embedded("13 Unemployment compensation......................................... 13"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_29", type="money", mode="copied")
def resident_credit_taxable_social_security_benefits_nys(context):
    social_security = fact(
        context,
        "resident_credit_taxable_social_security_benefits_nys",
        type="money",
        label="14 Taxable amount of Social Security benefits Amount reported on New York State return",
    )
    return value(
        social_security,
        evidence=[
            embedded("14 Taxable amount of Social Security benefits"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def resident_credit_taxable_social_security_benefits_taxed_other(context):
    social_security = fact(
        context,
        "resident_credit_taxable_social_security_benefits_taxed_other",
        type="money",
        label="14 Taxable amount of Social Security benefits Amount sourced to and taxed by other taxing authority",
    )
    return value(
        social_security,
        evidence=[
            embedded("14 Taxable amount of Social Security benefits"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_31", type="money", mode="copied")
def resident_credit_other_income_nys(context):
    other_income = fact(
        context,
        "resident_credit_other_income_nys",
        type="money",
        label="15 Other income Amount reported on New York State return",
    )
    return value(
        other_income,
        evidence=[
            embedded("15 Other income..................................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112r_2025_fill_in.page_1.field_32", type="money", mode="user_entry")
def resident_credit_other_income_taxed_other(context):
    other_income = fact(
        context,
        "resident_credit_other_income_taxed_other",
        type="money",
        label="15 Other income Amount sourced to and taxed by other taxing authority",
    )
    return value(
        other_income,
        evidence=[
            embedded("15 Other income..................................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_33",
    type="money",
    mode="calculated",
    provides="resident_credit_total_income_nys",
)
def resident_credit_total_income_nys(context):
    l1 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_3", type="money", blank="zero")
    l2 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_5", type="money", blank="zero")
    l3 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_7", type="money", blank="zero")
    l4 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_9", type="money", blank="zero")
    l5 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_11", type="money", blank="zero")
    l6 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_13", type="money", blank="zero")
    l7 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_15", type="money", blank="zero")
    l8 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_17", type="money", blank="zero")
    l9 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_19", type="money", blank="zero")
    l10 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_21", type="money", blank="zero")
    l11 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_23", type="money", blank="zero")
    l12 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_25", type="money", blank="zero")
    l13 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_27", type="money", blank="zero")
    l14 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_29", type="money", blank="zero")
    l15 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_31", type="money", blank="zero")
    total = (
        l1 + l2 + l3 + l4 + l5 + l6 + l7 + l8 + l9 + l10 + l11 + l12 + l13 + l14 + l15
    )
    return value(
        total,
        evidence=[
            embedded("16 Add lines 1 through 15....................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_34",
    type="money",
    mode="calculated",
    provides="resident_credit_total_income_taxed_other",
)
def resident_credit_total_income_taxed_other(context):
    l1 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_4", type="money", blank="zero")
    l2 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_6", type="money", blank="zero")
    l3 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_8", type="money", blank="zero")
    l4 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_10", type="money", blank="zero")
    l5 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_12", type="money", blank="zero")
    l6 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_14", type="money", blank="zero")
    l7 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_16", type="money", blank="zero")
    l8 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_18", type="money", blank="zero")
    l9 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_20", type="money", blank="zero")
    l10 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_22", type="money", blank="zero")
    l11 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_24", type="money", blank="zero")
    l12 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_26", type="money", blank="zero")
    l13 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_28", type="money", blank="zero")
    l14 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_30", type="money", blank="zero")
    l15 = field(context, "ny.source_documents.it112r_2025_fill_in.page_1.field_32", type="money", blank="zero")
    total = (
        l1 + l2 + l3 + l4 + l5 + l6 + l7 + l8 + l9 + l10 + l11 + l12 + l13 + l14 + l15
    )
    return value(
        total,
        evidence=[
            embedded("16 Add lines 1 through 15....................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_35",
    type="money",
    mode="copied",
)
def resident_credit_total_federal_adjustments_nys(context):
    adjustments = fact(
        context,
        "resident_credit_total_federal_adjustments_nys",
        type="money",
        label="17 Total federal adjustments to income Amount reported on New York State return",
    )
    return value(
        adjustments,
        evidence=[
            embedded("Total federal adjustments to income................................"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_36",
    type="money",
    mode="user_entry",
)
def resident_credit_total_federal_adjustments_taxed_other(context):
    adjustments = fact(
        context,
        "resident_credit_total_federal_adjustments_taxed_other",
        type="money",
        label="17 Total federal adjustments to income Amount sourced to and taxed by other taxing authority",
    )
    return value(
        adjustments,
        evidence=[
            embedded("Total federal adjustments to income................................"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_37",
    type="money",
    mode="calculated",
    provides="resident_credit_federal_adjusted_gross_income_nys",
)
def resident_credit_federal_adjusted_gross_income_nys(context):
    line_16 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)............................................"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_38",
    type="money",
    mode="calculated",
    provides="resident_credit_federal_adjusted_gross_income_taxed_other",
)
def resident_credit_federal_adjusted_gross_income_taxed_other(context):
    line_16 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_36",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)............................................"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_39",
    type="money",
    mode="copied",
)
def resident_credit_new_york_state_adjustments_nys(context):
    adjustments = fact(
        context,
        "resident_credit_new_york_state_adjustments_nys",
        type="money",
        label="19 New York State adjustments (see instructions) Amount reported on New York State return",
    )
    return value(
        adjustments,
        evidence=[
            embedded("19 New York State adjustments (see instructions)................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_40",
    type="money",
    mode="copied",
)
def resident_credit_new_york_adjusted_gross_income_nys(context):
    agi = semantic_value(context, "new_york_adjusted_gross_income", type="money")
    return value(
        agi,
        evidence=[
            embedded("20 New York State adjusted gross income (see instructions)."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_41",
    type="money",
    mode="calculated",
)
def resident_credit_new_york_state_adjusted_gross_income_taxed_other(context):
    agi = fact(
        context,
        "resident_credit_new_york_state_adjusted_gross_income_taxed_other",
        type="money",
        label="20 New York State adjusted gross income (see instructions) Amount sourced to and taxed by other taxing authority",
    )
    ev = [
        embedded("20 New York State adjusted gross income (see instructions)."),
        embedded("Amount sourced to and taxed"),
        embedded("by other taxing authority"),
    ]
    if agi is not None:
        return value(agi, evidence=ev)
    line_18_other = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_38",
        type="money",
    )
    if line_18_other is not None and line_18_other != dollars(0):
        return value(line_18_other, evidence=ev)
    return no_value(evidence=ev)

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_42",
    type="money",
    mode="copied",
)
def resident_credit_capital_gain_lump_sum_distributions_nys(context):
    dist = fact(
        context,
        "resident_credit_capital_gain_lump_sum_distributions_nys",
        type="money",
        label="21 Capital gain portion of lump-sum distributions (see instr.) Amount reported on New York State return",
    )
    return value(
        dist,
        evidence=[
            embedded("21 Capital gain portion of lump-sum distributions (see instr.)."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_43",
    type="money",
    mode="user_entry",
)
def resident_credit_capital_gain_lump_sum_distributions_taxed_other(context):
    dist = fact(
        context,
        "resident_credit_capital_gain_lump_sum_distributions_taxed_other",
        type="money",
        label="21 Capital gain portion of lump-sum distributions (see instr.) Amount sourced to and taxed by other taxing authority",
    )
    return value(
        dist,
        evidence=[
            embedded("21 Capital gain portion of lump-sum distributions (see instr.)."),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_44",
    type="money",
    mode="calculated",
    provides="resident_credit_nys_agi_plus_lump_sum_distributions_nys",
)
def resident_credit_nys_agi_plus_lump_sum_distributions_nys(context):
    line_20 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    return value(
        line_20 + line_21,
        evidence=[
            embedded("22 Add lines 20 and 21........................................................"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_1.field_45",
    type="money",
    mode="calculated",
    provides="resident_credit_nys_agi_plus_lump_sum_distributions_taxed_other",
)
def resident_credit_nys_agi_plus_lump_sum_distributions_taxed_other(context):
    line_20 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_43",
        type="money",
        blank="zero",
    )
    return value(
        line_20 + line_21,
        evidence=[
            embedded("22 Add lines 20 and 21........................................................"),
            embedded("Amount sourced to and taxed"),
            embedded("by other taxing authority"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def resident_credit_other_state_abbreviation(context):
    state_abbr = fact(
        context,
        "resident_credit_other_state_abbreviation",
        type="text",
        label="23 Enter the two-letter abbreviation of the other state, including the District of Columbia, where tax was paid (see instructions)",
    )
    return value(
        state_abbr,
        evidence=[
            embedded("where tax was paid (see instructions).......................................................................................... 23")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_2",
    type="text",
    mode="user_entry",
)
def resident_credit_other_locality_name(context):
    locality = fact(
        context,
        "resident_credit_other_locality_name",
        type="text",
        label="Also enter the locality name, if applicable Locality name:",
    )
    return value(
        locality,
        evidence=[
            embedded("Also enter the locality name, if applicable Locality name:")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def resident_credit_tax_paid_by_taxpayer(context):
    tax_paid = fact(
        context,
        "resident_credit_tax_paid_by_taxpayer",
        type="money",
        label="24a Taxpayer, including amounts paid on a group (composite) return for the taxpayer (see instructions)",
    )
    return value(
        tax_paid,
        evidence=[
            embedded("return for the taxpayer (see instructions)............................ 24a")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_4",
    type="boolean",
    mode="user_entry",
)
def resident_credit_group_return_indicator(context):
    group_return = fact(
        context,
        "resident_credit_group_return_indicator",
        type="boolean",
        label="If the taxes were paid on a group (composite) return, then mark an X in the box",
    )
    return value(
        group_return,
        evidence=[
            embedded("If the taxes were paid on a group (composite) return, then mark an X in the box...........................................................................")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_5",
    type="text",
    mode="user_entry",
)
def resident_credit_group_ein(context):
    ein = fact(
        context,
        "resident_credit_group_ein",
        type="text",
        label="Enter the group’s EIN",
    )
    return value(
        ein,
        evidence=[
            embedded("Enter the group’s EIN")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def resident_credit_tax_paid_by_entity_ptet(context):
    ptet_tax = fact(
        context,
        "resident_credit_tax_paid_by_entity_ptet",
        type="money",
        label="24b Entity on behalf of the taxpayer that were substantially similar to New York State’s pass-through entity tax (see instructions)",
    )
    return value(
        ptet_tax,
        evidence=[
            embedded("(see instructions) 24b")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="resident_credit_total_tax_imposed",
)
def resident_credit_total_tax_imposed(context):
    line_24a = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_24b = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    return value(
        line_24a + line_24b,
        evidence=[
            embedded("24 Total income tax imposed (add lines 24a and 24b)........................................................................... 24")
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_8",
    type="money",
    mode="copied",
)
def resident_credit_nys_tax_payable(context):
    # Form IT-112-R Line 25: NYS tax payable = IT-201 Line 39 (nys_tax) minus Line 40 (nys_household_credit).
    nys_tax = semantic_value(context, "nys_tax", type="money")
    if nys_tax is not None:
        hh_credit = semantic_value(
            context, "nys_household_credit", type="money", blank="zero"
        )
        tax_payable = max(dollars(0), nys_tax - hh_credit)
    else:
        tax_payable = fact(
            context,
            "resident_credit_nys_tax_payable",
            type="money",
            label="25 New York State tax payable (see instructions)",
        )
    if tax_payable is None:
        return no_value(
            evidence=[
                embedded(
                    "25 New York State tax payable (see instructions)................................................................................. 25"
                )
            ]
        )
    return value(
        tax_payable,
        evidence=[
            embedded(
                "25 New York State tax payable (see instructions)................................................................................. 25"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_9",
    type="rate",
    mode="calculated",
    provides="resident_credit_allocation_percentage",
)
def resident_credit_allocation_percentage(context):
    line_22_a = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_22_b = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_1.field_45",
        type="money",
        blank="zero",
    )
    source = embedded(
        "26 Divide line 22, column B, by line 22, column A (round to the fourth decimal place; see instructions)..... 26"
    )
    instr = instruction(
        "ny.source_documents.it112ri_2025.section_0007",
        "Line 26: Round to the fourth decimal place. For example, if the\namount on line 22 in column B was $12,000 and the amount on\nline 22 in column A was $36,000, the result would be 0.3333.\nEnter this decimal on line 26; do not convert to a percentage.",
    )
    if line_22_a <= dollars(0):
        return no_value(evidence=[source, instr])
    raw_ratio = line_22_b / line_22_a
    clamped = min(1.0, max(0.0, raw_ratio))
    return value(round_rate(clamped, 4), evidence=[source, instr])

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="resident_credit_tentative_credit",
)
def resident_credit_tentative_credit(context):
    line_25 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_9",
        type="rate",
    )
    source = embedded(
        "27 Multiply line 25 by line 26.............................................................................................................. 27"
    )
    if line_26 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_25 * line_26), evidence=[source])

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="resident_credit_tax_imposed_or_tentative_lesser",
)
def resident_credit_tax_imposed_or_tentative_lesser(context):
    line_24 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_10",
        type="money",
    )
    source = embedded(
        "28 Enter amount from line 24 or line 27, whichever is less (see instructions)......................................... 28"
    )
    if line_27 is None:
        return no_value(evidence=[source])
    return value(min(line_24, line_27), evidence=[source])

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def resident_credit_additional_forms_total(context):
    total = fact(
        context,
        "resident_credit_additional_forms_total",
        type="money",
        label="29 Total line 28 amounts from additional Forms IT-112-R and line 44 amounts from Forms IT-112-C, if any (see instructions)",
    )
    return value(
        total,
        evidence=[
            embedded(
                "29 Total line 28 amounts from additional Forms IT-112-R and line 44 amounts from"
            ),
            embedded("Forms IT-112-C, if any (see instructions) 29"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_13",
    type="money",
    mode="calculated",
    provides="resident_credit_total_credit_computed",
)
def resident_credit_total_credit_computed(context):
    line_28 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_11",
        type="money",
    )
    line_29 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_12",
        type="money",
    )
    ev = [
        embedded(
            "30 Add lines 28 and 29 ..................................................................................................................... 30"
        )
    ]
    if line_28 is None and line_29 is None:
        return no_value(evidence=ev)
    return value(
        (line_28 or dollars(0)) + (line_29 or dollars(0)),
        evidence=ev,
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_14",
    type="money",
    mode="copied",
)
def resident_credit_tax_due_before_credits(context):
    # Form IT-112-R Line 31: use Form IT-237 if filed, otherwise Form IT-201 Line 39 (nys_tax).
    tax_due = semantic_value(context, "tax_due_before_credits", type="money")
    if tax_due is None:
        tax_due = semantic_value(context, "nys_tax", type="money")
    return value(
        tax_due,
        evidence=[
            embedded(
                "31 Tax due before credits (see instructions) ........................................................................................ 31"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def resident_credit_other_credits_prior(context):
    credits_prior = fact(
        context,
        "resident_credit_other_credits_prior",
        type="money",
        label="32 Other credits that you applied before this credit (see instructions)",
    )
    return value(
        credits_prior,
        evidence=[
            embedded(
                "32 Other credits that you applied before this credit (see instructions) ................................................. 32"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="resident_credit_tax_less_prior_credits",
)
def resident_credit_tax_less_prior_credits(context):
    line_31 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_15",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_31 - line_32),
        evidence=[
            embedded(
                "33 Subtract line 32 from line 31 ........................................................................................................ 33"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="resident_credit_allowable",
)
def resident_credit_allowable(context):
    line_30 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_13",
        type="money",
    )
    ev = [
        embedded(
            "34 Enter the amount from line 30 or line 33, whichever is less (see instructions) ............................... 34"
        )
    ]
    if line_30 is None:
        return no_value(evidence=ev)
    line_33 = field(
        context,
        "ny.source_documents.it112r_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), min(line_30, line_33)),
        evidence=ev,
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def resident_credit_other_tax_withheld_estimated_payments(context):
    prepayments = fact(
        context,
        "resident_credit_other_tax_withheld_estimated_payments",
        type="money",
        label="35 Enter the total amount of tax withheld for and/or amount of estimated tax payments made to the other state, local government, or the District of Columbia (see instructions)",
    )
    return value(
        prepayments,
        evidence=[
            embedded(
                "35 Enter the total amount of tax withheld for and/or amount of estimated tax payments made"
            ),
            embedded(
                "to the other state, local government, or the District of Columbia (see instructions)..................... 35"
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_19",
    type="money",
    mode="user_entry",
)
def resident_credit_other_tax_overpayment(context):
    overpayment = fact(
        context,
        "resident_credit_other_tax_overpayment",
        type="money",
        label="36 Enter the amount of overpayment, if any, shown on the return you filed with the other state, local government, or the District of Columbia (see instructions)",
    )
    return value(
        overpayment,
        evidence=[
            embedded(
                "36 Enter the amount of overpayment, if any, shown on the return you filed with the other"
            ),
            embedded(
                "state, local government, or the District of Columbia (see instructions)........................................ 36"
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it112r_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def resident_credit_other_tax_balance_due(context):
    balance_due = fact(
        context,
        "resident_credit_other_tax_balance_due",
        type="money",
        label="37 Enter the balance due, if any, shown on the return you filed with the other state, local government, or the District of Columbia (see instructions)",
    )
    return value(
        balance_due,
        evidence=[
            embedded(
                "37 Enter the balance due, if any, shown on the return you filed with the other state,"
            ),
            embedded(
                "local government, or the District of Columbia (see instructions).................................................. 37"
            ),
        ],
    )
