@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_1", type="text", mode="copied")
def names_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    return value(name, evidence=[embedded("Names as shown on return")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_2", type="text", mode="copied")
def identifying_number_as_shown_on_return(context):
    ident_num = fact(context, "taxpayer_id", type="text", label="Social Security or employer identification number")
    return value(ident_num, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_3", type="money", mode="copied")
def wages_salaries_tips_nys_reported(context):
    amount = fact(context, "wages_salaries_tips.nys", type="money", label="1 Wages, salaries, tips, etc. - Amount reported on New York State return")
    return value(amount, evidence=[embedded("1 Wages, salaries, tips, etc."), embedded("Amount reported on"), embedded("New York State return")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_4", type="money", mode="user_entry")
def wages_salaries_tips_canadian_province(context):
    amount = fact(context, "wages_salaries_tips_canadian_province", type="money", label="1 Wages, salaries, tips, etc. - Amount sourced to and taxed by the Canadian province")
    return value(amount, evidence=[embedded("1 Wages, salaries, tips, etc."), embedded("Amount sourced to and taxed"), embedded("by the Canadian province")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_5", type="money", mode="copied")
def taxable_interest_income_nys_reported(context):
    amount = fact(context, "taxable_interest_income.nys", type="money", label="2 Taxable interest income - Amount reported on New York State return")
    return value(amount, evidence=[embedded("2 Taxable interest income"), embedded("Amount reported on"), embedded("New York State return")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_6", type="money", mode="user_entry")
def taxable_interest_income_canadian_province(context):
    amount = fact(context, "taxable_interest_income_canadian_province", type="money", label="2 Taxable interest income - Amount sourced to and taxed by the Canadian province")
    return value(amount, evidence=[embedded("2 Taxable interest income"), embedded("Amount sourced to and taxed"), embedded("by the Canadian province")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_7", type="money", mode="copied")
def ordinary_dividends_nys_reported(context):
    amount = fact(context, "ordinary_dividends.nys", type="money", label="3 Ordinary dividends - Amount reported on New York State return")
    return value(amount, evidence=[embedded("3 Ordinary dividends"), embedded("Amount reported on"), embedded("New York State return")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_8", type="money", mode="user_entry")
def ordinary_dividends_canadian_province(context):
    amount = fact(context, "ordinary_dividends_canadian_province", type="money", label="3 Ordinary dividends - Amount sourced to and taxed by the Canadian province")
    return value(amount, evidence=[embedded("3 Ordinary dividends"), embedded("Amount sourced to and taxed"), embedded("by the Canadian province")])

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_9", type="money", mode="copied")
def taxable_refunds_credits_offsets_state_local_income_taxes_nys_reported(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_state_local_income_taxes_nys",
        type="money",
        label="4 Taxable refunds, credits, or offsets of state and local income taxes - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def taxable_refunds_credits_offsets_state_local_income_taxes_canadian_province(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_state_local_income_taxes_canadian_province",
        type="money",
        label="4 Taxable refunds, credits, or offsets of state and local income taxes - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_11", type="money", mode="copied")
def alimony_received_nys_reported(context):
    amount = fact(
        context,
        "alimony_received.nys",
        type="money",
        label="5 Alimony received - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("5 Alimony received............................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def alimony_received_canadian_province(context):
    amount = fact(
        context,
        "alimony_received_canadian_province",
        type="money",
        label="5 Alimony received - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("5 Alimony received............................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_13", type="money", mode="copied")
def business_income_loss_nys_reported(context):
    amount = fact(
        context,
        "business_income_loss_nys",
        type="money",
        label="6 Business income or loss - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Business income or loss.................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_14", type="money", mode="user_entry")
def business_income_loss_canadian_province(context):
    amount = fact(
        context,
        "business_income_loss_canadian_province",
        type="money",
        label="6 Business income or loss - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Business income or loss.................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_15", type="money", mode="copied")
def capital_gain_loss_nys_reported(context):
    amount = fact(
        context,
        "capital_gain_loss_nys",
        type="money",
        label="7 Capital gain or loss - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("7  Capital gain or loss.........................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def capital_gain_loss_canadian_province(context):
    amount = fact(
        context,
        "capital_gain_loss_canadian_province",
        type="money",
        label="7 Capital gain or loss - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("7  Capital gain or loss.........................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_17", type="money", mode="copied")
def other_gains_losses_nys_reported(context):
    amount = fact(
        context,
        "other_gains_losses_nys",
        type="money",
        label="8 Other gains or losses - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("8 Other gains or losses......................................................."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_18", type="money", mode="user_entry")
def other_gains_losses_canadian_province(context):
    amount = fact(
        context,
        "other_gains_losses_canadian_province",
        type="money",
        label="8 Other gains or losses - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("8 Other gains or losses......................................................."),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_19", type="money", mode="copied")
def taxable_amount_ira_distributions_nys_reported(context):
    amount = fact(
        context,
        "taxable_amount_ira_distributions_nys",
        type="money",
        label="9 Taxable amount of IRA distributions - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("9 Taxable amount of IRA distributions................................"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def taxable_amount_ira_distributions_canadian_province(context):
    amount = fact(
        context,
        "taxable_amount_ira_distributions_canadian_province",
        type="money",
        label="9 Taxable amount of IRA distributions - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("9 Taxable amount of IRA distributions................................"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_21", type="money", mode="copied")
def taxable_amount_pensions_annuities_nys_reported(context):
    amount = fact(
        context,
        "taxable_amount_pensions_annuities_nys",
        type="money",
        label="10 Taxable amount of pensions and annuities - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_22", type="money", mode="user_entry")
def taxable_amount_pensions_annuities_canadian_province(context):
    amount = fact(
        context,
        "taxable_amount_pensions_annuities_canadian_province",
        type="money",
        label="10 Taxable amount of pensions and annuities - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_23", type="money", mode="copied")
def rental_real_estate_royalties_partnerships_trusts_nys_reported(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_trusts_nys",
        type="money",
        label="11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("11 Rental real estate, royalties, partnerships,"),
            embedded("S corporations, trusts, etc."),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def rental_real_estate_royalties_partnerships_trusts_canadian_province(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_trusts_canadian_province",
        type="money",
        label="11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("11 Rental real estate, royalties, partnerships,"),
            embedded("S corporations, trusts, etc."),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_25", type="money", mode="copied")
def farm_income_loss_nys_reported(context):
    amount = fact(
        context,
        "farm_income_loss_nys",
        type="money",
        label="12 Farm income or loss - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Farm income or loss"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def farm_income_loss_canadian_province(context):
    amount = fact(
        context,
        "farm_income_loss_canadian_province",
        type="money",
        label="12 Farm income or loss - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Farm income or loss"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_27", type="money", mode="copied")
def unemployment_compensation_nys_reported(context):
    amount = fact(
        context,
        "unemployment_compensation.nys",
        type="money",
        label="13 Unemployment compensation - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Unemployment compensation"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_28", type="money", mode="user_entry")
def unemployment_compensation_canadian_province(context):
    amount = fact(
        context,
        "unemployment_compensation_canadian_province",
        type="money",
        label="13 Unemployment compensation - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("13 Unemployment compensation"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_29", type="money", mode="copied")
def taxable_amount_social_security_benefits_nys_reported(context):
    amount = fact(
        context,
        "taxable_amount_social_security_benefits_nys",
        type="money",
        label="14 Taxable amount of Social Security benefits - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("14 Taxable amount of Social Security benefits"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def taxable_amount_social_security_benefits_canadian_province(context):
    amount = fact(
        context,
        "taxable_amount_social_security_benefits_canadian_province",
        type="money",
        label="14 Taxable amount of Social Security benefits - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("14 Taxable amount of Social Security benefits"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_31", type="money", mode="copied")
def other_income_nys_reported(context):
    amount = fact(
        context,
        "other_income.nys",
        type="money",
        label="15 Other income - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("15 Other income................................................................... 15"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_32", type="money", mode="user_entry")
def other_income_canadian_province(context):
    amount = fact(
        context,
        "other_income_canadian_province",
        type="money",
        label="15 Other income - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("15 Other income................................................................... 15"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_33", type="money", mode="calculated", provides="total_income_nys")
def total_income_nys(context):
    f3 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_3", type="money", blank="zero")
    f5 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_5", type="money", blank="zero")
    f7 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_7", type="money", blank="zero")
    f9 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_9", type="money", blank="zero")
    f11 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_11", type="money", blank="zero")
    f13 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_13", type="money", blank="zero")
    f15 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_15", type="money", blank="zero")
    f17 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_17", type="money", blank="zero")
    f19 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_19", type="money", blank="zero")
    f21 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_21", type="money", blank="zero")
    f23 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_23", type="money", blank="zero")
    f25 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_25", type="money", blank="zero")
    f27 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_27", type="money", blank="zero")
    f29 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_29", type="money", blank="zero")
    f31 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_31", type="money", blank="zero")
    total = f3 + f5 + f7 + f9 + f11 + f13 + f15 + f17 + f19 + f21 + f23 + f25 + f27 + f29 + f31
    return value(
        total,
        evidence=[
            embedded("16 Add lines 1 through 15..................................................... 16"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_34", type="money", mode="calculated", provides="total_income_canadian_province")
def total_income_canadian_province(context):
    f4 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_4", type="money", blank="zero")
    f6 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_6", type="money", blank="zero")
    f8 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_8", type="money", blank="zero")
    f10 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_10", type="money", blank="zero")
    f12 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_12", type="money", blank="zero")
    f14 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_14", type="money", blank="zero")
    f16 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_16", type="money", blank="zero")
    f18 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_18", type="money", blank="zero")
    f20 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_20", type="money", blank="zero")
    f22 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_22", type="money", blank="zero")
    f24 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_24", type="money", blank="zero")
    f26 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_26", type="money", blank="zero")
    f28 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_28", type="money", blank="zero")
    f30 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_30", type="money", blank="zero")
    f32 = field(context, "ny.source_documents.it112c_2025_fill_in.page_1.field_32", type="money", blank="zero")
    total = f4 + f6 + f8 + f10 + f12 + f14 + f16 + f18 + f20 + f22 + f24 + f26 + f28 + f30 + f32
    return value(
        total,
        evidence=[
            embedded("16 Add lines 1 through 15..................................................... 16"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_35", type="money", mode="copied")
def total_federal_adjustments_to_income_nys_reported(context):
    amount = fact(
        context,
        "total_federal_adjustments_to_income.nys",
        type="money",
        label="17 Total federal adjustments to income - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("17 Total federal adjustments to income................................ 17"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(target="ny.source_documents.it112c_2025_fill_in.page_1.field_36", type="money", mode="user_entry")
def total_federal_adjustments_to_income_canadian_province(context):
    amount = fact(
        context,
        "total_federal_adjustments_to_income_canadian_province",
        type="money",
        label="17 Total federal adjustments to income - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("17 Total federal adjustments to income................................ 17"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_37",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income_nys",
)
def federal_adjusted_gross_income_nys(context):
    line_16 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)............................................. 18"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_38",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income_canadian_province",
)
def federal_adjusted_gross_income_canadian_province(context):
    line_16 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_36",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)............................................. 18"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_39",
    type="money",
    mode="copied",
)
def new_york_state_adjustments_nys(context):
    amount = fact(
        context,
        "new_york_state_adjustments_nys",
        type="money",
        label="19 New York State adjustments (see instructions) - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("19 New York State adjustments (see instructions).................. 19"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_40",
    type="money",
    mode="copied",
)
def new_york_state_adjusted_gross_income_nys(context):
    amount = semantic_value(
        context,
        "new_york_adjusted_gross_income",
        type="money",
    )
    return value(
        amount,
        evidence=[
            embedded("20 New York State adjusted gross income (see instructions).. 20"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_41",
    type="money",
    mode="calculated",
)
def new_york_state_adjusted_gross_income_canadian_province(context):
    ev = [
        embedded("20 New York State adjusted gross income (see instructions).. 20"),
        embedded("Amount sourced to and taxed"),
        embedded("by the Canadian province"),
    ]
    amount = fact(
        context,
        "new_york_state_adjusted_gross_income_canadian_province",
        type="money",
        label="20 New York State adjusted gross income (see instructions) - Amount sourced to and taxed by the Canadian province",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    line_18_can = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_38",
        type="money",
    )
    if line_18_can is not None and line_18_can != dollars(0):
        return value(line_18_can, evidence=ev)
    return no_value(evidence=ev)

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_42",
    type="money",
    mode="copied",
)
def capital_gain_lump_sum_distributions_nys_reported(context):
    amount = fact(
        context,
        "capital_gain_lump_sum_distributions_nys",
        type="money",
        label="21 Capital gain portion of lump-sum distributions (see instr.) - Amount reported on New York State return",
    )
    return value(
        amount,
        evidence=[
            embedded("21  Capital gain portion of lump-sum distributions (see instr.)... 21"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_43",
    type="money",
    mode="user_entry",
)
def capital_gain_lump_sum_distributions_canadian_province(context):
    amount = fact(
        context,
        "capital_gain_lump_sum_distributions_canadian_province",
        type="money",
        label="21 Capital gain portion of lump-sum distributions (see instr.) - Amount sourced to and taxed by the Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("21  Capital gain portion of lump-sum distributions (see instr.)... 21"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_44",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_plus_lump_sum_distributions_nys",
)
def adjusted_gross_income_plus_lump_sum_distributions_nys(context):
    line_20 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    return value(
        line_20 + line_21,
        evidence=[
            embedded("22 Add lines 20 and 21......................................................... 22"),
            embedded("Amount reported on"),
            embedded("New York State return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_1.field_45",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_plus_lump_sum_distributions_canadian_province",
)
def adjusted_gross_income_plus_lump_sum_distributions_canadian_province(context):
    line_20 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_43",
        type="money",
        blank="zero",
    )
    return value(
        line_20 + line_21,
        evidence=[
            embedded("22 Add lines 20 and 21......................................................... 22"),
            embedded("Amount sourced to and taxed"),
            embedded("by the Canadian province"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def canadian_province_abbreviation(context):
    abbrev = fact(
        context,
        "canadian_province_abbreviation",
        type="text",
        label="23 Enter the two-letter abbreviation of the Canadian province where tax was paid (see instr.)",
    )
    return value(
        abbrev,
        evidence=[
            embedded("23 Enter the two-letter abbreviation of the Canadian province where tax was paid (see instr.) ......... 23"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def form_1116_line_9_income_taxes_canadian_province(context):
    amount = fact(
        context,
        "form_1116_line_9_income_taxes_canadian_province",
        type="money",
        label="24 Enter the amount from federal Form 1116, line 9, pertaining to this year’s income taxes imposed by the above Canadian province (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("24 Enter the amount from federal Form 1116, line 9, pertaining to this year’s income taxes"),
            embedded("imposed by the above Canadian province (see instructions)....................................................... 24"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def form_1116_line_12_reduction_foreign_taxes_canadian_province(context):
    amount = fact(
        context,
        "form_1116_line_12_reduction_foreign_taxes_canadian_province",
        type="money",
        label="25 Enter the amount from federal Form 1116, line 12, pertaining to the reduction in foreign taxes paid to the above Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("25 Enter the amount from federal Form 1116, line 12,"),
            embedded("pertaining to the reduction in foreign taxes paid to"),
            embedded("the above Canadian province........................................ 25"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def taxes_carried_back_claimed_federal_credit(context):
    amount = fact(
        context,
        "taxes_carried_back_claimed_federal_credit",
        type="money",
        label="26 Enter the amount from line 24 that was carried back and claimed as a credit for federal purposes",
    )
    return value(
        amount,
        evidence=[
            embedded("26 Enter the amount from line 24 that was carried back and"),
            embedded("claimed as a credit for federal purposes....................... 26"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_5",
    type="money",
    mode="calculated",
    provides="reduction_and_carried_back_taxes_total",
)
def reduction_and_carried_back_taxes_total(context):
    line_25 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )
    return value(
        line_25 + line_26,
        evidence=[
            embedded("27 Add lines 25 and 26...................................................................................................................... 27"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_6",
    type="money",
    mode="calculated",
    provides="canadian_taxes_paid_after_reduction",
)
def canadian_taxes_paid_after_reduction(context):
    line_24 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_5",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_24 - line_27),
        evidence=[
            embedded("28 Subtract line 27 from line 24......................................................................................................... 28"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def form_1116_line_10_prior_years_carryover_canadian_province(context):
    amount = fact(
        context,
        "form_1116_line_10_prior_years_carryover_canadian_province",
        type="money",
        label="29 Enter the amount from federal Form 1116, line 10, pertaining to carryover of taxes paid for prior years to the above Canadian province (submit a copy of federal Forms 1116)",
    )
    return value(
        amount,
        evidence=[
            embedded("29 Enter the amount from federal Form 1116, line 10, pertaining to carryover of taxes paid for"),
            embedded("prior years to the above Canadian province (submit a copy of federal Forms 1116) ...................... 29"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="total_canadian_taxes_current_and_carryover",
)
def total_canadian_taxes_current_and_carryover(context):
    line_28 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_7",
        type="money",
        blank="zero",
    )
    return value(
        line_28 + line_29,
        evidence=[
            embedded("30 Add lines 28 and 29...................................................................................................................... 30"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def form_1116_line_24_foreign_tax_credit_canadian_province(context):
    amount = fact(
        context,
        "form_1116_line_24_foreign_tax_credit_canadian_province",
        type="money",
        label="31 Enter the amount from federal Form 1116, line 24, pertaining to this year’s foreign tax credit for taxes paid to the above Canadian province",
    )
    return value(
        amount,
        evidence=[
            embedded("31 Enter the amount from federal Form 1116, line 24, pertaining to this year’s foreign tax credit"),
            embedded("for taxes paid to the above Canadian province......................................................................... 31"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="canadian_taxes_exceeding_federal_credit",
)
def canadian_taxes_exceeding_federal_credit(context):
    line_30 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_9",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_30 - line_31),
        evidence=[
            embedded("32 Subtract line 31 from line 30......................................................................................................... 32"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_11",
    type="money",
    mode="copied",
)
def nys_tax_payable(context):
    amount = fact(
        context,
        "nys_tax_payable",
        type="money",
        label="33 New York State tax payable (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("33 New York State tax payable (see instructions) ................................................................................ 33"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_12",
    type="rate",
    mode="calculated",
    provides="income_percentage_canadian_province",
)
def income_percentage_canadian_province(context):
    line_22_col_a = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_44",
        type="money",
    )
    line_22_col_b = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_1.field_45",
        type="money",
    )
    source = embedded("34 Divide line 22, column B, by line 22, column A (round to the fourth decimal place; see instructions)....... 34")
    if line_22_col_a is None or line_22_col_b is None or line_22_col_a <= 0:
        return no_value(evidence=[source])
    ratio = line_22_col_b / line_22_col_a
    if ratio > 1:
        ratio = 1
    if ratio < 0:
        ratio = 0
    return value(round_rate(ratio, 4), evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_13",
    type="money",
    mode="calculated",
    provides="tax_allocated_canadian_province",
)
def tax_allocated_canadian_province(context):
    line_33 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_11",
        type="money",
    )
    line_34 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_12",
        type="rate",
    )
    source = embedded("35 Multiply line 33 by line 34.............................................................................................................. 35")
    if line_33 is None or line_34 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_33 * line_34), evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="tentative_resident_credit",
)
def tentative_resident_credit(context):
    line_28 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_6",
        type="money",
    )
    line_32 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_10",
        type="money",
    )
    line_35 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_13",
        type="money",
    )
    source = embedded("36 Tentative credit (enter the lesser of line 28, 32, or 35)........................................................................ 36")
    if line_28 is None or line_32 is None or line_35 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), min(line_28, line_32, line_35)), evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_15",
    type="money",
    mode="copied",
)
def carryover_taxes_prior_years_canadian_province_line_37(context):
    amount = fact(
        context,
        "carryover_taxes_prior_years_canadian_province_line_37",
        type="money",
        label="37 Enter the amount from line 29",
    )
    return value(
        amount,
        evidence=[
            embedded("37 Enter the amount from line 29........................................... 37"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_16",
    type="money",
    mode="copied",
)
def foreign_tax_credit_canadian_province_line_38(context):
    amount = fact(
        context,
        "foreign_tax_credit_canadian_province_line_38",
        type="money",
        label="38 Enter the amount from line 31",
    )
    return value(
        amount,
        evidence=[
            embedded("38 Enter the amount from line 31........................................... 38"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="excess_prior_years_carryover_over_foreign_tax_credit",
)
def excess_prior_years_carryover_over_foreign_tax_credit(context):
    line_37 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_15",
        type="money",
    )
    line_38 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    source = embedded("39 Subtract line 38 from line 37 (if line 38 is more than line 37, leave blank) .......................................... 39")
    if line_37 is None or line_38 > line_37:
        return no_value(evidence=[source])
    return value(line_37 - line_38, evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="tentative_credit_plus_excess_carryover",
)
def tentative_credit_plus_excess_carryover(context):
    line_36 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_39 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_17",
        type="money",
        blank="zero",
    )
    return value(
        line_36 + line_39,
        evidence=[
            embedded("40 Add lines 36 and 39...................................................................................................................... 40"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_19",
    type="money",
    mode="user_entry",
)
def prior_years_resident_credit_claimed_canadian_provinces(context):
    amount = fact(
        context,
        "prior_years_resident_credit_claimed_canadian_provinces",
        type="money",
        label="41 Enter the prior-years resident credit claimed on Forms IT-112-R or IT-112-C for taxes paid to Canadian provinces (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("41 Enter the prior-years resident credit claimed on Forms IT-112-R or IT-112-C for taxes paid"),
            embedded("to Canadian provinces (see instructions) .................................................................................... 41"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_20",
    type="money",
    mode="calculated",
    provides="addback_resident_credit",
)
def addback_resident_credit(context):
    line_40 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_19",
        type="money",
        blank="zero",
    )
    source = embedded("42 If line 41 is more than line 40, subtract line 40 from line 41. This is your addback of")
    follow = embedded("resident credit (see instructions; do not make any entries on lines 43 through 50) ............................. 42")
    if line_41 > line_40:
        return value(line_41 - line_40, evidence=[source, follow])
    return no_value(evidence=[source, follow])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_21",
    type="money",
    mode="calculated",
    provides="tentative_credit_after_prior_year_adjustments",
)
def tentative_credit_after_prior_year_adjustments(context):
    line_40 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_19",
        type="money",
        blank="zero",
    )
    source = embedded("43 If line 41 is less than (or equal to) line 40, subtract line 41 from line 40")
    if line_41 <= line_40:
        return value(line_40 - line_41, evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_22",
    type="money",
    mode="calculated",
    provides="allowable_resident_credit",
)
def allowable_resident_credit(context):
    line_36 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_14",
        type="money",
    )
    line_43 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_21",
        type="money",
    )
    source = embedded("44 Enter the amount from line 36 or line 43, whichever is less (see instructions)")
    if line_36 is None or line_43 is None:
        return no_value(evidence=[source])
    return value(min(line_36, line_43), evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_23",
    type="money",
    mode="copied",
)
def resident_credit_additional_forms(context):
    amount = fact(
        context,
        "resident_credit_additional_forms",
        type="money",
        label="45 Total line 44 amounts from additional Forms IT-112-C and line 28 amounts from Forms IT-112-R, if any (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("45 Total line 44 amounts from additional Forms IT-112-C and line 28 amounts"),
            embedded("from Forms IT-112-R, if any (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="total_resident_credit",
)
def total_resident_credit(context):
    line_44 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_22",
        type="money",
    )
    line_45 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_23",
        type="money",
        blank="zero",
    )
    source = embedded("46 Add lines 44 and 45")
    if line_44 is None:
        return no_value(evidence=[source])
    return value(line_44 + line_45, evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_25",
    type="money",
    mode="copied",
)
def tax_due_before_credits(context):
    # Form IT-112-C Line 47: use Form IT-237 if filed, otherwise Form IT-201 Line 39 (nys_tax).
    amount = semantic_value(
        context,
        "tax_due_before_credits",
        type="money",
    )
    if amount is None:
        amount = semantic_value(context, "nys_tax", type="money")
    return value(
        amount,
        evidence=[
            embedded("47 Tax due before credits (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry",
)
def other_credits_applied_before_credit(context):
    amount = fact(
        context,
        "other_credits_applied_before_credit",
        type="money",
        label="48 Other credits that you applied before this credit (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("48 Other credits that you applied before this credit (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_27",
    type="money",
    mode="calculated",
    provides="tax_less_other_credits",
)
def tax_less_other_credits(context):
    line_47 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_25",
        type="money",
    )
    line_48 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_26",
        type="money",
        blank="zero",
    )
    source = embedded("49 Subtract line 48 from line 47")
    if line_47 is None:
        return no_value(evidence=[source])
    return value(line_47 - line_48, evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_2.field_28",
    type="money",
    mode="calculated",
    provides="resident_credit_applied",
)
def resident_credit_applied(context):
    line_46 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_24",
        type="money",
    )
    line_49 = field(
        context,
        "ny.source_documents.it112c_2025_fill_in.page_2.field_27",
        type="money",
    )
    source = embedded("50 Enter the amount from line 46 or line 49, whichever is less (see instructions)")
    if line_46 is None or line_49 is None:
        return no_value(evidence=[source])
    return value(min(line_46, line_49), evidence=[source])

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_1",
    type="money",
    mode="user_entry",
)
def provincial_tax(context):
    amount = fact(
        context,
        "provincial_tax",
        type="money",
        label="51 Enter the amount of your provincial tax",
    )
    return value(
        amount,
        evidence=[
            embedded("51 Enter the amount of your provincial tax........................................................................................ 51"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_2",
    type="money",
    mode="user_entry",
)
def total_tax_payable_canada(context):
    amount = fact(
        context,
        "total_tax_payable_canada",
        type="money",
        label="52 Enter your total tax payable (see instructions) - Canada",
    )
    return value(
        amount,
        evidence=[
            embedded("52 Enter your total tax payable (see instructions)..................... 52"),
            embedded("Canada"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_3",
    type="money",
    mode="user_entry",
)
def total_tax_payable_quebec(context):
    amount = fact(
        context,
        "total_tax_payable_quebec",
        type="money",
        label="52 Enter your total tax payable (see instructions) - Quebec",
    )
    return value(
        amount,
        evidence=[
            embedded("52 Enter your total tax payable (see instructions)..................... 52"),
            embedded("Quebec"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_4",
    type="money",
    mode="user_entry",
)
def prepayments_canada(context):
    amount = fact(
        context,
        "prepayments_canada",
        type="money",
        label="53 Enter the amount of your prepayments (see instructions) - Canada",
    )
    return value(
        amount,
        evidence=[
            embedded("53 Enter the amount of your prepayments (see instructions)..... 53"),
            embedded("Canada"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_5",
    type="money",
    mode="user_entry",
)
def prepayments_quebec(context):
    amount = fact(
        context,
        "prepayments_quebec",
        type="money",
        label="53 Enter the amount of your prepayments (see instructions) - Quebec",
    )
    return value(
        amount,
        evidence=[
            embedded("53 Enter the amount of your prepayments (see instructions)..... 53"),
            embedded("Quebec"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_6",
    type="money",
    mode="user_entry",
)
def overpayment_canada(context):
    amount = fact(
        context,
        "overpayment_canada",
        type="money",
        label="54 Enter the amount of overpayment, if any, shown on the return you filed with Canada or Quebec - Canada",
    )
    return value(
        amount,
        evidence=[
            embedded("54 Enter the amount of overpayment, if any, shown on the"),
            embedded("return you filed with Canada or Quebec........................ 54"),
            embedded("Canada"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_7",
    type="money",
    mode="user_entry",
)
def overpayment_quebec(context):
    amount = fact(
        context,
        "overpayment_quebec",
        type="money",
        label="54 Enter the amount of overpayment, if any, shown on the return you filed with Canada or Quebec - Quebec",
    )
    return value(
        amount,
        evidence=[
            embedded("54 Enter the amount of overpayment, if any, shown on the"),
            embedded("return you filed with Canada or Quebec........................ 54"),
            embedded("Quebec"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_8",
    type="money",
    mode="user_entry",
)
def balance_due_canada(context):
    amount = fact(
        context,
        "balance_due_canada",
        type="money",
        label="55 Enter the balance due, if any, shown on the return you filed with Canada or Quebec (see instructions) - Canada",
    )
    return value(
        amount,
        evidence=[
            embedded("55 Enter the balance due, if any, shown on the return"),
            embedded("you filed with Canada or Quebec (see instructions)......... 55"),
            embedded("Canada"),
        ],
    )

@field_rule(
    target="ny.source_documents.it112c_2025_fill_in.page_3.field_9",
    type="money",
    mode="user_entry",
)
def balance_due_quebec(context):
    amount = fact(
        context,
        "balance_due_quebec",
        type="money",
        label="55 Enter the balance due, if any, shown on the return you filed with Canada or Quebec (see instructions) - Quebec",
    )
    return value(
        amount,
        evidence=[
            embedded("55 Enter the balance due, if any, shown on the return"),
            embedded("you filed with Canada or Quebec (see instructions)......... 55"),
            embedded("Quebec"),
        ],
    )
