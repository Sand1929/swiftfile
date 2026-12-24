@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_and_spouse_names(context):
    names = fact(
        context,
        "taxpayer_and_spouse_names",
        type="text",
        label="Names as shown on return",
    )
    return value(names, evidence=[embedded("Names as shown on return")])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_copied(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def change_of_residence_nyc(context):
    res_type = choice(
        context,
        "change_of_residence_type",
        label="Change of city resident status",
        options={
            "nyc": "New York City change of residence – Complete Parts 1, 2, 3, and 4.",
            "yonkers": "Yonkers change of residence – Complete Parts 1 and 5.",
            "nyc_and_yonkers": "New York City and Yonkers change of residence – Complete the entire form.",
        },
    )
    ev = embedded("New York City change of residence – Complete Parts 1, 2, 3, and 4.")
    if res_type == "nyc":
        return value("nyc", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def change_of_residence_yonkers(context):
    res_type = choice(
        context,
        "change_of_residence_type",
        label="Change of city resident status",
        options={
            "nyc": "New York City change of residence – Complete Parts 1, 2, 3, and 4.",
            "yonkers": "Yonkers change of residence – Complete Parts 1 and 5.",
            "nyc_and_yonkers": "New York City and Yonkers change of residence – Complete the entire form.",
        },
    )
    ev = embedded("Yonkers change of residence – Complete Parts 1 and 5.")
    if res_type == "yonkers":
        return value("yonkers", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_5",
    type="choice",
    mode="choice",
)
def change_of_residence_nyc_and_yonkers(context):
    res_type = choice(
        context,
        "change_of_residence_type",
        label="Change of city resident status",
        options={
            "nyc": "New York City change of residence – Complete Parts 1, 2, 3, and 4.",
            "yonkers": "Yonkers change of residence – Complete Parts 1 and 5.",
            "nyc_and_yonkers": "New York City and Yonkers change of residence – Complete the entire form.",
        },
    )
    ev = embedded("New York City and Yonkers change of residence – Complete the entire form.")
    if res_type == "nyc_and_yonkers":
        return value("nyc_and_yonkers", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_6",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_all_sources(context):
    amt = fact(
        context,
        "wages_salaries_tips_all_sources",
        type="money",
        label="Wages, salaries, tips, etc. Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("1 Wages, salaries, tips, etc......................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_nyc_resident_period(context):
    amt = fact(
        context,
        "wages_salaries_tips_nyc_resident_period",
        type="money",
        label="Wages, salaries, tips, etc. Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("1 Wages, salaries, tips, etc......................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_yonkers_resident_period(context):
    amt = fact(
        context,
        "wages_salaries_tips_yonkers_resident_period",
        type="money",
        label="Wages, salaries, tips, etc. Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("1 Wages, salaries, tips, etc......................")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def taxable_interest_income_all_sources(context):
    amt = fact(
        context,
        "taxable_interest_income_all_sources",
        type="money",
        label="Taxable interest income Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("2 Taxable interest income .......................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_10",
    type="money",
    mode="user_entry",
)
def taxable_interest_income_nyc_resident_period(context):
    amt = fact(
        context,
        "taxable_interest_income_nyc_resident_period",
        type="money",
        label="Taxable interest income Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("2 Taxable interest income .......................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def taxable_interest_income_yonkers_resident_period(context):
    amt = fact(
        context,
        "taxable_interest_income_yonkers_resident_period",
        type="money",
        label="Taxable interest income Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("2 Taxable interest income .......................")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_all_sources(context):
    amt = fact(
        context,
        "ordinary_dividends_all_sources",
        type="money",
        label="Ordinary dividends Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("3 Ordinary dividends ...............................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_nyc_resident_period(context):
    amt = fact(
        context,
        "ordinary_dividends_nyc_resident_period",
        type="money",
        label="Ordinary dividends Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("3 Ordinary dividends ...............................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_yonkers_resident_period(context):
    amt = fact(
        context,
        "ordinary_dividends_yonkers_resident_period",
        type="money",
        label="Ordinary dividends Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("3 Ordinary dividends ...............................")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_all_sources(context):
    amt = fact(
        context,
        "taxable_refunds_credits_offsets_all_sources",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("4 Taxable refunds, credits, or offsets of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_nyc_resident_period(context):
    amt = fact(
        context,
        "taxable_refunds_credits_offsets_nyc_resident_period",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("4 Taxable refunds, credits, or offsets of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_yonkers_resident_period(context):
    amt = fact(
        context,
        "taxable_refunds_credits_offsets_yonkers_resident_period",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("4 Taxable refunds, credits, or offsets of")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def alimony_received_all_sources(context):
    amt = fact(
        context,
        "alimony_received_all_sources",
        type="money",
        label="Alimony received Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("5 Alimony received .................................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def alimony_received_nyc_resident_period(context):
    amt = fact(
        context,
        "alimony_received_nyc_resident_period",
        type="money",
        label="Alimony received Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("5 Alimony received .................................")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def alimony_received_yonkers_resident_period(context):
    amt = fact(
        context,
        "alimony_received_yonkers_resident_period",
        type="money",
        label="Alimony received Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("5 Alimony received .................................")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
    provides="business_income_loss_all_sources",
)
def business_income_loss_all_sources(context):
    amt = fact(
        context,
        "business_income_loss_all_sources",
        type="money",
        label="Business income or loss (submit copy of federal Schedule C, Form 1040) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("6 Business income or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
    provides="business_income_loss_nyc_resident_period",
)
def business_income_loss_nyc_resident_period(context):
    amt = fact(
        context,
        "business_income_loss_nyc_resident_period",
        type="money",
        label="Business income or loss (submit copy of federal Schedule C, Form 1040) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("6 Business income or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def business_income_loss_yonkers_resident_period(context):
    amt = fact(
        context,
        "business_income_loss_yonkers_resident_period",
        type="money",
        label="Business income or loss (submit copy of federal Schedule C, Form 1040) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("6 Business income or loss (submit copy of")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_all_sources(context):
    amt = fact(
        context,
        "capital_gain_loss_all_sources",
        type="money",
        label="Capital gain or loss (submit copy of federal Schedule D, Form 1040) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("7 Capital gain or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_nyc_resident_period(context):
    amt = fact(
        context,
        "capital_gain_loss_nyc_resident_period",
        type="money",
        label="Capital gain or loss (submit copy of federal Schedule D, Form 1040) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("7 Capital gain or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_yonkers_resident_period(context):
    amt = fact(
        context,
        "capital_gain_loss_yonkers_resident_period",
        type="money",
        label="Capital gain or loss (submit copy of federal Schedule D, Form 1040) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("7 Capital gain or loss (submit copy of")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_27",
    type="money",
    mode="user_entry",
)
def other_gains_losses_all_sources(context):
    amt = fact(
        context,
        "other_gains_losses_all_sources",
        type="money",
        label="Other gains or losses (submit copy of federal Form 4797) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("8 Other gains or losses (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_28",
    type="money",
    mode="user_entry",
)
def other_gains_losses_nyc_resident_period(context):
    amt = fact(
        context,
        "other_gains_losses_nyc_resident_period",
        type="money",
        label="Other gains or losses (submit copy of federal Form 4797) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("8 Other gains or losses (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_29",
    type="money",
    mode="user_entry",
)
def other_gains_losses_yonkers_resident_period(context):
    amt = fact(
        context,
        "other_gains_losses_yonkers_resident_period",
        type="money",
        label="Other gains or losses (submit copy of federal Form 4797) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("8 Other gains or losses (submit copy of")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_30",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_all_sources(context):
    amt = fact(
        context,
        "taxable_ira_distributions_all_sources",
        type="money",
        label="Taxable amount of IRA distributions Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("9 Taxable amount of IRA distributions ....")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_31",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_nyc_resident_period(context):
    amt = fact(
        context,
        "taxable_ira_distributions_nyc_resident_period",
        type="money",
        label="Taxable amount of IRA distributions Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("9 Taxable amount of IRA distributions ....")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_32",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_yonkers_resident_period(context):
    amt = fact(
        context,
        "taxable_ira_distributions_yonkers_resident_period",
        type="money",
        label="Taxable amount of IRA distributions Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("9 Taxable amount of IRA distributions ....")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def taxable_pensions_annuities_all_sources(context):
    amt = fact(
        context,
        "taxable_pensions_annuities_all_sources",
        type="money",
        label="Taxable amount of pensions and annuities Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("10 Taxable amount of pensions and annuities 10")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def taxable_pensions_annuities_nyc_resident_period(context):
    amt = fact(
        context,
        "taxable_pensions_annuities_nyc_resident_period",
        type="money",
        label="Taxable amount of pensions and annuities Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("10 Taxable amount of pensions and annuities 10")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def taxable_pensions_annuities_yonkers_resident_period(context):
    amt = fact(
        context,
        "taxable_pensions_annuities_yonkers_resident_period",
        type="money",
        label="Taxable amount of pensions and annuities Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("10 Taxable amount of pensions and annuities 10")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_36",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_etc_all_sources(context):
    amt = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_all_sources",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("11 Rental real estate, royalties, partnerships,")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_etc_nyc_resident_period(context):
    amt = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_nyc_resident_period",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("11 Rental real estate, royalties, partnerships,")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_etc_yonkers_resident_period(context):
    amt = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_yonkers_resident_period",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("11 Rental real estate, royalties, partnerships,")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def farm_income_loss_all_sources(context):
    amt = fact(
        context,
        "farm_income_loss_all_sources",
        type="money",
        label="Farm income or loss (submit copy of federal Schedule F, Form 1040) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("12 Farm income or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_40",
    type="money",
    mode="user_entry",
)
def farm_income_loss_nyc_resident_period(context):
    amt = fact(
        context,
        "farm_income_loss_nyc_resident_period",
        type="money",
        label="Farm income or loss (submit copy of federal Schedule F, Form 1040) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("12 Farm income or loss (submit copy of")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def farm_income_loss_yonkers_resident_period(context):
    amt = fact(
        context,
        "farm_income_loss_yonkers_resident_period",
        type="money",
        label="Farm income or loss (submit copy of federal Schedule F, Form 1040) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("12 Farm income or loss (submit copy of")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_all_sources(context):
    amt = fact(
        context,
        "unemployment_compensation_all_sources",
        type="money",
        label="Unemployment compensation Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("13 Unemployment compensation ............. 13")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_43",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_nyc_resident_period(context):
    amt = fact(
        context,
        "unemployment_compensation_nyc_resident_period",
        type="money",
        label="Unemployment compensation Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("13 Unemployment compensation ............. 13")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_yonkers_resident_period(context):
    amt = fact(
        context,
        "unemployment_compensation_yonkers_resident_period",
        type="money",
        label="Unemployment compensation Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("13 Unemployment compensation ............. 13")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_45",
    type="money",
    mode="user_entry",
)
def taxable_social_security_benefits_all_sources(context):
    amt = fact(
        context,
        "taxable_social_security_benefits_all_sources",
        type="money",
        label="Taxable amount of Social Security benefits Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[embedded("14 Taxable amount of Social Security benefits 14")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_46",
    type="money",
    mode="user_entry",
)
def taxable_social_security_benefits_nyc_resident_period(context):
    amt = fact(
        context,
        "taxable_social_security_benefits_nyc_resident_period",
        type="money",
        label="Taxable amount of Social Security benefits Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[embedded("14 Taxable amount of Social Security benefits 14")],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_47",
    type="money",
    mode="user_entry",
)
def taxable_social_security_benefits_yonkers_resident_period(context):
    amt = fact(
        context,
        "taxable_social_security_benefits_yonkers_resident_period",
        type="money",
        label="Taxable amount of Social Security benefits Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[embedded("14 Taxable amount of Social Security benefits 14")],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def other_income_description_line_1(context):
    desc = fact(
        context,
        "other_income_description.line_1",
        type="text",
        label="Other income Identify (line 1)",
    )
    return value(
        desc,
        evidence=[
            embedded("15 Other income ......................................."),
            embedded("Identify:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_49",
    type="text",
    mode="user_entry",
)
def other_income_description_line_2(context):
    desc = fact(
        context,
        "other_income_description.line_2",
        type="text",
        label="Other income Identify (line 2)",
    )
    return value(
        desc,
        evidence=[
            embedded("15 Other income ......................................."),
            embedded("Identify:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_50",
    type="money",
    mode="user_entry",
)
def other_income_all_sources(context):
    amt = fact(
        context,
        "other_income_all_sources",
        type="money",
        label="Other income Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[
            embedded("15 Other income ......................................."),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_51",
    type="money",
    mode="user_entry",
)
def other_income_nyc_resident_period(context):
    amt = fact(
        context,
        "other_income_nyc_resident_period",
        type="money",
        label="Other income Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("15 Other income ......................................."),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_52",
    type="money",
    mode="user_entry",
)
def other_income_yonkers_resident_period(context):
    amt = fact(
        context,
        "other_income_yonkers_resident_period",
        type="money",
        label="Other income Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("15 Other income ......................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_53",
    type="money",
    mode="calculated",
    provides="total_income_all_sources",
)
def total_income_all_sources(context):
    line_1 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_36",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_39",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_45",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_50",
        type="money",
        blank="zero",
    )
    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
    )
    return value(
        total,
        evidence=[
            embedded("16 Total (add lines 1 through 15)"),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_54",
    type="money",
    mode="calculated",
    provides="total_income_nyc_resident_period",
)
def total_income_nyc_resident_period(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Yonkers change of residence – Complete Parts 1 and 5.")
            ]
        )
    line_1 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_43",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_51",
        type="money",
        blank="zero",
    )
    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
    )
    return value(
        total,
        evidence=[
            embedded("16 Total (add lines 1 through 15)"),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_55",
    type="money",
    mode="calculated",
    provides="total_income_yonkers_resident_period",
)
def total_income_yonkers_resident_period(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "New York City change of residence – Complete Parts 1, 2, 3, and 4."
                )
            ]
        )
    line_1 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_52",
        type="money",
        blank="zero",
    )
    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
    )
    return value(
        total,
        evidence=[
            embedded("16 Total (add lines 1 through 15)"),
            embedded("Column C"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def total_federal_adjustments_to_income_description_line_1(context):
    desc = fact(
        context,
        "total_federal_adjustments_to_income_description.line_1",
        type="text",
        label="Total federal adjustments to income Identify (line 1)",
    )
    return value(
        desc,
        evidence=[
            embedded("17 Total federal adjustments to income ...."),
            embedded("Identify:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_57",
    type="text",
    mode="user_entry",
)
def total_federal_adjustments_to_income_description_line_2(context):
    desc = fact(
        context,
        "total_federal_adjustments_to_income_description.line_2",
        type="text",
        label="Total federal adjustments to income Identify (line 2)",
    )
    return value(
        desc,
        evidence=[
            embedded("17 Total federal adjustments to income ...."),
            embedded("Identify:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_58",
    type="money",
    mode="user_entry",
)
def total_federal_adjustments_to_income_all_sources(context):
    amt = fact(
        context,
        "total_federal_adjustments_to_income_all_sources",
        type="money",
        label="Total federal adjustments to income Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[
            embedded("17 Total federal adjustments to income ...."),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_59",
    type="money",
    mode="user_entry",
)
def total_federal_adjustments_to_income_nyc_resident_period(context):
    amt = fact(
        context,
        "total_federal_adjustments_to_income_nyc_resident_period",
        type="money",
        label="Total federal adjustments to income Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("17 Total federal adjustments to income ...."),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_60",
    type="money",
    mode="user_entry",
)
def total_federal_adjustments_to_income_yonkers_resident_period(context):
    amt = fact(
        context,
        "total_federal_adjustments_to_income_yonkers_resident_period",
        type="money",
        label="Total federal adjustments to income Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("17 Total federal adjustments to income ...."),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_61",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income_all_sources",
)
def federal_adjusted_gross_income_all_sources(context):
    line_16 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_53",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_58",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)"),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_62",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income_nyc_resident_period",
)
def federal_adjusted_gross_income_nyc_resident_period(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Yonkers change of residence – Complete Parts 1 and 5.")
            ]
        )
    line_16 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_54",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_59",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)"),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_63",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income_yonkers_resident_period",
)
def federal_adjusted_gross_income_yonkers_resident_period(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "New York City change of residence – Complete Parts 1, 2, 3, and 4."
                )
            ]
        )
    line_16 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_55",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_60",
        type="money",
        blank="zero",
    )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18 Federal adjusted gross income"),
            embedded("(subtract line 17 from line 16)"),
            embedded("Column C"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_64",
    type="money",
    mode="user_entry",
)
def new_york_modifications_all_sources(context):
    amt = fact(
        context,
        "new_york_modifications_all_sources",
        type="money",
        label="New York modifications (submit schedule) Column A Federal income and adjustments (all sources)",
    )
    return value(
        amt,
        evidence=[
            embedded("19 New York modifications (submit schedule) 19"),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_65",
    type="money",
    mode="user_entry",
)
def new_york_modifications_nyc_resident_period(context):
    amt = fact(
        context,
        "new_york_modifications_nyc_resident_period",
        type="money",
        label="New York modifications (submit schedule) Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("19 New York modifications (submit schedule) 19"),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_66",
    type="money",
    mode="user_entry",
)
def new_york_modifications_yonkers_resident_period(context):
    amt = fact(
        context,
        "new_york_modifications_yonkers_resident_period",
        type="money",
        label="New York modifications (submit schedule) Column C Amount of Column A for Yonkers resident period",
    )
    return value(
        amt,
        evidence=[
            embedded("19 New York modifications (submit schedule) 19"),
            embedded("Column C"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_67",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income_all_sources",
)
def new_york_adjusted_gross_income_all_sources(context):
    line_18 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_61",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_64",
        type="money",
        blank="zero",
    )
    return value(
        line_18 + line_19,
        evidence=[
            embedded("20 New York adjusted gross income"),
            embedded("(combine line 18 and line 19)"),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_68",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income_nyc_resident_period",
)
def new_york_adjusted_gross_income_nyc_resident_period(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Yonkers change of residence – Complete Parts 1 and 5.")
            ]
        )
    line_18 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_62",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_65",
        type="money",
        blank="zero",
    )
    return value(
        line_18 + line_19,
        evidence=[
            embedded("20 New York adjusted gross income"),
            embedded("(combine line 18 and line 19)"),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_1.field_69",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income_yonkers_resident_period",
)
def new_york_adjusted_gross_income_yonkers_resident_period(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "New York City change of residence – Complete Parts 1, 2, 3, and 4."
                )
            ]
        )
    line_18 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_63",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_66",
        type="money",
        blank="zero",
    )
    return value(
        line_18 + line_19,
        evidence=[
            embedded("20 New York adjusted gross income"),
            embedded("(combine line 18 and line 19)"),
            embedded("Column C"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_1",
    type="money",
    mode="user_entry",
)
def medical_and_dental_expenses_itemized_deductions(context):
    amt = fact(
        context,
        "medical_and_dental_expenses_itemized_deductions",
        type="money",
        label="Medical and dental expenses Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "21 Medical and dental expenses ....................................................... 21"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def medical_and_dental_expenses_nyc_resident_period(context):
    amt = fact(
        context,
        "medical_and_dental_expenses_nyc_resident_period",
        type="money",
        label="Medical and dental expenses Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "21 Medical and dental expenses ....................................................... 21"
            ),
            embedded("Column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def taxes_paid_itemized_deductions(context):
    amt = fact(
        context,
        "taxes_paid_itemized_deductions",
        type="money",
        label="Taxes you paid Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "22 Taxes you paid .............................................................................. 22"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def taxes_paid_nyc_resident_period(context):
    amt = fact(
        context,
        "taxes_paid_nyc_resident_period",
        type="money",
        label="Taxes you paid Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "22 Taxes you paid .............................................................................. 22"
            ),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def interest_paid_itemized_deductions(context):
    amt = fact(
        context,
        "interest_paid_itemized_deductions",
        type="money",
        label="Interest you paid Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "23 Interest you paid ........................................................................... 23"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def interest_paid_nyc_resident_period(context):
    amt = fact(
        context,
        "interest_paid_nyc_resident_period",
        type="money",
        label="Interest you paid Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "23 Interest you paid ........................................................................... 23"
            ),
            embedded("Column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def gifts_to_charity_itemized_deductions(context):
    amt = fact(
        context,
        "gifts_to_charity_itemized_deductions",
        type="money",
        label="Gifts to charity Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "24 Gifts to charity ............................................................................... 24"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def gifts_to_charity_nyc_resident_period(context):
    amt = fact(
        context,
        "gifts_to_charity_nyc_resident_period",
        type="money",
        label="Gifts to charity Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "24 Gifts to charity ............................................................................... 24"
            ),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def casualty_and_theft_losses_itemized_deductions(context):
    amt = fact(
        context,
        "casualty_and_theft_losses_itemized_deductions",
        type="money",
        label="Casualty and theft losses Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "25 Casualty and theft losses .............................................................. 25"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_10",
    type="money",
    mode="user_entry",
)
def casualty_and_theft_losses_nyc_resident_period(context):
    amt = fact(
        context,
        "casualty_and_theft_losses_nyc_resident_period",
        type="money",
        label="Casualty and theft losses Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "25 Casualty and theft losses .............................................................. 25"
            ),
            embedded("Column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry",
)
def job_expenses_and_certain_miscellaneous_deductions_itemized_deductions(context):
    amt = fact(
        context,
        "job_expenses_and_certain_miscellaneous_deductions_itemized_deductions",
        type="money",
        label="Job expenses and certain miscellaneous deductions Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "26 Job expenses and certain miscellaneous deductions ................... 26"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def job_expenses_and_certain_miscellaneous_deductions_nyc_resident_period(context):
    amt = fact(
        context,
        "job_expenses_and_certain_miscellaneous_deductions_nyc_resident_period",
        type="money",
        label="Job expenses and certain miscellaneous deductions Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "26 Job expenses and certain miscellaneous deductions ................... 26"
            ),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def other_itemized_deductions_itemized_deductions(context):
    amt = fact(
        context,
        "other_itemized_deductions_itemized_deductions",
        type="money",
        label="Other itemized deductions Column A Itemized deductions (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "27 Other itemized deductions ............................................................ 27"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def other_itemized_deductions_nyc_resident_period(context):
    amt = fact(
        context,
        "other_itemized_deductions_nyc_resident_period",
        type="money",
        label="Other itemized deductions Column B Amount of Column A for New York City resident period",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "27 Other itemized deductions ............................................................ 27"
            ),
            embedded("Column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_15",
    type="money",
    mode="calculated",
    provides="itemized_deductions_subtotal_itemized_deductions",
)
def itemized_deductions_subtotal_itemized_deductions(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 2 – Itemized deductions for New York City (see instructions)"
                )
            ]
        )
    v21 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_1",
        type="money",
    )
    v22 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_3",
        type="money",
    )
    v23 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_5",
        type="money",
    )
    v24 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_7",
        type="money",
    )
    v25 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_9",
        type="money",
    )
    v26 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_11",
        type="money",
    )
    v27 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_13",
        type="money",
    )
    if (
        v21 is None
        and v22 is None
        and v23 is None
        and v24 is None
        and v25 is None
        and v26 is None
        and v27 is None
    ):
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_21 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_13",
        type="money",
        blank="zero",
    )
    total = (
        line_21
        + line_22
        + line_23
        + line_24
        + line_25
        + line_26
        + line_27
    )
    return value(
        total,
        evidence=[
            embedded(
                "28 Add lines 21 through 27 ................................................................ 28"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="itemized_deductions_subtotal_nyc_resident_period",
)
def itemized_deductions_subtotal_nyc_resident_period(context):
    line_28_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_15",
        type="money",
    )
    if line_28_a is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_21 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    total = (
        line_21
        + line_22
        + line_23
        + line_24
        + line_25
        + line_26
        + line_27
    )
    return value(
        total,
        evidence=[
            embedded(
                "28 Add lines 21 through 27 ................................................................ 28"
            ),
            embedded("Column B"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="reduction_for_itemized_deduction_limitation_itemized_deductions",
)
def reduction_for_itemized_deduction_limitation_itemized_deductions(context):
    line_28_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_15",
        type="money",
    )
    if line_28_a is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    total_itemized = semantic_value(
        context,
        "total_itemized_deductions",
        type="money",
    )
    if total_itemized is not None:
        reduction = max(dollars(0), line_28_a - total_itemized)
    else:
        ws_line_9 = fact(
            context,
            "it196_line_40_worksheet_line_9",
            type="money",
            label="Amount from Form IT-196 Line 40 worksheet, line 9",
        )
        if ws_line_9 is not None:
            reduction = min(line_28_a, max(dollars(0), ws_line_9))
        else:
            reduction = dollars(0)
    return value(
        reduction,
        evidence=[
            embedded(
                "29 Reduction for itemized deduction limitation (see instructions) ......... 29"
            ),
            embedded("Column A"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0015",
                "Line 29 – Enter the amount from line 9 of the Line 40,\nTotal itemized deductions worksheet, in the instructions for\nForm IT-196.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="reduction_for_itemized_deduction_limitation_nyc_resident_period",
)
def reduction_for_itemized_deduction_limitation_nyc_resident_period(context):
    line_28_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_16",
        type="money",
    )
    if line_28_b is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_28_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_29_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_17",
        type="money",
        blank="zero",
    )
    if line_29_a == dollars(0):
        return value(
            dollars(0),
            evidence=[
                embedded(
                    "29 Reduction for itemized deduction limitation (see instructions) ......... 29"
                ),
                embedded("Column B"),
            ],
        )
    recomputed_limitation = fact(
        context,
        "it196_line_40_worksheet_line_9_nyc_resident_period",
        type="money",
        label="Amount from recomputed Form IT-196 Line 40 worksheet, line 9, for New York City resident period",
    )
    if recomputed_limitation is not None:
        reduction_b = min(
            line_29_a, min(line_28_b, max(dollars(0), recomputed_limitation))
        )
    elif line_28_a > dollars(0):
        reduction_b = min(
            line_29_a,
            min(line_28_b, round_dollars(line_29_a * (line_28_b / line_28_a))),
        )
    else:
        reduction_b = dollars(0)
    return value(
        reduction_b,
        evidence=[
            embedded(
                "29 Reduction for itemized deduction limitation (see instructions) ......... 29"
            ),
            embedded("Column B"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0015",
                "Lines 21 through 27 and line 29\nEnter the amount of itemized deductions from Column A incurred\nor paid, determined as if your tax year were limited to the period\nyou were a New York City resident.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_19",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_itemized_deductions",
)
def total_itemized_deductions_itemized_deductions(context):
    line_28_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_15",
        type="money",
    )
    if line_28_a is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_29_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_17",
        type="money",
        blank="zero",
    )
    return value(
        line_28_a - line_29_a,
        evidence=[
            embedded(
                "30 Total itemized deductions (subtract line 29 from line 28) ................... 30"
            ),
            embedded("Column A"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_20",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions_nyc_resident_period",
)
def total_itemized_deductions_nyc_resident_period(context):
    line_28_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_16",
        type="money",
    )
    if line_28_b is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_29_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_18",
        type="money",
        blank="zero",
    )
    return value(
        line_28_b - line_29_b,
        evidence=[
            embedded(
                "30 Total itemized deductions (subtract line 29 from line 28) ................... 30"
            ),
            embedded("Column B"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_21",
    type="money",
    mode="calculated",
    provides="state_local_foreign_income_taxes_and_other_subtractions",
)
def state_local_foreign_income_taxes_and_other_subtractions(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 2 – Itemized deductions for New York City (see instructions)"
                )
            ]
        )
    line_30_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_20",
        type="money",
    )
    if line_30_b is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif status == "married_filing_separately":
        table_status = "married_filing_separately"
    else:
        table_status = status

    applicable_amount = lookup(
        context,
        "ny.formit3601.table_1",
        keys=[table_status],
        type="money",
        column="applicable_amount",
    )

    line_18_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_62",
        type="money",
        blank="zero",
    )

    # Worksheet 1 - Long-term care adjustment
    ltc_premiums = fact(
        context,
        "long_term_care_premiums_federal_schedule_a_line_1",
        type="money",
        label="Long-term care insurance premiums included on federal Schedule A, line 1",
    )
    med_sched_a = fact(
        context,
        "medical_expenses_federal_schedule_a_line_1",
        type="money",
        label="Medical and dental expenses from federal Schedule A, line 1",
    )
    line_21_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    ws1_line_5 = dollars(0)
    if ltc_premiums is not None and med_sched_a is not None and med_sched_a > dollars(0):
        ws1_line_3 = round_rate(ltc_premiums / med_sched_a, 4)
        ws1_line_5 = round_dollars(line_21_b * ws1_line_3)

    sub_adj_b_c_e = fact(
        context,
        "subtraction_adjustments_b_c_and_portion_of_e",
        type="money",
        label="Subtraction adjustments B, C, and portion of E included in lines 19, 28, and 39",
    )
    if sub_adj_b_c_e is None:
        sub_adj_b_c_e = dollars(0)

    sub_adj_d_e = fact(
        context,
        "subtraction_adjustments_d_and_e_remainder",
        type="money",
        label="Subtraction adjustments D and E (excluding portion of E included in lines 19, 28, and 39)",
    )
    if sub_adj_d_e is None:
        sub_adj_d_e = dollars(0)

    line_22_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )

    if applicable_amount is None:
        return no_value(
            evidence=[
                embedded(
                    "31 State, local, and foreign income taxes (or general sales tax, if applicable)"
                )
            ]
        )

    if line_18_b <= applicable_amount:
        result = line_22_b + sub_adj_b_c_e + sub_adj_d_e + ws1_line_5
        return value(
            result,
            evidence=[
                embedded(
                    "31 State, local, and foreign income taxes (or general sales tax, if applicable)"
                ),
                embedded(
                    "and other subtraction adjustments ............................................................................................ 31"
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0017",
                    "5 Multiply line 3 by line 4.",
                ),
            ],
        )

    # Worksheet 2 - Subtraction adjustment limitation
    ws2_line_1 = fact(
        context,
        "it196_line_40_worksheet_line_9_nyc_resident_period",
        type="money",
        label="Amount from recomputed Form IT-196 Line 40 worksheet, line 9, for New York City resident period",
    )
    if ws2_line_1 is None:
        ws2_line_1 = field(
            context,
            "ny.source_documents.it360_1_2025_fill_in.page_2.field_18",
            type="money",
            blank="zero",
        )

    ws2_line_2 = fact(
        context,
        "it196_line_40_worksheet_line_3_nyc_resident_period",
        type="money",
        label="Amount from recomputed Form IT-196 Line 40 worksheet, line 3, for New York City resident period",
    )
    if ws2_line_2 is None:
        ws2_line_2 = field(
            context,
            "ny.source_documents.it360_1_2025_fill_in.page_2.field_16",
            type="money",
            blank="zero",
        )

    if ws2_line_2 > dollars(0) and ws2_line_1 > dollars(0):
        ws2_line_3 = round_rate(ws2_line_1 / ws2_line_2, 4)
    else:
        ws2_line_3 = 0.0

    ws2_line_4 = line_22_b
    ws2_line_5 = sub_adj_b_c_e
    ws2_line_6 = ws2_line_4 + ws2_line_5
    ws2_line_7 = round_dollars(ws2_line_6 * ws2_line_3)
    ws2_line_8 = ws2_line_6 - ws2_line_7
    ws2_line_9 = sub_adj_d_e
    ws2_line_10 = ws1_line_5
    ws2_line_11 = ws2_line_8 + ws2_line_9 + ws2_line_10

    return value(
        ws2_line_11,
        evidence=[
            embedded(
                "31 State, local, and foreign income taxes (or general sales tax, if applicable)"
            ),
            embedded(
                "and other subtraction adjustments ............................................................................................ 31"
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0018",
                "11 Add lines 8, 9, and 10. Enter the total on\nline 31",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_22",
    type="money",
    mode="calculated",
    provides="itemized_deductions_subtotal_less_subtractions",
)
def itemized_deductions_subtotal_less_subtractions(context):
    line_30 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_20",
        type="money",
    )
    line_31 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_21",
        type="money",
    )
    if line_30 is None or line_31 is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    return value(
        line_30 - line_31,
        evidence=[
            embedded("32 Subtract line 31 from line 30"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def addition_adjustments_and_college_tuition_itemized_deduction(context):
    amt = fact(
        context,
        "addition_adjustments_and_college_tuition_itemized_deduction",
        type="money",
        label="Addition adjustments and college tuition itemized deduction (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "33 Addition adjustments and college tuition itemized deduction (see instructions)"
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="itemized_deductions_subtotal_with_additions",
)
def itemized_deductions_subtotal_with_additions(context):
    line_32 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_22",
        type="money",
    )
    if line_32 is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )
    line_33 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_23",
        type="money",
        blank="zero",
    )
    return value(
        line_32 + line_33,
        evidence=[
            embedded("34 Add lines 32 and 33"),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_25",
    type="money",
    mode="calculated",
    provides="nyc_itemized_deduction_adjustment",
)
def nyc_itemized_deduction_adjustment(context):
    line_34 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_34 is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )

    line_20_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_68",
        type="money",
        blank="zero",
    )

    ev_100k = instruction(
        "ny.source_documents.it360_1i_2025.section_0019",
        "– $100,000 or less, enter 0 on Form IT-360.1, line 35.",
    )
    if line_20_b <= dollars(100000):
        return value(dollars(0), evidence=[ev_100k])

    if line_20_b <= dollars(475000):
        ev_ws_a = instruction(
            "ny.source_documents.it360_1i_2025.section_0019",
            "– more than $100,000 but not more than $475,000, complete",
        )
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing joint return",
                "married_filing_separately": "Married filing separate return",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
            },
        )
        if status == "single" or status == "married_filing_separately":
            thresh = dollars(100000)
            ev_thresh = instruction(
                "ny.source_documents.it360_1i_2025.section_0020",
                "enter $100,000;",
            )
        elif status == "head_of_household":
            thresh = dollars(150000)
            ev_thresh = instruction(
                "ny.source_documents.it360_1i_2025.section_0020",
                "enter $150,000;",
            )
        else:
            thresh = dollars(200000)
            ev_thresh = instruction(
                "ny.source_documents.it360_1i_2025.section_0020",
                "enter $200,000",
            )

        if thresh >= line_20_b:
            return value(
                dollars(0),
                evidence=[
                    ev_ws_a,
                    ev_thresh,
                    instruction(
                        "ny.source_documents.it360_1i_2025.section_0020",
                        "enter 0 on Form IT-360.1, line 35.",
                    ),
                ],
            )

        ws_a_line_3 = line_20_b - thresh
        ws_a_line_4 = min(ws_a_line_3, dollars(50000))
        ws_a_line_5 = round_rate(ws_a_line_4 / dollars(50000), 4)
        ws_a_line_6 = round_dollars(line_34 * 0.25)
        ws_a_line_7 = round_dollars(ws_a_line_5 * ws_a_line_6)

        return value(
            ws_a_line_7,
            evidence=[
                ev_ws_a,
                ev_thresh,
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Subtract line 2 from line 1.",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Enter the lesser of line 3 or $50,000",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Divide line 4 by $50,000 and round the",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Enter 25% (0.25) of Form IT-360.1, line 34",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Multiply line 5 by line 6",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0020",
                    "Enter this amount on Form IT-360.1, line 35.",
                ),
            ],
        )

    if line_20_b <= dollars(525000):
        ev_ws_b = instruction(
            "ny.source_documents.it360_1i_2025.section_0019",
            "– more than $475,000 but not more than $525,000, complete",
        )
        ws_b_line_1 = min(line_20_b - dollars(475000), dollars(50000))
        ws_b_line_2 = round_rate(ws_b_line_1 / dollars(50000), 4)
        ws_b_line_3 = round_dollars(line_34 * 0.25)
        ws_b_line_4 = round_dollars(ws_b_line_2 * ws_b_line_3)
        ws_b_line_5 = ws_b_line_3 + ws_b_line_4

        return value(
            ws_b_line_5,
            evidence=[
                ev_ws_b,
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "over $475,000 (cannot exceed $50,000)",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "Divide line 1 by $50,000 and round the",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "Enter 25% (0.25) of Form IT-360.1, line 34",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "Multiply line 2 by line 3",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "Add lines 3 and 4",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0021",
                    "Enter this amount on Form IT-360.1, line 35.",
                ),
            ],
        )

    if line_20_b <= dollars(1000000):
        res = round_dollars(line_34 * 0.50)
        return value(
            res,
            evidence=[
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0019",
                    "– more than $525,000 but not more than $1,000,000, enter",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0019",
                    "50% (0.50) of Form IT-360.1, line 34, on line 35.",
                ),
            ],
        )

    return no_value(
        evidence=[
            instruction(
                "ny.source_documents.it360_1i_2025.section_0019",
                "– more than $1,000,000, leave line 35 blank, and go to line 36.",
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_26",
    type="money",
    mode="calculated",
    provides="nyc_resident_period_itemized_deduction",
)
def nyc_resident_period_itemized_deduction(context):
    line_34 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_34 is None:
        return no_value(
            evidence=[
                embedded(
                    "If you are claiming the standard deduction, do not complete Part 2."
                )
            ]
        )

    line_20_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_68",
        type="money",
        blank="zero",
    )

    ev_embedded = embedded(
        "36 Itemized deduction (see instructions, enter here and on line 44)"
    )

    if line_20_b <= dollars(1000000):
        ev_instr = instruction(
            "ny.source_documents.it360_1i_2025.section_0022",
            "• $1,000,000 or less, subtract line 35 from line 34;",
        )
        line_35 = field(
            context,
            "ny.source_documents.it360_1_2025_fill_in.page_2.field_25",
            type="money",
            blank="zero",
        )
        return value(line_34 - line_35, evidence=[ev_embedded, ev_instr])

    if line_20_b <= dollars(10000000):
        ev_instr = instruction(
            "ny.source_documents.it360_1i_2025.section_0022",
            "• more than $1,000,000 but not more than $10,000,000, enter\n50% of line 24, Column B;",
        )
        line_24_b = field(
            context,
            "ny.source_documents.it360_1_2025_fill_in.page_2.field_8",
            type="money",
            blank="zero",
        )
        return value(
            round_dollars(line_24_b * 0.50),
            evidence=[ev_embedded, ev_instr],
        )

    ev_instr = instruction(
        "ny.source_documents.it360_1i_2025.section_0022",
        "• more than $10,000,000, enter 25% of line 24, Column B.",
    )
    line_24_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    return value(
        round_dollars(line_24_b * 0.25),
        evidence=[ev_embedded, ev_instr],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_27",
    type="text",
    mode="user_entry",
)
def nyc_resident_period_from_month(context):
    month = fact(
        context,
        "nyc_resident_period_from.month",
        type="text",
        label="Enter the period you were a New York City resident during 2025 From: month (mm)",
    )
    return value(
        month,
        evidence=[
            embedded("From: month"),
            embedded("(mm)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 37 – When entering the period you were a New York City\nresident, enter each month and day as a two-digit number.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_28",
    type="text",
    mode="user_entry",
)
def nyc_resident_period_from_day(context):
    day = fact(
        context,
        "nyc_resident_period_from.day",
        type="text",
        label="Enter the period you were a New York City resident during 2025 From: day (dd)",
    )
    return value(
        day,
        evidence=[
            embedded("day"),
            embedded("(dd)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 37 – When entering the period you were a New York City\nresident, enter each month and day as a two-digit number.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_29",
    type="text",
    mode="user_entry",
)
def nyc_resident_period_to_month(context):
    month = fact(
        context,
        "nyc_resident_period_to.month",
        type="text",
        label="Enter the period you were a New York City resident during 2025 To: month (mm)",
    )
    return value(
        month,
        evidence=[
            embedded("To: month"),
            embedded("(mm)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 37 – When entering the period you were a New York City\nresident, enter each month and day as a two-digit number.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_30",
    type="text",
    mode="user_entry",
)
def nyc_resident_period_to_day(context):
    day = fact(
        context,
        "nyc_resident_period_to.day",
        type="text",
        label="Enter the period you were a New York City resident during 2025 To: day (dd)",
    )
    return value(
        day,
        evidence=[
            embedded("day"),
            embedded("(dd)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 37 – When entering the period you were a New York City\nresident, enter each month and day as a two-digit number.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_31",
    type="whole_number",
    mode="user_entry",
)
def nyc_resident_period_full_months(context):
    months = fact(
        context,
        "nyc_resident_period_full_months",
        type="whole_number",
        label="Enter the number of full months in the New York City resident period",
    )
    return value(
        months,
        evidence=[
            embedded(
                "39 Enter the number of full months in the New York City resident period"
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 39 – Enter the number of full months you were a New York\nCity resident. Count any period of more than one-half month as\na full month; do not count a period of one-half month or less.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_32",
    type="money",
    mode="calculated",
    provides="prorated_dependent_exemption_value",
)
def prorated_dependent_exemption_value(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Part 3 – Dependent exemptions (see instructions)")
            ]
        )

    months = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_31",
        type="whole_number",
    )
    ev_line_40 = embedded(
        "40 Enter the prorated value of one dependent exemption (use Proration chart; see instructions)"
    )
    if months is None or months < 1 or months > 12:
        return no_value(evidence=[ev_line_40])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    if status == "single":
        can_be_claimed = choice(
            context,
            "taxpayer_can_be_claimed_as_dependent",
            label="Can you be claimed as a dependent on another taxpayer’s federal return?",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        if can_be_claimed == "yes":
            fs_key = "single_can_be_claimed"
        else:
            fs_key = "single_cannot_be_claimed"
    else:
        fs_key = status

    exemption_value = lookup(
        context,
        "ny.formit3601.proration_chart",
        keys=[months, fs_key],
        type="money",
        column="dependent_exemption",
    )

    if exemption_value is None:
        return no_value(evidence=[ev_line_40])

    return value(
        exemption_value,
        evidence=[
            ev_line_40,
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "Line 40 – Use the Proration chart to determine the prorated\nvalue of one dependent exemption for the number of months\nthat you were a resident of New York City.",
            ),
        ],
    )

@field_rule(target='ny.source_documents.it360_1_2025_fill_in.page_2.field_33', type='whole_number', mode='copied')
def dependent_exemptions_claimed_count(context):
    box_b = field(context, 'ny.source_documents.it360_1_2025_fill_in.page_1.field_4', type='choice')
    if box_b == 'yonkers':
        return no_value(evidence=[embedded('Part 3 – Dependent exemptions (see instructions)')])
    count = fact(context, 'dependents_count', type='whole_number', label='Enter the number of dependent exemptions you claimed on Form IT-201, line 36, or Form IT-203, line 35')
    ev = [embedded('41 Enter the number of dependent exemptions you claimed on Form IT-201, line 36,'), embedded('or Form IT-203, line 35')]
    if count is None:
        return no_value(evidence=[embedded('41 Enter the number of dependent exemptions you claimed on Form IT-201, line 36,'), embedded('or Form IT-203, line 35')])
    return value(count, evidence=[embedded('41 Enter the number of dependent exemptions you claimed on Form IT-201, line 36,'), embedded('or Form IT-203, line 35')])

@field_rule(target='ny.source_documents.it360_1_2025_fill_in.page_2.field_34', type='money', mode='calculated', provides='prorated_dependent_exemptions_total')
def prorated_dependent_exemptions_total(context):
    line_40 = field(context, 'ny.source_documents.it360_1_2025_fill_in.page_2.field_32', type='money')
    line_41 = field(context, 'ny.source_documents.it360_1_2025_fill_in.page_2.field_33', type='whole_number')
    ev = [embedded('42 Multiply the amount on line 40 by the number of dependent exemptions claimed'), embedded('on line 41 (enter here and on line 46)')]
    if line_40 is None or line_41 is None:
        return no_value(evidence=[embedded('42 Multiply the amount on line 40 by the number of dependent exemptions claimed'), embedded('on line 41 (enter here and on line 46)')])
    return value(line_40 * line_41, evidence=[embedded('42 Multiply the amount on line 40 by the number of dependent exemptions claimed'), embedded('on line 41 (enter here and on line 46)')])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_35",
    type="money",
    mode="calculated",
    provides="nyc_part_year_adjusted_gross_income",
)
def nyc_part_year_adjusted_gross_income(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Part 4 – Part-year New York City resident tax (see instructions)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0025",
                    "Complete Part 4 of Form IT-360.1 to compute your part-year\nNew York City resident tax.",
                ),
            ]
        )

    line_20_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_20_b is None:
        return no_value(
            evidence=[
                embedded("43 New York City adjusted gross income (see instructions)"),
            ]
        )

    charitable_gifts = fact(
        context,
        "charitable_gifts_trust_fund_contributions_in_line_16a",
        type="money",
        label="Contributions to New York Charitable Gifts Trust Fund included in line 16a",
    )

    if charitable_gifts is not None and charitable_gifts > dollars(0):
        ws_line_1 = line_20_b
        ws_line_2 = charitable_gifts
        ws_line_3 = ws_line_1 + ws_line_2
        return value(
            ws_line_3,
            evidence=[
                embedded("43 New York City adjusted gross income (see instructions)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0023",
                    "If Yes, complete the worksheet below to compute the amount to\nenter on line 43.",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0024",
                    "1 Enter amount from line 20, Column B",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0024",
                    "2 Enter amount of contributions to\n\nCharitable Gifts Trust Fund Accounts",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0024",
                    "3New York City adjusted gross income,\nadd lines 1 and 2",
                ),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0024",
                    "Enter this amount on Form IT-360.1, line 43.",
                ),
            ],
        )

    return value(
        line_20_b,
        evidence=[
            embedded("43 New York City adjusted gross income (see instructions)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0023",
                "If No, enter amount from line 20, Column B, on line 43.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_36",
    type="money",
    mode="calculated",
    provides="nyc_resident_period_deduction",
)
def nyc_resident_period_deduction(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    line_36 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_26",
        type="money",
    )
    if line_36 is not None:
        return value(
            line_36,
            evidence=[
                embedded("resident period itemized deduction (from line 36)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0026",
                    "If you are claiming the itemized deduction, enter on line 44 the\namount of your itemized deduction from line 36.",
                ),
            ],
        )

    months = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_31",
        type="whole_number",
    )
    ev_line_44 = embedded(
        "44 Resident period standard deduction (see instructions) or"
    )
    if months is None or months < 1 or months > 12:
        return no_value(evidence=[ev_line_44])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    claimed = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    is_dependent = claimed == "yes"

    if status == "single":
        if is_dependent:
            proration_status_key = "single_can_be_claimed"
        else:
            proration_status_key = "single_cannot_be_claimed"
    else:
        proration_status_key = status

    if status == "married_filing_jointly":
        std_status_key = "married_filing_jointly"
    elif status == "married_filing_separately":
        std_status_key = "married_filing_separately"
    else:
        std_status_key = status

    full_std = lookup(
        context,
        "ny.formit3601.standard_deduction",
        keys=[std_status_key, is_dependent],
        type="money",
        column="standard_deduction",
    )

    prorated_std = lookup(
        context,
        "ny.formit3601.proration_chart",
        keys=[months, proration_status_key],
        type="money",
        column="standard_deduction",
    )

    if prorated_std is None:
        return no_value(evidence=[ev_line_44])

    if full_std is not None and prorated_std > full_std:
        std_ded = full_std
    elif full_std is not None:
        std_ded = min(prorated_std, full_std)
    else:
        std_ded = prorated_std

    return value(
        std_ded,
        evidence=[
            ev_line_44,
            instruction(
                "ny.source_documents.it360_1i_2025.section_0026",
                "If you are claiming the standard deduction, enter your prorated\nstandard deduction. See How to prorate your standard deduction\nand dependent exemptions in these instructions.",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0008",
                "use the Proration chart below to find the allowable amount of\nyour standard deduction and exemptions.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="nyc_adjusted_gross_income_less_deduction",
)
def nyc_adjusted_gross_income_less_deduction(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )
    line_43 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_35",
        type="money",
    )
    line_44 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_36",
        type="money",
    )
    ev = embedded("45 Subtract line 44 from line 43")
    if line_43 is None or line_44 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_43 - line_44), evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_38",
    type="money",
    mode="copied",
)
def dependent_exemption_amount_copied(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )
    line_42 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_34",
        type="money",
    )
    ev = embedded("46 Dependent exemption amount (from line 42)")
    if line_42 is None:
        return no_value(evidence=[ev])
    return value(line_42, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_39",
    type="money",
    mode="calculated",
    provides="nyc_taxable_income",
)
def nyc_part_year_taxable_income(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )
    line_45 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_37",
        type="money",
    )
    ev = embedded("47 New York City taxable income (subtract line 46 from line 45)")
    if line_45 is None:
        return no_value(evidence=[ev])
    line_46 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_38",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_45 - line_46), evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_40",
    type="money",
    mode="calculated",
    provides="nyc_tax_on_taxable_income",
)
def nyc_tax_on_taxable_income(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    line_47 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_39",
        type="money",
    )
    ev_line_48 = embedded(
        "48 New York City tax on line 47 amount (see instructions)"
    )
    if line_47 is None:
        return no_value(evidence=[ev_line_48])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    if status == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif status == "married_filing_separately":
        table_status = "married_filing_separately"
    else:
        table_status = status

    base_tax = lookup(
        context,
        "ny.formit3601.nyc_tax_rates",
        keys=[table_status, line_47],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "ny.formit3601.nyc_tax_rates",
        keys=[table_status, line_47],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "ny.formit3601.nyc_tax_rates",
        keys=[table_status, line_47],
        type="money",
        column="excess_over",
    )

    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[ev_line_48])

    ev_sec_26 = instruction(
        "ny.source_documents.it360_1i_2025.section_0026",
        "Line 48 – Compute your part-year New York City resident tax\non the amount on line 47 by using the New York City tax rates\nbelow.",
    )
    ev_sec_27 = instruction(
        "ny.source_documents.it360_1i_2025.section_0027",
        "New York City tax rates",
    )

    tax = base_tax + round_dollars((line_47 - excess_over) * rate)
    return value(tax, evidence=[ev_line_48, ev_sec_26, ev_sec_27])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_41",
    type="money",
    mode="calculated",
    provides="total_nyc_household_credit_and_accumulation_distribution_credit",
)
def total_nyc_household_credit_and_accumulation_distribution_credit(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded("Part 4 – Part-year New York City resident tax (see instructions)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0028",
                    "Line 49 – Enter on line 49 the total of credits listed below that\nyou are entitled to claim.",
                ),
            ]
        )

    fagi = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_61",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_33",
        type="whole_number",
        blank="zero",
    )
    months = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_31",
        type="whole_number",
        blank="zero",
    )

    claimed = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    ev_embedded = embedded(
        "49 Total New York City household credit and accumulation distribution credit (see instructions) ......... 49"
    )
    ev_line_49 = instruction(
        "ny.source_documents.it360_1i_2025.section_0028",
        "Line 49 – Enter on line 49 the total of credits listed below that\nyou are entitled to claim.",
    )
    ev_qualify = instruction(
        "ny.source_documents.it360_1i_2025.section_0028",
        "You qualify to claim this credit if you marked the No box at\nitem C on the front page of your Form IT-201 or Form IT-203.",
    )
    ev_prorate = instruction(
        "ny.source_documents.it360_1i_2025.section_0028",
        "multiply $10 by 6/12 and include the result ($5) on line 49 of Form IT-360.1.",
    )
    ev_prorate_4 = instruction(
        "ny.source_documents.it360_1i_2025.section_0028",
        "(4/12 × $45)",
    )
    ev_acc_dist = instruction(
        "ny.source_documents.it360_1i_2025.section_0028",
        "If you are also entitled to claim the New York City household\ncredit, enter the total of the two credits on line 49.",
    )
    ev_note_2 = instruction(
        "ny.source_documents.it360_1i_2025.section_0032",
        "Note 2 This amount could be 0 or a negative number.",
    )
    ev_note_3 = instruction(
        "ny.source_documents.it360_1i_2025.section_0032",
        "Note 3 For each individual over 7, add the amount in this column to the column 7 amount.",
    )

    hh_credit = dollars(0)
    if claimed == "no":
        if status == "single":
            hh_credit = lookup(
                context,
                "ny.formit3601.nyc_household_credit_table_1",
                keys=[fagi],
                type="money",
                column="credit_amount",
            )
        elif (
            status == "married_filing_jointly"
            or status == "head_of_household"
            or status == "qualifying_surviving_spouse"
        ):
            if status == "married_filing_jointly":
                individuals = line_41 + 1 + 1
            else:
                individuals = line_41 + 1

            if individuals == 1:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_1",
                )
            elif individuals == 2:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_2",
                )
            elif individuals == 3:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_3",
                )
            elif individuals == 4:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_4",
                )
            elif individuals == 5:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_5",
                )
            elif individuals == 6:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_6",
                )
            elif individuals == 7:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_7",
                )
            else:
                c7 = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_7",
                )
                c_over = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_2",
                    keys=[fagi],
                    type="money",
                    column="credit_over_7",
                )
                if c7 is not None and c_over is not None:
                    hh_credit = c7 + (individuals - 7) * c_over
                else:
                    hh_credit = c7
        else:
            fagi_both = fact(
                context,
                "federal_agi_both_returns",
                type="money",
                label="Federal adjusted gross income total from both returns",
            )
            if fagi_both is not None:
                fagi_t3 = fagi_both
            else:
                fagi_t3 = fagi

            individuals = line_41 + 1 + 1

            if individuals == 1:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_1",
                )
            elif individuals == 2:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_2",
                )
            elif individuals == 3:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_3",
                )
            elif individuals == 4:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_4",
                )
            elif individuals == 5:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_5",
                )
            elif individuals == 6:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_6",
                )
            elif individuals == 7:
                hh_credit = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_7",
                )
            else:
                c7 = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_7",
                )
                c_over = lookup(
                    context,
                    "ny.formit3601.nyc_household_credit_table_3",
                    keys=[fagi_t3],
                    type="money",
                    column="credit_over_7",
                )
                if c7 is not None and c_over is not None:
                    hh_credit = c7 + (individuals - 7) * c_over
                else:
                    hh_credit = c7

    if hh_credit is None:
        hh_credit = dollars(0)

    if months > 12:
        m = 12
    elif months < 0:
        m = 0
    else:
        m = months

    prorated_hh_credit = round_dollars(hh_credit * m / 12)

    acc_dist_credit = fact(
        context,
        "nyc_accumulation_distribution_credit",
        type="money",
        label="New York City accumulation distribution credit (submit computation)",
    )
    if acc_dist_credit is None:
        acc_dist_credit = dollars(0)

    total_credit = prorated_hh_credit + acc_dist_credit
    return value(
        total_credit,
        evidence=[
            ev_embedded,
            ev_line_49,
            ev_qualify,
            ev_prorate,
            ev_prorate_4,
            ev_acc_dist,
            ev_note_2,
            ev_note_3,
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_42",
    type="money",
    mode="calculated",
    provides="nyc_tax_less_household_credit",
)
def nyc_tax_less_household_credit(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    line_48 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_40",
        type="money",
    )
    ev = embedded(
        "Subtract line 49 from line 48 (if line 49 is larger than line 48, enter 0)"
    )
    if line_48 is None:
        return no_value(evidence=[ev])

    line_49 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_41",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_48 - line_49), evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_43",
    type="money",
    mode="copied",
)
def nyc_part_year_separate_tax_on_lump_sum_distributions(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    amt = fact(
        context,
        "nyc_part_year_separate_tax_on_lump_sum_distributions",
        type="money",
        label="Part-year New York City separate tax on lump-sum distributions (from Form IT-230)",
    )
    ev = embedded(
        "Part-year New York City separate tax on lump-sum distributions (from Form IT-230)"
    )
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_44",
    type="money",
    mode="copied",
)
def nyc_part_year_resident_tax_on_capital_gain_portion(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    val = semantic_value(context, "capital_gain_tax_nyc", type="money")
    ev = embedded(
        "Part-year New York City resident tax on capital gain portion of lump-sum distributions"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(
        val,
        evidence=[
            ev,
            embedded("(from Form IT-230)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_45",
    type="money",
    mode="calculated",
    provides="nyc_tax_subtotal_with_lump_sum_distributions",
)
def nyc_tax_subtotal_with_lump_sum_distributions(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    line_50 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_42",
        type="money",
    )
    ev = embedded("Add lines 50, 51, and 52")
    if line_50 is None:
        return no_value(evidence=[ev])

    line_51 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_43",
        type="money",
        blank="zero",
    )
    line_52 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_44",
        type="money",
        blank="zero",
    )
    return value(line_50 + line_51 + line_52, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_46",
    type="money",
    mode="user_entry",
)
def credit_for_nyc_part_year_unincorporated_business_tax_paid(context):
    amt = fact(
        context,
        "credit_for_nyc_part_year_unincorporated_business_tax_paid",
        type="money",
        label="Credit for part-year New York City unincorporated business tax paid (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "Credit for part-year New York City unincorporated business tax paid (see instructions)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_2.field_47",
    type="money",
    mode="calculated",
    provides="part_year_nyc_resident_tax",
)
def part_year_nyc_resident_tax(context):
    box_b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_4",
        type="choice",
    )
    if box_b == "yonkers":
        return no_value(
            evidence=[
                embedded(
                    "Part 4 – Part-year New York City resident tax (see instructions)"
                )
            ]
        )

    line_53 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_45",
        type="money",
    )
    ev_1 = embedded(
        "Part-year New York City resident tax (subtract line 54 from line 53 and enter tax on Form IT-201,"
    )
    ev_2 = embedded(
        "line 50, or Form IT-203, line 51; if line 54 is larger than line 53, enter 0)"
    )
    if line_53 is None:
        return no_value(evidence=[ev_1, ev_2])

    line_54 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_2.field_46",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_53 - line_54), evidence=[ev_1, ev_2])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
    type="money",
    mode="copied",
)
def total_nys_taxes_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    val = semantic_value(context, "total_nys_taxes", type="money")
    ev = embedded("Total New York State taxes (Form IT-201, line 46)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_2",
    type="money",
    mode="copied",
)
def empire_state_child_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = semantic_value(context, "empire_state_child_credit", type="money")
    ev = embedded("Empire State child credit (Form IT-201, line 63)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_3",
    type="money",
    mode="copied",
)
def nys_child_and_dependent_care_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = semantic_value(context, "nys_child_and_dependent_care_credit", type="money")
    ev = embedded("NYS child and dependent care credit (Form IT-216, line 14)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_4",
    type="money",
    mode="copied",
)
def nys_earned_income_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = semantic_value(context, "nys_earned_income_credit", type="money")
    ev = embedded("Earned income credit (Form IT-201, line 65)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_5",
    type="money",
    mode="copied",
)
def noncustodial_parent_nys_earned_income_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = fact(
        context,
        "noncustodial_parent_nys_earned_income_credit",
        type="money",
        label="Noncustodial parent New York State earned income credit (Form IT-201, line 66)",
    )
    ev = embedded("Noncustodial parent New York State earned income credit")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_6",
    type="money",
    mode="copied",
)
def real_property_tax_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = semantic_value(context, "real_property_tax_credit", type="money")
    ev = embedded("Real property tax credit (Form IT-201, line 67)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_7",
    type="money",
    mode="copied",
)
def nyc_school_tax_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = fact(
        context,
        "nyc_school_tax_credit",
        type="money",
        label="New York City school tax credit (Form IT-201, lines 69 and 69a)",
    )
    ev = embedded("New York City school tax credit (Form IT-201, lines 69 and 69a)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_8",
    type="money",
    mode="copied",
)
def college_tuition_credit_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    val = fact(
        context,
        "college_tuition_credit",
        type="money",
        label="College tuition credit (Form IT-201, line 68)",
    )
    ev = embedded("College tuition credit (Form IT-201, line 68)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_9",
    type="text",
    mode="informational",
)
def line_62a_intentionally_left_blank(context):
    return None

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_10",
    type="money",
    mode="user_entry",
)
def nys_refundable_credits_full_year(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    amt = fact(
        context,
        "nys_refundable_credits",
        type="money",
        label="New York State refundable credits (see instructions)",
    )
    ev_line_63 = embedded(
        "63 New York State refundable credits (see instructions) ...................... 63"
    )
    ev_instr = instruction(
        "ny.source_documents.it360_1i_2025.section_0034",
        "Line 63 – Enter the amount from Form IT-201-ATT, line 13, less\nany amount from Form IT-119, line 3.",
    )
    if amt is None:
        return no_value(evidence=[ev_line_63, ev_instr])
    return value(amt, evidence=[ev_line_63, ev_instr])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_11",
    type="money",
    mode="calculated",
    provides="total_nys_refundable_credits_full_year",
)
def total_nys_refundable_credits_full_year(context):
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    line_57 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_2",
        type="money",
        blank="zero",
    )
    line_58 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_3",
        type="money",
        blank="zero",
    )
    line_59 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_60 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_61 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_61a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_7",
        type="money",
        blank="zero",
    )
    line_62 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_63 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_10",
        type="money",
        blank="zero",
    )
    total = (
        line_57
        + line_58
        + line_59
        + line_60
        + line_61
        + line_61a
        + line_62
        + line_63
    )
    return value(
        total,
        evidence=[
            embedded(
                "64 Add lines 57 through 63 ................................................................ 64"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_12",
    type="money",
    mode="calculated",
    provides="nys_tax_less_credits_full_year",
)
def nys_tax_less_credits_full_year(context):
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    ev_1 = embedded(
        "65 Subtract line 64 from line 56 (if line 64 is more than line 56, enter 0"
    )
    ev_2 = embedded("here and on Form IT-201, line 57)")
    if line_56 is None:
        return no_value(evidence=[ev_1, ev_2])
    line_64 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_11",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_56 - line_64), evidence=[ev_1, ev_2])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
    type="money",
    mode="copied",
)
def base_tax_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is not None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    val = semantic_value(context, "base_tax", type="money")
    ev = embedded(
        "66 Base tax (Form IT-203, line 44) ........................................................ 66"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_14",
    type="money",
    mode="copied",
)
def nys_nonrefundable_credits_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    val = semantic_value(
        context,
        "it203_att_total_nys_nonrefundable_credits_used",
        type="money",
    )
    ev = embedded(
        "67 New York State nonrefundable credits (Form IT-203-ATT, line 8) ..... 67"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_15",
    type="money",
    mode="calculated",
    provides="base_tax_less_nonrefundable_credits",
)
def base_tax_less_nonrefundable_credits(context):
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    ev = embedded(
        "68 Subtract line 67 from line 66 (if line 67 is more than line 66, enter 0) .. 68"
    )
    if line_66 is None:
        return no_value(evidence=[ev])
    line_67 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_14",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_66 - line_67), evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_16",
    type="money",
    mode="copied",
)
def it203_net_other_nys_taxes_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    val = semantic_value(context, "it203_net_other_nys_taxes", type="money")
    ev = embedded(
        "69 Net other New York State taxes (Form IT-203-ATT, line 33) .............. 69"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_17",
    type="money",
    mode="calculated",
    provides="nys_taxes_subtotal_part_year",
)
def nys_taxes_subtotal_part_year(context):
    line_68 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_15",
        type="money",
    )
    ev = embedded(
        "70 Add lines 68 and 69 ...................................................................... 70"
    )
    if line_68 is None:
        return no_value(evidence=[ev])
    line_69 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_16",
        type="money",
        blank="zero",
    )
    return value(line_68 + line_69, evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_18",
    type="money",
    mode="user_entry",
)
def nys_refundable_credits_part_year(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    amt = fact(
        context,
        "nys_refundable_credits_part_year",
        type="money",
        label="New York State refundable credits (see instructions)",
    )
    ev_line_71 = embedded(
        "71 New York State refundable credits (see instructions)"
    )
    ev_instr = instruction(
        "ny.source_documents.it360_1i_2025.section_0034",
        "Line 71 – Enter the total amounts from Form IT-203-ATT, lines 9,\n10, and 12, less any amount from Form IT-119, line 3.",
    )
    if amt is None:
        return no_value(evidence=[ev_line_71, ev_instr])
    return value(amt, evidence=[ev_line_71, ev_instr])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_19",
    type="text",
    mode="informational",
)
def line_71a_intentionally_left_blank(context):
    return None


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_20",
    type="money",
    mode="copied",
)
def nyc_school_tax_credit_part_year_copied(context):
    box_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_3",
        type="choice",
    )
    if box_a == "nyc":
        return no_value(
            evidence=[
                embedded(
                    "Part 5 – Part-year Yonkers resident income tax surcharge (see instructions)"
                )
            ]
        )
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    val = fact(
        context,
        "nyc_school_tax_credit_part_year",
        type="money",
        label="New York City school tax credit (Form IT-203, lines 60 and 60a)",
    )
    ev = embedded("71b New York City school tax credit (Form IT-203, lines 60 and 60a)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_21",
    type="money",
    mode="calculated",
    provides="total_nys_refundable_credits_part_year",
)
def total_nys_refundable_credits_part_year(context):
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    line_71 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_18",
        type="money",
        blank="zero",
    )
    line_71b = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_20",
        type="money",
        blank="zero",
    )
    total = line_71 + line_71b
    return value(
        total,
        evidence=[
            embedded("71c Add lines 71 and 71b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_22",
    type="money",
    mode="calculated",
    provides="nys_tax_less_credits_part_year",
)
def nys_tax_less_credits_part_year(context):
    line_70 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_17",
        type="money",
    )
    ev = embedded(
        "72 Subtract line 71c from line 70 (if line 71c is more than line 70, enter 0)"
    )
    if line_70 is None:
        return no_value(evidence=[ev])
    line_71c = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_21",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_70 - line_71c), evidence=[ev])

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_23",
    type="rate",
    mode="calculated",
    provides="income_percentage_full_year_nys_resident",
)
def income_percentage_full_year_nys_resident(context):
    line_56 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_1",
        type="money",
    )
    if line_56 is None:
        return no_value(
            evidence=[
                embedded("Full-year NYS resident"),
            ]
        )
    line_20_c = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_69",
        type="money",
    )
    line_20_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_67",
        type="money",
    )
    if line_20_c is None or line_20_a is None:
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0035",
                    "Income percentage worksheet",
                )
            ]
        )
    if line_20_a <= dollars(0) or line_20_c <= dollars(0):
        return value(
            0.0,
            evidence=[
                embedded("73 Income percentage (see worksheet in the instructions)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0035",
                    "c Divide line a by line b. Round the result to the\nfourth decimal place ....................................... c",
                ),
            ],
        )
    pct = round_rate(line_20_c / line_20_a, 4)
    return value(
        pct,
        evidence=[
            embedded("73 Income percentage (see worksheet in the instructions)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0034",
                "Line 73 – Income percentage\nEnter in the applicable column your income percentage from the\nworksheet below.",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "a Enter the amount from Form IT-360.1, line 20,\nColumn C ....................................................... a",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "b Enter the amount from Form IT-360.1, line 20,\nColumn A ........................................................ b",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "c Divide line a by line b. Round the result to the\nfourth decimal place ....................................... c",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_24",
    type="rate",
    mode="calculated",
    provides="income_percentage_part_year_nys_resident",
)
def income_percentage_part_year_nys_resident(context):
    line_66 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_13",
        type="money",
    )
    if line_66 is None:
        return no_value(
            evidence=[
                embedded("Part-year NYS resident"),
            ]
        )
    line_20_c = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_69",
        type="money",
    )
    line_20_a = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_1.field_67",
        type="money",
    )
    if line_20_c is None or line_20_a is None:
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0035",
                    "Income percentage worksheet",
                )
            ]
        )
    if line_20_a <= dollars(0) or line_20_c <= dollars(0):
        return value(
            0.0,
            evidence=[
                embedded("73 Income percentage (see worksheet in the instructions)"),
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0035",
                    "c Divide line a by line b. Round the result to the\nfourth decimal place ....................................... c",
                ),
            ],
        )
    pct = round_rate(line_20_c / line_20_a, 4)
    return value(
        pct,
        evidence=[
            embedded("73 Income percentage (see worksheet in the instructions)"),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0034",
                "Line 73 – Income percentage\nEnter in the applicable column your income percentage from the\nworksheet below.",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "a Enter the amount from Form IT-360.1, line 20,\nColumn C ....................................................... a",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "b Enter the amount from Form IT-360.1, line 20,\nColumn A ........................................................ b",
            ),
            instruction(
                "ny.source_documents.it360_1i_2025.section_0035",
                "c Divide line a by line b. Round the result to the\nfourth decimal place ....................................... c",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_25",
    type="money",
    mode="calculated",
    provides="net_state_tax_full_year_residents",
)
def net_state_tax_full_year_residents(context):
    line_65 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_12",
        type="money",
    )
    line_73 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_23",
        type="rate",
    )
    ev_1 = embedded(
        "74 Multiply line 65 by line 73. This is the net state tax for full-year"
    )
    ev_2 = embedded("state residents")
    if line_65 is None or line_73 is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(round_dollars(line_65 * line_73), evidence=[ev_1, ev_2])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_26",
    type="money",
    mode="calculated",
    provides="net_state_tax_part_year_residents",
)
def net_state_tax_part_year_residents(context):
    line_72 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_22",
        type="money",
    )
    line_73 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_24",
        type="rate",
    )
    ev_1 = embedded(
        "75 Multiply line 72 by line 73. This is the net state tax for part-year"
    )
    ev_2 = embedded("state residents")
    if line_72 is None or line_73 is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(round_dollars(line_72 * line_73), evidence=[ev_1, ev_2])


@field_rule(
    target="ny.source_documents.it360_1_2025_fill_in.page_3.field_27",
    type="money",
    mode="calculated",
    provides="part_year_yonkers_resident_income_tax_surcharge",
)
def part_year_yonkers_resident_income_tax_surcharge(context):
    line_74 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_25",
        type="money",
    )
    line_75 = field(
        context,
        "ny.source_documents.it360_1_2025_fill_in.page_3.field_26",
        type="money",
    )
    ev_1 = embedded("77 Part-year Yonkers resident income tax surcharge")
    ev_2 = embedded(
        "(Full-year NYS residents: Multiply line 74 by line 76. Part-year NYS residents: Multiply line 75 by line 76.)."
    )
    ev_rate_line = embedded(
        "76 Yonkers resident tax rate .............................................................. 76"
    )
    ev_rate_val = embedded(".1675")
    if line_74 is not None:
        return value(
            round_dollars(line_74 * 0.1675),
            evidence=[ev_1, ev_2, ev_rate_line, ev_rate_val],
        )
    if line_75 is not None:
        return value(
            round_dollars(line_75 * 0.1675),
            evidence=[ev_1, ev_2, ev_rate_line, ev_rate_val],
        )
    return no_value(evidence=[ev_1, ev_2])
