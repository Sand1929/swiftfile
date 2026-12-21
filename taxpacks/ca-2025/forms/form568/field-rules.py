@field_rule(target="ca.source_documents.2025_568.page_1.field_1", type="date", mode="user_entry")
def fiscal_year_beginning_date(context):
    val = fact(context, "fiscal_year_begin", type="date", label="For calendar year 2025 or fiscal year beginning")
    return value(val, evidence=[embedded("For calendar year 2025 or fiscal year beginning")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_ending_date(context):
    val = fact(context, "fiscal_year_end", type="date", label="and ending")
    return value(val, evidence=[embedded("and ending")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_3", type="text", mode="user_entry")
def limited_liability_company_name(context):
    val = fact(context, "llc_name", type="text", label="Limited liability company name")
    return value(val, evidence=[embedded("Limited liability company name (type or print)")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_4", type="text", mode="user_entry")
def california_secretary_of_state_file_number(context):
    val = fact(context, "ca_sos_file_number", type="text", label="California Secretary of State (SOS) file number")
    return value(val, evidence=[embedded("A California Secretary of State (SOS) file number")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_5", type="text", mode="user_entry")
def additional_information_entry(context):
    val = fact(context, "additional_information", type="text", label="Additional information")
    return value(val, evidence=[embedded("Additional information")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_6", type="text", mode="user_entry")
def federal_employer_identification_number(context):
    val = fact(context, "fein", type="text", label="FEIN")
    return value(val, evidence=[embedded("B FEIN")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_7", type="text", mode="user_entry")
def street_address_entry(context):
    val = fact(context, "street_address", type="text", label="Street address (suite, room, PO box)")
    return value(val, evidence=[embedded("Street address (suite, room, PO box)")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_8", type="text", mode="user_entry")
def pmb_number_entry(context):
    val = fact(context, "pmb_no", type="text", label="PMB no.")
    return value(val, evidence=[embedded("PMB no.")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_9", type="text", mode="user_entry")
def city_entry(context):
    val = fact(context, "city", type="text", label="City")
    return value(val, evidence=[embedded("City (If the LLC has a foreign address, see instructions.)")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_10", type="text", mode="user_entry")
def state_entry(context):
    val = fact(context, "state", type="text", label="State")
    return value(val, evidence=[embedded("State")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_11", type="text", mode="user_entry")
def zip_code_entry(context):
    val = fact(context, "zip_code", type="text", label="ZIP code")
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_12", type="text", mode="user_entry")
def foreign_country_name_entry(context):
    val = fact(context, "foreign_country_name", type="text", label="Foreign country name")
    return value(val, evidence=[embedded("Foreign country name")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_13", type="text", mode="user_entry")
def foreign_province_state_county_entry(context):
    val = fact(context, "foreign_province_state_county", type="text", label="Foreign province/state/county")
    return value(val, evidence=[embedded("Foreign province/state/county")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_14", type="text", mode="user_entry")
def foreign_postal_code_entry(context):
    val = fact(context, "foreign_postal_code", type="text", label="Foreign postal code")
    return value(val, evidence=[embedded("Foreign postal code")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_15", type="choice", mode="choice")
def accounting_method_cash(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (attach explanation)",
        },
    )
    source = embedded("• (1) □ Cash (2) □ Accrual (3) □ Other (attach explanation) •")
    if method == "cash":
        return value("cash", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_568.page_1.field_16", type="choice", mode="choice")
def accounting_method_accrual(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (attach explanation)",
        },
    )
    source = embedded("• (1) □ Cash (2) □ Accrual (3) □ Other (attach explanation) •")
    if method == "accrual":
        return value("accrual", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_568.page_1.field_17", type="choice", mode="choice")
def accounting_method_other(context):
    method = choice(
        context,
        "accounting_method",
        label="Accounting method",
        options={
            "cash": "Cash",
            "accrual": "Accrual",
            "other": "Other (attach explanation)",
        },
    )
    source = embedded("• (1) □ Cash (2) □ Accrual (3) □ Other (attach explanation) •")
    if method == "other":
        supporting(
            context,
            "other_accounting_method_explanation",
            type="text",
            label="Explanation of other accounting method",
            evidence=[source],
        )
        require(context, "other_accounting_method_explanation", evidence=[source])
        return value("other", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_568.page_1.field_18", type="date", mode="user_entry")
def date_business_started_in_california(context):
    start_date = fact(
        context,
        "date_business_started_in_ca",
        type="date",
        label="Date business started in California",
    )
    return value(start_date, evidence=[embedded("Date business started in CA")])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_19",
    type="money",
    mode="calculated",
    provides="total_assets_end_of_year",
)
def total_assets_end_of_year(context):
    form_cite = embedded("G Enter total assets at end of year.")
    item_g_cite = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0045",
        "If the LLC is required to complete this item, enter the total assets at the end of the\nLLC’s taxable year. This is determined by the accounting method regularly used to\nmaintain the LLC’s books and records. If there are no assets at the end of the\ntaxable year, enter $0.",
    )
    schedule_l_cite = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0088",
        "If Question 4a through Question 4c on federal Form 1065, Schedule B, are all\nanswered “Yes” and the LLC has 10 or fewer members, the LLC is not required to\ncomplete Schedules L, M-1, M-2, or Item G on Side 1 of Form 568 or Item K on\nSchedule K-1 (568).",
    )
    eoy_cash = field(context, "ca.source_documents.2025_568.page_6.field_2", type="money")
    eoy_receivables = field(context, "ca.source_documents.2025_568.page_6.field_4", type="money")
    eoy_bad_debt_allowance = field(context, "ca.source_documents.2025_568.page_6.field_7", type="money")
    eoy_inventories = field(context, "ca.source_documents.2025_568.page_6.field_10", type="money")
    eoy_us_gov_obligations = field(context, "ca.source_documents.2025_568.page_6.field_12", type="money")
    eoy_tax_exempt_securities = field(context, "ca.source_documents.2025_568.page_6.field_14", type="money")
    eoy_other_current_assets = field(context, "ca.source_documents.2025_568.page_6.field_16", type="money")
    eoy_loans_to_members = field(context, "ca.source_documents.2025_568.page_6.field_18", type="money")
    eoy_mortgage_loans = field(context, "ca.source_documents.2025_568.page_6.field_20", type="money")
    eoy_other_investments = field(context, "ca.source_documents.2025_568.page_6.field_22", type="money")
    eoy_buildings_depreciable = field(context, "ca.source_documents.2025_568.page_6.field_24", type="money")
    eoy_accumulated_depreciation = field(context, "ca.source_documents.2025_568.page_6.field_27", type="money")
    eoy_depletable_assets = field(context, "ca.source_documents.2025_568.page_6.field_30", type="money")
    eoy_accumulated_depletion = field(context, "ca.source_documents.2025_568.page_6.field_33", type="money")
    eoy_land = field(context, "ca.source_documents.2025_568.page_6.field_36", type="money")
    eoy_intangible_assets = field(context, "ca.source_documents.2025_568.page_6.field_38", type="money")
    eoy_accumulated_amortization = field(context, "ca.source_documents.2025_568.page_6.field_41", type="money")
    eoy_other_assets = field(context, "ca.source_documents.2025_568.page_6.field_44", type="money")
    has_schedule_l_eoy_assets = (
        eoy_cash is not None
        or eoy_receivables is not None
        or eoy_bad_debt_allowance is not None
        or eoy_inventories is not None
        or eoy_us_gov_obligations is not None
        or eoy_tax_exempt_securities is not None
        or eoy_other_current_assets is not None
        or eoy_loans_to_members is not None
        or eoy_mortgage_loans is not None
        or eoy_other_investments is not None
        or eoy_buildings_depreciable is not None
        or eoy_accumulated_depreciation is not None
        or eoy_depletable_assets is not None
        or eoy_accumulated_depletion is not None
        or eoy_land is not None
        or eoy_intangible_assets is not None
        or eoy_accumulated_amortization is not None
        or eoy_other_assets is not None
    )
    if has_schedule_l_eoy_assets:
        schedule_l_total_assets = field(
            context,
            "ca.source_documents.2025_568.page_6.field_46",
            type="money",
        )
        if schedule_l_total_assets is not None:
            return value(
                schedule_l_total_assets,
                evidence=[form_cite, item_g_cite, schedule_l_cite],
            )
        return no_value(evidence=[form_cite, item_g_cite, schedule_l_cite])
    reported_total_assets = fact(
        context,
        "total_assets_end_of_year_from_form_1065",
        type="money",
        label="Total assets at end of taxable year from federal Form 1065",
        description="Total assets at the end of the LLC's taxable year from federal Form 1065 (Item F / Schedule L) per the LLC's books and records. Leave blank if exempt from completing Schedule L and Item G.",
    )
    if reported_total_assets is None:
        return no_value(evidence=[form_cite, item_g_cite, schedule_l_cite])
    return value(reported_total_assets, evidence=[form_cite, item_g_cite, schedule_l_cite])

@field_rule(target="ca.source_documents.2025_568.page_1.field_20", type="choice", mode="choice")
def return_type_initial_return(context):
    selected = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if selected == "initial_return":
        return value("initial_return", evidence=[embedded("H Check the applicable box")])
    return no_value(evidence=[embedded("H Check the applicable box")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_21", type="choice", mode="choice")
def return_type_final_return(context):
    selected = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if selected == "final_return":
        return value("final_return", evidence=[embedded("H Check the applicable box")])
    return no_value(evidence=[embedded("H Check the applicable box")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_22", type="choice", mode="choice")
def return_type_amended_return(context):
    selected = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if selected == "amended_return":
        return value("amended_return", evidence=[embedded("H Check the applicable box")])
    return no_value(evidence=[embedded("H Check the applicable box")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_23", type="choice", mode="choice")
def return_type_protective_claim(context):
    selected = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if selected == "protective_claim":
        return value("protective_claim", evidence=[embedded("H Check the applicable box")])
    return no_value(evidence=[embedded("H Check the applicable box")])

@field_rule(target="ca.source_documents.2025_568.page_1.field_24", type="choice", mode="choice")
def item_i1_acquired_control_or_majority_ownership_yes(context):
    selected = choice(
        context,
        "llc_acquired_control_or_majority_ownership",
        label="Did this LLC acquire >50% control or majority ownership in another legal entity that owned California real property, leased it for 35+ years, or leased it from a government agency for any term? (If yes to both questions, answer yes; otherwise No.)",
        description="During this taxable year, did this LLC acquire control or majority ownership (more than a 50% interest) in another legal entity? If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1 = embedded(
        "(1) During this taxable year, did this LLC acquire control or majority ownership (more than a 50% interest) in another legal entity?"
    )
    q2 = embedded(
        "If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years\nor more, or lease such property from a government agency for any term? If yes to both questions, answer yes"
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "yes":
        return value("yes", evidence=[q1, q2, instr])
    return no_value(evidence=[q1, q2, instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_25", type="choice", mode="choice")
def item_i1_acquired_control_or_majority_ownership_no(context):
    selected = choice(
        context,
        "llc_acquired_control_or_majority_ownership",
        label="Did this LLC acquire >50% control or majority ownership in another legal entity that owned California real property, leased it for 35+ years, or leased it from a government agency for any term? (If yes to both questions, answer yes; otherwise No.)",
        description="During this taxable year, did this LLC acquire control or majority ownership (more than a 50% interest) in another legal entity? If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1 = embedded(
        "(1) During this taxable year, did this LLC acquire control or majority ownership (more than a 50% interest) in another legal entity?"
    )
    q2 = embedded(
        "If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years\nor more, or lease such property from a government agency for any term? If yes to both questions, answer yes"
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "no":
        return value("no", evidence=[q1, q2, instr])
    return no_value(evidence=[q1, q2, instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_26", type="choice", mode="choice")
def item_i2_another_entity_acquired_control_or_majority_ownership_yes(context):
    selected = choice(
        context,
        "another_entity_acquired_control_or_majority_ownership",
        label="Did another person or legal entity acquire >50% control or majority ownership of this LLC (or a controlled entity) that owned California real property, leased it for 35+ years, or leased it from a government agency for any term? (If yes to both questions, answer yes; otherwise No.)",
        description="During this taxable year, did another person or legal entity acquire control or majority ownership (more than a 50% interest) of this LLC or any legal entity in which the partnership holds a controlling or majority interest? If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1a = embedded(
        "(2) During this taxable year, did another person or legal entity acquire control or majority ownership (more than a 50%"
    )
    q1b = embedded(
        "interest) of this LLC or any legal entity in which the partnership holds a controlling or majority interest?"
    )
    q2 = embedded(
        "If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of\n35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes."
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "yes":
        return value("yes", evidence=[q1a, q1b, q2, instr])
    return no_value(evidence=[q1a, q1b, q2, instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_27", type="choice", mode="choice")
def item_i2_another_entity_acquired_control_or_majority_ownership_no(context):
    selected = choice(
        context,
        "another_entity_acquired_control_or_majority_ownership",
        label="Did another person or legal entity acquire >50% control or majority ownership of this LLC (or a controlled entity) that owned California real property, leased it for 35+ years, or leased it from a government agency for any term? (If yes to both questions, answer yes; otherwise No.)",
        description="During this taxable year, did another person or legal entity acquire control or majority ownership (more than a 50% interest) of this LLC or any legal entity in which the partnership holds a controlling or majority interest? If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of 35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1a = embedded(
        "(2) During this taxable year, did another person or legal entity acquire control or majority ownership (more than a 50%"
    )
    q1b = embedded(
        "interest) of this LLC or any legal entity in which the partnership holds a controlling or majority interest?"
    )
    q2 = embedded(
        "If yes, did the acquired entity(ies) own California real property (i.e., land, buildings), lease such property for a term of\n35 years or more, or lease such property from a government agency for any term? If yes to both questions, answer yes."
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "no":
        return value("no", evidence=[q1a, q1b, q2, instr])
    return no_value(evidence=[q1a, q1b, q2, instr])

@field_rule(target="ca.source_documents.2025_568.page_1.field_28", type="choice", mode="choice")
def item_i3_ca_real_property_transferred_excluded_from_reassessment_yes(context):
    selected = choice(
        context,
        "ca_real_property_transferred_excluded_from_reassessment",
        label="Has California real property transferred to the LLC excluded from property tax reassessment under R&TC Section 62(a)(2), and during this taxable year has >50% of the LLC's ownership interests cumulatively transferred in one or more transactions and not been reported on a previous year's tax return? (If yes to both questions, answer yes; otherwise No.)",
        description="Has California real property (i.e., land, buildings) transferred to the LLC that was excluded from property tax reassessment under Revenue and Taxation Code Section 62(a)(2)? If yes, during this taxable year, has more than 50% of the LLC's ownership interests cumulatively transferred in one or more transactions and it was not reported on a previous year's tax return? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1a = embedded(
        "(3) Has California real property (i.e., land, buildings) transferred to the LLC that was excluded from property tax"
    )
    q1b = embedded(
        "reassessment under Revenue and Taxation Code Section 62(a)(2)?"
    )
    q2 = embedded(
        "If yes, during this taxable year, has more than 50% of the LLC's ownership interests cumulatively transferred in one\nor more transactions and it was not reported on a previous year's tax return? If yes to both questions, answer yes."
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "yes":
        return value("yes", evidence=[q1a, q1b, q2, instr])
    return no_value(evidence=[q1a, q1b, q2, instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_29", type="choice", mode="choice")
def item_i3_ca_real_property_transferred_excluded_from_reassessment_no(context):
    selected = choice(
        context,
        "ca_real_property_transferred_excluded_from_reassessment",
        label="Has California real property transferred to the LLC excluded from property tax reassessment under R&TC Section 62(a)(2), and during this taxable year has >50% of the LLC's ownership interests cumulatively transferred in one or more transactions and not been reported on a previous year's tax return? (If yes to both questions, answer yes; otherwise No.)",
        description="Has California real property (i.e., land, buildings) transferred to the LLC that was excluded from property tax reassessment under Revenue and Taxation Code Section 62(a)(2)? If yes, during this taxable year, has more than 50% of the LLC's ownership interests cumulatively transferred in one or more transactions and it was not reported on a previous year's tax return? If yes to both questions, answer yes; otherwise answer No.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    q1a = embedded(
        "(3) Has California real property (i.e., land, buildings) transferred to the LLC that was excluded from property tax"
    )
    q1b = embedded(
        "reassessment under Revenue and Taxation Code Section 62(a)(2)?"
    )
    q2 = embedded(
        "If yes, during this taxable year, has more than 50% of the LLC's ownership interests cumulatively transferred in one\nor more transactions and it was not reported on a previous year's tax return? If yes to both questions, answer yes."
    )
    instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0048",
        "All LLCs must answer all three questions.",
    )
    if selected == "no":
        return value("no", evidence=[q1a, q1b, q2, instr])
    return no_value(evidence=[q1a, q1b, q2, instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_30", type="money", mode="copied")
def line_1_total_income_from_schedule_iw(context):
    schedule_iw_line_17 = field(context, "ca.source_documents.2025_568.page_7.field_25", type="money")
    form_cite = embedded(
        "1 Total income from Schedule IW, Limited Liability Company Income Worksheet. See instructions"
    )
    instr_cite = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0053",
        "Enter the LLC’s “Total California Income” as computed on line 17 of Schedule IW.\nThe amount entered on Form 568, line 1, may not be a negative number.",
    )
    if schedule_iw_line_17 is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(max(dollars(0), schedule_iw_line_17), evidence=[form_cite, instr_cite])

@field_rule(
    target="ca.source_documents.2025_568.page_1.field_31",
    type="money",
    mode="calculated",
    provides="llc_fee",
)
def limited_liability_company_fee(context):
    title_holding_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0019",
        "exclude certain title\nholding companies that are tax exempt provided that they are treated as\npartnerships or disregarded entities for tax purposes. As such they are not liable\nfor the annual LLC tax and fee.",
    )
    small_business_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0020",
        "($250,000) or less of total income from all sources derived from or attributable to\nCalifornia.",
    )
    deployed_military_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0020",
        "If the LLC is claiming Deployed Military Exemption, enter zero on line 2 and line 3 of\nForm 568.",
    )
    fee_table_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0021",
        "Use the following chart to compute the fee:",
    )
    fee_threshold_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0021",
        "If you have a total California annual income of $250,000 or greater, you must report\na fee.",
    )
    line_2_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0054",
        "Enter the amount of the LLC fee. The LLC must pay a fee if the total California\nincome is equal to or greater than $250,000.\n\nEnter zero if the LLC is claiming Deployed Military Exemption.",
    )

    line_1 = field(context, "ca.source_documents.2025_568.page_1.field_30", type="money")

    is_exempt_title_holding = (
        fact(
            context,
            "llc_is_501c2_or_501c25_title_holding_entity",
            type="boolean",
            label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?",
        )
        or fact(
            context,
            "llc_exempt_501c2_or_501c25",
            type="boolean",
            label="Exempt under IRC 501(c)(2) or 501(c)(25)",
        )
    )
    if is_exempt_title_holding:
        return no_value(evidence=[title_holding_ev])

    if line_1 is None or line_1 <= dollars(250000):
        deployed_military_exempt = fact(
            context,
            "llc_deployed_military_owner_loss_or_ceased",
            type="boolean",
            label="Is the LLC solely owned by a deployed member of the U.S. Armed Forces and operating at a loss or ceased operation?",
            description="Deployed Military Exemption applies to a small business LLC ($250,000 or less of total California income) solely owned by a deployed member of the U.S. Armed Forces that operates at a loss or ceases operation.",
        )
        if deployed_military_exempt:
            return value(
                dollars(0),
                evidence=[small_business_ev, deployed_military_ev, line_2_ev],
            )

    if line_1 is None or line_1 < dollars(250000):
        return no_value(evidence=[fee_threshold_ev, line_2_ev])

    fee = lookup(
        context,
        "ca.form568.llc_fee",
        keys=[line_1],
        type="money",
        column="llc_fee",
    )
    if fee is None:
        return no_value(evidence=[fee_table_ev, fee_threshold_ev])
    return value(fee, evidence=[fee_table_ev, fee_threshold_ev, line_2_ev])

@field_rule(
    target="ca.source_documents.2025_568.page_1.field_32",
    type="money",
    mode="calculated",
    provides="annual_llc_tax",
)
def annual_limited_liability_company_tax(context):
    title_holding_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0019",
        "exclude certain title\nholding companies that are tax exempt provided that they are treated as\npartnerships or disregarded entities for tax purposes. As such they are not liable\nfor the annual LLC tax and fee.",
    )
    small_business_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0020",
        "($250,000) or less of total income from all sources derived from or attributable to\nCalifornia.",
    )
    deployed_military_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0020",
        "If the LLC is claiming Deployed Military Exemption, enter zero on line 2 and line 3 of\nForm 568.",
    )
    line_3_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0055",
        "Enter the $800 annual tax.",
    )
    line_3_deployed_ev = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0055",
        "Enter zero on line 3 if the LLC is claiming Deployed Military Exemption.",
    )

    line_1 = field(context, "ca.source_documents.2025_568.page_1.field_30", type="money")

    is_exempt_title_holding = (
        fact(
            context,
            "llc_is_501c2_or_501c25_title_holding_entity",
            type="boolean",
            label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?",
        )
        or fact(
            context,
            "llc_exempt_501c2_or_501c25",
            type="boolean",
            label="Exempt under IRC 501(c)(2) or 501(c)(25)",
        )
    )
    if is_exempt_title_holding:
        return no_value(evidence=[title_holding_ev])

    if line_1 is None or line_1 <= dollars(250000):
        deployed_military_exempt = fact(
            context,
            "llc_deployed_military_owner_loss_or_ceased",
            type="boolean",
            label="Is the LLC solely owned by a deployed member of the U.S. Armed Forces and operating at a loss or ceased operation?",
            description="Deployed Military Exemption applies to a small business LLC ($250,000 or less of total California income) solely owned by a deployed member of the U.S. Armed Forces that operates at a loss or ceases operation.",
        )
        if deployed_military_exempt:
            return value(
                dollars(0),
                evidence=[small_business_ev, deployed_military_ev, line_3_deployed_ev],
            )

    doing_biz_l3 = fact(
        context,
        "llc_doing_business_in_california",
        type="boolean",
        label="Is the LLC doing business in California?",
    )
    if not doing_biz_l3:
        cancel_exempt_l3 = fact(
            context,
            "llc_exempt_final_return_cancellation",
            type="boolean",
            label="Exempt under R&TC Section 17947 final-return cancellation?",
        )
        if cancel_exempt_l3:
            return value(dollars(0), evidence=[small_business_ev, line_3_ev])

    return value(dollars(800), evidence=[small_business_ev, line_3_ev])


@field_rule(target="ca.source_documents.2025_568.page_1.field_33", type="money", mode="copied")
def pass_through_entity_elective_tax(context):
    ev_form = embedded("4 Pass-through entity elective tax. See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0056",
        "Enter the total amount of elective tax from form FTB 3804, Part I, Elective Tax, line\n3.",
    )
    val = semantic_value(context, "total_elective_tax", type="money")
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_34", type="money", mode="copied")
def nonconsenting_nonresident_members_tax_liability(context):
    ev_form = embedded("5 Nonconsenting nonresident members’ tax liability from Schedule T (Side 4)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0057",
        "Enter the total tax computed on Schedule T from Side 4 of Form 568.",
    )
    val = field(context, "ca.source_documents.2025_568.page_4.field_81", type="money")
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_35", type="money", mode="user_entry")
def partnership_level_tax_entry(context):
    ev_form = embedded(
        "6 Partnership level tax. If IRS concluded a centralized audit for this year, see instructions. If not, leave blank."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0058",
        "Use this line to report the Partnership Level Tax (PLT) for California purposes\nresulting from changes or corrections made by IRS under its centralized\npartnership audit regime.",
    )
    val = fact(
        context,
        "partnership_level_tax",
        type="money",
        label="Partnership level tax",
        description="Partnership Level Tax (PLT) for California purposes resulting from IRS centralized partnership audit changes; leave blank if not applicable.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_36",
    type="money",
    mode="calculated",
    provides="total_tax_and_fee",
)
def total_tax_and_fee(context):
    ev_form = embedded("7 Total tax and fee. Add line 2, line 3, line 4, line 5, and line 6.")
    line_2 = field(context, "ca.source_documents.2025_568.page_1.field_31", type="money", blank="zero")
    line_3 = field(context, "ca.source_documents.2025_568.page_1.field_32", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_568.page_1.field_33", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_568.page_1.field_34", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_568.page_1.field_35", type="money", blank="zero")
    total = line_2 + line_3 + line_4 + line_5 + line_6
    return value(total, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_1.field_37",
    type="money",
    mode="calculated",
    provides="amount_paid_with_forms_ftb_3537_3522_3536",
)
def amount_paid_with_ftb_3537_3522_3536(context):
    ev_form = embedded("8 Amount paid with form FTB 3537 and 2025 form FTB 3522 and form FTB 3536")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0059",
        "Enter the amount paid with form FTB 3537 and 2025 form FTB 3522 and form FTB\n3536. If the LLC is a nonconsenting nonresident member of another LLC, an amount\nwill be entered on line 15e of the Schedule K-1 from that LLC. In addition to amounts\npaid with form FTB 3537 and 2025 form FTB 3522 and form FTB 3536, the amount\nfrom line 15e of the Schedule K-1 may be claimed on line 8, but may not exceed the\namount on line 5.",
    )
    line_5 = field(context, "ca.source_documents.2025_568.page_1.field_34", type="money", blank="zero")
    paid_3522 = fact(
        context,
        "form3522_annual_llc_tax_paid",
        type="money",
        label="2025 annual LLC tax paid (form FTB 3522, Web Pay, or EFW)",
        description="Amount of 2025 annual LLC tax actually paid via 2025 form FTB 3522, Web Pay, or Electronic Funds Withdrawal (EFW).",
    )
    paid_3536 = fact(
        context,
        "llc_estimated_fee_payment",
        type="money",
        label="Amount paid with 2025 form FTB 3536",
        description="Estimated LLC fee paid with 2025 form FTB 3536 (or electronically).",
    )
    paid_3537 = fact(
        context,
        "form3537_extension_payment",
        type="money",
        label="Amount paid with form FTB 3537",
        description="Payment for automatic extension for LLCs paid with form FTB 3537 (or electronically).",
    )
    k1_15e_paid = fact(
        context,
        "other_llc_k1_line_15e_ncnr_tax_paid",
        type="money",
        label="Nonconsenting nonresident member tax paid by another LLC (Schedule K-1 (568), line 15e)",
        description="Nonconsenting nonresident member tax paid on this LLC's behalf by another LLC, from that LLC's Schedule K-1 (568), line 15e.",
    )
    if paid_3522 is None and paid_3536 is None and paid_3537 is None and k1_15e_paid is None:
        return no_value(evidence=[ev_form, ev_instr])
    amt_3522 = paid_3522 if paid_3522 is not None else dollars(0)
    amt_3536 = paid_3536 if paid_3536 is not None else dollars(0)
    amt_3537 = paid_3537 if paid_3537 is not None else dollars(0)
    amt_k1_15e = (
        min(max(dollars(0), k1_15e_paid), max(dollars(0), line_5))
        if k1_15e_paid is not None
        else dollars(0)
    )
    total = amt_3522 + amt_3536 + amt_3537 + amt_k1_15e
    return value(total, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_38",
    type="money",
    mode="calculated",
    provides="amounts_paid_for_pass_through_entity_elective_tax",
)
def amounts_paid_for_pass_through_entity_elective_tax(context):
    ev_form = embedded("9 Amounts paid for pass-through entity elective tax")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0060",
        "Enter any payments made for pass-through entity elective tax for the 2025 taxable\nyear. This includes electronic payments and payments made with form FTB 3893.\nThis also includes elective tax payments made with the entity's return.",
    )
    payment_1 = fact(
        context,
        "payment_1_amount",
        type="money",
        label="Amount of payment",
        description="2025 pass-through entity elective tax Payment 1 made with form FTB 3893 (or electronically).",
    )
    other_prior = fact(
        context,
        "other_prior_2025_pte_elective_tax_payments",
        type="money",
        label="Other prior 2025 PTE elective tax payments",
        description="Other prior 2025 pass-through entity elective tax payments from form FTB 3893.",
    )
    paid_with_return = fact(
        context,
        "pte_elective_tax_paid_with_return",
        type="money",
        label="Additional 2025 PTE elective tax payment made with Form 568",
        description="Any additional 2025 pass-through entity elective tax payment made with Form 568 (not included on form FTB 3893).",
    )
    if payment_1 is not None or other_prior is not None or paid_with_return is not None:
        amt_payment_1 = payment_1 if payment_1 is not None else dollars(0)
        amt_other_prior = other_prior if other_prior is not None else dollars(0)
        amt_paid_with_return = paid_with_return if paid_with_return is not None else dollars(0)
        total = amt_payment_1 + amt_other_prior + amt_paid_with_return
        return value(total, evidence=[ev_form, ev_instr])
    total_paid = record(
        context,
        "pte_elective_tax_payments_made_2025",
        type="money",
        label="2025 pass-through entity elective tax payments made, from payment records",
        description="Total 2025 pass-through entity elective tax payments made electronically, with form FTB 3893, and with Form 568, from your payment records.",
    )
    if total_paid is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(total_paid, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_568.page_1.field_39", type="money", mode="user_entry")
def overpayment_from_prior_year_allowed_as_credit(context):
    ev_form = embedded("10 Overpayment from prior year allowed as a credit")
    val = fact(
        context,
        "prior_year_overpayment_credit",
        type="money",
        label="Overpayment from prior year allowed as a credit",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_40",
    type="money",
    mode="calculated",
    provides="total_withholding",
)
def withholding_form_592b_and_593(context):
    ev_form = embedded("11 Withholding (Form 592-B and/or 593)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0061",
        "If the LLC was withheld upon by another entity, the LLC can either allocate the\nentire withholding credit to all its members or claim a portion on line 11 (not to\nexceed the total tax and fee due) and allocate the remaining portion to all its\nmembers.",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0061",
        "If the LLC claims any of the amount withheld, attach Form 592-B or Form\n\n593, Real Estate Withholding Statement, to the front lower portion of the LLC\nreturn.",
    )
    line_7 = field(context, "ca.source_documents.2025_568.page_1.field_36", type="money", blank="zero")
    claimed_withholding = fact(
        context,
        "llc_claimed_withholding_form_592b_or_593",
        type="money",
        label="Withholding claimed on Form 568 (Form 592-B and/or Form 593)",
        description="Portion of California withholding from Form 592-B and/or Form 593 that the LLC elects to claim on Form 568, line 11 (rather than allocate to its members).",
    )
    if claimed_withholding is None:
        return no_value(evidence=[ev_form, ev_instr])
    max_claimable = max(dollars(0), line_7)
    result = min(max(dollars(0), claimed_withholding), max_claimable)
    if result > dollars(0):
        supporting(
            context,
            "form_592b_or_593_attachment",
            type="text",
            label="Form 592-B or Form 593, Real Estate Withholding Statement",
            evidence=[ev_attach],
        )
        require(context, "form_592b_or_593_attachment", evidence=[ev_attach])
    return value(result, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_41",
    type="money",
    mode="calculated",
    provides="llc_total_payments",
)
def total_payments(context):
    ev_form = embedded("12 Total payments. Add line 8, line 9, line 10 and line 11")
    ev_claim_of_right = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        'Claim of Right. To claim the deduction, enter the amount on line 21. If you elect to\ntake the credit instead of the deduction, remember to use the California tax rate\nand add the credit amount to the total on line 12, Total payments (Form 568, Side 1).\nTo the left of this total, write "IRC 1341" and the amount of the credit.',
    )
    line_8 = field(context, "ca.source_documents.2025_568.page_1.field_37", type="money", blank="zero")
    line_9 = field(context, "ca.source_documents.2025_568.page_1.field_38", type="money", blank="zero")
    line_10 = field(context, "ca.source_documents.2025_568.page_1.field_39", type="money", blank="zero")
    line_11 = field(context, "ca.source_documents.2025_568.page_1.field_40", type="money", blank="zero")
    claim_of_right = fact(
        context,
        "claim_of_right_credit_irc_1341",
        type="money",
        label="Claim of right credit (IRC Section 1341)",
        description="Optional IRC Section 1341 Claim of Right credit elected instead of the Schedule B, line 21 deduction (computed using the California tax rate).",
    )
    claim_of_right_amt = claim_of_right if claim_of_right is not None else dollars(0)
    total = line_8 + line_9 + line_10 + line_11 + claim_of_right_amt
    return value(total, evidence=[ev_form, ev_claim_of_right])

@field_rule(
    target="ca.source_documents.2025_568.page_1.field_42",
    type="money",
    mode="calculated",
    provides="llc_use_tax",
)
def llc_use_tax_due(context):
    ev_form = embedded("13 Use tax. This is not a total line. See instructions")
    ev_general = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0042",
        "However, LLCs required to hold a California\nseller’s permit or to otherwise register with the California Department of Tax and\nFee Administration for sales and use tax purposes may not report use tax on their\nstate income tax return.",
    )
    ev_direct_cdtfa = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0062",
        "Note: The following businesses are required to report purchases subject to use tax\ndirectly to the California Department of Tax and Fee Administration and may not\nreport use tax on their income tax return:\n\nBusinesses that have, or are required to hold, a California seller’s permit.\nBusinesses that make more than $10,000 in purchases subject to use tax per\ncalendar year and have not paid use tax on those purchases to a retailer\nengaged in business in California or to a retailer authorized by the California\nDepartment of Tax and Fee Administration to collect the tax.\nBusinesses that are registered or required to be registered with the California\nDepartment of Tax and Fee Administration to report use tax.",
    )
    ev_worksheet = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0063",
        "Round all amounts to the nearest whole dollar.\n\n1. Enter purchases from out-of-state sellers made without payment of California\nsales/use tax.\nSee worksheet instructions.\n2. Enter the applicable sales and use tax rate.\nSee worksheet instructions.\n3. Multiply line 1 by the tax rate on line 2. Enter result here.\n4. Enter any sales or use tax paid to another state for purchases included on line\n1. See worksheet instructions.\n5. Total Use Tax Due. Subtract line 4 from line 3. Enter the amount here and on\nline 13. If the amount is less than zero, enter -0-.",
    )
    ev_line_1 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0064",
        "Report purchases of items that would have been subject to sales tax if purchased\nfrom a California retailer unless your receipt shows that California tax was paid\ndirectly to the retailer.",
    )
    ev_line_2 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0065",
        "Enter the sales and use tax rate applicable to the place in California where the\nproperty is used, stored, or otherwise consumed.",
    )
    ev_line_4 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0066",
        "This is a credit for tax paid to other states on purchases reported on line 1. The LLC\ncan claim a credit up to the amount of tax that would have been due if the purchase\nhad been made in California.",
    )

    has_sellers_permit = fact(
        context,
        "llc_use_tax_has_or_requires_sellers_permit",
        type="boolean",
        label="Does the LLC have, or is it required to hold, a California seller's permit?",
        description="LLCs that have or are required to hold a California seller's permit must report use tax directly to the CDTFA and may not report it on Form 568.",
    )
    registered_with_cdtfa = fact(
        context,
        "llc_use_tax_registered_with_cdtfa",
        type="boolean",
        label="Is the LLC registered, or required to be registered, with the CDTFA to report use tax?",
        description="LLCs registered or required to be registered with the California Department of Tax and Fee Administration to report use tax may not report use tax on Form 568.",
    )
    over_10000_calendar_year = fact(
        context,
        "llc_use_tax_purchases_over_10000_calendar_year",
        type="boolean",
        label="Did the LLC make more than $10,000 in purchases subject to use tax per calendar year without paying use tax to an authorized retailer?",
        description="LLCs with more than $10,000 in calendar-year purchases subject to use tax on which use tax was not paid to an authorized retailer must report use tax directly to the CDTFA.",
    )
    if has_sellers_permit or registered_with_cdtfa or over_10000_calendar_year:
        return no_value(evidence=[ev_form, ev_general, ev_direct_cdtfa])

    purchases = record(
        context,
        "llc_use_tax_worksheet_purchases",
        type="money",
        label="Eligible out-of-state purchases without California sales/use tax (Use Tax Worksheet, line 1)",
        description="Purchases from out-of-state sellers during the return's tax year without payment of California sales or use tax (including handling charges, excluding other states' sales or use tax and excluded transactions such as DMV-registered vehicles/vessels/trailers, mobile homes, documented vessels, aircraft, rental receipts, or registered consumer tobacco).",
    )
    if purchases is None or purchases <= dollars(0):
        return no_value(evidence=[ev_form, ev_worksheet, ev_line_1])
    if purchases > dollars(10000):
        return no_value(evidence=[ev_form, ev_direct_cdtfa])

    line_1 = round_dollars(purchases)

    tax_rate = fact(
        context,
        "llc_use_tax_sales_and_use_tax_rate",
        type="rate",
        label="Applicable California local sales and use tax rate (Use Tax Worksheet, line 2)",
        description="The sales and use tax rate applicable to the place in California where the property is used, stored, or otherwise consumed (from CDTFA).",
    )
    if tax_rate is None or tax_rate < 0:
        return no_value(evidence=[ev_form, ev_worksheet, ev_line_2])

    line_3 = round_dollars(line_1 * tax_rate)

    other_state_tax_paid = record(
        context,
        "llc_use_tax_paid_to_another_state",
        type="money",
        label="Credit for sales or use tax paid to another state on Worksheet line 1 purchases (Use Tax Worksheet, line 4)",
        description="Sales or use tax paid to another state for purchases included on Use Tax Worksheet line 1, capped per purchase at the tax that would have been due in California.",
    )
    if other_state_tax_paid is None or other_state_tax_paid <= dollars(0):
        line_4 = dollars(0)
    else:
        line_4 = min(round_dollars(other_state_tax_paid), line_3)

    line_5 = max(dollars(0), round_dollars(line_3 - line_4))
    return value(
        line_5,
        evidence=[
            ev_form,
            ev_direct_cdtfa,
            ev_worksheet,
            ev_line_1,
            ev_line_2,
            ev_line_4,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_1.field_43",
    type="money",
    mode="calculated",
    provides="llc_payments_balance",
)
def llc_payments_balance(context):
    ev = embedded("14 Payments balance. If line 12 is more than line 13, subtract line 13 from line 12")
    line_12 = field(context, "ca.source_documents.2025_568.page_1.field_41", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_568.page_1.field_42", type="money", blank="zero")
    if line_12 > line_13:
        return value(line_12 - line_13, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_44",
    type="money",
    mode="calculated",
    provides="llc_use_tax_balance",
)
def llc_use_tax_balance(context):
    ev = embedded("15 Use tax balance. If line 13 is more than line 12, subtract line 12 from line 13")
    line_12 = field(context, "ca.source_documents.2025_568.page_1.field_41", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_568.page_1.field_42", type="money", blank="zero")
    if line_13 > line_12:
        return value(line_13 - line_12, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_45",
    type="money",
    mode="calculated",
    provides="tax_and_fee_due",
)
def llc_tax_and_fee_due(context):
    ev = embedded("16 Tax and fee due. If line 7 is more than line 14, subtract line 14 from line 7")
    line_7 = field(context, "ca.source_documents.2025_568.page_1.field_36", type="money", blank="zero")
    line_14 = field(context, "ca.source_documents.2025_568.page_1.field_43", type="money", blank="zero")
    if line_7 > line_14:
        return value(line_7 - line_14, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_568.page_1.field_46",
    type="money",
    mode="calculated",
    provides="overpayment",
)
def llc_overpayment(context):
    ev = embedded("17 Overpayment. If line 14 is more than line 7, subtract line 7 from line 14")
    line_7 = field(context, "ca.source_documents.2025_568.page_1.field_36", type="money", blank="zero")
    line_14 = field(context, "ca.source_documents.2025_568.page_1.field_43", type="money", blank="zero")
    if line_14 > line_7:
        return value(line_14 - line_7, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_1",
    type="money",
    mode="user_entry",
)
def overpayment_credited_to_2026_entry(context):
    ev = embedded("18 Amount of line 17 to be credited to 2026 tax or fee")
    line_17 = field(context, "ca.source_documents.2025_568.page_1.field_46", type="money")
    if line_17 is None or line_17 <= dollars(0):
        return no_value(evidence=[ev])
    val = fact(
        context,
        "overpayment_credited_to_next_year",
        type="money",
        label="Amount of line 17 overpayment to credit to 2026 tax or fee",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_2",
    type="money",
    mode="calculated",
    provides="refund_amount",
)
def llc_refund(context):
    ev = embedded(
        "19 Refund. If the total of line 18 is less than line 17, subtract the total from line 17"
    )
    line_17 = field(context, "ca.source_documents.2025_568.page_1.field_46", type="money")
    line_18 = field(
        context, "ca.source_documents.2025_568.page_2.field_1", type="money", blank="zero"
    )
    if line_17 is None:
        return no_value(evidence=[ev])
    if line_18 < line_17:
        return value(line_17 - line_18, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_3",
    type="money",
    mode="user_entry",
)
def penalties_and_interest_entry(context):
    ev_form = embedded("20 Penalties and interest. See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0067",
        "Enter penalties and interest. See General Information G, Penalties and Interest.",
    )
    val = fact(
        context,
        "penalties_and_interest",
        type="money",
        label="Penalties and interest",
        description="Penalties and interest due on Form 568.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_4",
    type="money",
    mode="calculated",
    provides="llc_total_amount_due",
)
def llc_total_amount_due(context):
    ev_form = embedded(
        "21 Total amount due. Add line 15, line 16, line 18, and line 20, then subtract line 17 from the result."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0068",
        "Enter the total amount due.",
    )
    line_15 = field(
        context, "ca.source_documents.2025_568.page_1.field_44", type="money", blank="zero"
    )
    line_16 = field(
        context, "ca.source_documents.2025_568.page_1.field_45", type="money", blank="zero"
    )
    line_17 = field(
        context, "ca.source_documents.2025_568.page_1.field_46", type="money", blank="zero"
    )
    line_18 = field(
        context, "ca.source_documents.2025_568.page_2.field_1", type="money", blank="zero"
    )
    line_20 = field(
        context, "ca.source_documents.2025_568.page_2.field_3", type="money", blank="zero"
    )
    total_due = line_15 + line_16 + line_18 + line_20 - line_17
    if total_due > dollars(0):
        return value(total_due, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_5",
    type="text",
    mode="user_entry",
)
def principal_business_activity_code_entry(context):
    ev_form = embedded("J Principal business activity code (Do not leave blank)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0069",
        "California uses the six-digit PBA code from the Principal Business Activity Codes\nchart.",
    )
    val = fact(
        context,
        "principal_business_activity_code",
        type="text",
        label="Principal business activity (PBA) code",
        description="Six-digit Principal Business Activity (PBA) code classifying the activity from which the LLC derives the largest percentage of its total receipts.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_6",
    type="text",
    mode="user_entry",
)
def principal_business_activity_description_entry(context):
    ev_form = embedded("Business activity")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0121",
        "Once the principal business activity is determined, entries must be made on Form\n568, Item J.",
    )
    val = fact(
        context,
        "principal_business_activity_description",
        type="text",
        label="Principal business activity",
        description="Description of the LLC's principal business activity for Form 568, Item J.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_7",
    type="text",
    mode="user_entry",
)
def principal_product_or_service_description_entry(context):
    ev_form = embedded("Product or service")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0121",
        "Enter a description of the principal product or service of the LLC.",
    )
    val = fact(
        context,
        "principal_product_or_service_description",
        type="text",
        label="Principal product or service",
        description="Description of the principal product or service of the LLC for Form 568, Item J.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_8",
    type="whole_number",
    mode="user_entry",
)
def maximum_number_of_members_entry(context):
    ev_form = embedded(
        "K Enter the maximum number of members in the LLC at any time during the year. For multiple member LLCs, attach a"
    )
    ev_form_cont = embedded("California Schedule K-1 (568) for each of these members")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0070",
        "Enter the maximum number of members in the LLC at any time during the taxable\nyear.",
    )
    val = fact(
        context,
        "maximum_number_of_members",
        type="whole_number",
        label="Maximum number of members in the LLC during the year",
        description="Maximum number of members in the LLC at any time during the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_form_cont, ev_instr])
    return value(val, evidence=[ev_form, ev_form_cont, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_9",
    type="choice",
    mode="choice",
)
def llc_is_investment_partnership_yes(context):
    ev_form = embedded("L Is this LLC an investment partnership? See General Information O")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0072",
        "An “investment partnership” is a partnership that meets both of the following\ncriteria:",
    )
    selected = choice(
        context,
        "llc_is_investment_partnership",
        label="Is this LLC an investment partnership?",
        description="Whether the LLC qualifies as an investment partnership under Question L and General Information O.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_10",
    type="choice",
    mode="choice",
)
def llc_is_investment_partnership_no(context):
    ev_form = embedded("L Is this LLC an investment partnership? See General Information O")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0072",
        "An “investment partnership” is a partnership that meets both of the following\ncriteria:",
    )
    selected = choice(
        context,
        "llc_is_investment_partnership",
        label="Is this LLC an investment partnership?",
        description="Whether the LLC qualifies as an investment partnership under Question L and General Information O.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_11",
    type="choice",
    mode="choice",
)
def llc_apportioning_allocating_income_schedule_r_yes(context):
    ev_form = embedded(
        "M (1) Is this LLC apportioning or allocating income to California using Schedule R?"
    )
    selected = choice(
        context,
        "llc_apportioning_allocating_income_schedule_r",
        label="Is this LLC apportioning or allocating income to California using Schedule R?",
        description="Whether the LLC is apportioning or allocating income to California using California Schedule R.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_12",
    type="choice",
    mode="choice",
)
def llc_apportioning_allocating_income_schedule_r_no(context):
    ev_form = embedded(
        "M (1) Is this LLC apportioning or allocating income to California using Schedule R?"
    )
    selected = choice(
        context,
        "llc_apportioning_allocating_income_schedule_r",
        label="Is this LLC apportioning or allocating income to California using Schedule R?",
        description="Whether the LLC is apportioning or allocating income to California using California Schedule R.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_13",
    type="choice",
    mode="choice",
)
def llc_registered_ca_without_earning_income_sourced_in_state_yes(context):
    ev_form = embedded(
        "(2) If “No,” was this LLC registered in California without earning any income sourced in this state during the taxable year?"
    )
    m1_no = field(context, "ca.source_documents.2025_568.page_2.field_12", type="choice")
    if m1_no != "no":
        return no_value(evidence=[ev_form])
    selected = choice(
        context,
        "llc_registered_ca_without_earning_income_sourced_in_state",
        label="Was this LLC registered in California without earning any income sourced in this state during the taxable year?",
        description="Whether the LLC was registered in California without earning any California-sourced income during the taxable year (applicable when Question M(1) is answered No).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_14",
    type="choice",
    mode="choice",
)
def llc_registered_ca_without_earning_income_sourced_in_state_no(context):
    ev_form = embedded(
        "(2) If “No,” was this LLC registered in California without earning any income sourced in this state during the taxable year?"
    )
    m1_no = field(context, "ca.source_documents.2025_568.page_2.field_12", type="choice")
    if m1_no != "no":
        return no_value(evidence=[ev_form])
    selected = choice(
        context,
        "llc_registered_ca_without_earning_income_sourced_in_state",
        label="Was this LLC registered in California without earning any income sourced in this state during the taxable year?",
        description="Whether the LLC was registered in California without earning any California-sourced income during the taxable year (applicable when Question M(1) is answered No).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_15",
    type="choice",
    mode="choice",
)
def property_distribution_or_transfer_llc_interest_yes(context):
    ev_form = embedded(
        "N Was there a distribution of property or a transfer (for example, by sale or death) of an LLC interest during the taxable year?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0073",
        "If Question N is answered “Yes,” see the federal partnership instructions concerning\nan election to adjust the basis of the LLC’s assets under IRC Section 754.",
    )
    selected = choice(
        context,
        "property_distribution_or_transfer_llc_interest",
        label="Was there a distribution of property or a transfer of an LLC interest during the taxable year?",
        description="Whether there was a distribution of property or a transfer (for example, by sale or death) of an LLC interest during the taxable year.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_16",
    type="choice",
    mode="choice",
)
def property_distribution_or_transfer_llc_interest_no(context):
    ev_form = embedded(
        "N Was there a distribution of property or a transfer (for example, by sale or death) of an LLC interest during the taxable year?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0073",
        "If Question N is answered “Yes,” see the federal partnership instructions concerning\nan election to adjust the basis of the LLC’s assets under IRC Section 754.",
    )
    selected = choice(
        context,
        "property_distribution_or_transfer_llc_interest",
        label="Was there a distribution of property or a transfer of an LLC interest during the taxable year?",
        description="Whether there was a distribution of property or a transfer (for example, by sale or death) of an LLC interest during the taxable year.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_17",
    type="choice",
    mode="choice",
)
def llc_has_foreign_nonresident_members_yes(context):
    ev_form = embedded("P (1) Does the LLC have any foreign (non-U.S.) nonresident members?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "California requires taxes to be withheld from certain payments or allocations of\nincome and sent to the FTB (R&TC Sections 18662 and 18666).",
    )
    selected = choice(
        context,
        "llc_has_foreign_nonresident_members",
        label="Does the LLC have any foreign (non-U.S.) nonresident members?",
        description="Whether the LLC has any foreign (non-U.S.) nonresident members for Question P(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_18",
    type="choice",
    mode="choice",
)
def llc_has_foreign_nonresident_members_no(context):
    ev_form = embedded("P (1) Does the LLC have any foreign (non-U.S.) nonresident members?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "California requires taxes to be withheld from certain payments or allocations of\nincome and sent to the FTB (R&TC Sections 18662 and 18666).",
    )
    selected = choice(
        context,
        "llc_has_foreign_nonresident_members",
        label="Does the LLC have any foreign (non-U.S.) nonresident members?",
        description="Whether the LLC has any foreign (non-U.S.) nonresident members for Question P(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_19",
    type="choice",
    mode="choice",
)
def llc_has_domestic_nonresident_members_yes(context):
    ev_form = embedded("(2) Does the LLC have any domestic (non-foreign) nonresident members?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "California requires taxes to be withheld from certain payments or allocations of\nincome and sent to the FTB (R&TC Sections 18662 and 18666).",
    )
    selected = choice(
        context,
        "llc_has_domestic_nonresident_members",
        label="Does the LLC have any domestic (non-foreign) nonresident members?",
        description="Whether the LLC has any domestic (non-foreign) nonresident members for Question P(2).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_20",
    type="choice",
    mode="choice",
)
def llc_has_domestic_nonresident_members_no(context):
    ev_form = embedded("(2) Does the LLC have any domestic (non-foreign) nonresident members?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "California requires taxes to be withheld from certain payments or allocations of\nincome and sent to the FTB (R&TC Sections 18662 and 18666).",
    )
    selected = choice(
        context,
        "llc_has_domestic_nonresident_members",
        label="Does the LLC have any domestic (non-foreign) nonresident members?",
        description="Whether the LLC has any domestic (non-foreign) nonresident members for Question P(2).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_21",
    type="choice",
    mode="choice",
)
def form_592_series_filed_for_members_yes(context):
    ev_form = embedded(
        "(3) Were Form 592, Form 592-A, Form 592-B, Form 592-F, and Form 592-PTE filed for these members?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "The reference to Forms 592, 592-A,\n592-B, 592-F, and 592-PTE relates to LLC withholding.",
    )
    selected = choice(
        context,
        "form_592_series_filed_for_members",
        label="Were Form 592, Form 592-A, Form 592-B, Form 592-F, and Form 592-PTE filed for nonresident members?",
        description="Whether California withholding Forms 592, 592-A, 592-B, 592-F, and 592-PTE were filed for nonresident members for Question P(3).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_22",
    type="choice",
    mode="choice",
)
def form_592_series_filed_for_members_no(context):
    ev_form = embedded(
        "(3) Were Form 592, Form 592-A, Form 592-B, Form 592-F, and Form 592-PTE filed for these members?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0074",
        "The reference to Forms 592, 592-A,\n592-B, 592-F, and 592-PTE relates to LLC withholding.",
    )
    selected = choice(
        context,
        "form_592_series_filed_for_members",
        label="Were Form 592, Form 592-A, Form 592-B, Form 592-F, and Form 592-PTE filed for nonresident members?",
        description="Whether California withholding Forms 592, 592-A, 592-B, 592-F, and 592-PTE were filed for nonresident members for Question P(3).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_23",
    type="choice",
    mode="choice",
)
def members_are_llcs_or_partnerships_yes(context):
    ev_form = embedded("Q Are any members in this LLC also LLCs or partnerships?")
    selected = choice(
        context,
        "members_are_llcs_or_partnerships",
        label="Are any members in this LLC also LLCs or partnerships?",
        description="Whether any members of the LLC are themselves LLCs or partnerships for Question Q.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_24",
    type="choice",
    mode="choice",
)
def members_are_llcs_or_partnerships_no(context):
    ev_form = embedded("Q Are any members in this LLC also LLCs or partnerships?")
    selected = choice(
        context,
        "members_are_llcs_or_partnerships",
        label="Are any members in this LLC also LLCs or partnerships?",
        description="Whether any members of the LLC are themselves LLCs or partnerships for Question Q.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_25",
    type="choice",
    mode="choice",
)
def llc_under_audit_by_irs_or_prior_year_yes(context):
    ev_form = embedded("R Is this LLC under audit by the IRS or has it been audited in a prior year?")
    selected = choice(
        context,
        "llc_under_audit_by_irs_or_prior_year",
        label="Is this LLC under audit by the IRS or has it been audited in a prior year?",
        description="Whether the LLC is under audit by the IRS or has been audited in a prior year for Question R.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_26",
    type="choice",
    mode="choice",
)
def llc_under_audit_by_irs_or_prior_year_no(context):
    ev_form = embedded("R Is this LLC under audit by the IRS or has it been audited in a prior year?")
    selected = choice(
        context,
        "llc_under_audit_by_irs_or_prior_year",
        label="Is this LLC under audit by the IRS or has it been audited in a prior year?",
        description="Whether the LLC is under audit by the IRS or has been audited in a prior year for Question R.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_27",
    type="choice",
    mode="choice",
)
def llc_member_or_partner_in_another_llc_or_partnership_yes(context):
    ev_form = embedded("S Is this LLC a member or partner in another multiple member LLC or partnership?")
    selected = choice(
        context,
        "llc_member_or_partner_in_another_llc_or_partnership",
        label="Is this LLC a member or partner in another multiple member LLC or partnership?",
        description="Whether the LLC is a member or partner in another multiple member LLC or partnership for Question S.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_28",
    type="choice",
    mode="choice",
)
def llc_member_or_partner_in_another_llc_or_partnership_no(context):
    ev_form = embedded("S Is this LLC a member or partner in another multiple member LLC or partnership?")
    selected = choice(
        context,
        "llc_member_or_partner_in_another_llc_or_partnership",
        label="Is this LLC a member or partner in another multiple member LLC or partnership?",
        description="Whether the LLC is a member or partner in another multiple member LLC or partnership for Question S.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_29",
    type="choice",
    mode="choice",
)
def llc_is_publicly_traded_partnership_yes(context):
    ev_form = embedded("T Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?")
    selected = choice(
        context,
        "llc_is_publicly_traded_partnership",
        label="Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?",
        description="Whether the LLC is a publicly traded partnership as defined in IRC Section 469(k)(2) for Question T.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_30",
    type="choice",
    mode="choice",
)
def llc_is_publicly_traded_partnership_no(context):
    ev_form = embedded("T Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?")
    selected = choice(
        context,
        "llc_is_publicly_traded_partnership",
        label="Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?",
        description="Whether the LLC is a publicly traded partnership as defined in IRC Section 469(k)(2) for Question T.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_31",
    type="choice",
    mode="choice",
)
def llc_is_disregarded_entity_yes(context):
    ev_form = embedded("U (1) Is this LLC a business entity disregarded for tax purposes?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0036",
        "For tax purposes, an eligible entity with a single owner will be disregarded. If the\nseparate existence of an entity is disregarded, its activities are treated as activities\nof the owner and reported on the appropriate California return.",
    )
    selected = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes?",
        description="Whether the LLC is a single-member business entity disregarded for tax purposes under the check-the-box regulations for Question U(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_32",
    type="choice",
    mode="choice",
)
def llc_is_disregarded_entity_no(context):
    ev_form = embedded("U (1) Is this LLC a business entity disregarded for tax purposes?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0036",
        "For tax purposes, an eligible entity with a single owner will be disregarded. If the\nseparate existence of an entity is disregarded, its activities are treated as activities\nof the owner and reported on the appropriate California return.",
    )
    selected = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes?",
        description="Whether the LLC is a single-member business entity disregarded for tax purposes under the check-the-box regulations for Question U(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_33",
    type="choice",
    mode="choice",
)
def credits_or_carryovers_attributable_to_disregarded_entity_yes(context):
    ev_form_1 = embedded(
        "(2) If “Yes,” see instructions and complete Side 1, Side 2, Side 3, Schedule B, Side 5, and Side 7, if applicable. Are there"
    )
    ev_form_2 = embedded(
        "credits or credit carryovers attributable to the disregarded entity?"
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_form_1, ev_form_2])
    selected = choice(
        context,
        "credits_or_carryovers_attributable_to_disregarded_entity",
        label="Are there credits or credit carryovers attributable to the disregarded entity?",
        description="Whether there are credits or credit carryovers attributable to the disregarded entity for Question U(2) (applicable when Question U(1) is answered Yes).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_34",
    type="choice",
    mode="choice",
)
def credits_or_carryovers_attributable_to_disregarded_entity_no(context):
    ev_form_1 = embedded(
        "(2) If “Yes,” see instructions and complete Side 1, Side 2, Side 3, Schedule B, Side 5, and Side 7, if applicable. Are there"
    )
    ev_form_2 = embedded(
        "credits or credit carryovers attributable to the disregarded entity?"
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_form_1, ev_form_2])
    selected = choice(
        context,
        "credits_or_carryovers_attributable_to_disregarded_entity",
        label="Are there credits or credit carryovers attributable to the disregarded entity?",
        description="Whether there are credits or credit carryovers attributable to the disregarded entity for Question U(2) (applicable when Question U(1) is answered Yes).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_35",
    type="choice",
    mode="choice",
)
def disregarded_entity_ca_income_less_than_total_income_yes(context):
    ev_form_1 = embedded(
        "(3) If “Yes” to U(1), does the disregarded entity have total income derived from or attributable to California that is less than"
    )
    ev_form_2 = embedded("the LLC’s total income from all sources?.")
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_form_1, ev_form_2])
    selected = choice(
        context,
        "disregarded_entity_ca_income_less_than_total_income",
        label="Does the disregarded entity have total California income that is less than the LLC's total income from all sources?",
        description="Whether the disregarded entity has total income derived from or attributable to California that is less than the LLC's total income from all sources for Question U(3) (applicable when Question U(1) is answered Yes).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_36",
    type="choice",
    mode="choice",
)
def disregarded_entity_ca_income_less_than_total_income_no(context):
    ev_form_1 = embedded(
        "(3) If “Yes” to U(1), does the disregarded entity have total income derived from or attributable to California that is less than"
    )
    ev_form_2 = embedded("the LLC’s total income from all sources?.")
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_form_1, ev_form_2])
    selected = choice(
        context,
        "disregarded_entity_ca_income_less_than_total_income",
        label="Does the disregarded entity have total California income that is less than the LLC's total income from all sources?",
        description="Whether the disregarded entity has total income derived from or attributable to California that is less than the LLC's total income from all sources for Question U(3) (applicable when Question U(1) is answered Yes).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_37",
    type="choice",
    mode="choice",
)
def llc_included_reportable_or_listed_transaction_yes(context):
    ev_form_1 = embedded(
        "V Has the LLC included a Reportable Transaction, or Listed Transaction within this return?"
    )
    ev_form_2 = embedded(
        "(See instructions for definitions). If “Yes,” complete and attach federal Form 8886 for each transaction."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0076",
        "Federal Form 8886, Reportable Transaction Disclosure Statement, must be\nattached to any return on which the LLC has claimed or reported income from, or a\ndeduction, loss, credit, or other tax beneﬁt attributable to, participation in a\nreportable transaction. If the LLC is required to ﬁle this form with the federal\nreturn, attach a copy to the LLC’s Form 568.",
    )
    selected = choice(
        context,
        "llc_included_reportable_or_listed_transaction",
        label="Has the LLC included a Reportable Transaction or Listed Transaction within this return?",
        description="Whether the LLC included a Reportable Transaction or Listed Transaction within this Form 568 return for Question V.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        supporting(
            context,
            "federal_form_8886_attachment",
            type="text",
            label="Federal Form 8886 (Reportable Transaction Disclosure Statement)",
            evidence=[ev_form_2, ev_instr],
            repeatable=True,
        )
        require(
            context,
            "federal_form_8886_attachment",
            evidence=[ev_form_2, ev_instr],
        )
        return value("yes", evidence=[ev_form_1, ev_form_2, ev_instr])
    return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_38",
    type="choice",
    mode="choice",
)
def llc_included_reportable_or_listed_transaction_no(context):
    ev_form_1 = embedded(
        "V Has the LLC included a Reportable Transaction, or Listed Transaction within this return?"
    )
    ev_form_2 = embedded(
        "(See instructions for definitions). If “Yes,” complete and attach federal Form 8886 for each transaction."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0076",
        "Federal Form 8886, Reportable Transaction Disclosure Statement, must be\nattached to any return on which the LLC has claimed or reported income from, or a\ndeduction, loss, credit, or other tax beneﬁt attributable to, participation in a\nreportable transaction. If the LLC is required to ﬁle this form with the federal\nreturn, attach a copy to the LLC’s Form 568.",
    )
    selected = choice(
        context,
        "llc_included_reportable_or_listed_transaction",
        label="Has the LLC included a Reportable Transaction or Listed Transaction within this return?",
        description="Whether the LLC included a Reportable Transaction or Listed Transaction within this Form 568 return for Question V.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2, ev_instr])
    return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_39",
    type="choice",
    mode="choice",
)
def llc_filed_federal_schedule_m3_yes(context):
    ev_form = embedded("W Did this LLC file the Federal Schedule M-3 (federal Form 1065)?")
    selected = choice(
        context,
        "llc_filed_federal_schedule_m3",
        label="Did this LLC file the Federal Schedule M-3 (federal Form 1065)?",
        description="Whether this LLC filed Federal Schedule M-3 (federal Form 1065) for Question W.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_40",
    type="choice",
    mode="choice",
)
def llc_filed_federal_schedule_m3_no(context):
    ev_form = embedded("W Did this LLC file the Federal Schedule M-3 (federal Form 1065)?")
    selected = choice(
        context,
        "llc_filed_federal_schedule_m3",
        label="Did this LLC file the Federal Schedule M-3 (federal Form 1065)?",
        description="Whether this LLC filed Federal Schedule M-3 (federal Form 1065) for Question W.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_41",
    type="choice",
    mode="choice",
)
def llc_direct_owner_of_entity_filed_federal_schedule_m3_yes(context):
    ev_form = embedded("X Is this LLC a direct owner of an entity that filed a federal Schedule M-3?")
    selected = choice(
        context,
        "llc_direct_owner_of_entity_filed_federal_schedule_m3",
        label="Is this LLC a direct owner of an entity that filed a federal Schedule M-3?",
        description="Whether this LLC is a direct owner of an entity that filed a federal Schedule M-3 for Question X.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_42",
    type="choice",
    mode="choice",
)
def llc_direct_owner_of_entity_filed_federal_schedule_m3_no(context):
    ev_form = embedded("X Is this LLC a direct owner of an entity that filed a federal Schedule M-3?")
    selected = choice(
        context,
        "llc_direct_owner_of_entity_filed_federal_schedule_m3",
        label="Is this LLC a direct owner of an entity that filed a federal Schedule M-3?",
        description="Whether this LLC is a direct owner of an entity that filed a federal Schedule M-3 for Question X.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_43",
    type="choice",
    mode="choice",
)
def llc_has_beneficial_interest_in_trust_or_grantor_yes(context):
    ev_form = embedded(
        "Y Does the LLC have a beneficial interest in a trust or is it a grantor of a Trust?."
    )
    ev_attach = embedded(
        "If “Yes,” attach schedule of trusts and federal identification numbers."
    )
    selected = choice(
        context,
        "llc_has_beneficial_interest_in_trust_or_grantor",
        label="Does the LLC have a beneficial interest in a trust or is it a grantor of a trust?",
        description="Whether the LLC has a beneficial interest in a trust or is a grantor of a trust for Question Y.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        supporting(
            context,
            "schedule_of_trusts_and_federal_id_numbers",
            type="text",
            label="Schedule of trusts and federal identification numbers",
            evidence=[ev_attach],
            repeatable=True,
        )
        require(
            context,
            "schedule_of_trusts_and_federal_id_numbers",
            evidence=[ev_attach],
        )
        return value("yes", evidence=[ev_form, ev_attach])
    return no_value(evidence=[ev_form, ev_attach])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_44",
    type="choice",
    mode="choice",
)
def llc_has_beneficial_interest_in_trust_or_grantor_no(context):
    ev_form = embedded(
        "Y Does the LLC have a beneficial interest in a trust or is it a grantor of a Trust?."
    )
    selected = choice(
        context,
        "llc_has_beneficial_interest_in_trust_or_grantor",
        label="Does the LLC have a beneficial interest in a trust or is it a grantor of a trust?",
        description="Whether the LLC has a beneficial interest in a trust or is a grantor of a trust for Question Y.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_45",
    type="choice",
    mode="choice",
)
def llc_owns_interest_in_disregarded_entity_yes(context):
    ev_form = embedded(
        "Z Does this LLC own an interest in a business entity disregarded for tax purposes?.."
    )
    selected = choice(
        context,
        "llc_owns_interest_in_disregarded_entity",
        label="Does this LLC own an interest in a business entity disregarded for tax purposes?",
        description="Whether this LLC owns an interest in a business entity disregarded for tax purposes for Question Z.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_46",
    type="choice",
    mode="choice",
)
def llc_owns_interest_in_disregarded_entity_no(context):
    ev_form = embedded(
        "Z Does this LLC own an interest in a business entity disregarded for tax purposes?.."
    )
    selected = choice(
        context,
        "llc_owns_interest_in_disregarded_entity",
        label="Does this LLC own an interest in a business entity disregarded for tax purposes?",
        description="Whether this LLC owns an interest in a business entity disregarded for tax purposes for Question Z.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_47",
    type="choice",
    mode="choice",
)
def members_related_to_other_members_yes(context):
    ev_form = embedded(
        "AA Is any member of the LLC related (as defined in IRC Section 267(c)(4)) to any other member of the LLC?"
    )
    selected = choice(
        context,
        "members_related_to_other_members",
        label="Is any member of the LLC related (as defined in IRC Section 267(c)(4)) to any other member of the LLC?",
        description="Whether any member of the LLC is related (as defined in IRC Section 267(c)(4)) to any other member of the LLC for Question AA.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_48",
    type="choice",
    mode="choice",
)
def members_related_to_other_members_no(context):
    ev_form = embedded(
        "AA Is any member of the LLC related (as defined in IRC Section 267(c)(4)) to any other member of the LLC?"
    )
    selected = choice(
        context,
        "members_related_to_other_members",
        label="Is any member of the LLC related (as defined in IRC Section 267(c)(4)) to any other member of the LLC?",
        description="Whether any member of the LLC is related (as defined in IRC Section 267(c)(4)) to any other member of the LLC for Question AA.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_2.field_49",
    type="choice",
    mode="choice",
)
def member_is_trust_for_benefit_of_related_person_yes(context):
    ev_form_1 = embedded(
        "BB Is any member of the LLC a trust for the benefit of any person related (as defined in IRC Section 267(c)(4))"
    )
    ev_form_2 = embedded("to any other member?")
    selected = choice(
        context,
        "member_is_trust_for_benefit_of_related_person",
        label="Is any member of the LLC a trust for the benefit of any person related (as defined in IRC Section 267(c)(4)) to any other member?",
        description="Whether any member of the LLC is a trust for the benefit of any person related (as defined in IRC Section 267(c)(4)) to any other member for Question BB.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_2.field_50",
    type="choice",
    mode="choice",
)
def member_is_trust_for_benefit_of_related_person_no(context):
    ev_form_1 = embedded(
        "BB Is any member of the LLC a trust for the benefit of any person related (as defined in IRC Section 267(c)(4))"
    )
    ev_form_2 = embedded("to any other member?")
    selected = choice(
        context,
        "member_is_trust_for_benefit_of_related_person",
        label="Is any member of the LLC a trust for the benefit of any person related (as defined in IRC Section 267(c)(4)) to any other member?",
        description="Whether any member of the LLC is a trust for the benefit of any person related (as defined in IRC Section 267(c)(4)) to any other member for Question BB.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_1",
    type="choice",
    mode="choice",
)
def llc_deferring_income_from_disposition_of_assets_yes(context):
    ev_form = embedded(
        "CC (1) Is the LLC deferring any income from the disposition of assets? (see instructions)"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0077",
        "Check the “Yes” or “No” box to indicate if the LLC is deferring any income from the\ndisposition of assets.",
    )
    selected = choice(
        context,
        "llc_deferring_income_from_disposition_of_assets",
        label="Is the LLC deferring any income from the disposition of assets?",
        description="Whether the LLC is deferring any income from a disposition of assets in the current taxable year or prior taxable years for Question CC(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_2",
    type="choice",
    mode="choice",
)
def llc_deferring_income_from_disposition_of_assets_no(context):
    ev_form = embedded(
        "CC (1) Is the LLC deferring any income from the disposition of assets? (see instructions)"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0077",
        "Check the “Yes” or “No” box to indicate if the LLC is deferring any income from the\ndisposition of assets.",
    )
    selected = choice(
        context,
        "llc_deferring_income_from_disposition_of_assets",
        label="Is the LLC deferring any income from the disposition of assets?",
        description="Whether the LLC is deferring any income from a disposition of assets in the current taxable year or prior taxable years for Question CC(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_3",
    type="text",
    mode="user_entry",
)
def asset_disposition_year_entry(context):
    ev_form = embedded("(2) If “Yes,” enter the year of asset disposition.")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0077",
        "If “Yes,” enter the four-digit year in which the assets were\ndisposed (ex. 2025) on line CC (2). If there are multiple years, write “see attached”\non the line and attach a schedule listing the years.",
    )
    cc1_yes = field(context, "ca.source_documents.2025_568.page_3.field_1", type="choice")
    if cc1_yes != "yes":
        return no_value(evidence=[ev_form, ev_instr])
    val = fact(
        context,
        "asset_disposition_year",
        type="text",
        label="Year of asset disposition",
        description="Four-digit year in which the assets were disposed (for example, 2025), or 'see attached' if there are multiple years.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val in ("see attached", "See attached", "SEE ATTACHED"):
        supporting(
            context,
            "asset_disposition_years_schedule",
            type="text",
            label="Schedule listing years of asset disposition",
            evidence=[ev_instr],
            repeatable=True,
        )
        require(
            context,
            "asset_disposition_years_schedule",
            evidence=[ev_instr],
        )
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_4",
    type="boolean",
    mode="user_entry",
)
def reporting_deferred_income_installment_sale_entry(context):
    ev_form_1 = embedded("DD Is the LLC reporting previously deferred Income from:")
    ev_form_2 = embedded("Installment Sale")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0078",
        "Check the box for the type(s) of previously deferred income the LLC is reporting.",
    )
    val = fact(
        context,
        "reporting_deferred_income_installment_sale",
        type="boolean",
        label="Reporting previously deferred income from an installment sale",
        description="Whether the LLC is reporting previously deferred income from an installment sale for Question DD.",
    )
    if val is None:
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    return value(val, evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_5",
    type="boolean",
    mode="user_entry",
)
def reporting_deferred_income_irc_1031_entry(context):
    ev_form_1 = embedded("DD Is the LLC reporting previously deferred Income from:")
    ev_form_2 = embedded("IRC §1031")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0078",
        "Check the box for the type(s) of previously deferred income the LLC is reporting.",
    )
    val = fact(
        context,
        "reporting_deferred_income_irc_1031",
        type="boolean",
        label="Reporting previously deferred income from IRC §1031",
        description="Whether the LLC is reporting previously deferred income from an IRC Section 1031 like-kind exchange for Question DD.",
    )
    if val is None:
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    return value(val, evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_6",
    type="boolean",
    mode="user_entry",
)
def reporting_deferred_income_irc_1033_entry(context):
    ev_form_1 = embedded("DD Is the LLC reporting previously deferred Income from:")
    ev_form_2 = embedded("IRC §1033")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0078",
        "Check the box for the type(s) of previously deferred income the LLC is reporting.",
    )
    val = fact(
        context,
        "reporting_deferred_income_irc_1033",
        type="boolean",
        label="Reporting previously deferred income from IRC §1033",
        description="Whether the LLC is reporting previously deferred income from an IRC Section 1033 involuntary conversion for Question DD.",
    )
    if val is None:
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    return value(val, evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_7",
    type="boolean",
    mode="user_entry",
)
def reporting_deferred_income_other_entry(context):
    ev_form_1 = embedded("DD Is the LLC reporting previously deferred Income from:")
    ev_form_2 = embedded("Other")
    ev_multiple = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0078",
        "If\nthere are multiple sources of income, check the box for the appropriate items and\nattach a schedule listing the income type and year of disposition.",
    )
    ev_other = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0078",
        "If the LLC is\nreporting “Other” types of previously deferred income, check the box for “Other”\nand attach a schedule listing the income type and year of disposition.",
    )
    installment = field(context, "ca.source_documents.2025_568.page_3.field_4", type="boolean")
    irc_1031 = field(context, "ca.source_documents.2025_568.page_3.field_5", type="boolean")
    irc_1033 = field(context, "ca.source_documents.2025_568.page_3.field_6", type="boolean")
    val = fact(
        context,
        "reporting_deferred_income_other",
        type="boolean",
        label="Reporting previously deferred income from other sources",
        description="Whether the LLC is reporting previously deferred income from other sources for Question DD.",
    )
    checked_count = 0
    if installment:
        checked_count = checked_count + 1
    if irc_1031:
        checked_count = checked_count + 1
    if irc_1033:
        checked_count = checked_count + 1
    if val:
        checked_count = checked_count + 1
    if val:
        supporting(
            context,
            "deferred_income_type_and_disposition_year_schedule",
            type="text",
            label="Schedule listing previously deferred income type and year of disposition",
            evidence=[ev_other],
            repeatable=True,
        )
        require(
            context,
            "deferred_income_type_and_disposition_year_schedule",
            evidence=[ev_other],
        )
    elif checked_count > 1:
        supporting(
            context,
            "deferred_income_type_and_disposition_year_schedule",
            type="text",
            label="Schedule listing previously deferred income type and year of disposition",
            evidence=[ev_multiple],
            repeatable=True,
        )
        require(
            context,
            "deferred_income_type_and_disposition_year_schedule",
            evidence=[ev_multiple],
        )
    if val is None:
        return no_value(evidence=[ev_form_1, ev_form_2, ev_other])
    return value(val, evidence=[ev_form_1, ev_form_2, ev_other])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_8",
    type="text",
    mode="user_entry",
)
def doing_business_as_name_entry(context):
    ev_form = embedded("EE “Doing business as” name. See instructions:")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0079",
        "LLCs doing business under a name other than that entered on Side 1 of Form 568\nmust enter the doing business as (DBA) name in Question EE. If the LLC is doing\nbusiness under multiple DBA’s attach a schedule listing all DBA’s. Leave Question\nEE blank if the LLC is not using DBA’s to conduct business.",
    )
    val = fact(
        context,
        "doing_business_as_name",
        type="text",
        label="Doing business as (DBA) name",
        description="Doing business as (DBA) name if the LLC is doing business under a name other than the LLC name entered on Side 1 of Form 568; leave blank if not using a DBA.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_9",
    type="choice",
    mode="choice",
)
def llc_operated_as_another_entity_type_previous_five_years_yes(context):
    ev_form_1 = embedded(
        "FF (1) Has this LLC operated as another entity type such as a Corporation, S Corporation, General Partnership,"
    )
    ev_form_2 = embedded(
        "Limited Partnership, or Sole Proprietorship in the previous five (5) years?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0080",
        "Check the “Yes” or “No” box to indicate if the LLC operated as another entity type\nsuch as a Corporation, S Corporation, General Partnership, Limited Partnership,\nLLC, or Sole Proprietorship in the previous ﬁve (5) years.",
    )
    selected = choice(
        context,
        "llc_operated_as_another_entity_type_previous_five_years",
        label="Has this LLC operated as another entity type in the previous five years?",
        description="Whether this LLC operated as another entity type such as a Corporation, S Corporation, General Partnership, Limited Partnership, LLC, or Sole Proprietorship in the previous five (5) years for Question FF(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form_1, ev_form_2, ev_instr])
    return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_10",
    type="choice",
    mode="choice",
)
def llc_operated_as_another_entity_type_previous_five_years_no(context):
    ev_form_1 = embedded(
        "FF (1) Has this LLC operated as another entity type such as a Corporation, S Corporation, General Partnership,"
    )
    ev_form_2 = embedded(
        "Limited Partnership, or Sole Proprietorship in the previous five (5) years?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0080",
        "Check the “Yes” or “No” box to indicate if the LLC operated as another entity type\nsuch as a Corporation, S Corporation, General Partnership, Limited Partnership,\nLLC, or Sole Proprietorship in the previous ﬁve (5) years.",
    )
    selected = choice(
        context,
        "llc_operated_as_another_entity_type_previous_five_years",
        label="Has this LLC operated as another entity type in the previous five years?",
        description="Whether this LLC operated as another entity type such as a Corporation, S Corporation, General Partnership, Limited Partnership, LLC, or Sole Proprietorship in the previous five (5) years for Question FF(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2, ev_instr])
    return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_11",
    type="text",
    mode="user_entry",
)
def prior_entity_fein_name_type_entry(context):
    ev_form_1 = embedded(
        "(2) If “Yes”, provide prior FEIN(s) if different, business name(s), and entity type(s) for prior returns"
    )
    ev_form_2 = embedded(
        "filed with the FTB and/or IRS (see instructions): _________________________________________________________________________________"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0080",
        "If “Yes,” enter prior FEIN(s)\nif different, business name(s), and entity type(s) for prior returns ﬁled with the FTB\nand/or IRS on line FF (2). If there are multiple entries, write “see attached” on the\n\nline and attach a schedule listing the prior FEINs, business names, and entity types.",
    )
    ff1_yes = field(context, "ca.source_documents.2025_568.page_3.field_9", type="choice")
    if ff1_yes != "yes":
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    val = fact(
        context,
        "prior_entity_fein_name_type",
        type="text",
        label="Prior FEIN(s), business name(s), and entity type(s)",
        description="Prior FEIN(s) if different, business name(s), and entity type(s) for prior returns filed with the FTB and/or IRS, or 'see attached' if there are multiple entries.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    if val in ("see attached", "See attached", "SEE ATTACHED"):
        supporting(
            context,
            "prior_entity_fein_name_type_schedule",
            type="text",
            label="Schedule listing prior FEINs, business names, and entity types",
            evidence=[ev_instr],
            repeatable=True,
        )
        require(
            context,
            "prior_entity_fein_name_type_schedule",
            evidence=[ev_instr],
        )
    return value(val, evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_12",
    type="choice",
    mode="choice",
)
def llc_previously_operated_outside_ca_yes(context):
    ev_form = embedded("GG (1) Has this LLC previously operated outside California?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0081",
        "Check “Yes” or “No” if the LLC previously operated outside California.",
    )
    selected = choice(
        context,
        "llc_previously_operated_outside_ca",
        label="Has this LLC previously operated outside California?",
        description="Whether this LLC previously operated outside California for Question GG(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_13",
    type="choice",
    mode="choice",
)
def llc_previously_operated_outside_ca_no(context):
    ev_form = embedded("GG (1) Has this LLC previously operated outside California?")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0081",
        "Check “Yes” or “No” if the LLC previously operated outside California.",
    )
    selected = choice(
        context,
        "llc_previously_operated_outside_ca",
        label="Has this LLC previously operated outside California?",
        description="Whether this LLC previously operated outside California for Question GG(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_14",
    type="choice",
    mode="choice",
)
def first_year_doing_business_in_ca_yes(context):
    ev_form = embedded("(2) Is this the first year of doing business in California?.")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0081",
        "Check “Yes”\nor “No” if this is the LLC’s ﬁrst year of doing business in California.",
    )
    selected = choice(
        context,
        "first_year_doing_business_in_ca",
        label="Is this the first year of doing business in California?",
        description="Whether this is the LLC's first year of doing business in California for Question GG(2).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_15",
    type="choice",
    mode="choice",
)
def first_year_doing_business_in_ca_no(context):
    ev_form = embedded("(2) Is this the first year of doing business in California?.")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0081",
        "Check “Yes”\nor “No” if this is the LLC’s ﬁrst year of doing business in California.",
    )
    selected = choice(
        context,
        "first_year_doing_business_in_ca",
        label="Is this the first year of doing business in California?",
        description="Whether this is the LLC's first year of doing business in California for Question GG(2).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_16",
    type="choice",
    mode="choice",
)
def llc_is_section_721c_partnership_yes(context):
    ev_form = embedded(
        "HH Is the LLC a section 721(c) partnership, as defined in Treasury Regulations Section 1.721(c)-1T(b)(14)?"
    )
    selected = choice(
        context,
        "llc_is_section_721c_partnership",
        label="Is the LLC a section 721(c) partnership?",
        description="Whether the LLC is a section 721(c) partnership, as defined in Treasury Regulations Section 1.721(c)-1T(b)(14), for Question HH.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_17",
    type="choice",
    mode="choice",
)
def llc_is_section_721c_partnership_no(context):
    ev_form = embedded(
        "HH Is the LLC a section 721(c) partnership, as defined in Treasury Regulations Section 1.721(c)-1T(b)(14)?"
    )
    selected = choice(
        context,
        "llc_is_section_721c_partnership",
        label="Is the LLC a section 721(c) partnership?",
        description="Whether the LLC is a section 721(c) partnership, as defined in Treasury Regulations Section 1.721(c)-1T(b)(14), for Question HH.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_18",
    type="choice",
    mode="choice",
)
def transfers_subject_to_disclosure_section_1707_8_yes(context):
    ev_form_1 = embedded(
        "At any time during the tax year, were there any transfers between the LLC and its members subject to the"
    )
    ev_form_2 = embedded("disclosure requirements of Regulations section 1.707-8?")
    selected = choice(
        context,
        "transfers_subject_to_disclosure_section_1707_8",
        label="Were there any transfers between the LLC and its members subject to Regulations section 1.707-8?",
        description="Whether there were any transfers during the tax year between the LLC and its members subject to the disclosure requirements of Regulations section 1.707-8 for Question II.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_19",
    type="choice",
    mode="choice",
)
def transfers_subject_to_disclosure_section_1707_8_no(context):
    ev_form_1 = embedded(
        "At any time during the tax year, were there any transfers between the LLC and its members subject to the"
    )
    ev_form_2 = embedded("disclosure requirements of Regulations section 1.707-8?")
    selected = choice(
        context,
        "transfers_subject_to_disclosure_section_1707_8",
        label="Were there any transfers between the LLC and its members subject to Regulations section 1.707-8?",
        description="Whether there were any transfers during the tax year between the LLC and its members subject to the disclosure requirements of Regulations section 1.707-8 for Question II.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_20",
    type="boolean",
    mode="user_entry",
)
def aggregated_activities_for_irc_section_465_entry(context):
    ev_form = embedded(
        "JJ Check if the LLC: (1) \u2022\u2002Aggregated activities for IRC Section 465 at-risk purposes"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0082",
        "Check the applicable box if activities were aggregated for at-risk purposes or\ngrouped for passive activity purposes.",
    )
    val = fact(
        context,
        "aggregated_activities_for_irc_section_465",
        type="boolean",
        label="Aggregated activities for IRC Section 465 at-risk purposes",
        description="Whether the LLC aggregated activities for IRC Section 465 at-risk purposes for Question JJ(1).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_21",
    type="boolean",
    mode="user_entry",
)
def grouped_activities_for_irc_section_469_entry(context):
    ev_form = embedded(
        "(2) \u2022\u2002Grouped activities for IRC Section 469 passive activity purposes"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0082",
        "Check the applicable box if activities were aggregated for at-risk purposes or\ngrouped for passive activity purposes.",
    )
    val = fact(
        context,
        "grouped_activities_for_irc_section_469",
        type="boolean",
        label="Grouped activities for IRC Section 469 passive activity purposes",
        description="Whether the LLC grouped activities for IRC Section 469 passive activity purposes for Question JJ(2).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_22",
    type="choice",
    mode="choice",
)
def previously_filed_unclaimed_property_holder_remit_report_yes(context):
    ev_form = embedded(
        "KK (1) Has this business entity previously filed an unclaimed property Holder Remit Report with the State Controller’s Office?"
    )
    selected = choice(
        context,
        "previously_filed_unclaimed_property_holder_remit_report",
        label="Has this business entity previously filed an unclaimed property Holder Remit Report with the State Controller's Office?",
        description="Whether this business entity previously filed an unclaimed property Holder Remit Report with the State Controller's Office for Question KK(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_23",
    type="choice",
    mode="choice",
)
def previously_filed_unclaimed_property_holder_remit_report_no(context):
    ev_form = embedded(
        "KK (1) Has this business entity previously filed an unclaimed property Holder Remit Report with the State Controller’s Office?"
    )
    selected = choice(
        context,
        "previously_filed_unclaimed_property_holder_remit_report",
        label="Has this business entity previously filed an unclaimed property Holder Remit Report with the State Controller's Office?",
        description="Whether this business entity previously filed an unclaimed property Holder Remit Report with the State Controller's Office for Question KK(1).",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_24",
    type="date",
    mode="user_entry",
)
def unclaimed_property_last_report_filed_date_entry(context):
    ev_form = embedded("(2) If “Yes,” when was the last report filed? (mm/dd/yyyy)")
    kk1_yes = field(context, "ca.source_documents.2025_568.page_3.field_22", type="choice")
    if kk1_yes != "yes":
        return no_value(evidence=[ev_form])
    val = fact(
        context,
        "unclaimed_property_last_report_filed_date",
        type="date",
        label="Date last unclaimed property Holder Remit Report was filed",
        description="Date when the last unclaimed property Holder Remit Report was filed with the State Controller's Office for Question KK(2).",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_25",
    type="whole_number",
    mode="user_entry",
)
def unclaimed_property_amount_last_remitted_dollars_entry(context):
    ev_form = embedded("(3) Amount last remitted")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0083",
        "On line (3), do not round cents to the nearest whole dollar. Enter the amounts with\ndollars and cents as actually remitted.",
    )
    kk1_yes = field(context, "ca.source_documents.2025_568.page_3.field_22", type="choice")
    if kk1_yes != "yes":
        return no_value(evidence=[ev_form, ev_instr])
    val = fact(
        context,
        "unclaimed_property_amount_last_remitted.dollars",
        type="whole_number",
        label="Amount last remitted (dollars)",
        description="Whole-dollar portion of the unclaimed property amount last remitted to the State Controller's Office without rounding cents to the nearest whole dollar for Question KK(3).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_26",
    type="whole_number",
    mode="user_entry",
)
def unclaimed_property_amount_last_remitted_cents_entry(context):
    ev_form = embedded("(3) Amount last remitted")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0083",
        "On line (3), do not round cents to the nearest whole dollar. Enter the amounts with\ndollars and cents as actually remitted.",
    )
    kk1_yes = field(context, "ca.source_documents.2025_568.page_3.field_22", type="choice")
    if kk1_yes != "yes":
        return no_value(evidence=[ev_form, ev_instr])
    val = fact(
        context,
        "unclaimed_property_amount_last_remitted.cents",
        type="whole_number",
        label="Amount last remitted (cents)",
        description="Cents portion (0 to 99) of the unclaimed property amount last remitted to the State Controller's Office without rounding for Question KK(3).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_27",
    type="text",
    mode="user_entry",
)
def smllc_sole_owner_tin_entry(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_field = embedded("• Federal TIN/SSN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Complete all requested information and provide the identiﬁcation number of the\nentity (Federal TIN/SSN or FEIN/CA Corp no./CA SOS File no.) that will report the\nitems of income, deductions, credits, etc., of the disregarded entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    val = fact(
        context,
        "smllc_sole_owner_tin",
        type="text",
        label="Sole owner's Federal TIN/SSN",
        description="Federal TIN or SSN of the sole owner reporting the items of income, deductions, and credits of the disregarded single member LLC.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    return value(val, evidence=[ev_header, ev_field, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_28",
    type="text",
    mode="user_entry",
)
def smllc_sole_owner_name_entry(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_field = embedded("Sole Owner’s name (as shown on owner’s return)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Complete all requested information and provide the identiﬁcation number of the\nentity (Federal TIN/SSN or FEIN/CA Corp no./CA SOS File no.) that will report the\nitems of income, deductions, credits, etc., of the disregarded entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    val = fact(
        context,
        "smllc_sole_owner_name",
        type="text",
        label="Sole owner's name (as shown on owner's return)",
        description="Name of the sole owner as shown on the owner's tax return for the disregarded single member LLC.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    return value(val, evidence=[ev_header, ev_field, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_29",
    type="text",
    mode="user_entry",
)
def smllc_sole_owner_entity_id_entry(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_field = embedded("FEIN/CA Corp no./CA SOS File no.")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Complete all requested information and provide the identiﬁcation number of the\nentity (Federal TIN/SSN or FEIN/CA Corp no./CA SOS File no.) that will report the\nitems of income, deductions, credits, etc., of the disregarded entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    val = fact(
        context,
        "smllc_sole_owner_entity_id",
        type="text",
        label="Sole owner's FEIN, CA Corp no., or CA SOS File no.",
        description="FEIN, California Corporation number, or California Secretary of State file number of the entity reporting the items of the disregarded single member LLC.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    return value(val, evidence=[ev_header, ev_field, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_30",
    type="text",
    mode="user_entry",
)
def smllc_sole_owner_address_entry(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_field = embedded("Street address, City, State, and ZIP code")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Complete all requested information and provide the identiﬁcation number of the\nentity (Federal TIN/SSN or FEIN/CA Corp no./CA SOS File no.) that will report the\nitems of income, deductions, credits, etc., of the disregarded entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    val = fact(
        context,
        "smllc_sole_owner_address",
        type="text",
        label="Sole owner's street address, city, state, and ZIP code",
        description="Mailing address (street address, city, state, and ZIP code) of the sole owner of the disregarded single member LLC.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_header, ev_field, ev_instr])
    return value(val, evidence=[ev_header, ev_field, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_31",
    type="choice",
    mode="choice",
)
def smllc_ultimate_owner_entity_type_individual(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_question = embedded(
        "• What type of entity is the ultimate owner of this SMLLC? See instructions. Check only one box:"
    )
    ev_option = embedded("• (1) Individual")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Check\nthe box for the entity type of the ultimate owner of the SMLLC. Note: Check exempt\norganization if the owner is a pension plan, charitable organization, insurance\ncompany, or a government entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])
    selected = choice(
        context,
        "smllc_ultimate_owner_entity_type",
        label="Entity type of the ultimate owner of this SMLLC",
        description="Entity type of the ultimate owner of the disregarded single member LLC. Select Exempt Organization if the owner is a pension plan, charitable organization, insurance company, or government entity.",
        options={
            "individual": "Individual",
            "c_corporation": "C Corporation",
            "pass_through": "Pass-Through (S corporation, partnership, LLC classified as a partnership)",
            "estate_trust": "Estate/Trust",
            "exempt_organization": "Exempt Organization",
        },
    )
    if selected == "individual":
        return value("individual", evidence=[ev_header, ev_question, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_32",
    type="choice",
    mode="choice",
)
def smllc_ultimate_owner_entity_type_c_corporation(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_question = embedded(
        "• What type of entity is the ultimate owner of this SMLLC? See instructions. Check only one box:"
    )
    ev_option = embedded("• (2) C Corporation")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Check\nthe box for the entity type of the ultimate owner of the SMLLC. Note: Check exempt\norganization if the owner is a pension plan, charitable organization, insurance\ncompany, or a government entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])
    selected = choice(
        context,
        "smllc_ultimate_owner_entity_type",
        label="Entity type of the ultimate owner of this SMLLC",
        description="Entity type of the ultimate owner of the disregarded single member LLC. Select Exempt Organization if the owner is a pension plan, charitable organization, insurance company, or government entity.",
        options={
            "individual": "Individual",
            "c_corporation": "C Corporation",
            "pass_through": "Pass-Through (S corporation, partnership, LLC classified as a partnership)",
            "estate_trust": "Estate/Trust",
            "exempt_organization": "Exempt Organization",
        },
    )
    if selected == "c_corporation":
        return value("c_corporation", evidence=[ev_header, ev_question, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_33",
    type="choice",
    mode="choice",
)
def smllc_ultimate_owner_entity_type_pass_through(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_question = embedded(
        "• What type of entity is the ultimate owner of this SMLLC? See instructions. Check only one box:"
    )
    ev_option = embedded(
        "• (3) Pass-Through (S corporation, partnership, LLC classified as a partnership)"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Check\nthe box for the entity type of the ultimate owner of the SMLLC. Note: Check exempt\norganization if the owner is a pension plan, charitable organization, insurance\ncompany, or a government entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])
    selected = choice(
        context,
        "smllc_ultimate_owner_entity_type",
        label="Entity type of the ultimate owner of this SMLLC",
        description="Entity type of the ultimate owner of the disregarded single member LLC. Select Exempt Organization if the owner is a pension plan, charitable organization, insurance company, or government entity.",
        options={
            "individual": "Individual",
            "c_corporation": "C Corporation",
            "pass_through": "Pass-Through (S corporation, partnership, LLC classified as a partnership)",
            "estate_trust": "Estate/Trust",
            "exempt_organization": "Exempt Organization",
        },
    )
    if selected == "pass_through":
        return value("pass_through", evidence=[ev_header, ev_question, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_34",
    type="choice",
    mode="choice",
)
def smllc_ultimate_owner_entity_type_estate_trust(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_question = embedded(
        "• What type of entity is the ultimate owner of this SMLLC? See instructions. Check only one box:"
    )
    ev_option = embedded("• (4) Estate/Trust")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Check\nthe box for the entity type of the ultimate owner of the SMLLC. Note: Check exempt\norganization if the owner is a pension plan, charitable organization, insurance\ncompany, or a government entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])
    selected = choice(
        context,
        "smllc_ultimate_owner_entity_type",
        label="Entity type of the ultimate owner of this SMLLC",
        description="Entity type of the ultimate owner of the disregarded single member LLC. Select Exempt Organization if the owner is a pension plan, charitable organization, insurance company, or government entity.",
        options={
            "individual": "Individual",
            "c_corporation": "C Corporation",
            "pass_through": "Pass-Through (S corporation, partnership, LLC classified as a partnership)",
            "estate_trust": "Estate/Trust",
            "exempt_organization": "Exempt Organization",
        },
    )
    if selected == "estate_trust":
        return value("estate_trust", evidence=[ev_header, ev_question, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_35",
    type="choice",
    mode="choice",
)
def smllc_ultimate_owner_entity_type_exempt_organization(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_question = embedded(
        "• What type of entity is the ultimate owner of this SMLLC? See instructions. Check only one box:"
    )
    ev_option = embedded("• (5) Exempt Organization")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "Check\nthe box for the entity type of the ultimate owner of the SMLLC. Note: Check exempt\norganization if the owner is a pension plan, charitable organization, insurance\ncompany, or a government entity.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])
    selected = choice(
        context,
        "smllc_ultimate_owner_entity_type",
        label="Entity type of the ultimate owner of this SMLLC",
        description="Entity type of the ultimate owner of the disregarded single member LLC. Select Exempt Organization if the owner is a pension plan, charitable organization, insurance company, or government entity.",
        options={
            "individual": "Individual",
            "c_corporation": "C Corporation",
            "pass_through": "Pass-Through (S corporation, partnership, LLC classified as a partnership)",
            "estate_trust": "Estate/Trust",
            "exempt_organization": "Exempt Organization",
        },
    )
    if selected == "exempt_organization":
        return value("exempt_organization", evidence=[ev_header, ev_question, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_question, ev_option, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_36",
    type="date",
    mode="user_entry",
)
def smllc_member_consent_signature_date_entry(context):
    ev_header = embedded(
        "Single Member LLC Information and Consent — Complete only if the LLC is disregarded."
    )
    ev_consent = embedded(
        "Member’s Consent Statement: I consent to the jurisdiction of the State of California to tax my LLC income and agree to file returns and pay tax as may be\nrequired by the Franchise Tax Board."
    )
    ev_date = embedded("Signature ▶ Date")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "An SMLLC\nconsents to be taxed under California jurisdiction by signing the Single Member\nLLC Information and Consent on Form 568.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_header, ev_consent, ev_date, ev_instr])
    val = fact(
        context,
        "smllc_member_consent_signature_date",
        type="date",
        label="SMLLC Member's Consent Statement signature date",
        description="Date the sole owner signed the Single Member LLC Member's Consent Statement.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_consent, ev_date, ev_instr])
    return value(val, evidence=[ev_header, ev_consent, ev_date, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_37",
    type="date",
    mode="user_entry",
)
def authorized_member_or_manager_signature_date_entry(context):
    ev_sig = embedded("Signature of authorized member or manager")
    ev_date = embedded("Date")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Form 568 is not considered a valid return unless it is signed by an authorized\nmember or manager of the LLC.",
    )
    val = fact(
        context,
        "authorized_member_or_manager_signature_date",
        type="date",
        label="Signature date of authorized member or manager",
        description="Date the authorized member or manager signed Form 568.",
    )
    if val is None:
        return no_value(evidence=[ev_sig, ev_date, ev_instr])
    return value(val, evidence=[ev_sig, ev_date, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_38",
    type="text",
    mode="user_entry",
)
def authorized_member_or_manager_email_entry(context):
    ev_form = embedded("Authorized member or manager’s email address (optional)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Include an authorized member or manager’s phone number and email address in\ncase the FTB needs to contact the LLC for information needed to process this\nreturn.",
    )
    val = fact(
        context,
        "authorized_member_or_manager_email",
        type="text",
        label="Authorized member or manager's email address (optional)",
        description="Optional email address of the authorized member or manager for FTB contact regarding Form 568.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_39",
    type="text",
    mode="user_entry",
)
def authorized_member_or_manager_phone_number_entry(context):
    ev_form = embedded("Telephone")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Include an authorized member or manager’s phone number and email address in\ncase the FTB needs to contact the LLC for information needed to process this\nreturn.",
    )
    val = fact(
        context,
        "authorized_member_or_manager_phone_number",
        type="text",
        label="Authorized member or manager's telephone number",
        description="Telephone number of the authorized member or manager for FTB contact regarding Form 568.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_40",
    type="text",
    mode="user_entry",
)
def paid_preparer_name_entry(context):
    ev_form = embedded("Preparer’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Paid preparer's name",
        description="Name of the paid preparer completing the Paid Preparer's Use Only section of Form 568.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_41",
    type="date",
    mode="user_entry",
)
def paid_preparer_signature_date_entry(context):
    ev_sig = embedded("Preparer’s signature")
    ev_date = embedded("Date")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_signature_date",
        type="date",
        label="Paid preparer's signature date",
        description="Date the paid preparer signed Form 568.",
    )
    if val is None:
        return no_value(evidence=[ev_sig, ev_date, ev_instr])
    return value(val, evidence=[ev_sig, ev_date, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_42",
    type="boolean",
    mode="user_entry",
)
def paid_preparer_is_self_employed_entry(context):
    ev_check = embedded("Check if")
    ev_self_employed = embedded("self employed")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_is_self_employed",
        type="boolean",
        label="Paid preparer is self-employed",
        description="Whether the paid preparer completing Form 568 is self-employed.",
    )
    if val is None:
        return no_value(evidence=[ev_check, ev_self_employed, ev_instr])
    return value(val, evidence=[ev_check, ev_self_employed, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_43",
    type="text",
    mode="user_entry",
)
def paid_preparer_ptin_entry(context):
    ev_form = embedded("PTIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Tax preparers must provide their\npreparer tax identiﬁcation number (PTIN).",
    )
    val = fact(
        context,
        "paid_preparer_ptin",
        type="text",
        label="Paid preparer's PTIN",
        description="Preparer tax identification number (PTIN) of the paid preparer completing Form 568.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_44",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_name_and_address_entry(context):
    ev_form = embedded("Firm’s name (or yours, if self-employed) and address")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_firm_name_and_address",
        type="text",
        label="Paid preparer firm's name (or yours, if self-employed) and address",
        description="Name and address of the paid preparer's firm, or the paid preparer's name and address if self-employed.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_45",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_fein_entry(context):
    ev_form = embedded("Firm’s FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_firm_fein",
        type="text",
        label="Paid preparer firm's FEIN",
        description="Federal Employer Identification Number (FEIN) of the paid preparer's firm.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_3.field_46",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_phone_number_entry(context):
    ev_form = embedded("Telephone")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "Anyone who is paid to prepare the LLC return must sign the return and complete\nthe “Paid Preparer’s Use Only” area of the return.",
    )
    val = fact(
        context,
        "paid_preparer_firm_phone_number",
        type="text",
        label="Paid preparer firm's telephone number",
        description="Telephone number of the paid preparer's firm.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_47",
    type="choice",
    mode="choice",
)
def ftb_discuss_return_with_preparer_yes(context):
    ev_form = embedded(
        "May the FTB discuss this return with the preparer shown above (see instructions)?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "If the LLC wants to allow the paid preparer to discuss its 2025 Form 568 with the\nFTB, check the “Yes” box in the signature area of the return.",
    )
    selected = choice(
        context,
        "ftb_discuss_return_with_preparer",
        label="May the FTB discuss this return with the paid preparer?",
        description="Whether the LLC authorizes the Franchise Tax Board to discuss this 2025 Form 568 with the paid preparer shown in the Paid Preparer's Use Only section.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_3.field_48",
    type="choice",
    mode="choice",
)
def ftb_discuss_return_with_preparer_no(context):
    ev_form = embedded(
        "May the FTB discuss this return with the preparer shown above (see instructions)?"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0030",
        "If the LLC wants to allow the paid preparer to discuss its 2025 Form 568 with the\nFTB, check the “Yes” box in the signature area of the return.",
    )
    selected = choice(
        context,
        "ftb_discuss_return_with_preparer",
        label="May the FTB discuss this return with the paid preparer?",
        description="Whether the LLC authorizes the Franchise Tax Board to discuss this 2025 Form 568 with the paid preparer shown in the Paid Preparer's Use Only section.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_1",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_beginning_inventory_entry(context):
    ev_form = embedded("Inventory at beginning of year")
    val = fact(
        context,
        "cost_of_goods_sold_beginning_inventory",
        type="money",
        label="Inventory at beginning of year",
        description="Schedule A, line 1 inventory at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_2",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_purchases_entry(context):
    ev_form = embedded("Purchases less cost of items withdrawn for personal use")
    val = fact(
        context,
        "cost_of_goods_sold_purchases",
        type="money",
        label="Purchases less cost of items withdrawn for personal use",
        description="Schedule A, line 2 purchases less the cost of items withdrawn for personal use.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_3",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_labor_costs_entry(context):
    ev_form = embedded("Cost of labor")
    val = fact(
        context,
        "cost_of_goods_sold_labor_costs",
        type="money",
        label="Cost of labor",
        description="Schedule A, line 3 cost of labor.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_4",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_additional_section_263a_costs_entry(context):
    ev_form = embedded("Additional IRC Section 263A costs. Attach schedule")
    val = fact(
        context,
        "cost_of_goods_sold_additional_section_263a_costs",
        type="money",
        label="Additional IRC Section 263A costs",
        description="Schedule A, line 4 additional IRC Section 263A costs.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    if val != dollars(0):
        supporting(
            context,
            "schedule_a_additional_section_263a_costs_schedule",
            type="text",
            label="Schedule of additional IRC Section 263A costs",
            evidence=[ev_form],
            repeatable=True,
        )
        require(
            context,
            "schedule_a_additional_section_263a_costs_schedule",
            evidence=[ev_form],
        )
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_5",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_other_costs_entry(context):
    ev_form = embedded("Other costs. Attach schedule")
    val = fact(
        context,
        "cost_of_goods_sold_other_costs",
        type="money",
        label="Other costs",
        description="Schedule A, line 5 other costs of goods sold.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    if val != dollars(0):
        supporting(
            context,
            "schedule_a_other_costs_schedule",
            type="text",
            label="Schedule of other costs of goods sold",
            evidence=[ev_form],
            repeatable=True,
        )
        require(
            context,
            "schedule_a_other_costs_schedule",
            evidence=[ev_form],
        )
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_6",
    type="money",
    mode="calculated",
    provides="cost_of_goods_sold_total_costs",
)
def cost_of_goods_sold_total_costs(context):
    ev_form = embedded("Total. Add line 1 through line 5")
    line_1 = field(
        context, "ca.source_documents.2025_568.page_4.field_1", type="money", blank="zero"
    )
    line_2 = field(
        context, "ca.source_documents.2025_568.page_4.field_2", type="money", blank="zero"
    )
    line_3 = field(
        context, "ca.source_documents.2025_568.page_4.field_3", type="money", blank="zero"
    )
    line_4 = field(
        context, "ca.source_documents.2025_568.page_4.field_4", type="money", blank="zero"
    )
    line_5 = field(
        context, "ca.source_documents.2025_568.page_4.field_5", type="money", blank="zero"
    )
    total = line_1 + line_2 + line_3 + line_4 + line_5
    return value(total, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_7",
    type="money",
    mode="user_entry",
)
def cost_of_goods_sold_ending_inventory_entry(context):
    ev_form = embedded("Inventory at end of year")
    val = fact(
        context,
        "cost_of_goods_sold_ending_inventory",
        type="money",
        label="Inventory at end of year",
        description="Schedule A, line 7 inventory at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_8",
    type="money",
    mode="calculated",
    provides="cost_of_goods_sold",
)
def cost_of_goods_sold(context):
    ev_form = embedded(
        "Cost of goods sold. Subtract line 7 from line 6. Enter here and on Schedule B, line 2"
    )
    line_6 = field(
        context, "ca.source_documents.2025_568.page_4.field_6", type="money", blank="zero"
    )
    line_7 = field(
        context, "ca.source_documents.2025_568.page_4.field_7", type="money", blank="zero"
    )
    return value(line_6 - line_7, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_9",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_cost_entry(context):
    ev_header = embedded("a Check all methods used for valuing closing inventory:")
    ev_option = embedded("(1) \u2022\u2009Cost")
    val = fact(
        context,
        "inventory_valuation_method_cost",
        type="boolean",
        label="Closing inventory valued at cost",
        description="Whether the Cost method was used for valuing closing inventory on Schedule A, line 9a(1).",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_option])
    return value(val, evidence=[ev_header, ev_option])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_10",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_lower_of_cost_or_market_entry(context):
    ev_header = embedded("a Check all methods used for valuing closing inventory:")
    ev_option = embedded(
        "(2) \u2022\u2009Lower of cost or market as described in Treas. Reg. Section 1.471-4"
    )
    val = fact(
        context,
        "inventory_valuation_method_lower_of_cost_or_market",
        type="boolean",
        label="Closing inventory valued at lower of cost or market",
        description="Whether the Lower of cost or market method as described in Treas. Reg. Section 1.471-4 was used for valuing closing inventory on Schedule A, line 9a(2).",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_option])
    return value(val, evidence=[ev_header, ev_option])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_11",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_write_down_subnormal_goods_entry(context):
    ev_header = embedded("a Check all methods used for valuing closing inventory:")
    ev_option = embedded(
        "(3) \u2022\u2009Write down of \u201csubnormal\u201d goods as\ndescribed in Treas. Reg. Section 1.471-2(c)"
    )
    val = fact(
        context,
        "inventory_valuation_method_write_down_subnormal_goods",
        type="boolean",
        label="Closing inventory valued using write down of subnormal goods",
        description="Whether write down of subnormal goods as described in Treas. Reg. Section 1.471-2(c) was used for valuing closing inventory on Schedule A, line 9a(3).",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_option])
    return value(val, evidence=[ev_header, ev_option])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_12",
    type="boolean",
    mode="user_entry",
)
def inventory_valuation_method_other_entry(context):
    ev_header = embedded("a Check all methods used for valuing closing inventory:")
    ev_option = embedded("(4) \u2022\u2009Other. Specify method used and attach explanation")
    val = fact(
        context,
        "inventory_valuation_method_other",
        type="boolean",
        label="Closing inventory valued using another method",
        description="Whether another method was used for valuing closing inventory on Schedule A, line 9a(4).",
    )
    if val:
        supporting(
            context,
            "schedule_a_other_inventory_valuation_method_explanation",
            type="text",
            label="Explanation of other closing inventory valuation method",
            evidence=[ev_option],
            repeatable=False,
        )
        require(
            context,
            "schedule_a_other_inventory_valuation_method_explanation",
            evidence=[ev_option],
        )
    if val is None:
        return no_value(evidence=[ev_header, ev_option])
    return value(val, evidence=[ev_header, ev_option])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_13",
    type="text",
    mode="user_entry",
)
def inventory_valuation_other_method_description_entry(context):
    ev_cond = embedded("If checkbox 4 is selected Specify other method used and attach explanation.")
    ev_line = embedded(
        "(4) \u2022\u2009Other. Specify method used and attach explanation ___________________________"
    )
    other_checked = field(context, "ca.source_documents.2025_568.page_4.field_12", type="boolean")
    if not other_checked:
        return no_value(evidence=[ev_cond, ev_line])
    val = fact(
        context,
        "inventory_valuation_other_method_description",
        type="text",
        label="Other closing inventory valuation method",
        description="Specification of the other method used for valuing closing inventory on Schedule A, line 9a(4).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_cond, ev_line])
    return value(val, evidence=[ev_cond, ev_line])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_14",
    type="boolean",
    mode="user_entry",
)
def lifo_inventory_method_adopted_entry(context):
    ev_form = embedded(
        "b Check this box if the LIFO inventory method was adopted this taxable year for any goods. If checked, attach federal Form 970 \u2022"
    )
    val = fact(
        context,
        "lifo_inventory_method_adopted",
        type="boolean",
        label="LIFO inventory method adopted this taxable year",
        description="Whether the LIFO inventory method was adopted this taxable year for any goods on Schedule A, line 9b.",
    )
    if val:
        supporting(
            context,
            "federal_form_970_lifo_attachment",
            type="text",
            label="Federal Form 970 (Application To Use LIFO Inventory Method)",
            evidence=[ev_form],
            repeatable=False,
        )
        require(
            context,
            "federal_form_970_lifo_attachment",
            evidence=[ev_form],
        )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_15",
    type="choice",
    mode="choice",
)
def irc_section_263a_rules_apply_yes(context):
    ev_form = embedded(
        "c Do the rules of IRC Section 263A (with respect to property produced or acquired for resale) apply to the LLC? \u2022\u2009Yes \u2022\u2009No"
    )
    selected = choice(
        context,
        "irc_section_263a_rules_apply",
        label="Do the rules of IRC Section 263A apply to the LLC?",
        description="Whether the rules of IRC Section 263A (with respect to property produced or acquired for resale) apply to the LLC for Schedule A, line 9c.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_16",
    type="choice",
    mode="choice",
)
def irc_section_263a_rules_apply_no(context):
    ev_form = embedded(
        "c Do the rules of IRC Section 263A (with respect to property produced or acquired for resale) apply to the LLC? \u2022\u2009Yes \u2022\u2009No"
    )
    selected = choice(
        context,
        "irc_section_263a_rules_apply",
        label="Do the rules of IRC Section 263A apply to the LLC?",
        description="Whether the rules of IRC Section 263A (with respect to property produced or acquired for resale) apply to the LLC for Schedule A, line 9c.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_17",
    type="choice",
    mode="choice",
)
def inventory_valuation_or_quantity_determination_changed_yes(context):
    ev_form_1 = embedded(
        "d Was there any change (other than for IRC Section 263A purposes) in determining quantities, cost, or valuations between opening"
    )
    ev_form_2 = embedded(
        "and closing inventory? If \u201cYes,\u201d attach explanation \u2022\u2009Yes \u2022\u2009No"
    )
    selected = choice(
        context,
        "inventory_valuation_or_quantity_determination_changed",
        label="Was there any change in determining quantities, cost, or valuations between opening and closing inventory?",
        description="Whether there was any change (other than for IRC Section 263A purposes) in determining quantities, cost, or valuations between opening and closing inventory for Schedule A, line 9d.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        supporting(
            context,
            "schedule_a_inventory_determination_change_explanation",
            type="text",
            label="Explanation of change in determining inventory quantities, cost, or valuations",
            evidence=[ev_form_1, ev_form_2],
            repeatable=False,
        )
        require(
            context,
            "schedule_a_inventory_determination_change_explanation",
            evidence=[ev_form_1, ev_form_2],
        )
        return value("yes", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_18",
    type="choice",
    mode="choice",
)
def inventory_valuation_or_quantity_determination_changed_no(context):
    ev_form_1 = embedded(
        "d Was there any change (other than for IRC Section 263A purposes) in determining quantities, cost, or valuations between opening"
    )
    ev_form_2 = embedded(
        "and closing inventory? If \u201cYes,\u201d attach explanation \u2022\u2009Yes \u2022\u2009No"
    )
    selected = choice(
        context,
        "inventory_valuation_or_quantity_determination_changed",
        label="Was there any change in determining quantities, cost, or valuations between opening and closing inventory?",
        description="Whether there was any change (other than for IRC Section 263A purposes) in determining quantities, cost, or valuations between opening and closing inventory for Schedule A, line 9d.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[ev_form_1, ev_form_2])
    return no_value(evidence=[ev_form_1, ev_form_2])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_19",
    type="money",
    mode="user_entry",
)
def schedule_b_gross_receipts_or_sales_entry(context):
    ev_form = embedded("1 a Gross receipts or sales $")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity income on line 1 through line 12.",
    )
    val = fact(
        context,
        "gross_receipts_or_sales",
        type="money",
        label="Gross receipts or sales",
        description="Schedule B, line 1a gross receipts or sales from trade or business activities (worldwide amounts under California law).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_20",
    type="money",
    mode="user_entry",
)
def schedule_b_returns_and_allowances_entry(context):
    ev_form = embedded("b Less returns and allowances $")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity income on line 1 through line 12.",
    )
    val = fact(
        context,
        "returns_and_allowances",
        type="money",
        label="Returns and allowances",
        description="Schedule B, line 1b returns and allowances to subtract from gross receipts or sales.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_21",
    type="money",
    mode="calculated",
    provides="net_gross_receipts",
)
def schedule_b_net_gross_receipts(context):
    ev_form = embedded(
        "1 a Gross receipts or sales $ _____________ b Less returns and allowances $ _____________ c Balance \u2022 1c 00"
    )
    line_1a = field(
        context, "ca.source_documents.2025_568.page_4.field_19", type="money", blank="zero"
    )
    line_1b = field(
        context, "ca.source_documents.2025_568.page_4.field_20", type="money", blank="zero"
    )
    return value(line_1a - line_1b, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_22",
    type="money",
    mode="copied",
)
def schedule_b_cost_of_goods_sold(context):
    ev_form = embedded("2 Cost of goods sold (Schedule A, line 8)")
    val = field(context, "ca.source_documents.2025_568.page_4.field_8", type="money")
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_23",
    type="money",
    mode="calculated",
    provides="gross_profit",
)
def schedule_b_gross_profit(context):
    ev_form = embedded("3 GROSS PROFIT. Subtract line 2 from line 1c")
    line_1c = field(
        context, "ca.source_documents.2025_568.page_4.field_21", type="money", blank="zero"
    )
    line_2 = field(
        context, "ca.source_documents.2025_568.page_4.field_22", type="money", blank="zero"
    )
    return value(line_1c - line_2, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_24",
    type="money",
    mode="user_entry",
)
def schedule_b_ordinary_income_from_pass_through_entities_entry(context):
    ev_form = embedded(
        "4 Total ordinary income from other LLCs, partnerships, and fiduciaries. Attach schedule"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity income on line 1 through line 12.",
    )
    ev_separate = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms.",
    )
    val = fact(
        context,
        "total_ordinary_income_from_pass_through_entities",
        type="money",
        label="Total ordinary income from other LLCs, partnerships, and fiduciaries",
        description="Schedule B, line 4 total ordinary income (not net of losses) from other LLCs, partnerships, and fiduciaries (worldwide amounts under California law).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr, ev_separate])
    if val != dollars(0):
        supporting(
            context,
            "schedule_b_pass_through_ordinary_income_schedule",
            type="text",
            label="Schedule of ordinary income from other LLCs, partnerships, and fiduciaries",
            evidence=[ev_form],
            repeatable=True,
        )
        require(
            context,
            "schedule_b_pass_through_ordinary_income_schedule",
            evidence=[ev_form],
        )
    return value(val, evidence=[ev_form, ev_instr, ev_separate])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_25",
    type="money",
    mode="user_entry",
)
def schedule_b_ordinary_loss_from_pass_through_entities_entry(context):
    ev_form = embedded(
        "5 Total ordinary loss from other LLCs, partnerships, and fiduciaries. Attach schedule"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms. For example, the\nLLC is required to report a $100 Other Income item and a <$20> Other Loss item.\nThe $100 Other Income item must be reported on line 10 and the <$20> Other Loss\nitem loss must be reported as a negative number on line 11.",
    )
    val = fact(
        context,
        "total_ordinary_loss_from_pass_through_entities",
        type="money",
        label="Total ordinary loss from other LLCs, partnerships, and fiduciaries (enter as a negative number)",
        description="Schedule B, line 5 total ordinary loss from other LLCs, partnerships, and fiduciaries (worldwide amounts under California law). Report losses as negative numbers.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val == dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_instr])
    loss = -abs(val)
    supporting(
        context,
        "schedule_b_pass_through_ordinary_loss_schedule",
        type="text",
        label="Schedule of ordinary loss from other LLCs, partnerships, and fiduciaries",
        evidence=[ev_form],
        repeatable=True,
    )
    require(
        context,
        "schedule_b_pass_through_ordinary_loss_schedule",
        evidence=[ev_form],
    )
    return value(loss, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_26",
    type="money",
    mode="user_entry",
)
def schedule_b_total_farm_profit_entry(context):
    ev_form = embedded("6 Total farm profit. Attach federal Schedule F (Form 1040).")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Enter on line 6 the LLC’s total farm proﬁt from federal Schedule F (Form 1040),\nProﬁt or Loss From Farming, line 34, Net farm proﬁt or (loss).",
    )
    val = fact(
        context,
        "total_farm_profit",
        type="money",
        label="Total farm profit",
        description="Schedule B, line 6 total farm profit from federal Schedule F (Form 1040), line 34 (adjusted to California amounts if different).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "federal_schedule_f_attachment",
            type="text",
            label="Federal Schedule F (Form 1040), Profit or Loss From Farming",
            evidence=[ev_form, ev_instr],
            repeatable=False,
        )
        require(
            context,
            "federal_schedule_f_attachment",
            evidence=[ev_form, ev_instr],
        )
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_27",
    type="money",
    mode="user_entry",
)
def schedule_b_total_farm_loss_entry(context):
    ev_form = embedded("7 Total farm loss. Attach federal Schedule F (Form 1040).")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Enter on line 7 the\nLLC’s total farm loss from federal Schedule F (Form 1040), line 34. Attach federal\nSchedule F to Form 568.",
    )
    ev_neg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms. For example, the\nLLC is required to report a $100 Other Income item and a <$20> Other Loss item.\nThe $100 Other Income item must be reported on line 10 and the <$20> Other Loss\nitem loss must be reported as a negative number on line 11.",
    )
    val = fact(
        context,
        "total_farm_loss",
        type="money",
        label="Total farm loss (enter as a negative number)",
        description="Schedule B, line 7 total farm loss from federal Schedule F (Form 1040), line 34 (adjusted to California amounts if different). Report losses as negative numbers.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr, ev_neg])
    if val == dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_instr, ev_neg])
    loss = -abs(val)
    supporting(
        context,
        "federal_schedule_f_attachment",
        type="text",
        label="Federal Schedule F (Form 1040), Profit or Loss From Farming",
        evidence=[ev_form, ev_instr],
        repeatable=False,
    )
    require(
        context,
        "federal_schedule_f_attachment",
        evidence=[ev_form, ev_instr],
    )
    return value(loss, evidence=[ev_form, ev_instr, ev_neg])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_28",
    type="money",
    mode="calculated",
    provides="total_gains_from_schedule_d1",
)
def total_gains_from_schedule_d1_line_8(context):
    ev_form = embedded("8 Total gains included on Schedule D-1, Part II, line 17 (gain only)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Include only ordinary gains or losses from the sale, exchange, or involuntary\nconversion of assets used in a trade or business activity.",
    )
    ev_separate = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms.",
    )
    schedule_d1_line_17 = semantic_value(context, "ordinary_gain_or_loss", type="money")
    if schedule_d1_line_17 is not None:
        r1 = semantic_value(context, "ordinary_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "ordinary_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "ordinary_property_gain_or_loss_row_3", type="money", blank="zero")
        l12 = semantic_value(context, "gain_from_line_7_or_amount_from_line_8", type="money", blank="zero")
        l13 = semantic_value(context, "recapture_property_total_recapture_gain", type="money", blank="zero")
        l15 = semantic_value(context, "ordinary_gain_installment_sales", type="money", blank="zero")
        l14_raw = fact(context, "net_gain_or_loss_from_federal_form_4684_lines_31_and_38a", type="money", label="Net gain or (loss) from federal Form 4684, lines 31 and 38a")
        l16_raw = fact(context, "ordinary_gain_or_loss_like_kind_exchanges", type="money", label="Ordinary gain or (loss) from like-kind exchanges (federal Form 8824)")
        l14 = l14_raw if l14_raw is not None else dollars(0)
        l16 = l16_raw if l16_raw is not None else dollars(0)
        l13_pos = l13 if l13 > dollars(0) else dollars(0)
        residual = schedule_d1_line_17 - (r1 + r2 + r3 + l12 + l13_pos + l14 + l15 + l16)
        total_gains = dollars(0)
        for comp in (r1, r2, r3, l12, l13_pos, l14, l15, l16, residual):
            if comp > dollars(0):
                total_gains = total_gains + comp
        if total_gains > dollars(0):
            return value(total_gains, evidence=[ev_form, ev_instr, ev_separate])
        return no_value(evidence=[ev_form, ev_instr, ev_separate])
    federal_gains = fact(
        context,
        "federal_form_4797_part_ii_line_17_ordinary_gains",
        type="money",
        label="Total ordinary trade or business gains from federal Form 4797, Part II, line 17",
        description="Total ordinary gains (gain only) from the sale, exchange, or involuntary conversion of trade or business assets from federal Form 4797, Part II, line 17, when California Schedule D-1 is not required because California gains and losses match federal Form 4797.",
    )
    if federal_gains is not None and federal_gains > dollars(0):
        return value(federal_gains, evidence=[ev_form, ev_instr, ev_separate])
    return no_value(evidence=[ev_form, ev_instr, ev_separate])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_29",
    type="money",
    mode="calculated",
    provides="total_losses_from_schedule_d1",
)
def total_losses_from_schedule_d1_line_9(context):
    ev_form = embedded("9 Total losses included on Schedule D-1, Part II, line 17 (loss only)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Include only ordinary gains or losses from the sale, exchange, or involuntary\nconversion of assets used in a trade or business activity.",
    )
    ev_neg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms. For example, the\nLLC is required to report a $100 Other Income item and a <$20> Other Loss item.\nThe $100 Other Income item must be reported on line 10 and the <$20> Other Loss\nitem loss must be reported as a negative number on line 11.",
    )
    schedule_d1_line_17 = semantic_value(context, "ordinary_gain_or_loss", type="money")
    if schedule_d1_line_17 is not None:
        r1 = semantic_value(context, "ordinary_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "ordinary_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "ordinary_property_gain_or_loss_row_3", type="money", blank="zero")
        l12 = semantic_value(context, "gain_from_line_7_or_amount_from_line_8", type="money", blank="zero")
        l13 = semantic_value(context, "recapture_property_total_recapture_gain", type="money", blank="zero")
        l15 = semantic_value(context, "ordinary_gain_installment_sales", type="money", blank="zero")
        l14_raw = fact(context, "net_gain_or_loss_from_federal_form_4684_lines_31_and_38a", type="money", label="Net gain or (loss) from federal Form 4684, lines 31 and 38a")
        l16_raw = fact(context, "ordinary_gain_or_loss_like_kind_exchanges", type="money", label="Ordinary gain or (loss) from like-kind exchanges (federal Form 8824)")
        l14 = l14_raw if l14_raw is not None else dollars(0)
        l16 = l16_raw if l16_raw is not None else dollars(0)
        l13_pos = l13 if l13 > dollars(0) else dollars(0)
        residual = schedule_d1_line_17 - (r1 + r2 + r3 + l12 + l13_pos + l14 + l15 + l16)
        total_losses = dollars(0)
        for comp in (r1, r2, r3, l12, l13_pos, l14, l15, l16, residual):
            if comp < dollars(0):
                total_losses = total_losses + comp
        if total_losses < dollars(0):
            return value(total_losses, evidence=[ev_form, ev_instr, ev_neg])
        return no_value(evidence=[ev_form, ev_instr, ev_neg])
    federal_losses = fact(
        context,
        "federal_form_4797_part_ii_line_17_ordinary_losses",
        type="money",
        label="Total ordinary trade or business losses from federal Form 4797, Part II, line 17",
        description="Total ordinary losses (loss only) from the sale, exchange, or involuntary conversion of trade or business assets from federal Form 4797, Part II, line 17, when California Schedule D-1 is not required because California gains and losses match federal Form 4797.",
    )
    if federal_losses is not None and federal_losses != dollars(0):
        return value(-abs(federal_losses), evidence=[ev_form, ev_instr, ev_neg])
    return no_value(evidence=[ev_form, ev_instr, ev_neg])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_30",
    type="money",
    mode="user_entry",
)
def schedule_b_other_income_entry(context):
    ev_form = embedded("10 Other income. Attach schedule")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms. For example, the\nLLC is required to report a $100 Other Income item and a <$20> Other Loss item.\nThe $100 Other Income item must be reported on line 10 and the <$20> Other Loss\nitem loss must be reported as a negative number on line 11.",
    )
    val = fact(
        context,
        "other_income",
        type="money",
        label="Other income",
        description="Schedule B, line 10 other trade or business income (not net of losses; worldwide amounts under California law).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_b_other_income_schedule",
            type="text",
            label="Schedule of other income",
            evidence=[ev_form],
            repeatable=True,
        )
        require(
            context,
            "schedule_b_other_income_schedule",
            evidence=[ev_form],
        )
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_31",
    type="money",
    mode="user_entry",
)
def schedule_b_other_loss_entry(context):
    ev_form = embedded("11 Other loss. Attach schedule")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Form 568, Schedule B, line 4 through line 11 have been separated to report total\ngains and total losses. Net amounts are no longer reported. List total gains and\ntotal losses separately, even if listed together on federal forms. For example, the\nLLC is required to report a $100 Other Income item and a <$20> Other Loss item.\nThe $100 Other Income item must be reported on line 10 and the <$20> Other Loss\nitem loss must be reported as a negative number on line 11.",
    )
    val = fact(
        context,
        "other_loss",
        type="money",
        label="Other loss (enter as a negative number)",
        description="Schedule B, line 11 other trade or business loss (worldwide amounts under California law). Report losses as negative numbers.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val == dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_instr])
    loss = -abs(val)
    supporting(
        context,
        "schedule_b_other_loss_schedule",
        type="text",
        label="Schedule of other loss",
        evidence=[ev_form],
        repeatable=True,
    )
    require(
        context,
        "schedule_b_other_loss_schedule",
        evidence=[ev_form],
    )
    return value(loss, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_32",
    type="money",
    mode="calculated",
    provides="total_income_or_loss",
)
def schedule_b_total_income_or_loss(context):
    ev_form = embedded("12 Total income (loss). Combine line 3 through line 11")
    line_3 = field(
        context, "ca.source_documents.2025_568.page_4.field_23", type="money", blank="zero"
    )
    line_4 = field(
        context, "ca.source_documents.2025_568.page_4.field_24", type="money", blank="zero"
    )
    line_5 = field(
        context, "ca.source_documents.2025_568.page_4.field_25", type="money", blank="zero"
    )
    line_6 = field(
        context, "ca.source_documents.2025_568.page_4.field_26", type="money", blank="zero"
    )
    line_7 = field(
        context, "ca.source_documents.2025_568.page_4.field_27", type="money", blank="zero"
    )
    line_8 = field(
        context, "ca.source_documents.2025_568.page_4.field_28", type="money", blank="zero"
    )
    line_9 = field(
        context, "ca.source_documents.2025_568.page_4.field_29", type="money", blank="zero"
    )
    line_10 = field(
        context, "ca.source_documents.2025_568.page_4.field_30", type="money", blank="zero"
    )
    line_11 = field(
        context, "ca.source_documents.2025_568.page_4.field_31", type="money", blank="zero"
    )
    total = (
        line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
    )
    return value(total, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_33",
    type="money",
    mode="user_entry",
)
def schedule_b_salaries_and_wages_other_than_to_members_entry(context):
    ev_form = embedded("13 Salaries and wages (other than to members)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity deductions on line 13 through line 21.",
    )
    val = fact(
        context,
        "salaries_and_wages_other_than_to_members",
        type="money",
        label="Salaries and wages (other than to members)",
        description="Schedule B, line 13 salaries and wages paid to employees other than members (worldwide trade or business deductions under California law).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_34",
    type="money",
    mode="user_entry",
)
def schedule_b_guaranteed_payments_to_members_entry(context):
    ev_form = embedded("14 Guaranteed payments to members")
    val = fact(
        context,
        "guaranteed_payments_to_members",
        type="money",
        label="Guaranteed payments to members",
        description="Schedule B, line 14 guaranteed payments to members.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_35",
    type="money",
    mode="user_entry",
)
def schedule_b_bad_debts_entry(context):
    ev_form = embedded("15 Bad debts")
    val = fact(
        context,
        "bad_debts",
        type="money",
        label="Bad debts",
        description="Schedule B, line 15 deductible bad debts.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_36",
    type="money",
    mode="user_entry",
)
def schedule_b_deductible_interest_expense_entry(context):
    ev_form = embedded("16 Deductible interest expense not claimed elsewhere on return")
    val = fact(
        context,
        "deductible_interest_expense",
        type="money",
        label="Deductible interest expense not claimed elsewhere on return",
        description="Schedule B, line 16 deductible trade or business interest expense not claimed elsewhere on Form 568.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_37",
    type="money",
    mode="copied",
)
def schedule_b_depreciation_and_amortization(context):
    ev_form = embedded(
        "17 a Depreciation and amortization. Attach form FTB 3885L $ __________________"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Transfer the\ntotal from form FTB 3885L, line 6, to Form 568, Side 4, line 17a, or federal Form\n8825, as appropriate (use California amounts).",
    )
    val = semantic_value(context, "total_depreciation_and_amortization", type="money")
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_38",
    type="money",
    mode="user_entry",
)
def schedule_b_depreciation_reported_elsewhere_entry(context):
    ev_form = embedded("b Less depreciation reported on Schedule A and elsewhere on return")
    val = fact(
        context,
        "depreciation_reported_on_schedule_a_and_elsewhere",
        type="money",
        label="Depreciation reported on Schedule A and elsewhere on return",
        description="Schedule B, line 17b depreciation reported on Schedule A and elsewhere on Form 568.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_39",
    type="money",
    mode="calculated",
    provides="depreciation_balance",
)
def schedule_b_depreciation_balance(context):
    ev_17a = embedded(
        "17 a Depreciation and amortization. Attach form FTB 3885L $ __________________"
    )
    ev_17b = embedded("b Less depreciation reported on Schedule A and elsewhere on return")
    ev_17c = embedded("c Balance \u2022")
    line_17a = field(
        context, "ca.source_documents.2025_568.page_4.field_37", type="money", blank="zero"
    )
    line_17b = field(
        context, "ca.source_documents.2025_568.page_4.field_38", type="money", blank="zero"
    )
    return value(line_17a - line_17b, evidence=[ev_17a, ev_17b, ev_17c])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_40",
    type="money",
    mode="user_entry",
)
def schedule_b_depletion_entry(context):
    ev_form = embedded("18 Depletion. Do not deduct oil and gas depletion")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity deductions on line 13 through line 21.",
    )
    val = fact(
        context,
        "depletion",
        type="money",
        label="Depletion (do not deduct oil and gas depletion)",
        description="Schedule B, line 18 trade or business depletion deduction, excluding oil and gas depletion.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_41",
    type="money",
    mode="user_entry",
)
def schedule_b_retirement_plans_etc_entry(context):
    ev_form = embedded("19 Retirement plans, etc")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity deductions on line 13 through line 21.",
    )
    val = fact(
        context,
        "retirement_plans_etc",
        type="money",
        label="Retirement plans, etc.",
        description="Schedule B, line 19 trade or business deduction for retirement plans, etc.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_42",
    type="money",
    mode="user_entry",
)
def schedule_b_employee_benefit_programs_entry(context):
    ev_form = embedded("20 Employee benefit programs")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Follow the instructions for federal Form 1065 and include only trade or business\nactivity deductions on line 13 through line 21.",
    )
    val = fact(
        context,
        "employee_benefit_programs",
        type="money",
        label="Employee benefit programs",
        description="Schedule B, line 20 trade or business deduction for employee benefit programs.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_43",
    type="money",
    mode="user_entry",
)
def schedule_b_other_deductions_entry(context):
    ev_form = embedded("21 Other deductions. Attach schedule")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Line 21 (Other Deductions) includes\nrepairs, rents and taxes.",
    )
    val = fact(
        context,
        "other_deductions",
        type="money",
        label="Other deductions",
        description="Schedule B, line 21 other trade or business deductions, including repairs, rents, and taxes.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_b_other_deductions_schedule",
            type="text",
            label="Schedule of other deductions",
            evidence=[ev_form],
            repeatable=True,
        )
        require(
            context,
            "schedule_b_other_deductions_schedule",
            evidence=[ev_form],
        )
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_44",
    type="money",
    mode="calculated",
    provides="total_deductions",
)
def schedule_b_total_deductions(context):
    ev_form = embedded("22 Total deductions. Add line 13 through line 21")
    line_13 = field(
        context, "ca.source_documents.2025_568.page_4.field_33", type="money", blank="zero"
    )
    line_14 = field(
        context, "ca.source_documents.2025_568.page_4.field_34", type="money", blank="zero"
    )
    line_15 = field(
        context, "ca.source_documents.2025_568.page_4.field_35", type="money", blank="zero"
    )
    line_16 = field(
        context, "ca.source_documents.2025_568.page_4.field_36", type="money", blank="zero"
    )
    line_17c = field(
        context, "ca.source_documents.2025_568.page_4.field_39", type="money", blank="zero"
    )
    line_18 = field(
        context, "ca.source_documents.2025_568.page_4.field_40", type="money", blank="zero"
    )
    line_19 = field(
        context, "ca.source_documents.2025_568.page_4.field_41", type="money", blank="zero"
    )
    line_20 = field(
        context, "ca.source_documents.2025_568.page_4.field_42", type="money", blank="zero"
    )
    line_21 = field(
        context, "ca.source_documents.2025_568.page_4.field_43", type="money", blank="zero"
    )
    total = (
        line_13
        + line_14
        + line_15
        + line_16
        + line_17c
        + line_18
        + line_19
        + line_20
        + line_21
    )
    return value(total, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_45",
    type="money",
    mode="calculated",
    provides="ordinary_income_or_loss_from_trade_or_business",
)
def schedule_b_ordinary_income_or_loss(context):
    ev_form = embedded(
        "23 Ordinary income (loss) from trade or business activities. Subtract line 22 from line 12"
    )
    line_12 = field(
        context, "ca.source_documents.2025_568.page_4.field_32", type="money", blank="zero"
    )
    line_22 = field(
        context, "ca.source_documents.2025_568.page_4.field_44", type="money", blank="zero"
    )
    return value(line_12 - line_22, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_46",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_1_name_entry(context):
    ev_col = embedded("(a)")
    ev_label = embedded("Member’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_1_name",
        type="text",
        label="Nonconsenting nonresident member 1 name",
        description="Name of the first nonconsenting nonresident member listed on Schedule T, column (a).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label, ev_instr])
    return value(val, evidence=[ev_col, ev_label, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_47",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_1_tin_entry(context):
    ev_col = embedded("(b)")
    ev_label_1 = embedded("SSN, ITIN,")
    ev_label_2 = embedded("or FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_1_tin",
        type="text",
        label="Nonconsenting nonresident member 1 SSN, ITIN, or FEIN",
        description="SSN, ITIN, or FEIN of the first nonconsenting nonresident member listed on Schedule T, column (b).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_48",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_1_distributive_share_entry(context):
    ev_col = embedded("(c)")
    ev_label_1 = embedded("Distributive")
    ev_label_2 = embedded("share of income")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Also, list the nonresident\nmembers’ distributive share of income.",
    )
    val = fact(
        context,
        "nonconsenting_member_1_distributive_share_of_income",
        type="money",
        label="Nonconsenting nonresident member 1 distributive share of income",
        description="California-source distributive share of income for the first nonconsenting nonresident member listed on Schedule T, column (c).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_49",
    type="rate",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_1_tax_rate_entry(context):
    ev_col = embedded("(d)")
    ev_label_1 = embedded("Tax")
    ev_label_2 = embedded("rate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "To compute the amount of tax that must be paid by the LLC on behalf of a\nnonconsenting nonresident member, multiply such member’s distributive share of\nincome by the following rates:\n\n8.84% if the member is a C corporation.\n12.3% if the member is an individual, partnership, LLC, estate, or trust.\n1.5% if the member is an S corporation.",
    )
    val = fact(
        context,
        "nonconsenting_member_1_tax_rate",
        type="rate",
        label="Nonconsenting nonresident member 1 tax rate",
        description="Applicable California tax rate for the first nonconsenting nonresident member listed on Schedule T, column (d): 8.84% for a C corporation, 12.3% for an individual, partnership, LLC, estate, or trust, or 1.5% for an S corporation.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_50",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_1_total_tax_due",
)
def schedule_t_nonconsenting_member_1_total_tax_due(context):
    ev_col = embedded("(e)")
    ev_label_1 = embedded("Member’s")
    ev_label_2 = embedded("total tax due")
    ev_label_3 = embedded("(see instructions)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Multiply column (c) by column (d) and put the result in column (e) for each\nnonconsenting nonresident member.",
    )
    ev_round = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0043",
        "Whole numbers should be shown on the return and accompanying schedules.",
    )
    col_c = field(context, "ca.source_documents.2025_568.page_4.field_48", type="money")
    col_d = field(context, "ca.source_documents.2025_568.page_4.field_49", type="rate")
    if col_c is None or col_d is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round])
    total_tax_due = round_dollars(max(dollars(0), col_c * col_d))
    return value(
        total_tax_due,
        evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_51",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_1_amount_withheld_entry(context):
    ev_col = embedded("(f)")
    ev_label_1 = embedded("Amount withheld by this")
    ev_label_2 = embedded("LLC on this member –")
    ev_label_3 = embedded("reported on Form 592-B")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Each member’s Nonconsenting Nonresident Members’ Tax may be reduced by the\namount of tax previously withheld under R&TC Section 18662 and paid by the LLC\non behalf of such member.",
    )
    val = fact(
        context,
        "nonconsenting_member_1_amount_withheld",
        type="money",
        label="Amount withheld by this LLC on nonconsenting member 1 (Form 592-B)",
        description="Tax previously withheld under R&TC Section 18662 and paid by this LLC on behalf of the first nonconsenting nonresident member, as reported on Form 592-B.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_52",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_1_net_tax_due",
)
def schedule_t_nonconsenting_member_1_net_tax_due(context):
    ev_col = embedded("(g)")
    ev_line_1 = embedded("Member’s")
    ev_line_2 = embedded("net tax due")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Reduce column (e) by the amount in column (f)\nand put the net amount in column (g) for each nonconsenting nonresident member.\n\nColumn (g) cannot be less than zero.",
    )
    col_e = field(context, "ca.source_documents.2025_568.page_4.field_50", type="money")
    col_f = field(
        context, "ca.source_documents.2025_568.page_4.field_51", type="money", blank="zero"
    )
    if col_e is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    net_tax = max(dollars(0), col_e - col_f)
    return value(net_tax, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_53",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_2_name_entry(context):
    ev_col = embedded("(a)")
    ev_label = embedded("Member’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_2_name",
        type="text",
        label="Nonconsenting nonresident member 2 name",
        description="Name of the second nonconsenting nonresident member listed on Schedule T, column (a).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label, ev_instr])
    return value(val, evidence=[ev_col, ev_label, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_54",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_2_tin_entry(context):
    ev_col = embedded("(b)")
    ev_line_1 = embedded("SSN, ITIN,")
    ev_line_2 = embedded("or FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_2_tin",
        type="text",
        label="Nonconsenting nonresident member 2 SSN, ITIN, or FEIN",
        description="SSN, ITIN, or FEIN of the second nonconsenting nonresident member listed on Schedule T, column (b).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_55",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_2_distributive_share_of_income_entry(context):
    ev_col = embedded("(c)")
    ev_line_1 = embedded("Distributive")
    ev_line_2 = embedded("share of income")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Also, list the nonresident\nmembers’ distributive share of income.",
    )
    val = fact(
        context,
        "nonconsenting_member_2_distributive_share_of_income",
        type="money",
        label="Nonconsenting nonresident member 2 distributive share of income",
        description="Distributive share of California income for the second nonconsenting nonresident member on Schedule T, column (c).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_56",
    type="rate",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_2_tax_rate_entry(context):
    ev_col = embedded("(d)")
    ev_line_1 = embedded("Tax")
    ev_line_2 = embedded("rate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "To compute the amount of tax that must be paid by the LLC on behalf of a\nnonconsenting nonresident member, multiply such member’s distributive share of\nincome by the following rates:\n\n8.84% if the member is a C corporation.\n12.3% if the member is an individual, partnership, LLC, estate, or trust.\n1.5% if the member is an S corporation.",
    )
    val = fact(
        context,
        "nonconsenting_member_2_tax_rate",
        type="rate",
        label="Nonconsenting nonresident member 2 tax rate",
        description="Applicable tax rate on Schedule T, column (d) for the second nonconsenting nonresident member (8.84% for C corporations, 12.3% for individuals, partnerships, LLCs, estates, or trusts, and 1.5% for S corporations).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_57",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_2_total_tax_due",
)
def schedule_t_nonconsenting_member_2_total_tax_due(context):
    ev_col = embedded("(e)")
    ev_label_1 = embedded("Member’s")
    ev_label_2 = embedded("total tax due")
    ev_label_3 = embedded("(see instructions)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Multiply column (c) by column (d) and put the result in column (e) for each\nnonconsenting nonresident member.",
    )
    ev_round = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0043",
        "Whole numbers should be shown on the return and accompanying schedules.",
    )
    col_c = field(context, "ca.source_documents.2025_568.page_4.field_55", type="money")
    col_d = field(context, "ca.source_documents.2025_568.page_4.field_56", type="rate")
    if col_c is None or col_d is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round])
    total_tax_due = round_dollars(max(dollars(0), col_c * col_d))
    return value(
        total_tax_due,
        evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_58",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_2_amount_withheld_entry(context):
    ev_col = embedded("(f)")
    ev_label_1 = embedded("Amount withheld by this")
    ev_label_2 = embedded("LLC on this member –")
    ev_label_3 = embedded("reported on Form 592-B")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Each member’s Nonconsenting Nonresident Members’ Tax may be reduced by the\namount of tax previously withheld under R&TC Section 18662 and paid by the LLC\non behalf of such member.",
    )
    val = fact(
        context,
        "nonconsenting_member_2_amount_withheld",
        type="money",
        label="Amount withheld by this LLC on nonconsenting member 2 (Form 592-B)",
        description="Tax previously withheld under R&TC Section 18662 and paid by this LLC on behalf of the second nonconsenting nonresident member, as reported on Form 592-B.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_59",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_2_net_tax_due",
)
def schedule_t_nonconsenting_member_2_net_tax_due(context):
    ev_col = embedded("(g)")
    ev_line_1 = embedded("Member’s")
    ev_line_2 = embedded("net tax due")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Reduce column (e) by the amount in column (f)\nand put the net amount in column (g) for each nonconsenting nonresident member.\n\nColumn (g) cannot be less than zero.",
    )
    col_e = field(context, "ca.source_documents.2025_568.page_4.field_57", type="money")
    col_f = field(
        context, "ca.source_documents.2025_568.page_4.field_58", type="money", blank="zero"
    )
    if col_e is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    net_tax = max(dollars(0), col_e - col_f)
    return value(net_tax, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_60",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_3_name_entry(context):
    ev_col = embedded("(a)")
    ev_label = embedded("Member’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_3_name",
        type="text",
        label="Nonconsenting nonresident member 3 name",
        description="Name of the third nonconsenting nonresident member listed on Schedule T, column (a).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label, ev_instr])
    return value(val, evidence=[ev_col, ev_label, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_61",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_3_tin_entry(context):
    ev_col = embedded("(b)")
    ev_line_1 = embedded("SSN, ITIN,")
    ev_line_2 = embedded("or FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_3_tin",
        type="text",
        label="Nonconsenting nonresident member 3 SSN, ITIN, or FEIN",
        description="SSN, ITIN, or FEIN of the third nonconsenting nonresident member listed on Schedule T, column (b).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_62",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_3_distributive_share_of_income_entry(context):
    ev_col = embedded("(c)")
    ev_line_1 = embedded("Distributive")
    ev_line_2 = embedded("share of income")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Also, list the nonresident\nmembers’ distributive share of income.",
    )
    val = fact(
        context,
        "nonconsenting_member_3_distributive_share_of_income",
        type="money",
        label="Nonconsenting nonresident member 3 distributive share of income",
        description="Distributive share of California income for the third nonconsenting nonresident member on Schedule T, column (c).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_63",
    type="rate",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_3_tax_rate_entry(context):
    ev_col = embedded("(d)")
    ev_line_1 = embedded("Tax")
    ev_line_2 = embedded("rate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "To compute the amount of tax that must be paid by the LLC on behalf of a\nnonconsenting nonresident member, multiply such member’s distributive share of\nincome by the following rates:\n\n8.84% if the member is a C corporation.\n12.3% if the member is an individual, partnership, LLC, estate, or trust.\n1.5% if the member is an S corporation.",
    )
    val = fact(
        context,
        "nonconsenting_member_3_tax_rate",
        type="rate",
        label="Nonconsenting nonresident member 3 tax rate",
        description="Applicable tax rate on Schedule T, column (d) for the third nonconsenting nonresident member (8.84% for C corporations, 12.3% for individuals, partnerships, LLCs, estates, or trusts, and 1.5% for S corporations).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_64",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_3_total_tax_due",
)
def schedule_t_nonconsenting_member_3_total_tax_due(context):
    ev_col = embedded("(e)")
    ev_label_1 = embedded("Member’s")
    ev_label_2 = embedded("total tax due")
    ev_label_3 = embedded("(see instructions)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Multiply column (c) by column (d) and put the result in column (e) for each\nnonconsenting nonresident member.",
    )
    ev_round = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0043",
        "Whole numbers should be shown on the return and accompanying schedules.",
    )
    col_c = field(context, "ca.source_documents.2025_568.page_4.field_62", type="money")
    col_d = field(context, "ca.source_documents.2025_568.page_4.field_63", type="rate")
    if col_c is None or col_d is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round])
    total_tax_due = round_dollars(max(dollars(0), col_c * col_d))
    return value(
        total_tax_due,
        evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_65",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_3_amount_withheld_entry(context):
    ev_col = embedded("(f)")
    ev_label_1 = embedded("Amount withheld by this")
    ev_label_2 = embedded("LLC on this member –")
    ev_label_3 = embedded("reported on Form 592-B")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Each member’s Nonconsenting Nonresident Members’ Tax may be reduced by the\namount of tax previously withheld under R&TC Section 18662 and paid by the LLC\non behalf of such member.",
    )
    val = fact(
        context,
        "nonconsenting_member_3_amount_withheld",
        type="money",
        label="Amount withheld by this LLC on nonconsenting member 3 (Form 592-B)",
        description="Tax previously withheld under R&TC Section 18662 and paid by this LLC on behalf of the third nonconsenting nonresident member, as reported on Form 592-B.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])
    return value(val, evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_66",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_3_net_tax_due",
)
def schedule_t_nonconsenting_member_3_net_tax_due(context):
    ev_col = embedded("(g)")
    ev_line_1 = embedded("Member’s")
    ev_line_2 = embedded("net tax due")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Reduce column (e) by the amount in column (f)\nand put the net amount in column (g) for each nonconsenting nonresident member.\n\nColumn (g) cannot be less than zero.",
    )
    col_e = field(context, "ca.source_documents.2025_568.page_4.field_64", type="money")
    col_f = field(
        context, "ca.source_documents.2025_568.page_4.field_65", type="money", blank="zero"
    )
    if col_e is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    net_tax = max(dollars(0), col_e - col_f)
    return value(net_tax, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_67",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_4_name_entry(context):
    ev_col = embedded("(a)")
    ev_label = embedded("Member’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_4_name",
        type="text",
        label="Nonconsenting nonresident member 4 name",
        description="Name of the fourth nonconsenting nonresident member listed on Schedule T, column (a).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label, ev_instr])
    return value(val, evidence=[ev_col, ev_label, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_68",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_4_tin_entry(context):
    ev_col = embedded("(b)")
    ev_line_1 = embedded("SSN, ITIN,")
    ev_line_2 = embedded("or FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_4_tin",
        type="text",
        label="Nonconsenting nonresident member 4 SSN, ITIN, or FEIN",
        description="SSN, ITIN, or FEIN of the fourth nonconsenting nonresident member listed on Schedule T, column (b).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_69",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_4_distributive_share_of_income_entry(context):
    ev_col = embedded("(c)")
    ev_line_1 = embedded("Distributive")
    ev_line_2 = embedded("share of income")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Also, list the nonresident\nmembers’ distributive share of income.",
    )
    val = fact(
        context,
        "nonconsenting_member_4_distributive_share_of_income",
        type="money",
        label="Nonconsenting nonresident member 4 distributive share of income",
        description="Distributive share of California income for the fourth nonconsenting nonresident member on Schedule T, column (c).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_70",
    type="rate",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_4_tax_rate_entry(context):
    ev_col = embedded("(d)")
    ev_line_1 = embedded("Tax")
    ev_line_2 = embedded("rate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "To compute the amount of tax that must be paid by the LLC on behalf of a\nnonconsenting nonresident member, multiply such member’s distributive share of\nincome by the following rates:\n\n8.84% if the member is a C corporation.\n12.3% if the member is an individual, partnership, LLC, estate, or trust.\n1.5% if the member is an S corporation.",
    )
    val = fact(
        context,
        "nonconsenting_member_4_tax_rate",
        type="rate",
        label="Nonconsenting nonresident member 4 tax rate",
        description="Applicable tax rate on Schedule T, column (d) for the fourth nonconsenting nonresident member (8.84% for C corporations, 12.3% for individuals, partnerships, LLCs, estates, or trusts, and 1.5% for S corporations).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_71",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_4_total_tax_due",
)
def schedule_t_nonconsenting_member_4_total_tax_due(context):
    ev_col = embedded("(e)")
    ev_label_1 = embedded("Member’s")
    ev_label_2 = embedded("total tax due")
    ev_label_3 = embedded("(see instructions)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Multiply column (c) by column (d) and put the result in column (e) for each\nnonconsenting nonresident member.",
    )
    ev_round = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0043",
        "Whole numbers should be shown on the return and accompanying schedules.",
    )
    col_c = field(context, "ca.source_documents.2025_568.page_4.field_69", type="money")
    col_d = field(context, "ca.source_documents.2025_568.page_4.field_70", type="rate")
    if col_c is None or col_d is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round])
    total_tax_due = round_dollars(max(dollars(0), col_c * col_d))
    return value(
        total_tax_due,
        evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_72",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_4_amount_withheld_entry(context):
    ev_col = embedded("(f)")
    ev_line_1 = embedded("Amount withheld by this")
    ev_line_2 = embedded("LLC on this member –")
    ev_line_3 = embedded("reported on Form 592-B")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Each member’s Nonconsenting Nonresident Members’ Tax may be reduced by the\namount of tax previously withheld under R&TC Section 18662 and paid by the LLC\non behalf of such member.",
    )
    val = fact(
        context,
        "nonconsenting_member_4_amount_withheld",
        type="money",
        label="Nonconsenting nonresident member 4 amount withheld (Form 592-B)",
        description="Amount of California tax previously withheld under R&TC Section 18662 and paid by this LLC on behalf of the fourth nonconsenting nonresident member, reported on Form 592-B.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_line_3, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_line_3, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_73",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_4_net_tax_due",
)
def schedule_t_nonconsenting_member_4_net_tax_due(context):
    ev_col = embedded("(g)")
    ev_line_1 = embedded("Member’s")
    ev_line_2 = embedded("net tax due")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Reduce column (e) by the amount in column (f)\nand put the net amount in column (g) for each nonconsenting nonresident member.\n\nColumn (g) cannot be less than zero.",
    )
    col_e = field(context, "ca.source_documents.2025_568.page_4.field_71", type="money")
    col_f = field(
        context, "ca.source_documents.2025_568.page_4.field_72", type="money", blank="zero"
    )
    if col_e is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    net_tax = max(dollars(0), col_e - col_f)
    return value(net_tax, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_74",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_5_name_entry(context):
    ev_col = embedded("(a)")
    ev_label = embedded("Member’s name")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_5_name",
        type="text",
        label="Nonconsenting nonresident member 5 name",
        description="Name of the fifth nonconsenting nonresident member listed on Schedule T, column (a).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_label, ev_instr])
    return value(val, evidence=[ev_col, ev_label, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_75",
    type="text",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_5_tin_entry(context):
    ev_col = embedded("(b)")
    ev_line_1 = embedded("SSN, ITIN,")
    ev_line_2 = embedded("or FEIN")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "List the names and identiﬁcation numbers of all nonresident\nmembers who have not signed a form FTB 3832 or a nonresident single member\nwho has not signed the SMLLC Information and Consent on Side 3 of Form 568, and\nhave not consented to be subject to California tax.",
    )
    val = fact(
        context,
        "nonconsenting_member_5_tin",
        type="text",
        label="Nonconsenting nonresident member 5 SSN, ITIN, or FEIN",
        description="SSN, ITIN, or FEIN of the fifth nonconsenting nonresident member listed on Schedule T, column (b).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_76",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_5_distributive_share_of_income_entry(context):
    ev_col = embedded("(c)")
    ev_line_1 = embedded("Distributive")
    ev_line_2 = embedded("share of income")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Also, list the nonresident\nmembers’ distributive share of income.",
    )
    val = fact(
        context,
        "nonconsenting_member_5_distributive_share_of_income",
        type="money",
        label="Nonconsenting nonresident member 5 distributive share of income",
        description="Distributive share of California income for the fifth nonconsenting nonresident member on Schedule T, column (c).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_4.field_77",
    type="rate",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_5_tax_rate_entry(context):
    ev_col = embedded("(d)")
    ev_line_1 = embedded("Tax")
    ev_line_2 = embedded("rate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "To compute the amount of tax that must be paid by the LLC on behalf of a\nnonconsenting nonresident member, multiply such member’s distributive share of\nincome by the following rates:\n\n8.84% if the member is a C corporation.\n12.3% if the member is an individual, partnership, LLC, estate, or trust.\n1.5% if the member is an S corporation.",
    )
    val = fact(
        context,
        "nonconsenting_member_5_tax_rate",
        type="rate",
        label="Nonconsenting nonresident member 5 tax rate",
        description="Applicable tax rate on Schedule T, column (d) for the fifth nonconsenting nonresident member (8.84% for C corporations, 12.3% for individuals, partnerships, LLCs, estates, or trusts, and 1.5% for S corporations).",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_78",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_5_total_tax_due",
)
def schedule_t_nonconsenting_member_5_total_tax_due(context):
    ev_col = embedded("(e)")
    ev_label_1 = embedded("Member’s")
    ev_label_2 = embedded("total tax due")
    ev_label_3 = embedded("(see instructions)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Multiply column (c) by column (d) and put the result in column (e) for each\nnonconsenting nonresident member.",
    )
    ev_round = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0043",
        "Whole numbers should be shown on the return and accompanying schedules.",
    )
    col_c = field(context, "ca.source_documents.2025_568.page_4.field_76", type="money")
    col_d = field(context, "ca.source_documents.2025_568.page_4.field_77", type="rate")
    if col_c is None or col_d is None:
        return no_value(evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round])
    total_tax_due = round_dollars(max(dollars(0), col_c * col_d))
    return value(
        total_tax_due,
        evidence=[ev_col, ev_label_1, ev_label_2, ev_label_3, ev_instr, ev_round],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_79",
    type="money",
    mode="user_entry",
)
def schedule_t_nonconsenting_member_5_amount_withheld_entry(context):
    ev_col = embedded("(f)")
    ev_line_1 = embedded("Amount withheld by this")
    ev_line_2 = embedded("LLC on this member –")
    ev_line_3 = embedded("reported on Form 592-B")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Each member’s Nonconsenting Nonresident Members’ Tax may be reduced by the\namount of tax previously withheld under R&TC Section 18662 and paid by the LLC\non behalf of such member.",
    )
    val = fact(
        context,
        "nonconsenting_member_5_amount_withheld",
        type="money",
        label="Nonconsenting nonresident member 5 amount withheld (Form 592-B)",
        description="Amount of California tax previously withheld under R&TC Section 18662 and paid by this LLC on behalf of the fifth nonconsenting nonresident member, reported on Form 592-B.",
    )
    if val is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_line_3, ev_instr])
    return value(val, evidence=[ev_col, ev_line_1, ev_line_2, ev_line_3, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_80",
    type="money",
    mode="calculated",
    provides="nonconsenting_member_5_net_tax_due",
)
def schedule_t_nonconsenting_member_5_net_tax_due(context):
    ev_col = embedded("(g)")
    ev_line_1 = embedded("Member’s")
    ev_line_2 = embedded("net tax due")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0087",
        "Reduce column (e) by the amount in column (f)\nand put the net amount in column (g) for each nonconsenting nonresident member.\n\nColumn (g) cannot be less than zero.",
    )
    col_e = field(context, "ca.source_documents.2025_568.page_4.field_78", type="money")
    col_f = field(
        context, "ca.source_documents.2025_568.page_4.field_79", type="money", blank="zero"
    )
    if col_e is None:
        return no_value(evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])
    net_tax = max(dollars(0), col_e - col_f)
    return value(net_tax, evidence=[ev_col, ev_line_1, ev_line_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_4.field_81",
    type="money",
    mode="calculated",
    provides="schedule_t_total_tax_due",
)
def schedule_t_total_tax_due(context):
    ev_form = embedded(
        "Total the amount of tax due. Enter the total here and on Side 1, line 4. If less than zero enter -0-"
    )
    row_1 = field(
        context, "ca.source_documents.2025_568.page_4.field_52", type="money", blank="zero"
    )
    row_2 = field(
        context, "ca.source_documents.2025_568.page_4.field_59", type="money", blank="zero"
    )
    row_3 = field(
        context, "ca.source_documents.2025_568.page_4.field_66", type="money", blank="zero"
    )
    row_4 = field(
        context, "ca.source_documents.2025_568.page_4.field_73", type="money", blank="zero"
    )
    row_5 = field(
        context, "ca.source_documents.2025_568.page_4.field_80", type="money", blank="zero"
    )
    total = row_1 + row_2 + row_3 + row_4 + row_5
    return value(max(dollars(0), total), evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_1",
    type="money",
    mode="user_entry",
)
def schedule_k_ordinary_income_loss_federal_entry(context):
    ev_line = embedded("1 Ordinary income (loss) from trade or business activities")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "See the instructions for federal Form 1065, Speciﬁc Instructions Schedules K and\nK-1, and Schedule K-1 (568) Income (Loss), line 1 through line 11.",
    )
    val = fact(
        context,
        "schedule_k_ordinary_income_loss_federal",
        type="money",
        label="Ordinary income (loss) from trade or business activities (federal Form 1065, Schedule K, line 1)",
        description="Schedule K, line 1, column (b) ordinary income (loss) from trade or business activities from federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(val, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_2",
    type="money",
    mode="calculated",
    provides="schedule_k_ordinary_income_loss_california_adjustments",
)
def schedule_k_ordinary_income_loss_california_adjustments(context):
    ev_line = embedded("1 Ordinary income (loss) from trade or business activities")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_1c = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "An adjustment to increase the business income of a service LLC to reﬂect the\nguaranteed payment deduction adjustment required by Cal. Code Regs., tit. 18\nsection 17951-4(g) should be made here.",
    )

    sch_a_1 = field(context, "ca.source_documents.2025_568.page_4.field_1", type="money")
    sch_a_2 = field(context, "ca.source_documents.2025_568.page_4.field_2", type="money")
    sch_a_3 = field(context, "ca.source_documents.2025_568.page_4.field_3", type="money")
    sch_a_4 = field(context, "ca.source_documents.2025_568.page_4.field_4", type="money")
    sch_a_5 = field(context, "ca.source_documents.2025_568.page_4.field_5", type="money")
    sch_a_7 = field(context, "ca.source_documents.2025_568.page_4.field_7", type="money")
    sch_b_1a = field(context, "ca.source_documents.2025_568.page_4.field_19", type="money")
    sch_b_1b = field(context, "ca.source_documents.2025_568.page_4.field_20", type="money")
    sch_b_4 = field(context, "ca.source_documents.2025_568.page_4.field_24", type="money")
    sch_b_5 = field(context, "ca.source_documents.2025_568.page_4.field_25", type="money")
    sch_b_6 = field(context, "ca.source_documents.2025_568.page_4.field_26", type="money")
    sch_b_7 = field(context, "ca.source_documents.2025_568.page_4.field_27", type="money")
    sch_b_8 = field(context, "ca.source_documents.2025_568.page_4.field_28", type="money")
    sch_b_9 = field(context, "ca.source_documents.2025_568.page_4.field_29", type="money")
    sch_b_10 = field(context, "ca.source_documents.2025_568.page_4.field_30", type="money")
    sch_b_11 = field(context, "ca.source_documents.2025_568.page_4.field_31", type="money")
    sch_b_13 = field(context, "ca.source_documents.2025_568.page_4.field_33", type="money")
    sch_b_14 = field(context, "ca.source_documents.2025_568.page_4.field_34", type="money")
    sch_b_15 = field(context, "ca.source_documents.2025_568.page_4.field_35", type="money")
    sch_b_16 = field(context, "ca.source_documents.2025_568.page_4.field_36", type="money")
    sch_b_17a = field(context, "ca.source_documents.2025_568.page_4.field_37", type="money")
    sch_b_17b = field(context, "ca.source_documents.2025_568.page_4.field_38", type="money")
    sch_b_18 = field(context, "ca.source_documents.2025_568.page_4.field_40", type="money")
    sch_b_19 = field(context, "ca.source_documents.2025_568.page_4.field_41", type="money")
    sch_b_20 = field(context, "ca.source_documents.2025_568.page_4.field_42", type="money")
    sch_b_21 = field(context, "ca.source_documents.2025_568.page_4.field_43", type="money")

    has_schedule_b_entries = (
        sch_a_1 is not None
        or sch_a_2 is not None
        or sch_a_3 is not None
        or sch_a_4 is not None
        or sch_a_5 is not None
        or sch_a_7 is not None
        or sch_b_1a is not None
        or sch_b_1b is not None
        or sch_b_4 is not None
        or sch_b_5 is not None
        or sch_b_6 is not None
        or sch_b_7 is not None
        or sch_b_8 is not None
        or sch_b_9 is not None
        or sch_b_10 is not None
        or sch_b_11 is not None
        or sch_b_13 is not None
        or sch_b_14 is not None
        or sch_b_15 is not None
        or sch_b_16 is not None
        or sch_b_17a is not None
        or sch_b_17b is not None
        or sch_b_18 is not None
        or sch_b_19 is not None
        or sch_b_20 is not None
        or sch_b_21 is not None
    )

    if has_schedule_b_entries:
        schedule_b_line_23 = field(
            context, "ca.source_documents.2025_568.page_4.field_45", type="money", blank="zero"
        )
        gp_adj_fact = fact(
            context,
            "service_llc_guaranteed_payment_deduction_adjustment_17951_4g",
            type="money",
            label="Service LLC guaranteed payment deduction adjustment (Cal. Code Regs., tit. 18 section 17951-4(g))",
            description="Optional adjustment to increase the business income of a service LLC to reflect the guaranteed payment deduction adjustment required by Cal. Code Regs., tit. 18 section 17951-4(g). Leave blank or enter 0 if not applicable.",
        )
        gp_adjustment = gp_adj_fact if gp_adj_fact is not None else dollars(0)
        col_b = field(
            context, "ca.source_documents.2025_568.page_5.field_1", type="money", blank="zero"
        )
        ca_adjustment = (schedule_b_line_23 + gp_adjustment) - col_b
        return value(ca_adjustment, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_1c])

    manual_adjustment = fact(
        context,
        "schedule_k_ordinary_income_loss_california_adjustments_from_form_1065",
        type="money",
        label="California adjustments to ordinary income (loss) from federal Form 1065, Schedule K, line 1",
        description="California adjustments to ordinary income (loss) from trade or business activities from federal Form 1065, Schedule K, line 1 (including any service-LLC guaranteed payment deduction adjustment under Cal. Code Regs., tit. 18 section 17951-4(g)), when Schedule B (Form 568) is not completed.",
    )
    if manual_adjustment is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_1c])
    return value(manual_adjustment, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_1c])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_3",
    type="money",
    mode="calculated",
    provides="schedule_k_ordinary_income_loss_total_california_law",
)
def schedule_k_ordinary_income_loss_total_california_law(context):
    ev_line = embedded("1 Ordinary income (loss) from trade or business activities")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_1c = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "An adjustment to increase the business income of a service LLC to reﬂect the\nguaranteed payment deduction adjustment required by Cal. Code Regs., tit. 18\nsection 17951-4(g) should be made here.",
    )

    sch_a_1 = field(context, "ca.source_documents.2025_568.page_4.field_1", type="money")
    sch_a_2 = field(context, "ca.source_documents.2025_568.page_4.field_2", type="money")
    sch_a_3 = field(context, "ca.source_documents.2025_568.page_4.field_3", type="money")
    sch_a_4 = field(context, "ca.source_documents.2025_568.page_4.field_4", type="money")
    sch_a_5 = field(context, "ca.source_documents.2025_568.page_4.field_5", type="money")
    sch_a_7 = field(context, "ca.source_documents.2025_568.page_4.field_7", type="money")
    sch_b_1a = field(context, "ca.source_documents.2025_568.page_4.field_19", type="money")
    sch_b_1b = field(context, "ca.source_documents.2025_568.page_4.field_20", type="money")
    sch_b_4 = field(context, "ca.source_documents.2025_568.page_4.field_24", type="money")
    sch_b_5 = field(context, "ca.source_documents.2025_568.page_4.field_25", type="money")
    sch_b_6 = field(context, "ca.source_documents.2025_568.page_4.field_26", type="money")
    sch_b_7 = field(context, "ca.source_documents.2025_568.page_4.field_27", type="money")
    sch_b_8 = field(context, "ca.source_documents.2025_568.page_4.field_28", type="money")
    sch_b_9 = field(context, "ca.source_documents.2025_568.page_4.field_29", type="money")
    sch_b_10 = field(context, "ca.source_documents.2025_568.page_4.field_30", type="money")
    sch_b_11 = field(context, "ca.source_documents.2025_568.page_4.field_31", type="money")
    sch_b_13 = field(context, "ca.source_documents.2025_568.page_4.field_33", type="money")
    sch_b_14 = field(context, "ca.source_documents.2025_568.page_4.field_34", type="money")
    sch_b_15 = field(context, "ca.source_documents.2025_568.page_4.field_35", type="money")
    sch_b_16 = field(context, "ca.source_documents.2025_568.page_4.field_36", type="money")
    sch_b_17a = field(context, "ca.source_documents.2025_568.page_4.field_37", type="money")
    sch_b_17b = field(context, "ca.source_documents.2025_568.page_4.field_38", type="money")
    sch_b_18 = field(context, "ca.source_documents.2025_568.page_4.field_40", type="money")
    sch_b_19 = field(context, "ca.source_documents.2025_568.page_4.field_41", type="money")
    sch_b_20 = field(context, "ca.source_documents.2025_568.page_4.field_42", type="money")
    sch_b_21 = field(context, "ca.source_documents.2025_568.page_4.field_43", type="money")

    has_schedule_b_entries = (
        sch_a_1 is not None
        or sch_a_2 is not None
        or sch_a_3 is not None
        or sch_a_4 is not None
        or sch_a_5 is not None
        or sch_a_7 is not None
        or sch_b_1a is not None
        or sch_b_1b is not None
        or sch_b_4 is not None
        or sch_b_5 is not None
        or sch_b_6 is not None
        or sch_b_7 is not None
        or sch_b_8 is not None
        or sch_b_9 is not None
        or sch_b_10 is not None
        or sch_b_11 is not None
        or sch_b_13 is not None
        or sch_b_14 is not None
        or sch_b_15 is not None
        or sch_b_16 is not None
        or sch_b_17a is not None
        or sch_b_17b is not None
        or sch_b_18 is not None
        or sch_b_19 is not None
        or sch_b_20 is not None
        or sch_b_21 is not None
    )

    if has_schedule_b_entries:
        schedule_b_line_23 = field(
            context, "ca.source_documents.2025_568.page_4.field_45", type="money", blank="zero"
        )
        gp_adj_fact = fact(
            context,
            "service_llc_guaranteed_payment_deduction_adjustment_17951_4g",
            type="money",
            label="Service LLC guaranteed payment deduction adjustment (Cal. Code Regs., tit. 18 section 17951-4(g))",
            description="Optional adjustment to increase the business income of a service LLC to reflect the guaranteed payment deduction adjustment required by Cal. Code Regs., tit. 18 section 17951-4(g). Leave blank or enter 0 if not applicable.",
        )
        gp_adjustment = gp_adj_fact if gp_adj_fact is not None else dollars(0)
        return value(
            schedule_b_line_23 + gp_adjustment,
            evidence=[ev_line, ev_col, ev_instr_k, ev_instr_1c],
        )

    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_1", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_2", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col, ev_instr_k])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_4",
    type="money",
    mode="user_entry",
)
def schedule_k_net_rental_real_estate_income_loss_federal_entry(context):
    ev_line = embedded(
        "2 Net income (loss) from rental real estate activities. Attach federal Form 8825 2"
    )
    ev_col = embedded("(b)")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    val = fact(
        context,
        "schedule_k_net_rental_real_estate_income_loss_federal",
        type="money",
        label="Schedule K, line 2(b) net rental real estate income (loss) (federal Form 1065)",
        description="Net income (loss) from rental real estate activities reported on federal Form 1065, Schedule K, line 2.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_col_1, ev_col_2])
    if val != dollars(0):
        supporting(
            context,
            "federal_form_8825_attachment",
            type="text",
            label="Federal Form 8825 (Rental Real Estate Income and Expenses of a Partnership or an S Corporation)",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "federal_form_8825_attachment",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_5",
    type="money",
    mode="user_entry",
)
def schedule_k_net_rental_real_estate_income_loss_california_adjustments_entry(context):
    ev_line = embedded(
        "2 Net income (loss) from rental real estate activities. Attach federal Form 8825 2"
    )
    ev_col = embedded("(c)")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    val = fact(
        context,
        "schedule_k_net_rental_real_estate_income_loss_california_adjustments",
        type="money",
        label="Schedule K, line 2(c) net rental real estate income (loss) California adjustments",
        description="California adjustments to net income (loss) from rental real estate activities.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_col_1, ev_col_2])
    if val != dollars(0):
        supporting(
            context,
            "federal_form_8825_attachment",
            type="text",
            label="Federal Form 8825 (Rental Real Estate Income and Expenses of a Partnership or an S Corporation)",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "federal_form_8825_attachment",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_6",
    type="money",
    mode="calculated",
    provides="schedule_k_net_rental_real_estate_income_loss_total_california_law",
)
def schedule_k_net_rental_real_estate_income_loss_total_california_law(context):
    ev_line = embedded(
        "2 Net income (loss) from rental real estate activities. Attach federal Form 8825 2"
    )
    ev_col = embedded("(d)")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_4", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_5", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col, ev_col_1, ev_col_2])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_7",
    type="money",
    mode="user_entry",
)
def schedule_k_gross_income_loss_other_rental_activities_federal_entry(context):
    ev_line = embedded(
        "3 a Gross income (loss) from other rental activities . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_gross_income_loss_other_rental_activities_federal",
        type="money",
        label="Schedule K, line 3a(b) gross income (loss) from other rental activities (federal Form 1065)",
        description="Gross income (loss) from other rental activities reported on federal Form 1065, Schedule K, line 3a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_8",
    type="money",
    mode="user_entry",
)
def schedule_k_gross_income_loss_other_rental_activities_california_adjustments_entry(
    context,
):
    ev_line = embedded(
        "3 a Gross income (loss) from other rental activities . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_gross_income_loss_other_rental_activities_california_adjustments",
        type="money",
        label="Schedule K, line 3a(c) gross income (loss) from other rental activities California adjustments",
        description="California adjustments to gross income (loss) from other rental activities.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_9",
    type="money",
    mode="calculated",
    provides="schedule_k_gross_income_loss_other_rental_activities_total_california_law",
)
def schedule_k_gross_income_loss_other_rental_activities_total_california_law(context):
    ev_line = embedded(
        "3 a Gross income (loss) from other rental activities . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_7", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_8", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_10",
    type="money",
    mode="user_entry",
)
def schedule_k_expenses_other_rental_activities_federal_entry(context):
    ev_line = embedded(
        "b Less expenses. Attach schedule . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_expenses_other_rental_activities_federal",
        type="money",
        label="Schedule K, line 3b(b) expenses from other rental activities (federal Form 1065)",
        description="Expenses from other rental activities reported on federal Form 1065, Schedule K, line 3b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_rental_activities_expenses_schedule",
            type="text",
            label="Schedule of expenses from other rental activities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_rental_activities_expenses_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_11",
    type="money",
    mode="user_entry",
)
def schedule_k_expenses_other_rental_activities_california_adjustments_entry(context):
    ev_line = embedded(
        "b Less expenses. Attach schedule . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_expenses_other_rental_activities_california_adjustments",
        type="money",
        label="Schedule K, line 3b(c) expenses from other rental activities California adjustments",
        description="California adjustments to expenses from other rental activities.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_rental_activities_expenses_schedule",
            type="text",
            label="Schedule of expenses from other rental activities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_rental_activities_expenses_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_12",
    type="money",
    mode="calculated",
    provides="schedule_k_expenses_other_rental_activities_total_california_law",
)
def schedule_k_expenses_other_rental_activities_total_california_law(context):
    ev_line = embedded(
        "b Less expenses. Attach schedule . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_10", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_11", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_13",
    type="money",
    mode="calculated",
    provides="schedule_k_net_income_loss_other_rental_activities_federal",
)
def schedule_k_net_income_loss_other_rental_activities_federal(context):
    ev_line = embedded("Subtract line 3b from line 3a")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    line_3a = field(
        context, "ca.source_documents.2025_568.page_5.field_7", type="money", blank="zero"
    )
    line_3b = field(
        context, "ca.source_documents.2025_568.page_5.field_10", type="money", blank="zero"
    )
    return value(line_3a - line_3b, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_14",
    type="money",
    mode="calculated",
    provides="schedule_k_net_income_loss_other_rental_activities_california_adjustments",
)
def schedule_k_net_income_loss_other_rental_activities_california_adjustments(context):
    ev_line = embedded("Subtract line 3b from line 3a")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    line_3a = field(
        context, "ca.source_documents.2025_568.page_5.field_8", type="money", blank="zero"
    )
    line_3b = field(
        context, "ca.source_documents.2025_568.page_5.field_11", type="money", blank="zero"
    )
    return value(line_3a - line_3b, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_15",
    type="money",
    mode="calculated",
    provides="schedule_k_net_income_loss_other_rental_activities_total_california_law",
)
def schedule_k_net_income_loss_other_rental_activities_total_california_law(context):
    ev_line_1 = embedded(
        "c Net income (loss) from other rental activities. Subtract line 3b"
    )
    ev_line_2 = embedded(
        "from line 3a . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    line_3a = field(
        context, "ca.source_documents.2025_568.page_5.field_9", type="money", blank="zero"
    )
    line_3b = field(
        context, "ca.source_documents.2025_568.page_5.field_12", type="money", blank="zero"
    )
    return value(line_3a - line_3b, evidence=[ev_line_1, ev_line_2, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_16",
    type="money",
    mode="user_entry",
)
def schedule_k_guaranteed_payments_services_federal_entry(context):
    ev_line = embedded("4 Guaranteed payments a Services")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    val = fact(
        context,
        "schedule_k_guaranteed_payments_services_federal",
        type="money",
        label="Schedule K, line 4a(b) guaranteed payments for services (federal Form 1065)",
        description="Guaranteed payments for services reported on federal Form 1065, Schedule K, line 4a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_17",
    type="money",
    mode="user_entry",
)
def schedule_k_guaranteed_payments_services_california_adjustments_entry(context):
    ev_line = embedded("4 Guaranteed payments a Services")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    val = fact(
        context,
        "schedule_k_guaranteed_payments_services_california_adjustments",
        type="money",
        label="Schedule K, line 4a(c) guaranteed payments for services California adjustments",
        description="California adjustments to guaranteed payments for services on Schedule K, line 4a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_18",
    type="money",
    mode="calculated",
    provides="schedule_k_guaranteed_payments_services_total_california_law",
)
def schedule_k_guaranteed_payments_services_total_california_law(context):
    ev_line = embedded("4 Guaranteed payments a Services")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_16", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_17", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_19",
    type="money",
    mode="user_entry",
)
def schedule_k_guaranteed_payments_capital_federal_entry(context):
    ev_line = embedded("b Capital")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    val = fact(
        context,
        "schedule_k_guaranteed_payments_capital_federal",
        type="money",
        label="Schedule K, line 4b(b) guaranteed payments for capital (federal Form 1065)",
        description="Guaranteed payments for capital reported on federal Form 1065, Schedule K, line 4b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_20",
    type="money",
    mode="user_entry",
)
def schedule_k_guaranteed_payments_capital_california_adjustments_entry(context):
    ev_line = embedded("b Capital")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    val = fact(
        context,
        "schedule_k_guaranteed_payments_capital_california_adjustments",
        type="money",
        label="Schedule K, line 4b(c) guaranteed payments for capital California adjustments",
        description="California adjustments to guaranteed payments for capital on Schedule K, line 4b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_21",
    type="money",
    mode="calculated",
    provides="schedule_k_guaranteed_payments_capital_total_california_law",
)
def schedule_k_guaranteed_payments_capital_total_california_law(context):
    ev_line = embedded("b Capital")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_19", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_20", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_22",
    type="money",
    mode="calculated",
    provides="schedule_k_guaranteed_payments_total_federal",
)
def schedule_k_guaranteed_payments_total_federal(context):
    ev_group = embedded("Guaranteed payments")
    ev_line = embedded("c Total")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    line_4a = field(
        context, "ca.source_documents.2025_568.page_5.field_16", type="money", blank="zero"
    )
    line_4b = field(
        context, "ca.source_documents.2025_568.page_5.field_19", type="money", blank="zero"
    )
    return value(line_4a + line_4b, evidence=[ev_group, ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_23",
    type="money",
    mode="calculated",
    provides="schedule_k_guaranteed_payments_total_california_adjustments",
)
def schedule_k_guaranteed_payments_total_california_adjustments(context):
    ev_group = embedded("Guaranteed payments")
    ev_line = embedded("c Total")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    line_4a = field(
        context, "ca.source_documents.2025_568.page_5.field_17", type="money", blank="zero"
    )
    line_4b = field(
        context, "ca.source_documents.2025_568.page_5.field_20", type="money", blank="zero"
    )
    return value(line_4a + line_4b, evidence=[ev_group, ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_24",
    type="money",
    mode="calculated",
    provides="schedule_k_guaranteed_payments_total_california_law",
)
def schedule_k_guaranteed_payments_total_california_law(context):
    ev_group = embedded("Guaranteed payments")
    ev_line = embedded("c Total")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    line_4a = field(
        context, "ca.source_documents.2025_568.page_5.field_18", type="money", blank="zero"
    )
    line_4b = field(
        context, "ca.source_documents.2025_568.page_5.field_21", type="money", blank="zero"
    )
    return value(line_4a + line_4b, evidence=[ev_group, ev_line, ev_col_1, ev_col_2])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_25",
    type="money",
    mode="user_entry",
)
def schedule_k_interest_income_federal_entry(context):
    ev_line = embedded("5 Interest income")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_interest_income_federal",
        type="money",
        label="Schedule K, line 5(b) interest income (federal Form 1065)",
        description="Interest income reported on federal Form 1065, Schedule K, line 5.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_26",
    type="money",
    mode="user_entry",
)
def schedule_k_interest_income_california_adjustments_entry(context):
    ev_line = embedded("5 Interest income")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_interest_income_california_adjustments",
        type="money",
        label="Schedule K, line 5(c) interest income California adjustments",
        description="California adjustments to interest income on Schedule K, line 5.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_27",
    type="money",
    mode="calculated",
    provides="schedule_k_interest_income_total_california_law",
)
def schedule_k_interest_income_total_california_law(context):
    ev_line = embedded("5 Interest income")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_25", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_26", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_28",
    type="money",
    mode="user_entry",
)
def schedule_k_dividends_federal_entry(context):
    ev_line = embedded("6 Dividends")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_dividends_federal",
        type="money",
        label="Schedule K, line 6(b) dividends (federal Form 1065)",
        description="Dividends reported on federal Form 1065, Schedule K, line 6.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_29",
    type="money",
    mode="user_entry",
)
def schedule_k_dividends_california_adjustments_entry(context):
    ev_line = embedded("6 Dividends")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_dividends_california_adjustments",
        type="money",
        label="Schedule K, line 6(c) dividends California adjustments",
        description="California adjustments to dividends on Schedule K, line 6.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_30",
    type="money",
    mode="calculated",
    provides="schedule_k_dividends_total_california_law",
)
def schedule_k_dividends_total_california_law(context):
    ev_line = embedded("6 Dividends")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_28", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_29", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_31",
    type="money",
    mode="user_entry",
)
def schedule_k_royalties_federal_entry(context):
    ev_line = embedded("7 Royalties")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_royalties_federal",
        type="money",
        label="Schedule K, line 7(b) royalties (federal Form 1065)",
        description="Royalties reported on federal Form 1065, Schedule K, line 7.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_32",
    type="money",
    mode="user_entry",
)
def schedule_k_royalties_california_adjustments_entry(context):
    ev_line = embedded("7 Royalties")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_royalties_california_adjustments",
        type="money",
        label="Schedule K, line 7(c) royalties California adjustments",
        description="California adjustments to royalties on Schedule K, line 7.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_33",
    type="money",
    mode="calculated",
    provides="schedule_k_royalties_total_california_law",
)
def schedule_k_royalties_total_california_law(context):
    ev_line = embedded("7 Royalties")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_31", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_32", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_34",
    type="money",
    mode="user_entry",
)
def schedule_k_net_short_term_capital_gain_loss_federal_entry(context):
    ev_line = embedded("8 Net short-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_net_short_term_capital_gain_loss_federal",
        type="money",
        label="Schedule K, line 8(b) net short-term capital gain (loss) (federal Form 1065)",
        description="Net short-term capital gain (loss) reported on federal Form 1065, Schedule K, line 8.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_35",
    type="money",
    mode="calculated",
    provides="schedule_k_net_short_term_capital_gain_loss_california_adjustments",
)
def schedule_k_net_short_term_capital_gain_loss_california_adjustments(context):
    ev_line = embedded("8 Net short-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ca_total = semantic_value(context, "net_short_term_capital_gain_loss", type="money")
    if ca_total is not None:
        col_b = field(
            context, "ca.source_documents.2025_568.page_5.field_34", type="money", blank="zero"
        )
        return value(ca_total - col_b, evidence=[ev_line, ev_col])
    adj = fact(
        context,
        "schedule_k_line_8_california_adjustment_from_schedule_d_568",
        type="money",
        label="Schedule K, line 8(c) net short-term capital gain (loss) California adjustment (from Schedule D (568) and federal Form 1065, Schedule K)",
        description="California adjustment to net short-term capital gain (loss), representing the difference between California Schedule D (568), line 4 and federal Form 1065, Schedule K, line 8, when Schedule D (568) is not completed in this package.",
    )
    if adj is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(adj, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_36",
    type="money",
    mode="calculated",
    provides="schedule_k_net_short_term_capital_gain_loss_total_california_law",
)
def schedule_k_net_short_term_capital_gain_loss_total_california_law(context):
    ev_line = embedded("8 Net short-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ca_total = semantic_value(context, "net_short_term_capital_gain_loss", type="money")
    if ca_total is not None:
        return value(ca_total, evidence=[ev_line, ev_col])
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_34", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_35", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_37",
    type="money",
    mode="user_entry",
)
def schedule_k_net_long_term_capital_gain_loss_federal_entry(context):
    ev_line = embedded("9 Net long-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_net_long_term_capital_gain_loss_federal",
        type="money",
        label="Schedule K, line 9(b) net long-term capital gain (loss) (federal Form 1065)",
        description="Net long-term capital gain (loss) reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_38",
    type="money",
    mode="calculated",
    provides="schedule_k_net_long_term_capital_gain_loss_california_adjustments",
)
def schedule_k_net_long_term_capital_gain_loss_california_adjustments(context):
    ev_line = embedded("9 Net long-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ca_total = semantic_value(context, "net_long_term_capital_gain_loss", type="money")
    if ca_total is not None:
        col_b = field(
            context, "ca.source_documents.2025_568.page_5.field_37", type="money", blank="zero"
        )
        return value(ca_total - col_b, evidence=[ev_line, ev_col])
    adj = fact(
        context,
        "schedule_k_line_9_california_adjustment_from_schedule_d_568",
        type="money",
        label="Schedule K, line 9(c) net long-term capital gain (loss) California adjustment (from Schedule D (568) and federal Form 1065, Schedule K)",
        description="California adjustment to net long-term capital gain (loss), representing the difference between California Schedule D (568), line 9 and federal Form 1065, Schedule K, when Schedule D (568) is not completed in this package.",
    )
    if adj is None:
        return no_value(evidence=[ev_line, ev_col])
    return value(adj, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_39",
    type="money",
    mode="calculated",
    provides="schedule_k_net_long_term_capital_gain_loss_total_california_law",
)
def schedule_k_net_long_term_capital_gain_loss_total_california_law(context):
    ev_line = embedded("9 Net long-term capital gain (loss). Attach Schedule D (568)")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ca_total = semantic_value(context, "net_long_term_capital_gain_loss", type="money")
    if ca_total is not None:
        return value(ca_total, evidence=[ev_line, ev_col])
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_37", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_38", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_40",
    type="money",
    mode="user_entry",
)
def schedule_k_total_gain_irc_section_1231_federal_entry(context):
    ev_line = embedded(
        "10 a Total gain under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported. For example, the\npartnership is required to report a $100 IRC Section 1231 gain item and a <$60> IRC\nSection 1231 loss item. The $100 IRC Section 1231 gain item must be reported on\nline 10a and the <$60> IRC Section 1231 loss item must be reported as a negative\nnumber on line 10b.",
    )
    val = fact(
        context,
        "schedule_k_total_gain_irc_section_1231_federal",
        type="money",
        label="Schedule K, line 10a(b) total gain under IRC Section 1231 (federal Form 1065)",
        description="Total gain under IRC Section 1231 (other than due to casualty or theft) reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(val, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_41",
    type="money",
    mode="calculated",
    provides="schedule_k_total_gain_irc_section_1231_california_adjustments",
)
def schedule_k_total_gain_irc_section_1231_california_adjustments(context):
    ev_line = embedded(
        "10 a Total gain under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_10 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Enter on lines 10a and 10b the amounts shown on Schedule D-1, line 7. Do not\ninclude specially allocated ordinary gains and losses, or net gains (losses) from\ninvoluntary conversions due to casualties or thefts on this line. Instead, report them\non line 11b or 11c, along with a schedule and explanation.",
    )
    d1_line_7 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    col_b_10a = field(
        context, "ca.source_documents.2025_568.page_5.field_40", type="money", blank="zero"
    )
    if d1_line_7 is not None:
        r1 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_3", type="money", blank="zero")
        l4 = semantic_value(context, "schedule_d1.irc_section_1231_gain_installment_sales", type="money", blank="zero")
        l6 = semantic_value(context, "gain_from_line_35_other_than_casualty_and_theft", type="money", blank="zero")
        l3_casualty_raw = fact(context, "gain_from_federal_form_4684_line_39", type="money", label="Gain from federal Form 4684, line 39 (casualty or theft)")
        l3_casualty = l3_casualty_raw if l3_casualty_raw is not None else dollars(0)
        l5_likekind_raw = fact(context, "irc_section_1231_gain_or_loss_like_kind_exchanges", type="money", label="IRC Section 1231 gain or (loss) from like-kind exchanges (federal Form 8824)")
        l5_likekind = l5_likekind_raw if l5_likekind_raw is not None else dollars(0)
        l6_pos = l6 if l6 > dollars(0) else dollars(0)
        residual = d1_line_7 - (r1 + r2 + r3 + l3_casualty + l4 + l5_likekind + l6_pos)
        ca_10a = dollars(0)
        for comp in (r1, r2, r3, l4, l5_likekind, l6_pos, residual):
            if comp > dollars(0):
                ca_10a = ca_10a + comp
        if ca_10a == dollars(0) and col_b_10a == dollars(0):
            return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
        return value(
            ca_10a - col_b_10a,
            evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10],
        )
    adj = fact(
        context,
        "schedule_k_line_10a_california_adjustment_from_schedule_d1",
        type="money",
        label="Schedule K, line 10a(c) IRC Section 1231 gain California adjustment (from Schedule D-1 and federal Form 1065, Schedule K)",
        description="California adjustment to total IRC Section 1231 gain (other than due to casualty or theft), representing the difference between California Schedule D-1, line 7 and federal Form 1065, Schedule K, when Schedule D-1 is not completed in this package or when separate gross Section 1231 gains and losses are reported.",
    )
    if adj is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
    return value(adj, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_42",
    type="money",
    mode="calculated",
    provides="schedule_k_total_gain_irc_section_1231_total_california_law",
)
def schedule_k_total_gain_irc_section_1231_total_california_law(context):
    ev_line = embedded(
        "10 a Total gain under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_10 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Enter on lines 10a and 10b the amounts shown on Schedule D-1, line 7. Do not\ninclude specially allocated ordinary gains and losses, or net gains (losses) from\ninvoluntary conversions due to casualties or thefts on this line. Instead, report them\non line 11b or 11c, along with a schedule and explanation.",
    )
    d1_line_7 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    col_b_10a = field(
        context, "ca.source_documents.2025_568.page_5.field_40", type="money", blank="zero"
    )
    if d1_line_7 is not None:
        r1 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_3", type="money", blank="zero")
        l4 = semantic_value(context, "schedule_d1.irc_section_1231_gain_installment_sales", type="money", blank="zero")
        l6 = semantic_value(context, "gain_from_line_35_other_than_casualty_and_theft", type="money", blank="zero")
        l3_casualty_raw = fact(context, "gain_from_federal_form_4684_line_39", type="money", label="Gain from federal Form 4684, line 39 (casualty or theft)")
        l3_casualty = l3_casualty_raw if l3_casualty_raw is not None else dollars(0)
        l5_likekind_raw = fact(context, "irc_section_1231_gain_or_loss_like_kind_exchanges", type="money", label="IRC Section 1231 gain or (loss) from like-kind exchanges (federal Form 8824)")
        l5_likekind = l5_likekind_raw if l5_likekind_raw is not None else dollars(0)
        l6_pos = l6 if l6 > dollars(0) else dollars(0)
        residual = d1_line_7 - (r1 + r2 + r3 + l3_casualty + l4 + l5_likekind + l6_pos)
        ca_10a = dollars(0)
        for comp in (r1, r2, r3, l4, l5_likekind, l6_pos, residual):
            if comp > dollars(0):
                ca_10a = ca_10a + comp
        if ca_10a == dollars(0) and col_b_10a == dollars(0):
            return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
        return value(ca_10a, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_41", type="money", blank="zero"
    )
    return value(col_b_10a + col_c, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_43",
    type="money",
    mode="user_entry",
)
def schedule_k_total_loss_irc_section_1231_federal_entry(context):
    ev_line = embedded(
        "b Total loss under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported. For example, the\npartnership is required to report a $100 IRC Section 1231 gain item and a <$60> IRC\nSection 1231 loss item. The $100 IRC Section 1231 gain item must be reported on\nline 10a and the <$60> IRC Section 1231 loss item must be reported as a negative\nnumber on line 10b.",
    )
    val = fact(
        context,
        "schedule_k_total_loss_irc_section_1231_federal",
        type="money",
        label="Schedule K, line 10b(b) total loss under IRC Section 1231 (federal Form 1065; enter as a negative number)",
        description="Total loss under IRC Section 1231 (other than due to casualty or theft) reported on federal Form 1065, Schedule K. Report losses as negative numbers.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    if val == dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_col, ev_instr])
    return value(-abs(val), evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_44",
    type="money",
    mode="calculated",
    provides="schedule_k_total_loss_irc_section_1231_california_adjustments",
)
def schedule_k_total_loss_irc_section_1231_california_adjustments(context):
    ev_line = embedded(
        "b Total loss under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_10 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Enter on lines 10a and 10b the amounts shown on Schedule D-1, line 7. Do not\ninclude specially allocated ordinary gains and losses, or net gains (losses) from\ninvoluntary conversions due to casualties or thefts on this line. Instead, report them\non line 11b or 11c, along with a schedule and explanation.",
    )
    d1_line_7 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    col_b_10b = field(
        context, "ca.source_documents.2025_568.page_5.field_43", type="money", blank="zero"
    )
    if d1_line_7 is not None:
        r1 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_3", type="money", blank="zero")
        l4 = semantic_value(context, "schedule_d1.irc_section_1231_gain_installment_sales", type="money", blank="zero")
        l6 = semantic_value(context, "gain_from_line_35_other_than_casualty_and_theft", type="money", blank="zero")
        l3_casualty_raw = fact(context, "gain_from_federal_form_4684_line_39", type="money", label="Gain from federal Form 4684, line 39 (casualty or theft)")
        l3_casualty = l3_casualty_raw if l3_casualty_raw is not None else dollars(0)
        l5_likekind_raw = fact(context, "irc_section_1231_gain_or_loss_like_kind_exchanges", type="money", label="IRC Section 1231 gain or (loss) from like-kind exchanges (federal Form 8824)")
        l5_likekind = l5_likekind_raw if l5_likekind_raw is not None else dollars(0)
        l6_pos = l6 if l6 > dollars(0) else dollars(0)
        residual = d1_line_7 - (r1 + r2 + r3 + l3_casualty + l4 + l5_likekind + l6_pos)
        ca_10b = dollars(0)
        for comp in (r1, r2, r3, l4, l5_likekind, l6_pos, residual):
            if comp < dollars(0):
                ca_10b = ca_10b + comp
        if ca_10b == dollars(0) and col_b_10b == dollars(0):
            return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
        return value(
            ca_10b - col_b_10b,
            evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10],
        )
    adj = fact(
        context,
        "schedule_k_line_10b_california_adjustment_from_schedule_d1",
        type="money",
        label="Schedule K, line 10b(c) IRC Section 1231 loss California adjustment (from Schedule D-1 and federal Form 1065, Schedule K)",
        description="California adjustment to total IRC Section 1231 loss (other than due to casualty or theft), representing the difference between California Schedule D-1, line 7 and federal Form 1065, Schedule K, when Schedule D-1 is not completed in this package or when separate gross Section 1231 gains and losses are reported.",
    )
    if adj is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
    return value(adj, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_45",
    type="money",
    mode="calculated",
    provides="schedule_k_total_loss_irc_section_1231_total_california_law",
)
def schedule_k_total_loss_irc_section_1231_total_california_law(context):
    ev_line = embedded(
        "b Total loss under IRC Section 1231 (other than due to casualty or theft) ."
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    ev_instr_10 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Enter on lines 10a and 10b the amounts shown on Schedule D-1, line 7. Do not\ninclude specially allocated ordinary gains and losses, or net gains (losses) from\ninvoluntary conversions due to casualties or thefts on this line. Instead, report them\non line 11b or 11c, along with a schedule and explanation.",
    )
    d1_line_7 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    col_b_10b = field(
        context, "ca.source_documents.2025_568.page_5.field_43", type="money", blank="zero"
    )
    if d1_line_7 is not None:
        r1 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_1", type="money", blank="zero")
        r2 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_2", type="money", blank="zero")
        r3 = semantic_value(context, "trade_or_business_property_gain_or_loss_row_3", type="money", blank="zero")
        l4 = semantic_value(context, "schedule_d1.irc_section_1231_gain_installment_sales", type="money", blank="zero")
        l6 = semantic_value(context, "gain_from_line_35_other_than_casualty_and_theft", type="money", blank="zero")
        l3_casualty_raw = fact(context, "gain_from_federal_form_4684_line_39", type="money", label="Gain from federal Form 4684, line 39 (casualty or theft)")
        l3_casualty = l3_casualty_raw if l3_casualty_raw is not None else dollars(0)
        l5_likekind_raw = fact(context, "irc_section_1231_gain_or_loss_like_kind_exchanges", type="money", label="IRC Section 1231 gain or (loss) from like-kind exchanges (federal Form 8824)")
        l5_likekind = l5_likekind_raw if l5_likekind_raw is not None else dollars(0)
        l6_pos = l6 if l6 > dollars(0) else dollars(0)
        residual = d1_line_7 - (r1 + r2 + r3 + l3_casualty + l4 + l5_likekind + l6_pos)
        ca_10b = dollars(0)
        for comp in (r1, r2, r3, l4, l5_likekind, l6_pos, residual):
            if comp < dollars(0):
                ca_10b = ca_10b + comp
        if ca_10b == dollars(0) and col_b_10b == dollars(0):
            return no_value(evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
        return value(ca_10b, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_44", type="money", blank="zero"
    )
    return value(col_b_10b + col_c, evidence=[ev_line, ev_col, ev_instr_k, ev_instr_10])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_46",
    type="money",
    mode="user_entry",
)
def schedule_k_other_portfolio_income_loss_federal_entry(context):
    ev_line = embedded("11 a Other portfolio income (loss). Attach schedule")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    val = fact(
        context,
        "schedule_k_other_portfolio_income_loss_federal",
        type="money",
        label="Schedule K, line 11a(b) other portfolio income (loss) (federal Form 1065)",
        description="Other portfolio income (loss) reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_portfolio_income_loss_schedule",
            type="text",
            label="Schedule of other portfolio income (loss)",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_portfolio_income_loss_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_47",
    type="money",
    mode="user_entry",
)
def schedule_k_other_portfolio_income_loss_california_adjustments_entry(context):
    ev_line = embedded("11 a Other portfolio income (loss). Attach schedule")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    val = fact(
        context,
        "schedule_k_other_portfolio_income_loss_california_adjustments",
        type="money",
        label="Schedule K, line 11a(c) other portfolio income (loss) California adjustments",
        description="California adjustments to other portfolio income (loss) on Schedule K, line 11a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_portfolio_income_loss_schedule",
            type="text",
            label="Schedule of other portfolio income (loss)",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_portfolio_income_loss_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_48",
    type="money",
    mode="calculated",
    provides="schedule_k_other_portfolio_income_loss_total_california_law",
)
def schedule_k_other_portfolio_income_loss_total_california_law(context):
    ev_line = embedded("11 a Other portfolio income (loss). Attach schedule")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_46", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_47", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_49",
    type="money",
    mode="user_entry",
)
def schedule_k_total_other_income_federal_entry(context):
    ev_line = embedded("b Total other income. Attach schedule")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported.",
    )
    val = fact(
        context,
        "schedule_k_total_other_income_federal",
        type="money",
        label="Schedule K, line 11b(b) total other income (federal Form 1065)",
        description="Total other income (not net of losses) reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_total_other_income_schedule",
            type="text",
            label="Schedule of total other income",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_total_other_income_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_50",
    type="money",
    mode="user_entry",
)
def schedule_k_total_other_income_california_adjustments_entry(context):
    ev_line = embedded("b Total other income. Attach schedule")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported.",
    )
    val = fact(
        context,
        "schedule_k_total_other_income_california_adjustments",
        type="money",
        label="Schedule K, line 11b(c) total other income California adjustments",
        description="California adjustments to total other income on Schedule K, line 11b (including California exclusions and nonconformity adjustments).",
    )
    cas_4684 = fact(
        context,
        "gain_from_federal_form_4684_line_39",
        type="money",
        label="Gain from federal Form 4684, line 39 (casualty or theft)",
    )
    fed_11b = field(context, "ca.source_documents.2025_568.page_5.field_49", type="money")
    cas_4684_pos = (
        cas_4684
        if (
            cas_4684 is not None
            and cas_4684 > dollars(0)
            and (fed_11b is None or fed_11b == dollars(0))
        )
        else dollars(0)
    )
    if val is None and cas_4684_pos == dollars(0):
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    total_11bc = (val if val is not None else dollars(0)) + cas_4684_pos
    if total_11bc != dollars(0):
        supporting(
            context,
            "schedule_k_total_other_income_schedule",
            type="text",
            label="Schedule of total other income",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_total_other_income_schedule",
            evidence=[ev_line],
        )
    return value(total_11bc, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_51",
    type="money",
    mode="calculated",
    provides="schedule_k_total_other_income_total_california_law",
)
def schedule_k_total_other_income_total_california_law(context):
    ev_line = embedded("b Total other income. Attach schedule")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_49", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_50", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_52",
    type="money",
    mode="user_entry",
)
def schedule_k_total_other_loss_federal_entry(context):
    ev_line = embedded("c Total other loss. Attach schedule")
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported. For example, the\npartnership is required to report a $100 IRC Section 1231 gain item and a <$60> IRC\nSection 1231 loss item. The $100 IRC Section 1231 gain item must be reported on\nline 10a and the <$60> IRC Section 1231 loss item must be reported as a negative\nnumber on line 10b.",
    )
    val = fact(
        context,
        "schedule_k_total_other_loss_federal",
        type="money",
        label="Schedule K, line 11c(b) total other loss (federal Form 1065; enter as a negative number)",
        description="Total other loss (not net of income) reported on federal Form 1065, Schedule K. Report losses as negative numbers.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    if val == dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_col, ev_instr])
    supporting(
        context,
        "schedule_k_total_other_loss_schedule",
        type="text",
        label="Schedule of total other loss",
        evidence=[ev_line],
        repeatable=True,
    )
    require(
        context,
        "schedule_k_total_other_loss_schedule",
        evidence=[ev_line],
    )
    return value(-abs(val), evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_53",
    type="money",
    mode="user_entry",
)
def schedule_k_total_other_loss_california_adjustments_entry(context):
    ev_line = embedded("c Total other loss. Attach schedule")
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported.",
    )
    val = fact(
        context,
        "schedule_k_total_other_loss_california_adjustments",
        type="money",
        label="Schedule K, line 11c(c) total other loss California adjustments",
        description="California adjustments to total other loss on Schedule K, line 11c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_total_other_loss_schedule",
            type="text",
            label="Schedule of total other loss",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_total_other_loss_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_54",
    type="money",
    mode="calculated",
    provides="schedule_k_total_other_loss_total_california_law",
)
def schedule_k_total_other_loss_total_california_law(context):
    ev_line = embedded("c Total other loss. Attach schedule")
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Form 568,\nSchedule K and Schedule K-1 lines 10a and 10b have been separated to report total\ngains and total losses, and lines 11b and 11c have been separated to report total\nother income and losses. Net amounts are no longer reported.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_52", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_53", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_55",
    type="money",
    mode="user_entry",
)
def schedule_k_section_179_expense_deduction_federal_entry(context):
    ev_line = embedded(
        "12 Expense deduction for recovery property (IRC Section 179). Attach schedule"
    )
    ev_col = embedded("(b)\nAmounts from\nfederal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "IRC Section 179 expense deductions are subject to different rules for California.\nSee instructions for form FTB 3885L.",
    )
    val = fact(
        context,
        "schedule_k_section_179_expense_deduction_federal",
        type="money",
        label="Schedule K, line 12(b) IRC Section 179 expense deduction (federal Form 1065)",
        description="Expense deduction for recovery property under IRC Section 179 reported on federal Form 1065, Schedule K, line 12.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_section_179_expense_deduction_schedule",
            type="text",
            label="Schedule of IRC Section 179 expense deduction for recovery property",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_section_179_expense_deduction_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_56",
    type="money",
    mode="calculated",
    provides="schedule_k_section_179_expense_deduction_california_adjustments",
)
def schedule_k_section_179_expense_deduction_california_adjustments(context):
    ev_line = embedded(
        "12 Expense deduction for recovery property (IRC Section 179). Attach schedule"
    )
    ev_col = embedded("(c)\nCalifornia\nadjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "IRC Section 179 expense deductions are subject to different rules for California.\nSee instructions for form FTB 3885L.",
    )
    ca_total = semantic_value(context, "section_179_expense_deduction", type="money")
    if ca_total is not None:
        col_b = field(
            context, "ca.source_documents.2025_568.page_5.field_55", type="money", blank="zero"
        )
        return value(ca_total - col_b, evidence=[ev_line, ev_col, ev_instr])
    adj = fact(
        context,
        "schedule_k_line_12_california_adjustment_from_form_ftb_3885l",
        type="money",
        label="Schedule K, line 12(c) IRC Section 179 expense deduction California adjustment (from form FTB 3885L and federal Form 1065, Schedule K)",
        description="California adjustment to the IRC Section 179 expense deduction, representing the difference between form FTB 3885L, line 7 and federal Form 1065, Schedule K, line 12, when form FTB 3885L is not completed in this package.",
    )
    if adj is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(adj, evidence=[ev_line, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_57",
    type="money",
    mode="calculated",
    provides="schedule_k_section_179_expense_deduction_total_california_law",
)
def schedule_k_section_179_expense_deduction_total_california_law(context):
    ev_line = embedded(
        "12 Expense deduction for recovery property (IRC Section 179). Attach schedule"
    )
    ev_col = embedded("(d)\nTotal amounts using\n\nCalifornia law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "IRC Section 179 expense deductions are subject to different rules for California.\nSee instructions for form FTB 3885L.",
    )
    ca_total = semantic_value(context, "section_179_expense_deduction", type="money")
    if ca_total is not None:
        total = ca_total
    else:
        col_b = field(
            context, "ca.source_documents.2025_568.page_5.field_55", type="money", blank="zero"
        )
        col_c = field(
            context, "ca.source_documents.2025_568.page_5.field_56", type="money", blank="zero"
        )
        total = col_b + col_c
    if total != dollars(0):
        supporting(
            context,
            "schedule_k_section_179_expense_deduction_schedule",
            type="text",
            label="Schedule of IRC Section 179 expense deduction for recovery property",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_section_179_expense_deduction_schedule",
            evidence=[ev_line],
        )
    return value(total, evidence=[ev_line, ev_col, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_58",
    type="money",
    mode="user_entry",
)
def schedule_k_cash_contributions_federal_entry(context):
    ev_line = embedded("13 a Cash contributions")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Attach an itemized list to both schedules that show the amount subject to the 50\npercent, 30 percent, and 20 percent limitations.",
    )
    val = fact(
        context,
        "schedule_k_cash_contributions_federal",
        type="money",
        label="Schedule K, line 13a(b) charitable cash contributions (federal Form 1065)",
        description="Total charitable cash contributions made by the LLC during the taxable year as reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            type="text",
            label="Itemized list of charitable contributions showing amounts subject to the 50%, 30%, and 20% limitations",
            evidence=[ev_attach],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            evidence=[ev_attach],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_59",
    type="money",
    mode="user_entry",
)
def schedule_k_cash_contributions_california_adjustments_entry(context):
    ev_line = embedded("13 a Cash contributions")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Attach an itemized list to both schedules that show the amount subject to the 50\npercent, 30 percent, and 20 percent limitations.",
    )
    val = fact(
        context,
        "schedule_k_cash_contributions_california_adjustments",
        type="money",
        label="Schedule K, line 13a(c) charitable cash contributions California adjustments",
        description="California adjustments to charitable cash contributions on Schedule K, line 13a (excluding amounts taken into account for the College Access Tax credit).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            type="text",
            label="Itemized list of charitable contributions showing amounts subject to the 50%, 30%, and 20% limitations",
            evidence=[ev_attach],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            evidence=[ev_attach],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_60",
    type="money",
    mode="calculated",
    provides="schedule_k_cash_contributions_total_california_law",
)
def schedule_k_cash_contributions_total_california_law(context):
    ev_line = embedded("13 a Cash contributions")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_58", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_59", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_61",
    type="money",
    mode="user_entry",
)
def schedule_k_noncash_contributions_federal_entry(context):
    ev_line = embedded("b Noncash contributions")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Attach an itemized list to both schedules that show the amount subject to the 50\npercent, 30 percent, and 20 percent limitations.",
    )
    val = fact(
        context,
        "schedule_k_noncash_contributions_federal",
        type="money",
        label="Schedule K, line 13b(b) charitable noncash contributions (federal Form 1065)",
        description="Total charitable noncash contributions made by the LLC during the taxable year as reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            type="text",
            label="Itemized list of charitable contributions showing amounts subject to the 50%, 30%, and 20% limitations",
            evidence=[ev_attach],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            evidence=[ev_attach],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_62",
    type="money",
    mode="user_entry",
)
def schedule_k_noncash_contributions_california_adjustments_entry(context):
    ev_line = embedded("b Noncash contributions")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Attach an itemized list to both schedules that show the amount subject to the 50\npercent, 30 percent, and 20 percent limitations.",
    )
    val = fact(
        context,
        "schedule_k_noncash_contributions_california_adjustments",
        type="money",
        label="Schedule K, line 13b(c) charitable noncash contributions California adjustments",
        description="California adjustments to charitable noncash contributions on Schedule K, line 13b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            type="text",
            label="Itemized list of charitable contributions showing amounts subject to the 50%, 30%, and 20% limitations",
            evidence=[ev_attach],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_charitable_contributions_itemized_list",
            evidence=[ev_attach],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_63",
    type="money",
    mode="calculated",
    provides="schedule_k_noncash_contributions_total_california_law",
)
def schedule_k_noncash_contributions_total_california_law(context):
    ev_line = embedded("b Noncash contributions")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Enter on lines 13a and 13b the total amount of charitable cash contributions and\ncharitable noncash contributions made by the LLC during its taxable year on\nSchedule K (568) and each member’s distributive share on Schedule K-1 (568).",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_61", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_62", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_64",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_interest_expense_federal_entry(context):
    ev_line = embedded("c Investment interest expense")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "This line must be completed whether or not a member is subject to the investment\ninterest rules. Enter the interest paid or accrued to purchase or carry property held\nfor investment.",
    )
    val = fact(
        context,
        "schedule_k_investment_interest_expense_federal",
        type="money",
        label="Schedule K, line 13c(b) investment interest expense (federal Form 1065)",
        description="Interest paid or accrued to purchase or carry property held for investment as reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_65",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_interest_expense_california_adjustments_entry(context):
    ev_line = embedded("c Investment interest expense")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "This line must be completed whether or not a member is subject to the investment\ninterest rules. Enter the interest paid or accrued to purchase or carry property held\nfor investment.",
    )
    val = fact(
        context,
        "schedule_k_investment_interest_expense_california_adjustments",
        type="money",
        label="Schedule K, line 13c(c) investment interest expense California adjustments",
        description="California adjustments to investment interest expense on Schedule K, line 13c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_66",
    type="money",
    mode="calculated",
    provides="schedule_k_investment_interest_expense_total_california_law",
)
def schedule_k_investment_interest_expense_total_california_law(context):
    ev_line = embedded("c Investment interest expense")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "This line must be completed whether or not a member is subject to the investment\ninterest rules. Enter the interest paid or accrued to purchase or carry property held\nfor investment.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_64", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_65", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_67",
    type="money",
    mode="user_entry",
)
def schedule_k_section_59e_expenditures_federal_entry(context):
    ev_line = embedded(
        "d 1 Total expenditures to which IRC Section 59(e) election may apply"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    val = fact(
        context,
        "schedule_k_section_59e_expenditures_federal",
        type="money",
        label="Schedule K, line 13d1(b) IRC Section 59(e) expenditures (federal Form 1065)",
        description="Total expenditures to which an IRC Section 59(e) election may apply as reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_68",
    type="money",
    mode="user_entry",
)
def schedule_k_section_59e_expenditures_california_adjustments_entry(context):
    ev_line = embedded(
        "d 1 Total expenditures to which IRC Section 59(e) election may apply"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    val = fact(
        context,
        "schedule_k_section_59e_expenditures_california_adjustments",
        type="money",
        label="Schedule K, line 13d1(c) IRC Section 59(e) expenditures California adjustments",
        description="California adjustments to expenditures to which an IRC Section 59(e) election may apply on Schedule K, line 13d1.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_69",
    type="money",
    mode="calculated",
    provides="schedule_k_section_59e_expenditures_total_california_law",
)
def schedule_k_section_59e_expenditures_total_california_law(context):
    ev_line = embedded(
        "d 1 Total expenditures to which IRC Section 59(e) election may apply"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_67", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_68", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_70",
    type="text",
    mode="user_entry",
)
def schedule_k_section_59e_expenditures_type_entry(context):
    ev_line = embedded("2 Type of expenditures")
    ev_code = embedded("13d2")
    val = fact(
        context,
        "schedule_k_section_59e_expenditures_type",
        type="text",
        label="Schedule K, line 13d2 type of IRC Section 59(e) expenditures",
        description="Type of expenditures reported on Schedule K, line 13d1 to which an IRC Section 59(e) election may apply.",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_line, ev_code])
    return value(val, evidence=[ev_line, ev_code])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_71",
    type="money",
    mode="user_entry",
)
def schedule_k_deductions_related_to_portfolio_income_federal_entry(context):
    ev_line = embedded("e Deductions related to portfolio income")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Therefore, interest\n\nexpense allocable to portfolio income should be reported on line 13c of Schedule K\n(568) and Schedule K-1 (568) rather than line 13e of Schedule K (568) and\nSchedule K-1 (568).",
    )
    val = fact(
        context,
        "schedule_k_deductions_related_to_portfolio_income_federal",
        type="money",
        label="Schedule K, line 13e(b) deductions related to portfolio income (federal Form 1065)",
        description="Deductions related to portfolio income (other than interest expense reported on line 13c) as reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_72",
    type="money",
    mode="user_entry",
)
def schedule_k_deductions_related_to_portfolio_income_california_adjustments_entry(
    context,
):
    ev_line = embedded("e Deductions related to portfolio income")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Therefore, interest\n\nexpense allocable to portfolio income should be reported on line 13c of Schedule K\n(568) and Schedule K-1 (568) rather than line 13e of Schedule K (568) and\nSchedule K-1 (568).",
    )
    val = fact(
        context,
        "schedule_k_deductions_related_to_portfolio_income_california_adjustments",
        type="money",
        label="Schedule K, line 13e(c) deductions related to portfolio income California adjustments",
        description="California adjustments to deductions related to portfolio income on Schedule K, line 13e.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_73",
    type="money",
    mode="calculated",
    provides="schedule_k_deductions_related_to_portfolio_income_total_california_law",
)
def schedule_k_deductions_related_to_portfolio_income_total_california_law(context):
    ev_line = embedded("e Deductions related to portfolio income")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0110",
        "Therefore, interest\n\nexpense allocable to portfolio income should be reported on line 13c of Schedule K\n(568) and Schedule K-1 (568) rather than line 13e of Schedule K (568) and\nSchedule K-1 (568).",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_71", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_72", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_74",
    type="money",
    mode="user_entry",
)
def schedule_k_other_deductions_federal_entry(context):
    ev_line = embedded("f Other deductions. Attach schedule")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    val = fact(
        context,
        "schedule_k_other_deductions_federal",
        type="money",
        label="Schedule K, line 13f(b) other deductions (federal Form 1065)",
        description="Other deductions reported on federal Form 1065, Schedule K.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_deductions_schedule",
            type="text",
            label="Schedule of other deductions",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_deductions_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_75",
    type="money",
    mode="user_entry",
)
def schedule_k_other_deductions_california_adjustments_entry(context):
    ev_line = embedded("f Other deductions. Attach schedule")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    val = fact(
        context,
        "schedule_k_other_deductions_california_adjustments",
        type="money",
        label="Schedule K, line 13f(c) other deductions California adjustments",
        description="California adjustments to other deductions on Schedule K, line 13f.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_deductions_schedule",
            type="text",
            label="Schedule of other deductions",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_deductions_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_76",
    type="money",
    mode="calculated",
    provides="schedule_k_other_deductions_total_california_law",
)
def schedule_k_other_deductions_total_california_law(context):
    ev_line = embedded("f Other deductions. Attach schedule")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_74", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_75", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_77",
    type="money",
    mode="user_entry",
)
def schedule_k_withholding_on_llc_allocated_to_all_members_entry(context):
    ev_line = embedded("15 a Withholding on LLC allocated to all members")
    ev_code = embedded("15a")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "Add the total amounts on all member\u2019s Schedule K-1 (568).",
    )
    val = fact(
        context,
        "schedule_k_withholding_on_llc_allocated_to_all_members",
        type="money",
        label="Schedule K, line 15a withholding on LLC allocated to all members",
        description="Total withholding allocated to all members from all members' Schedules K-1 (568), line 15a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_78",
    type="money",
    mode="user_entry",
)
def schedule_k_low_income_housing_credit_entry(context):
    ev_line = embedded("b Low-income housing credit")
    ev_code = embedded("15b")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "A credit may be claimed by owners of residential rental projects providing low-\nincome housing (IRC Section 42).",
    )
    val = fact(
        context,
        "schedule_k_low_income_housing_credit",
        type="money",
        label="Schedule K, line 15b low-income housing credit",
        description="California low-income housing credit (IRC Section 42 / form FTB 3521) for residential rental projects.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_79",
    type="money",
    mode="user_entry",
)
def schedule_k_credits_other_than_line_15b_rental_real_estate_entry(context):
    ev_line_1 = embedded(
        "c Credits other than the credit shown on line 15b related to rental real"
    )
    ev_line_2 = embedded("estate activities. Attach schedule")
    ev_code = embedded("15c")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "Report any information that the members need to \ufb01gure credits related to a rental\nreal estate activity, other than the low-income housing credit.",
    )
    val = fact(
        context,
        "schedule_k_credits_other_than_line_15b_rental_real_estate",
        type="money",
        label="Schedule K, line 15c credits other than line 15b related to rental real estate activities",
        description="Total California credits (other than the low-income housing credit on line 15b) related to rental real estate activities.",
    )
    if val is None:
        return no_value(evidence=[ev_line_1, ev_line_2, ev_code, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_rental_real_estate_credits_schedule",
            type="text",
            label="Schedule of credits other than line 15b related to rental real estate activities",
            evidence=[ev_line_1, ev_line_2, ev_instr],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_rental_real_estate_credits_schedule",
            evidence=[ev_line_1, ev_line_2, ev_instr],
        )
    return value(val, evidence=[ev_line_1, ev_line_2, ev_code, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_80",
    type="money",
    mode="user_entry",
)
def schedule_k_credits_related_to_other_rental_activities_entry(context):
    ev_line = embedded("d Credits related to other rental activities. Attach schedule")
    ev_code = embedded("15d")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "Use this line to report information that the members need to \ufb01gure credits related\nto a rental activity.",
    )
    val = fact(
        context,
        "schedule_k_credits_related_to_other_rental_activities",
        type="money",
        label="Schedule K, line 15d credits related to other rental activities",
        description="Total California credits related to other rental activities.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_rental_activities_credits_schedule",
            type="text",
            label="Schedule of credits related to other rental activities",
            evidence=[ev_line, ev_instr],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_rental_activities_credits_schedule",
            evidence=[ev_line, ev_instr],
        )
    return value(val, evidence=[ev_line, ev_code, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_81",
    type="money",
    mode="informational",
)
def schedule_k_nonconsenting_nonresident_members_tax_paid_entry(context):
    ev_line = embedded("e Nonconsenting nonresident members\u2019 tax paid by LLC")
    ev_code = embedded("15e")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "This is not a distributive share item, it is only reported on the speci\ufb01c\nnonresident member\u2019s Schedule K-1.",
    )
    return no_value(evidence=[ev_line, ev_code, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_82",
    type="money",
    mode="user_entry",
)
def schedule_k_other_credits_entry(context):
    ev_line = embedded("f Other credits. Attach schedule")
    ev_code = embedded("15f")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0111",
        "Attach a schedule showing each member\u2019s allocable share of any credit or credit\ninformation that is related to a trade or business activity.",
    )
    val = fact(
        context,
        "schedule_k_other_credits",
        type="money",
        label="Schedule K, line 15f other credits",
        description="Total other California credits related to a trade or business activity (including allocable share of net income taxes paid to other states and other trade or business credits).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_credits_schedule",
            type="text",
            label="Schedule showing each member's allocable share of other credits",
            evidence=[ev_line, ev_instr],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_credits_schedule",
            evidence=[ev_line, ev_instr],
        )
    return value(val, evidence=[ev_line, ev_code, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_83",
    type="money",
    mode="user_entry",
)
def schedule_k_depreciation_adjustment_federal_entry(context):
    ev_line = embedded(
        "17 a Depreciation adjustment on property placed in service after 1986. . . . . . . 17a"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_depreciation_adjustment_federal",
        type="money",
        label="Schedule K, line 17a(b) AMT depreciation adjustment on property placed in service after 1986 (federal Form 1065)",
        description="Alternative minimum tax (AMT) depreciation adjustment on property placed in service after 1986 as reported on federal Form 1065, Schedule K, line 17a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_84",
    type="money",
    mode="user_entry",
)
def schedule_k_depreciation_adjustment_california_adjustments_entry(context):
    ev_line = embedded(
        "17 a Depreciation adjustment on property placed in service after 1986. . . . . . . 17a"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_depreciation_adjustment_california_adjustments",
        type="money",
        label="Schedule K, line 17a(c) AMT depreciation adjustment California adjustments",
        description="California adjustments to the AMT depreciation adjustment on property placed in service after 1986 on Schedule K, line 17a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_85",
    type="money",
    mode="calculated",
    provides="schedule_k_depreciation_adjustment_total_california_law",
)
def schedule_k_depreciation_adjustment_total_california_law(context):
    ev_line = embedded(
        "17 a Depreciation adjustment on property placed in service after 1986. . . . . . . 17a"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_83", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_84", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_86",
    type="money",
    mode="user_entry",
)
def schedule_k_adjusted_gain_loss_federal_entry(context):
    ev_line = embedded(
        "b Adjusted gain or loss . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17b"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_adjusted_gain_loss_federal",
        type="money",
        label="Schedule K, line 17b(b) AMT adjusted gain or loss (federal Form 1065)",
        description="Alternative minimum tax (AMT) adjusted gain or loss as reported on federal Form 1065, Schedule K, line 17b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_87",
    type="money",
    mode="user_entry",
)
def schedule_k_adjusted_gain_loss_california_adjustments_entry(context):
    ev_line = embedded(
        "b Adjusted gain or loss . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17b"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_adjusted_gain_loss_california_adjustments",
        type="money",
        label="Schedule K, line 17b(c) AMT adjusted gain or loss California adjustments",
        description="California adjustments to the AMT adjusted gain or loss on Schedule K, line 17b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_88",
    type="money",
    mode="calculated",
    provides="schedule_k_adjusted_gain_loss_total_california_law",
)
def schedule_k_adjusted_gain_loss_total_california_law(context):
    ev_line = embedded(
        "b Adjusted gain or loss . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17b"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_86", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_87", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_89",
    type="money",
    mode="user_entry",
)
def schedule_k_depletion_other_than_oil_gas_federal_entry(context):
    ev_line = embedded(
        "c Depletion (other than oil and gas) . . . . . . . . . . . . . . . . . . . . . . . . . . 17c"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_depletion_other_than_oil_gas_federal",
        type="money",
        label="Schedule K, line 17c(b) AMT depletion (other than oil and gas) (federal Form 1065)",
        description="Alternative minimum tax (AMT) depletion (other than oil and gas) as reported on federal Form 1065, Schedule K, line 17c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_90",
    type="money",
    mode="user_entry",
)
def schedule_k_depletion_other_than_oil_gas_california_adjustments_entry(context):
    ev_line = embedded(
        "c Depletion (other than oil and gas) . . . . . . . . . . . . . . . . . . . . . . . . . . 17c"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_depletion_other_than_oil_gas_california_adjustments",
        type="money",
        label="Schedule K, line 17c(c) AMT depletion (other than oil and gas) California adjustments",
        description="California adjustments to AMT depletion (other than oil and gas) on Schedule K, line 17c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_91",
    type="money",
    mode="calculated",
    provides="schedule_k_depletion_other_than_oil_gas_total_california_law",
)
def schedule_k_depletion_other_than_oil_gas_total_california_law(context):
    ev_line = embedded(
        "c Depletion (other than oil and gas) . . . . . . . . . . . . . . . . . . . . . . . . . . 17c"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_89", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_90", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_92",
    type="money",
    mode="user_entry",
)
def schedule_k_gross_income_oil_gas_geothermal_properties_federal_entry(context):
    ev_line = embedded(
        "d Gross income from oil, gas, and geothermal properties . . . . . . . . . . . . 17d"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_gross_income_oil_gas_geothermal_properties_federal",
        type="money",
        label="Schedule K, line 17d(b) gross income from oil, gas, and geothermal properties (federal Form 1065)",
        description="Gross income from oil, gas, and geothermal properties for AMT purposes as reported on federal Form 1065, Schedule K, line 17d.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_93",
    type="money",
    mode="user_entry",
)
def schedule_k_gross_income_oil_gas_geothermal_properties_california_adjustments_entry(
    context,
):
    ev_line = embedded(
        "d Gross income from oil, gas, and geothermal properties . . . . . . . . . . . . 17d"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_gross_income_oil_gas_geothermal_properties_california_adjustments",
        type="money",
        label="Schedule K, line 17d(c) gross income from oil, gas, and geothermal properties California adjustments",
        description="California adjustments to gross income from oil, gas, and geothermal properties on Schedule K, line 17d.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_94",
    type="money",
    mode="calculated",
    provides="schedule_k_gross_income_oil_gas_geothermal_properties_total_california_law",
)
def schedule_k_gross_income_oil_gas_geothermal_properties_total_california_law(context):
    ev_line = embedded(
        "d Gross income from oil, gas, and geothermal properties . . . . . . . . . . . . 17d"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_92", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_93", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_95",
    type="money",
    mode="user_entry",
)
def schedule_k_deductions_allocable_oil_gas_geothermal_properties_federal_entry(context):
    ev_line = embedded(
        "e Deductions allocable to oil, gas, and geothermal properties . . . . . . . . 17e"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_deductions_allocable_oil_gas_geothermal_properties_federal",
        type="money",
        label="Schedule K, line 17e(b) deductions allocable to oil, gas, and geothermal properties (federal Form 1065)",
        description="Deductions allocable to oil, gas, and geothermal properties for AMT purposes as reported on federal Form 1065, Schedule K, line 17e.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_96",
    type="money",
    mode="user_entry",
)
def schedule_k_deductions_allocable_oil_gas_geothermal_properties_california_adjustments_entry(
    context,
):
    ev_line = embedded(
        "e Deductions allocable to oil, gas, and geothermal properties . . . . . . . . 17e"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_deductions_allocable_oil_gas_geothermal_properties_california_adjustments",
        type="money",
        label="Schedule K, line 17e(c) deductions allocable to oil, gas, and geothermal properties California adjustments",
        description="California adjustments to deductions allocable to oil, gas, and geothermal properties on Schedule K, line 17e.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_97",
    type="money",
    mode="calculated",
    provides="schedule_k_deductions_allocable_oil_gas_geothermal_properties_total_california_law",
)
def schedule_k_deductions_allocable_oil_gas_geothermal_properties_total_california_law(
    context,
):
    ev_line = embedded(
        "e Deductions allocable to oil, gas, and geothermal properties . . . . . . . . 17e"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_95", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_96", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_98",
    type="money",
    mode="user_entry",
)
def schedule_k_other_amt_items_federal_entry(context):
    ev_line = embedded(
        "f Other alternative minimum tax items. Attach schedule . . . . . . . . . . . . 17f"
    )
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_other_amt_items_federal",
        type="money",
        label="Schedule K, line 17f(b) other alternative minimum tax items (federal Form 1065)",
        description="Other alternative minimum tax (AMT) items reported on federal Form 1065, Schedule K, line 17f.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_amt_items_schedule",
            type="text",
            label="Schedule of other alternative minimum tax items",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_amt_items_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_99",
    type="money",
    mode="user_entry",
)
def schedule_k_other_amt_items_california_adjustments_entry(context):
    ev_line = embedded(
        "f Other alternative minimum tax items. Attach schedule . . . . . . . . . . . . 17f"
    )
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    val = fact(
        context,
        "schedule_k_other_amt_items_california_adjustments",
        type="money",
        label="Schedule K, line 17f(c) other alternative minimum tax items California adjustments",
        description="California adjustments to other alternative minimum tax (AMT) items on Schedule K, line 17f.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    if val != dollars(0):
        supporting(
            context,
            "schedule_k_other_amt_items_schedule",
            type="text",
            label="Schedule of other alternative minimum tax items",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_k_other_amt_items_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_100",
    type="money",
    mode="calculated",
    provides="schedule_k_other_amt_items_total_california_law",
)
def schedule_k_other_amt_items_total_california_law(context):
    ev_line = embedded(
        "f Other alternative minimum tax items. Attach schedule . . . . . . . . . . . . 17f"
    )
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0112",
        "Enter each member\u2019s distributive share of income and deductions that are\nadjustments and tax preference items.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_98", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_99", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_101",
    type="money",
    mode="user_entry",
)
def schedule_k_tax_exempt_interest_income_federal_entry(context):
    ev_line = embedded("18 a Tax-exempt interest income")
    ev_code = embedded("18a")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_tax_exempt_interest_income_federal",
        type="money",
        label="Schedule K, line 18a(b) tax-exempt interest income (federal Form 1065)",
        description="Tax-exempt interest income reported on federal Form 1065, Schedule K, line 18a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_102",
    type="money",
    mode="user_entry",
)
def schedule_k_tax_exempt_interest_income_california_adjustments_entry(context):
    ev_line = embedded("18 a Tax-exempt interest income")
    ev_code = embedded("18a")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_tax_exempt_interest_income_california_adjustments",
        type="money",
        label="Schedule K, line 18a(c) tax-exempt interest income California adjustments",
        description="California adjustments to tax-exempt interest income on Schedule K, line 18a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_103",
    type="money",
    mode="calculated",
    provides="schedule_k_tax_exempt_interest_income_total_california_law",
)
def schedule_k_tax_exempt_interest_income_total_california_law(context):
    ev_line = embedded("18 a Tax-exempt interest income")
    ev_code = embedded("18a")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_101", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_102", type="money", blank="zero"
    )
    return value(
        col_b + col_c, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_104",
    type="money",
    mode="user_entry",
)
def schedule_k_other_tax_exempt_income_federal_entry(context):
    ev_line = embedded("b Other tax-exempt income")
    ev_code = embedded("18b")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_other_tax_exempt_income_federal",
        type="money",
        label="Schedule K, line 18b(b) other tax-exempt income (federal Form 1065)",
        description="Other tax-exempt income reported on federal Form 1065, Schedule K, line 18b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_105",
    type="money",
    mode="user_entry",
)
def schedule_k_other_tax_exempt_income_california_adjustments_entry(context):
    ev_line = embedded("b Other tax-exempt income")
    ev_code = embedded("18b")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_other_tax_exempt_income_california_adjustments",
        type="money",
        label="Schedule K, line 18b(c) other tax-exempt income California adjustments",
        description="California adjustments to other tax-exempt income on Schedule K, line 18b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_106",
    type="money",
    mode="calculated",
    provides="schedule_k_other_tax_exempt_income_total_california_law",
)
def schedule_k_other_tax_exempt_income_total_california_law(context):
    ev_line = embedded("b Other tax-exempt income")
    ev_code = embedded("18b")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_104", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_105", type="money", blank="zero"
    )
    return value(
        col_b + col_c, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_107",
    type="money",
    mode="user_entry",
)
def schedule_k_nondeductible_expenses_federal_entry(context):
    ev_line = embedded("c Nondeductible expenses")
    ev_code = embedded("18c")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_nondeductible_expenses_federal",
        type="money",
        label="Schedule K, line 18c(b) nondeductible expenses (federal Form 1065)",
        description="Nondeductible expenses reported on federal Form 1065, Schedule K, line 18c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_108",
    type="money",
    mode="user_entry",
)
def schedule_k_nondeductible_expenses_california_adjustments_entry(context):
    ev_line = embedded("c Nondeductible expenses")
    ev_code = embedded("18c")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    val = fact(
        context,
        "schedule_k_nondeductible_expenses_california_adjustments",
        type="money",
        label="Schedule K, line 18c(c) nondeductible expenses California adjustments",
        description="California adjustments to nondeductible expenses on Schedule K, line 18c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_109",
    type="money",
    mode="calculated",
    provides="schedule_k_nondeductible_expenses_total_california_law",
)
def schedule_k_nondeductible_expenses_total_california_law(context):
    ev_line = embedded("c Nondeductible expenses")
    ev_code = embedded("18c")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0113",
        "Enter on Schedule K (568), the amounts of tax-exempt interest income, other tax-\nexempt income, and nondeductible expenses from federal Schedule K (1065), lines\n18a, 18b, and 18c.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_107", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_108", type="money", blank="zero"
    )
    return value(
        col_b + col_c, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr]
    )

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_110",
    type="money",
    mode="user_entry",
)
def schedule_k_distributions_of_money_federal_entry(context):
    ev_line = embedded("19 a Distributions of money (cash and marketable securities)")
    ev_code = embedded("19a")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    val = fact(
        context,
        "schedule_k_distributions_of_money_federal",
        type="money",
        label="Schedule K, line 19a(b) distributions of money (cash and marketable securities) (federal Form 1065)",
        description="Distributions of cash and marketable securities reported on federal Form 1065, Schedule K, line 19a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_111",
    type="money",
    mode="user_entry",
)
def schedule_k_distributions_of_money_california_adjustments_entry(context):
    ev_line = embedded("19 a Distributions of money (cash and marketable securities)")
    ev_code = embedded("19a")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    val = fact(
        context,
        "schedule_k_distributions_of_money_california_adjustments",
        type="money",
        label="Schedule K, line 19a(c) distributions of money California adjustments",
        description="California adjustments to distributions of money (cash and marketable securities) on Schedule K, line 19a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_112",
    type="money",
    mode="calculated",
    provides="schedule_k_distributions_of_money_total_california_law",
)
def schedule_k_distributions_of_money_total_california_law(context):
    ev_line = embedded("19 a Distributions of money (cash and marketable securities)")
    ev_code = embedded("19a")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_110", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_111", type="money", blank="zero"
    )
    return value(
        col_b + col_c, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_113",
    type="money",
    mode="user_entry",
)
def schedule_k_distribution_of_property_other_than_money_federal_entry(context):
    ev_line = embedded("b Distribution of property other than money")
    ev_code = embedded("19b")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    val = fact(
        context,
        "schedule_k_distribution_of_property_other_than_money_federal",
        type="money",
        label="Schedule K, line 19b(b) distribution of property other than money (federal Form 1065)",
        description="Distributions of property other than money reported on federal Form 1065, Schedule K, line 19b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_114",
    type="money",
    mode="user_entry",
)
def schedule_k_distribution_of_property_other_than_money_california_adjustments_entry(
    context,
):
    ev_line = embedded("b Distribution of property other than money")
    ev_code = embedded("19b")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    val = fact(
        context,
        "schedule_k_distribution_of_property_other_than_money_california_adjustments",
        type="money",
        label="Schedule K, line 19b(c) distribution of property other than money California adjustments",
        description="California adjustments to distributions of property other than money on Schedule K, line 19b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_115",
    type="money",
    mode="calculated",
    provides="schedule_k_distribution_of_property_other_than_money_total_california_law",
)
def schedule_k_distribution_of_property_other_than_money_total_california_law(context):
    ev_line = embedded("b Distribution of property other than money")
    ev_code = embedded("19b")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0114",
        "Enter on Schedule K (568), the amounts of cash and marketable securities, and\nother property from federal Schedule K (1065), line 19a and line 19b.",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_113", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_114", type="money", blank="zero"
    )
    return value(
        col_b + col_c, evidence=[ev_line, ev_code, ev_col_1, ev_col_2, ev_instr]
    )

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_116",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_income_federal_entry(context):
    ev_line = embedded("20 a Investment income")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20a only the investment income included on line 5, line 6, line 7, and\nline 11a of Schedule K (568) and Schedule K-1 (568).",
    )
    val = fact(
        context,
        "schedule_k_investment_income_federal",
        type="money",
        label="Schedule K, line 20a(b) investment income (federal Form 1065)",
        description="Investment income included on lines 5, 6, 7, and 11a as reported on federal Form 1065, Schedule K, line 20a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_117",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_income_california_adjustments_entry(context):
    ev_line = embedded("20 a Investment income")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20a only the investment income included on line 5, line 6, line 7, and\nline 11a of Schedule K (568) and Schedule K-1 (568).",
    )
    val = fact(
        context,
        "schedule_k_investment_income_california_adjustments",
        type="money",
        label="Schedule K, line 20a(c) investment income California adjustments",
        description="California adjustments to investment income included on Schedule K, line 20a.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_118",
    type="money",
    mode="calculated",
    provides="schedule_k_investment_income_total_california_law",
)
def schedule_k_investment_income_total_california_law(context):
    ev_line = embedded("20 a Investment income")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20a only the investment income included on line 5, line 6, line 7, and\nline 11a of Schedule K (568) and Schedule K-1 (568).",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_116", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_117", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_119",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_expenses_federal_entry(context):
    ev_line = embedded("b Investment expenses")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20b only\ninvestment expenses included on line 13e of Schedule K (568) and Schedule K-1\n(568).",
    )
    val = fact(
        context,
        "schedule_k_investment_expenses_federal",
        type="money",
        label="Schedule K, line 20b(b) investment expenses (federal Form 1065)",
        description="Investment expenses included on line 13e as reported on federal Form 1065, Schedule K, line 20b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_120",
    type="money",
    mode="user_entry",
)
def schedule_k_investment_expenses_california_adjustments_entry(context):
    ev_line = embedded("b Investment expenses")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20b only\ninvestment expenses included on line 13e of Schedule K (568) and Schedule K-1\n(568).",
    )
    val = fact(
        context,
        "schedule_k_investment_expenses_california_adjustments",
        type="money",
        label="Schedule K, line 20b(c) investment expenses California adjustments",
        description="California adjustments to investment expenses included on Schedule K, line 20b.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_121",
    type="money",
    mode="calculated",
    provides="schedule_k_investment_expenses_total_california_law",
)
def schedule_k_investment_expenses_total_california_law(context):
    ev_line = embedded("b Investment expenses")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter on line 20b only\ninvestment expenses included on line 13e of Schedule K (568) and Schedule K-1\n(568).",
    )
    col_b = field(
        context, "ca.source_documents.2025_568.page_5.field_119", type="money", blank="zero"
    )
    col_c = field(
        context, "ca.source_documents.2025_568.page_5.field_120", type="money", blank="zero"
    )
    return value(col_b + col_c, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_122",
    type="money",
    mode="user_entry",
)
def schedule_k_other_information_federal_entry(context):
    ev_line = embedded("c Other information. See instructions")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "See the instructions for the federal Schedule K (1065), line 20c, Other Items and\nAmounts.",
    )
    val = fact(
        context,
        "schedule_k_other_information_federal",
        type="money",
        label="Schedule K, line 20c(b) other information (federal Form 1065)",
        description="Other items and amounts reported on federal Form 1065, Schedule K, line 20c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_123",
    type="money",
    mode="user_entry",
)
def schedule_k_other_information_total_california_law_entry(context):
    ev_line = embedded("c Other information. See instructions")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0115",
        "Enter the recaptured amount if the LLC completed the credit recapture portion for\nany of the following forms:\n\nFTB 3835, State Historic Rehabilitation Tax Credit\nFTB 3531, California Competes Tax Credit – Enter only the recaptured amount\nused. Get the instructions for form FTB 3531, Part III, Credit Recapture, for\nmore information.\nFTB 3554, New Employment Credit",
    )
    val = fact(
        context,
        "schedule_k_other_information_total_california_law",
        type="money",
        label="Schedule K, line 20c(d) other information (California law)",
        description="Other information and recaptured credit amounts (such as from form FTB 3835, FTB 3531, or FTB 3554) under California law for Schedule K, line 20c.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_line, ev_col_1, ev_col_2, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_5.field_124",
    type="money",
    mode="calculated",
    provides="schedule_k_total_distributive_income_federal",
)
def schedule_k_total_distributive_income_federal(context):
    ev_1 = embedded("21 a Total distributive income/payment items. Combine lines 1, 2, 3c")
    ev_2 = embedded("and 4c through 11c. From the result, subtract the sum of lines 12")
    ev_3 = embedded("through 13f")
    ev_col_1 = embedded("Amounts from")
    ev_col_2 = embedded("federal K (1065)")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    income_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_1", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_4", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_13", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_22", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_25", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_28", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_31", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_34", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_37", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_40", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_43", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_46", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_49", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_52", type="money", blank="zero"),
        ]
    )
    deduction_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_55", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_58", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_61", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_64", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_67", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_71", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_74", type="money", blank="zero"),
        ]
    )
    return value(
        income_items - deduction_items,
        evidence=[ev_1, ev_2, ev_3, ev_col_1, ev_col_2, ev_instr],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_125",
    type="money",
    mode="calculated",
    provides="schedule_k_total_distributive_income_california_adjustments",
)
def schedule_k_total_distributive_income_california_adjustments(context):
    ev_1 = embedded("21 a Total distributive income/payment items. Combine lines 1, 2, 3c")
    ev_2 = embedded("and 4c through 11c. From the result, subtract the sum of lines 12")
    ev_3 = embedded("through 13f")
    ev_col_1 = embedded("California")
    ev_col_2 = embedded("adjustments")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    income_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_2", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_5", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_14", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_23", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_26", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_29", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_32", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_35", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_38", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_41", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_44", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_47", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_50", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_53", type="money", blank="zero"),
        ]
    )
    deduction_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_56", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_59", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_62", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_65", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_68", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_72", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_75", type="money", blank="zero"),
        ]
    )
    return value(
        income_items - deduction_items,
        evidence=[ev_1, ev_2, ev_3, ev_col_1, ev_col_2, ev_instr],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_126",
    type="money",
    mode="calculated",
    provides="schedule_k_total_distributive_income_total_california_law",
)
def schedule_k_total_distributive_income_total_california_law(context):
    ev_1 = embedded("21 a Total distributive income/payment items. Combine lines 1, 2, 3c")
    ev_2 = embedded("and 4c through 11c. From the result, subtract the sum of lines 12")
    ev_3 = embedded("through 13f")
    ev_col_1 = embedded("Total amounts using")
    ev_col_2 = embedded("California law")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    raw_fields = (
        field(context, "ca.source_documents.2025_568.page_5.field_3", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_6", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_15", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_24", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_27", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_30", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_33", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_36", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_39", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_42", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_45", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_48", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_51", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_54", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_57", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_60", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_63", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_66", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_69", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_73", type="money"),
        field(context, "ca.source_documents.2025_568.page_5.field_76", type="money"),
    )
    any_populated = False
    for rf in raw_fields:
        if rf is not None and rf != dollars(0):
            any_populated = True
    if not any_populated:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_col_1, ev_col_2, ev_instr])
    income_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_3", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_6", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_15", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_24", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_27", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_30", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_33", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_36", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_39", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_42", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_45", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_48", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_51", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_54", type="money", blank="zero"),
        ]
    )
    deduction_items = sum(
        [
            field(context, "ca.source_documents.2025_568.page_5.field_57", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_60", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_63", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_66", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_69", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_73", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_5.field_76", type="money", blank="zero"),
        ]
    )
    return value(
        income_items - deduction_items,
        evidence=[ev_1, ev_2, ev_3, ev_col_1, ev_col_2, ev_instr],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_127",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_corporate_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col = embedded("Corporate")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_corporate",
        type="money",
        label="Schedule K, line 21b(a) analysis of members: Corporate",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to corporate members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_128",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_individual_active_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col_1 = embedded("(b) Individual")
    ev_col_2 = embedded("i. Active")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_individual_active",
        type="money",
        label="Schedule K, line 21b(b)(i) analysis of members: Individual (Active)",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to active individual members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_129",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_individual_passive_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col_1 = embedded("(b) Individual")
    ev_col_2 = embedded("ii. Passive")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_individual_passive",
        type="money",
        label="Schedule K, line 21b(b)(ii) analysis of members: Individual (Passive)",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to passive individual members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col_1, ev_col_2, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col_1, ev_col_2, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_130",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_partnership_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col = embedded("Partnership")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_partnership",
        type="money",
        label="Schedule K, line 21b(c) analysis of members: Partnership",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to partnership members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_131",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_exempt_organization_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col = embedded("Exempt Organization")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_exempt_organization",
        type="money",
        label="Schedule K, line 21b(d) analysis of members: Exempt Organization",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to exempt organization members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_132",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_nominee_other_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col = embedded("Nominee/Other")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_nominee_other",
        type="money",
        label="Schedule K, line 21b(e) analysis of members: Nominee/Other",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to nominee or other members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_5.field_133",
    type="money",
    mode="user_entry",
)
def schedule_k_analysis_of_members_llc_entry(context):
    ev_1 = embedded("Analysis of")
    ev_2 = embedded("members:")
    ev_col = embedded("LLC")
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0117",
        "See the federal instructions for Schedule K (1065), Analysis of Net Income (Loss).",
    )
    val = fact(
        context,
        "schedule_k_analysis_of_members_llc",
        type="money",
        label="Schedule K, line 21b(f) analysis of members: LLC",
        description="Portion of Schedule K, line 21a total distributive income/payment items allocable to LLC members.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_col, ev_instr])
    return value(val, evidence=[ev_1, ev_2, ev_col, ev_instr])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_1",
    type="money",
    mode="user_entry",
)
def schedule_l_cash_beginning_of_year_entry(context):
    ev_line = embedded("1 Cash")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_cash_beginning_of_year",
        type="money",
        label="Schedule L, line 1(b) cash at beginning of taxable year",
        description="Cash reported on Schedule L (Balance Sheets), line 1, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_2",
    type="money",
    mode="user_entry",
)
def schedule_l_cash_end_of_year_entry(context):
    ev_line = embedded("1 Cash")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_cash_end_of_year",
        type="money",
        label="Schedule L, line 1(d) cash at end of taxable year",
        description="Cash reported on Schedule L (Balance Sheets), line 1, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_3",
    type="money",
    mode="user_entry",
)
def schedule_l_trade_notes_and_accounts_receivable_beginning_of_year_entry(context):
    ev_line = embedded("2 a Trade notes and accounts receivable")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_trade_notes_and_accounts_receivable_beginning_of_year",
        type="money",
        label="Schedule L, line 2a(a) trade notes and accounts receivable at beginning of taxable year",
        description="Trade notes and accounts receivable reported on Schedule L (Balance Sheets), line 2a, column (a) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_4",
    type="money",
    mode="user_entry",
)
def schedule_l_trade_notes_and_accounts_receivable_end_of_year_entry(context):
    ev_line = embedded("a Trade notes and accounts receivable")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_trade_notes_and_accounts_receivable_end_of_year",
        type="money",
        label="Schedule L, line 2a(c) trade notes and accounts receivable at end of taxable year",
        description="Trade notes and accounts receivable reported on Schedule L (Balance Sheets), line 2a, column (c) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_5",
    type="money",
    mode="user_entry",
)
def schedule_l_allowance_for_bad_debts_beginning_of_year_entry(context):
    ev_line = embedded("b Less allowance for bad debts")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_allowance_for_bad_debts_beginning_of_year",
        type="money",
        label="Schedule L, line 2b(a) allowance for bad debts at beginning of taxable year",
        description="Allowance for bad debts at the beginning of the taxable year (enter as a positive amount to be subtracted from line 2a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_6",
    type="money",
    mode="calculated",
    provides="schedule_l_trade_notes_and_accounts_receivable_net_beginning_of_year",
)
def schedule_l_trade_notes_and_accounts_receivable_net_beginning_of_year(context):
    ev_2a = embedded("a Trade notes and accounts receivable")
    ev_2b = embedded("b Less allowance for bad debts")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    gross_receivables = field(
        context, "ca.source_documents.2025_568.page_6.field_3", type="money", blank="zero"
    )
    allowance_bad_debts = field(
        context, "ca.source_documents.2025_568.page_6.field_5", type="money", blank="zero"
    )
    return value(
        gross_receivables - allowance_bad_debts,
        evidence=[ev_2a, ev_2b, ev_period, ev_col],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_7",
    type="money",
    mode="user_entry",
)
def schedule_l_allowance_for_bad_debts_end_of_year_entry(context):
    ev_line = embedded("b Less allowance for bad debts")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_allowance_for_bad_debts_end_of_year",
        type="money",
        label="Schedule L, line 2b(c) allowance for bad debts at end of taxable year",
        description="Allowance for bad debts at the end of the taxable year (enter as a positive amount to be subtracted from line 2a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_8",
    type="money",
    mode="calculated",
    provides="schedule_l_trade_notes_and_accounts_receivable_net_end_of_year",
)
def schedule_l_trade_notes_and_accounts_receivable_net_end_of_year(context):
    ev_2a = embedded("a Trade notes and accounts receivable")
    ev_2b = embedded("b Less allowance for bad debts")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    gross_receivables = field(
        context, "ca.source_documents.2025_568.page_6.field_4", type="money", blank="zero"
    )
    allowance_bad_debts = field(
        context, "ca.source_documents.2025_568.page_6.field_7", type="money", blank="zero"
    )
    return value(
        gross_receivables - allowance_bad_debts,
        evidence=[ev_2a, ev_2b, ev_period, ev_col],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_9",
    type="money",
    mode="user_entry",
)
def schedule_l_inventories_beginning_of_year_entry(context):
    ev_line = embedded("3 Inventories")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_inventories_beginning_of_year",
        type="money",
        label="Schedule L, line 3(b) inventories at beginning of taxable year",
        description="Inventories reported on Schedule L (Balance Sheets), line 3, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_10",
    type="money",
    mode="user_entry",
)
def schedule_l_inventories_end_of_year_entry(context):
    ev_line = embedded("Inventories")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_inventories_end_of_year",
        type="money",
        label="Schedule L, line 3(d) inventories at end of taxable year",
        description="Inventories reported on Schedule L (Balance Sheets), line 3, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_11",
    type="money",
    mode="user_entry",
)
def schedule_l_us_government_obligations_beginning_of_year_entry(context):
    ev_line = embedded("4 U.S. government obligations")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_us_government_obligations_beginning_of_year",
        type="money",
        label="Schedule L, line 4(b) U.S. government obligations at beginning of taxable year",
        description="U.S. government obligations reported on Schedule L (Balance Sheets), line 4, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_12",
    type="money",
    mode="user_entry",
)
def schedule_l_us_government_obligations_end_of_year_entry(context):
    ev_line = embedded("4 U.S. government obligations")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_us_government_obligations_end_of_year",
        type="money",
        label="Schedule L, line 4(d) U.S. government obligations at end of taxable year",
        description="U.S. government obligations reported on Schedule L (Balance Sheets), line 4, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_13",
    type="money",
    mode="user_entry",
)
def schedule_l_tax_exempt_securities_beginning_of_year_entry(context):
    ev_line = embedded("5 Tax-exempt securities")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_tax_exempt_securities_beginning_of_year",
        type="money",
        label="Schedule L, line 5(b) tax-exempt securities at beginning of taxable year",
        description="Tax-exempt securities reported on Schedule L (Balance Sheets), line 5, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_14",
    type="money",
    mode="user_entry",
)
def schedule_l_tax_exempt_securities_end_of_year_entry(context):
    ev_line = embedded("5 Tax-exempt securities")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_tax_exempt_securities_end_of_year",
        type="money",
        label="Schedule L, line 5(d) tax-exempt securities at end of taxable year",
        description="Tax-exempt securities reported on Schedule L (Balance Sheets), line 5, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_15",
    type="money",
    mode="user_entry",
)
def schedule_l_other_current_assets_beginning_of_year_entry(context):
    ev_line = embedded("6 Other current assets. Attach schedule")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_other_current_assets_beginning_of_year",
        type="money",
        label="Schedule L, line 6(b) other current assets at beginning of taxable year",
        description="Other current assets reported on Schedule L (Balance Sheets), line 6, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_current_assets_schedule",
            type="text",
            label="Schedule of other current assets",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_current_assets_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_16",
    type="money",
    mode="user_entry",
)
def schedule_l_other_current_assets_end_of_year_entry(context):
    ev_line = embedded("Other current assets. Attach schedule")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_other_current_assets_end_of_year",
        type="money",
        label="Schedule L, line 6(d) other current assets at end of taxable year",
        description="Other current assets reported on Schedule L (Balance Sheets), line 6, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_current_assets_schedule",
            type="text",
            label="Schedule of other current assets",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_current_assets_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_17",
    type="money",
    mode="user_entry",
)
def schedule_l_loans_to_members_beginning_of_year_entry(context):
    ev_line = embedded("7 a Loans to members")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_loans_to_members_beginning_of_year",
        type="money",
        label="Schedule L, line 7a(b) loans to members at beginning of taxable year",
        description="Loans to members reported on Schedule L (Balance Sheets), line 7a, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_18",
    type="money",
    mode="user_entry",
)
def schedule_l_loans_to_members_end_of_year_entry(context):
    ev_line = embedded("a Loans to members")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_loans_to_members_end_of_year",
        type="money",
        label="Schedule L, line 7a(d) loans to members at end of taxable year",
        description="Loans to members reported on Schedule L (Balance Sheets), line 7a, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_19",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgage_and_real_estate_loans_beginning_of_year_entry(context):
    ev_line = embedded("b Mortgage and real estate loans")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_mortgage_and_real_estate_loans_beginning_of_year",
        type="money",
        label="Schedule L, line 7b(b) mortgage and real estate loans at beginning of taxable year",
        description="Mortgage and real estate loans reported on Schedule L (Balance Sheets), line 7b, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_20",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgage_and_real_estate_loans_end_of_year_entry(context):
    ev_line = embedded("b Mortgage and real estate loans")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_mortgage_and_real_estate_loans_end_of_year",
        type="money",
        label="Schedule L, line 7b(d) mortgage and real estate loans at end of taxable year",
        description="Mortgage and real estate loans reported on Schedule L (Balance Sheets), line 7b, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_21",
    type="money",
    mode="user_entry",
)
def schedule_l_other_investments_beginning_of_year_entry(context):
    ev_line = embedded("8 Other investments. Attach schedule")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_other_investments_beginning_of_year",
        type="money",
        label="Schedule L, line 8(b) other investments at beginning of taxable year",
        description="Other investments reported on Schedule L (Balance Sheets), line 8, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_investments_schedule",
            type="text",
            label="Schedule of other investments",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_investments_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_22",
    type="money",
    mode="user_entry",
)
def schedule_l_other_investments_end_of_year_entry(context):
    ev_line = embedded("Other investments. Attach schedule")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_other_investments_end_of_year",
        type="money",
        label="Schedule L, line 8(d) other investments at end of taxable year",
        description="Other investments reported on Schedule L (Balance Sheets), line 8, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_investments_schedule",
            type="text",
            label="Schedule of other investments",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_investments_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_23",
    type="money",
    mode="user_entry",
)
def schedule_l_buildings_and_depreciable_assets_beginning_of_year_entry(context):
    ev_line = embedded("9 a Buildings and other depreciable assets")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_buildings_and_depreciable_assets_beginning_of_year",
        type="money",
        label="Schedule L, line 9a(a) buildings and other depreciable assets at beginning of taxable year",
        description="Buildings and other depreciable assets reported on Schedule L (Balance Sheets), line 9a, column (a) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_24",
    type="money",
    mode="user_entry",
)
def schedule_l_buildings_and_depreciable_assets_end_of_year_entry(context):
    ev_line = embedded("a Buildings and other depreciable assets")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_buildings_and_depreciable_assets_end_of_year",
        type="money",
        label="Schedule L, line 9a(c) buildings and other depreciable assets at end of taxable year",
        description="Buildings and other depreciable assets reported on Schedule L (Balance Sheets), line 9a, column (c) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_25",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_depreciation_beginning_of_year_entry(context):
    ev_line = embedded("b Less accumulated depreciation")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_accumulated_depreciation_beginning_of_year",
        type="money",
        label="Schedule L, line 9b(a) accumulated depreciation at beginning of taxable year",
        description="Accumulated depreciation at the beginning of the taxable year (enter as a positive amount to be subtracted from line 9a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_26",
    type="money",
    mode="calculated",
    provides="schedule_l_buildings_and_depreciable_assets_net_beginning_of_year",
)
def schedule_l_buildings_and_depreciable_assets_net_beginning_of_year(context):
    ev_9a = embedded("a Buildings and other depreciable assets")
    ev_9b = embedded("b Less accumulated depreciation")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_23", type="money", blank="zero"
    )
    accumulated_depreciation = field(
        context, "ca.source_documents.2025_568.page_6.field_25", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_depreciation,
        evidence=[ev_9a, ev_9b, ev_period, ev_col],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_27",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_depreciation_end_of_year_entry(context):
    ev_line = embedded("b Less accumulated depreciation")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_accumulated_depreciation_end_of_year",
        type="money",
        label="Schedule L, line 9b(c) accumulated depreciation at end of taxable year",
        description="Accumulated depreciation at the end of the taxable year (enter as a positive amount to be subtracted from line 9a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_28",
    type="money",
    mode="calculated",
    provides="schedule_l_buildings_and_depreciable_assets_net_end_of_year",
)
def schedule_l_buildings_and_depreciable_assets_net_end_of_year(context):
    ev_9a = embedded("a Buildings and other depreciable assets")
    ev_9b = embedded("b Less accumulated depreciation")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_24", type="money", blank="zero"
    )
    accumulated_depreciation = field(
        context, "ca.source_documents.2025_568.page_6.field_27", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_depreciation,
        evidence=[ev_9a, ev_9b, ev_period, ev_col],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_29",
    type="money",
    mode="user_entry",
)
def schedule_l_depletable_assets_beginning_of_year_entry(context):
    ev_line = embedded("10 a Depletable assets")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_depletable_assets_beginning_of_year",
        type="money",
        label="Schedule L, line 10a(a) depletable assets at beginning of taxable year",
        description="Depletable assets reported on Schedule L (Balance Sheets), line 10a, column (a) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_30",
    type="money",
    mode="user_entry",
)
def schedule_l_depletable_assets_end_of_year_entry(context):
    ev_line = embedded("a Depletable assets")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_depletable_assets_end_of_year",
        type="money",
        label="Schedule L, line 10a(c) depletable assets at end of taxable year",
        description="Depletable assets reported on Schedule L (Balance Sheets), line 10a, column (c) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_31",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_depletion_beginning_of_year_entry(context):
    ev_line = embedded("b Less accumulated depletion")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_accumulated_depletion_beginning_of_year",
        type="money",
        label="Schedule L, line 10b(a) accumulated depletion at beginning of taxable year",
        description="Accumulated depletion at the beginning of the taxable year (enter as a positive amount to be subtracted from line 10a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_32",
    type="money",
    mode="calculated",
    provides="schedule_l_depletable_assets_net_beginning_of_year",
)
def schedule_l_depletable_assets_net_beginning_of_year(context):
    ev_10a = embedded("a Depletable assets")
    ev_10b = embedded("b Less accumulated depletion")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_29", type="money", blank="zero"
    )
    accumulated_depletion = field(
        context, "ca.source_documents.2025_568.page_6.field_31", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_depletion,
        evidence=[ev_10a, ev_10b, ev_period, ev_col],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_33",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_depletion_end_of_year_entry(context):
    ev_line = embedded("b Less accumulated depletion")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_accumulated_depletion_end_of_year",
        type="money",
        label="Schedule L, line 10b(c) accumulated depletion at end of taxable year",
        description="Accumulated depletion at the end of the taxable year (enter as a positive amount to be subtracted from line 10a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_34",
    type="money",
    mode="calculated",
    provides="schedule_l_depletable_assets_net_end_of_year",
)
def schedule_l_depletable_assets_net_end_of_year(context):
    ev_10a = embedded("a Depletable assets")
    ev_10b = embedded("b Less accumulated depletion")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_30", type="money", blank="zero"
    )
    accumulated_depletion = field(
        context, "ca.source_documents.2025_568.page_6.field_33", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_depletion,
        evidence=[ev_10a, ev_10b, ev_period, ev_col],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_35",
    type="money",
    mode="user_entry",
)
def schedule_l_land_beginning_of_year_entry(context):
    ev_line = embedded("11 Land (net of any amortization)")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_land_beginning_of_year",
        type="money",
        label="Schedule L, line 11(b) land (net of any amortization) at beginning of taxable year",
        description="Land (net of any amortization) reported on Schedule L (Balance Sheets), line 11, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_36",
    type="money",
    mode="user_entry",
)
def schedule_l_land_end_of_year_entry(context):
    ev_line = embedded("Land (net of any amortization)")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_land_end_of_year",
        type="money",
        label="Schedule L, line 11(d) land (net of any amortization) at end of taxable year",
        description="Land (net of any amortization) reported on Schedule L (Balance Sheets), line 11, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_37",
    type="money",
    mode="user_entry",
)
def schedule_l_intangible_assets_beginning_of_year_entry(context):
    ev_line = embedded("12 a Intangible assets (amortizable only)")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_intangible_assets_beginning_of_year",
        type="money",
        label="Schedule L, line 12a(a) intangible assets (amortizable only) at beginning of taxable year",
        description="Intangible assets (amortizable only) reported on Schedule L (Balance Sheets), line 12a, column (a) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_38",
    type="money",
    mode="user_entry",
)
def schedule_l_intangible_assets_end_of_year_entry(context):
    ev_line = embedded("a Intangible assets (amortizable only)")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_intangible_assets_end_of_year",
        type="money",
        label="Schedule L, line 12a(c) intangible assets (amortizable only) at end of taxable year",
        description="Intangible assets (amortizable only) reported on Schedule L (Balance Sheets), line 12a, column (c) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_39",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_amortization_beginning_of_year_entry(context):
    ev_line = embedded("b Less accumulated amortization")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(a)")
    val = fact(
        context,
        "schedule_l_accumulated_amortization_beginning_of_year",
        type="money",
        label="Schedule L, line 12b(a) accumulated amortization at beginning of taxable year",
        description="Accumulated amortization at the beginning of the taxable year (enter as a positive amount to be subtracted from line 12a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_40",
    type="money",
    mode="calculated",
    provides="schedule_l_intangible_assets_net_beginning_of_year",
)
def schedule_l_intangible_assets_net_beginning_of_year(context):
    ev_12a = embedded("a Intangible assets (amortizable only)")
    ev_12b = embedded("b Less accumulated amortization")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_37", type="money", blank="zero"
    )
    accumulated_amortization = field(
        context, "ca.source_documents.2025_568.page_6.field_39", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_amortization,
        evidence=[ev_12a, ev_12b, ev_period, ev_col],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_41",
    type="money",
    mode="user_entry",
)
def schedule_l_accumulated_amortization_end_of_year_entry(context):
    ev_line = embedded("b Less accumulated amortization")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(c)")
    val = fact(
        context,
        "schedule_l_accumulated_amortization_end_of_year",
        type="money",
        label="Schedule L, line 12b(c) accumulated amortization at end of taxable year",
        description="Accumulated amortization at the end of the taxable year (enter as a positive amount to be subtracted from line 12a).",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_42",
    type="money",
    mode="calculated",
    provides="schedule_l_intangible_assets_net_end_of_year",
)
def schedule_l_intangible_assets_net_end_of_year(context):
    ev_12a = embedded("a Intangible assets (amortizable only)")
    ev_12b = embedded("b Less accumulated amortization")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    gross_assets = field(
        context, "ca.source_documents.2025_568.page_6.field_38", type="money", blank="zero"
    )
    accumulated_amortization = field(
        context, "ca.source_documents.2025_568.page_6.field_41", type="money", blank="zero"
    )
    return value(
        gross_assets - accumulated_amortization,
        evidence=[ev_12a, ev_12b, ev_period, ev_col],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_43",
    type="money",
    mode="user_entry",
)
def schedule_l_other_assets_beginning_of_year_entry(context):
    ev_line = embedded("13 Other assets. Attach schedule")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    val = fact(
        context,
        "schedule_l_other_assets_beginning_of_year",
        type="money",
        label="Schedule L, line 13(b) other assets at beginning of taxable year",
        description="Other assets reported on Schedule L (Balance Sheets), line 13, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_assets_schedule",
            type="text",
            label="Schedule of other assets",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_assets_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_44",
    type="money",
    mode="user_entry",
)
def schedule_l_other_assets_end_of_year_entry(context):
    ev_line = embedded("Other assets. Attach schedule")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    val = fact(
        context,
        "schedule_l_other_assets_end_of_year",
        type="money",
        label="Schedule L, line 13(d) other assets at end of taxable year",
        description="Other assets reported on Schedule L (Balance Sheets), line 13, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_assets_schedule",
            type="text",
            label="Schedule of other assets",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_assets_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_45",
    type="money",
    mode="calculated",
    provides="schedule_l_total_assets_beginning_of_year",
)
def schedule_l_total_assets_beginning_of_year(context):
    ev_line = embedded("14 Total assets")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded("(b)")
    total = sum(
        [
            field(context, "ca.source_documents.2025_568.page_6.field_1", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_6", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_9", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_11", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_13", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_15", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_17", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_19", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_21", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_26", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_32", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_35", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_40", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_43", type="money", blank="zero"),
        ]
    )
    return value(total, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_46",
    type="money",
    mode="calculated",
    provides="schedule_l_total_assets_end_of_year",
)
def schedule_l_total_assets_end_of_year(context):
    ev_line = embedded("Total assets")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("(d)")
    total = sum(
        [
            field(context, "ca.source_documents.2025_568.page_6.field_2", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_8", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_10", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_12", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_14", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_16", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_18", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_20", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_22", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_28", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_34", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_36", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_42", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_44", type="money", blank="zero"),
        ]
    )
    return value(total, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_47",
    type="money",
    mode="user_entry",
)
def schedule_l_accounts_payable_beginning_of_year_entry(context):
    ev_section = embedded("Liabilities and Capital")
    ev_line = embedded("15 Accounts payable")
    ev_period = embedded("Beginning of taxable year")
    val = fact(
        context,
        "schedule_l_accounts_payable_beginning_of_year",
        type="money",
        label="Schedule L, line 15(b) accounts payable at beginning of taxable year",
        description="Accounts payable reported on Schedule L (Balance Sheets), line 15, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_section, ev_line, ev_period])
    return value(val, evidence=[ev_section, ev_line, ev_period])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_48",
    type="money",
    mode="user_entry",
)
def schedule_l_accounts_payable_end_of_year_entry(context):
    ev_line = embedded("Accounts payable")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 15. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_accounts_payable_end_of_year",
        type="money",
        label="Schedule L, line 15(d) accounts payable at end of taxable year",
        description="Accounts payable reported on Schedule L (Balance Sheets), line 15, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_49",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgages_notes_bonds_payable_less_than_1_year_beginning_of_year_entry(
    context,
):
    ev_line = embedded("16 Mortgages, notes, bonds payable in less than 1 year")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 16. Mortgages, notes, bonds payable in less than 1 year. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_mortgages_notes_bonds_payable_less_than_1_year_beginning_of_year",
        type="money",
        label="Schedule L, line 16(b) mortgages, notes, bonds payable in less than 1 year at beginning of taxable year",
        description="Mortgages, notes, and bonds payable in less than 1 year reported on Schedule L (Balance Sheets), line 16, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_50",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgages_notes_bonds_payable_less_than_1_year_end_of_year_entry(
    context,
):
    ev_line = embedded("Mortgages, notes, bonds payable in less than 1 year")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 16. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_mortgages_notes_bonds_payable_less_than_1_year_end_of_year",
        type="money",
        label="Schedule L, line 16(d) mortgages, notes, bonds payable in less than 1 year at end of taxable year",
        description="Mortgages, notes, and bonds payable in less than 1 year reported on Schedule L (Balance Sheets), line 16, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_51",
    type="money",
    mode="user_entry",
)
def schedule_l_other_current_liabilities_beginning_of_year_entry(context):
    ev_line = embedded("17 Other current liabilities. Attach schedule")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 17. Other current liabilities. Attach schedule. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_other_current_liabilities_beginning_of_year",
        type="money",
        label="Schedule L, line 17(b) other current liabilities at beginning of taxable year",
        description="Other current liabilities reported on Schedule L (Balance Sheets), line 17, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_current_liabilities_schedule",
            type="text",
            label="Schedule of other current liabilities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_current_liabilities_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_52",
    type="money",
    mode="user_entry",
)
def schedule_l_other_current_liabilities_end_of_year_entry(context):
    ev_line = embedded("Other current liabilities. Attach schedule")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 17. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_other_current_liabilities_end_of_year",
        type="money",
        label="Schedule L, line 17(d) other current liabilities at end of taxable year",
        description="Other current liabilities reported on Schedule L (Balance Sheets), line 17, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_current_liabilities_schedule",
            type="text",
            label="Schedule of other current liabilities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_current_liabilities_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_53",
    type="money",
    mode="user_entry",
)
def schedule_l_all_nonrecourse_loans_beginning_of_year_entry(context):
    ev_line = embedded("18 All nonrecourse loans")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 18. All nonrecourse loans. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_all_nonrecourse_loans_beginning_of_year",
        type="money",
        label="Schedule L, line 18(b) all nonrecourse loans at beginning of taxable year",
        description="All nonrecourse loans reported on Schedule L (Balance Sheets), line 18, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_54",
    type="money",
    mode="user_entry",
)
def schedule_l_all_nonrecourse_loans_end_of_year_entry(context):
    ev_line = embedded("All nonrecourse loans")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 18. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_all_nonrecourse_loans_end_of_year",
        type="money",
        label="Schedule L, line 18(d) all nonrecourse loans at end of taxable year",
        description="All nonrecourse loans reported on Schedule L (Balance Sheets), line 18, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_55",
    type="money",
    mode="user_entry",
)
def schedule_l_loans_from_members_beginning_of_year_entry(context):
    ev_line = embedded("19 a Loans from members")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 19 a. Loans from members. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_loans_from_members_beginning_of_year",
        type="money",
        label="Schedule L, line 19a(b) loans from members at beginning of taxable year",
        description="Loans from members reported on Schedule L (Balance Sheets), line 19a, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_56",
    type="money",
    mode="user_entry",
)
def schedule_l_loans_from_members_end_of_year_entry(context):
    ev_line = embedded("a Loans from members")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 19 a. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_loans_from_members_end_of_year",
        type="money",
        label="Schedule L, line 19a(d) loans from members at end of taxable year",
        description="Loans from members reported on Schedule L (Balance Sheets), line 19a, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_57",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgages_notes_bonds_payable_1_year_or_more_beginning_of_year_entry(
    context,
):
    ev_line = embedded("b Mortgages, notes, bonds payable in 1 year or more")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 19b. Mortgages, notes, bonds payable in 1 year or more. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_mortgages_notes_bonds_payable_1_year_or_more_beginning_of_year",
        type="money",
        label="Schedule L, line 19b(b) mortgages, notes, bonds payable in 1 year or more at beginning of taxable year",
        description="Mortgages, notes, and bonds payable in 1 year or more reported on Schedule L (Balance Sheets), line 19b, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_58",
    type="money",
    mode="user_entry",
)
def schedule_l_mortgages_notes_bonds_payable_1_year_or_more_end_of_year_entry(
    context,
):
    ev_line = embedded("b Mortgages, notes, bonds payable in 1 year or more")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 19b. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_mortgages_notes_bonds_payable_1_year_or_more_end_of_year",
        type="money",
        label="Schedule L, line 19b(d) mortgages, notes, bonds payable in 1 year or more at end of taxable year",
        description="Mortgages, notes, and bonds payable in 1 year or more reported on Schedule L (Balance Sheets), line 19b, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_59",
    type="money",
    mode="user_entry",
)
def schedule_l_other_liabilities_beginning_of_year_entry(context):
    ev_line = embedded("20 Other liabilities. Attach schedule")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 20. Other liabilities. Attach schedule. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_other_liabilities_beginning_of_year",
        type="money",
        label="Schedule L, line 20(b) other liabilities at beginning of taxable year",
        description="Other liabilities reported on Schedule L (Balance Sheets), line 20, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_liabilities_schedule",
            type="text",
            label="Schedule of other liabilities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_liabilities_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_60",
    type="money",
    mode="user_entry",
)
def schedule_l_other_liabilities_end_of_year_entry(context):
    ev_line = embedded("Other liabilities. Attach schedule")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 20. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_other_liabilities_end_of_year",
        type="money",
        label="Schedule L, line 20(d) other liabilities at end of taxable year",
        description="Other liabilities reported on Schedule L (Balance Sheets), line 20, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    if val != dollars(0):
        supporting(
            context,
            "schedule_l_other_liabilities_schedule",
            type="text",
            label="Schedule of other liabilities",
            evidence=[ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_l_other_liabilities_schedule",
            evidence=[ev_line],
        )
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_61",
    type="money",
    mode="user_entry",
)
def schedule_l_members_capital_accounts_beginning_of_year_entry(context):
    ev_line = embedded("21 Members\u2019 capital accounts")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 21. Members\u2019 capital accounts. Beginning of taxable year. Column (b)."
    )
    val = fact(
        context,
        "schedule_l_members_capital_accounts_beginning_of_year",
        type="money",
        label="Schedule L, line 21(b) members' capital accounts at beginning of taxable year",
        description="Members' capital accounts reported on Schedule L (Balance Sheets), line 21, column (b) at the beginning of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_62",
    type="money",
    mode="user_entry",
)
def schedule_l_members_capital_accounts_end_of_year_entry(context):
    ev_line = embedded("Members\u2019 capital accounts")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 21. End of taxable year. Column (d).")
    val = fact(
        context,
        "schedule_l_members_capital_accounts_end_of_year",
        type="money",
        label="Schedule L, line 21(d) members' capital accounts at end of taxable year",
        description="Members' capital accounts reported on Schedule L (Balance Sheets), line 21, column (d) at the end of the taxable year.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_period, ev_col])
    return value(val, evidence=[ev_line, ev_period, ev_col])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_63",
    type="money",
    mode="calculated",
    provides="schedule_l_total_liabilities_and_capital_beginning_of_year",
)
def schedule_l_total_liabilities_and_capital_beginning_of_year(context):
    ev_line = embedded("22 Total liabilities and capital")
    ev_period = embedded("Beginning of taxable year")
    ev_col = embedded(
        "Line 22. Total liabilities and capital. Beginning of taxable year. Column (b)."
    )
    total = sum(
        [
            field(context, "ca.source_documents.2025_568.page_6.field_47", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_49", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_51", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_53", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_55", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_57", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_59", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_61", type="money", blank="zero"),
        ]
    )
    return value(total, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_64",
    type="money",
    mode="calculated",
    provides="schedule_l_total_liabilities_and_capital_end_of_year",
)
def schedule_l_total_liabilities_and_capital_end_of_year(context):
    ev_line = embedded("Total liabilities and capital")
    ev_period = embedded("End of taxable year")
    ev_col = embedded("Line 22. End of taxable year. Column (d).")
    total = sum(
        [
            field(context, "ca.source_documents.2025_568.page_6.field_48", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_50", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_52", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_54", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_56", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_58", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_60", type="money", blank="zero"),
            field(context, "ca.source_documents.2025_568.page_6.field_62", type="money", blank="zero"),
        ]
    )
    return value(total, evidence=[ev_line, ev_period, ev_col])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_65",
    type="money",
    mode="user_entry",
)
def schedule_m1_net_income_loss_per_books_entry(context):
    ev_line = embedded("1 Net income (loss) per books")
    ev_native = embedded(
        "Schedule M-1. Reconciliation of Income (Loss) per Books With Income (Loss) per Return. Line 1. Net income (loss) per books."
    )
    val = fact(
        context,
        "schedule_m1_net_income_loss_per_books",
        type="money",
        label="Schedule M-1, line 1 net income (loss) per books",
        description="Net income (loss) per books reported on Schedule M-1, line 1 using total amounts under California law.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    return value(val, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_66",
    type="money",
    mode="user_entry",
)
def schedule_m1_income_on_schedule_k_not_on_books_entry(context):
    ev_part_1 = embedded("2 Income included on Schedule K, line 1 through line 11c")
    ev_part_2 = embedded("not recorded on books this year. Itemize")
    ev_native = embedded(
        "Line 2. Income included on Schedule K, line 1 through line 11c not recorded on books this year. Itemize."
    )
    val = fact(
        context,
        "schedule_m1_income_on_schedule_k_not_on_books",
        type="money",
        label="Schedule M-1, line 2 income on Schedule K not recorded on books",
        description="Income included on Schedule K, line 1 through line 11c not recorded on books this year.",
    )
    if val is None:
        return no_value(evidence=[ev_part_1, ev_part_2, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m1_line_2_itemized_income_statement",
            type="text",
            label="Itemized statement of Schedule K income not recorded on books this year",
            evidence=[ev_native],
            repeatable=True,
        )
        require(
            context,
            "schedule_m1_line_2_itemized_income_statement",
            evidence=[ev_native],
        )
    return value(val, evidence=[ev_part_1, ev_part_2, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_67",
    type="money",
    mode="user_entry",
)
def schedule_m1_guaranteed_payments_entry(context):
    ev_line = embedded("3 Guaranteed payments (other than health insurance)")
    ev_native = embedded("Line 3. Guaranteed payments (other than health insurance).")
    val = fact(
        context,
        "schedule_m1_guaranteed_payments",
        type="money",
        label="Schedule M-1, line 3 guaranteed payments (other than health insurance)",
        description="Guaranteed payments (other than health insurance) reported on Schedule M-1, line 3.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    return value(val, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_68",
    type="money",
    mode="user_entry",
)
def schedule_m1_expenses_recorded_on_books_not_on_k_depreciation_entry(context):
    ev_header_1 = embedded("4 Expenses recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 13f. Itemize:")
    ev_line = embedded("a Depreciation")
    ev_native = embedded(
        "Line 4. Expenses recorded on books this year not included on Schedule K, line 1 through line 13f. Itemize: Line 4a. Depreciation."
    )
    val = fact(
        context,
        "schedule_m1_expenses_recorded_on_books_not_on_k_depreciation",
        type="money",
        label="Schedule M-1, line 4a depreciation recorded on books not included on Schedule K",
        description="Depreciation expense recorded on books this year not included on Schedule K, line 1 through line 13f.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_69",
    type="money",
    mode="user_entry",
)
def schedule_m1_expenses_recorded_on_books_not_on_k_travel_and_entertainment_entry(context):
    ev_header_1 = embedded("4 Expenses recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 13f. Itemize:")
    ev_line = embedded("b Travel and entertainment")
    ev_native = embedded("Line 4b. Travel and entertainment.")
    val = fact(
        context,
        "schedule_m1_expenses_recorded_on_books_not_on_k_travel_and_entertainment",
        type="money",
        label="Schedule M-1, line 4b travel and entertainment recorded on books not included on Schedule K",
        description="Travel and entertainment expenses recorded on books this year not included on Schedule K, line 1 through line 13f.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_70",
    type="money",
    mode="user_entry",
)
def schedule_m1_expenses_recorded_on_books_not_on_k_annual_llc_tax_entry(context):
    ev_header_1 = embedded("4 Expenses recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 13f. Itemize:")
    ev_line = embedded("c Annual LLC tax")
    ev_native = embedded("Line 4c. Annual LLC tax.")
    val = fact(
        context,
        "schedule_m1_expenses_recorded_on_books_not_on_k_annual_llc_tax",
        type="money",
        label="Schedule M-1, line 4c annual LLC tax recorded on books not included on Schedule K",
        description="Annual LLC tax expense recorded on books this year not included on Schedule K, line 1 through line 13f.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_71",
    type="money",
    mode="user_entry",
)
def schedule_m1_expenses_recorded_on_books_not_on_k_other_entry(context):
    ev_header_1 = embedded("4 Expenses recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 13f. Itemize:")
    ev_line = embedded("d Other")
    ev_native = embedded("Line 4d. Other.")
    val = fact(
        context,
        "schedule_m1_expenses_recorded_on_books_not_on_k_other",
        type="money",
        label="Schedule M-1, line 4d other expenses recorded on books not included on Schedule K",
        description="Other expenses recorded on books this year not included on Schedule K, line 1 through line 13f.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m1_line_4d_itemized_other_expenses_statement",
            type="text",
            label="Itemized statement of other book expenses not included on Schedule K",
            evidence=[ev_header_1, ev_header_2, ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_m1_line_4d_itemized_other_expenses_statement",
            evidence=[ev_header_1, ev_header_2, ev_line],
        )
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_72",
    type="money",
    mode="calculated",
    provides="schedule_m1_expenses_recorded_on_books_not_on_k_total",
)
def schedule_m1_expenses_recorded_on_books_not_on_k_total(context):
    ev_line = embedded("e Total. Add line 4a through line 4d.")
    ev_native = embedded("Line 4e. Total. Add line 4a through line 4d.")
    line_4a = field(
        context, "ca.source_documents.2025_568.page_6.field_68", type="money", blank="zero"
    )
    line_4b = field(
        context, "ca.source_documents.2025_568.page_6.field_69", type="money", blank="zero"
    )
    line_4c = field(
        context, "ca.source_documents.2025_568.page_6.field_70", type="money", blank="zero"
    )
    line_4d = field(
        context, "ca.source_documents.2025_568.page_6.field_71", type="money", blank="zero"
    )
    total = line_4a + line_4b + line_4c + line_4d
    return value(total, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_73",
    type="money",
    mode="calculated",
    provides="schedule_m1_total_lines_1_through_4e",
)
def schedule_m1_total_lines_1_through_4e(context):
    ev_line = embedded("5 Total of line 1 through line 4e")
    ev_native = embedded("Line 5. Total of line 1 through line 4e.")
    line_1 = field(
        context, "ca.source_documents.2025_568.page_6.field_65", type="money", blank="zero"
    )
    line_2 = field(
        context, "ca.source_documents.2025_568.page_6.field_66", type="money", blank="zero"
    )
    line_3 = field(
        context, "ca.source_documents.2025_568.page_6.field_67", type="money", blank="zero"
    )
    line_4e = field(
        context, "ca.source_documents.2025_568.page_6.field_72", type="money", blank="zero"
    )
    total = line_1 + line_2 + line_3 + line_4e
    return value(total, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_74",
    type="money",
    mode="user_entry",
)
def schedule_m1_income_on_books_not_on_k_tax_exempt_interest_entry(context):
    ev_header_1 = embedded("6 Income recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 11c. Itemize:")
    ev_line = embedded("a Tax-exempt interest")
    ev_native = embedded(
        "Line 6. Income recorded on books this year not included on Schedule K, line 1 through line 11c. Itemize: Line 6a. Tax-exempt interest."
    )
    val = fact(
        context,
        "schedule_m1_income_on_books_not_on_k_tax_exempt_interest",
        type="money",
        label="Schedule M-1, line 6a tax-exempt interest recorded on books not included on Schedule K",
        description="Tax-exempt interest income recorded on books this year not included on Schedule K, line 1 through line 11c.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_75",
    type="money",
    mode="user_entry",
)
def schedule_m1_income_on_books_not_on_k_other_entry(context):
    ev_header_1 = embedded("6 Income recorded on books this year not included on")
    ev_header_2 = embedded("Schedule K, line 1 through line 11c. Itemize:")
    ev_line = embedded("b Other . . . . . . . . . . . . . . . . . . . .")
    ev_native = embedded("Line 6b. Other.")
    val = fact(
        context,
        "schedule_m1_income_on_books_not_on_k_other",
        type="money",
        label="Schedule M-1, line 6b other income recorded on books not included on Schedule K",
        description="Other income recorded on books this year not included on Schedule K, line 1 through line 11c.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m1_line_6b_itemized_other_income_statement",
            type="text",
            label="Itemized statement of other book income not included on Schedule K",
            evidence=[ev_header_1, ev_header_2, ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_m1_line_6b_itemized_other_income_statement",
            evidence=[ev_header_1, ev_header_2, ev_line],
        )
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_76",
    type="money",
    mode="calculated",
    provides="schedule_m1_income_on_books_not_on_k_total",
)
def schedule_m1_income_on_books_not_on_k_total(context):
    ev_line = embedded("c Total. Add line 6a and line 6b . . . . . . . . . . . . . . . . . . . .\u2022")
    ev_native = embedded("Line 6c. Total. Add line 6a and line 6b.")
    line_6a = field(
        context, "ca.source_documents.2025_568.page_6.field_74", type="money", blank="zero"
    )
    line_6b = field(
        context, "ca.source_documents.2025_568.page_6.field_75", type="money", blank="zero"
    )
    total = line_6a + line_6b
    return value(total, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_77",
    type="money",
    mode="user_entry",
)
def schedule_m1_deductions_on_k_not_charged_against_book_depreciation_entry(context):
    ev_header_1 = embedded("7 Deductions included on Schedule K, line 1 through line 13f")
    ev_header_2 = embedded("not charged against book income this year. Itemize:")
    ev_line = embedded("a Depreciation . . . . . . . . . . . . . . . . . . . .")
    ev_native = embedded(
        "Line 7. Deductions included on Schedule K, line 1 through line 13f not charged against book income this year. Itemize: Line 7a. Depreciation."
    )
    val = fact(
        context,
        "schedule_m1_deductions_on_k_not_charged_against_book_depreciation",
        type="money",
        label="Schedule M-1, line 7a depreciation on Schedule K not charged against book income",
        description="Depreciation deduction included on Schedule K, line 1 through line 13f not charged against book income this year.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_78",
    type="money",
    mode="user_entry",
)
def schedule_m1_deductions_on_k_not_charged_against_book_other_entry(context):
    ev_header_1 = embedded("7 Deductions included on Schedule K, line 1 through line 13f")
    ev_header_2 = embedded("not charged against book income this year. Itemize:")
    ev_line = embedded("b Other . . . . . . . . . . . . . . . . . . . .")
    ev_native = embedded("Line 7b. Other.")
    val = fact(
        context,
        "schedule_m1_deductions_on_k_not_charged_against_book_other",
        type="money",
        label="Schedule M-1, line 7b other deductions on Schedule K not charged against book income",
        description="Other deductions included on Schedule K, line 1 through line 13f not charged against book income this year.",
    )
    if val is None:
        return no_value(evidence=[ev_header_1, ev_header_2, ev_line, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m1_line_7b_itemized_other_deductions_statement",
            type="text",
            label="Itemized statement of other Schedule K deductions not charged against book income",
            evidence=[ev_header_1, ev_header_2, ev_line],
            repeatable=True,
        )
        require(
            context,
            "schedule_m1_line_7b_itemized_other_deductions_statement",
            evidence=[ev_header_1, ev_header_2, ev_line],
        )
    return value(val, evidence=[ev_header_1, ev_header_2, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_79",
    type="money",
    mode="calculated",
    provides="schedule_m1_deductions_on_k_not_charged_against_book_total",
)
def schedule_m1_deductions_on_k_not_charged_against_book_total(context):
    ev_line = embedded("c Total. Add line 7a and line 7b . . . . . . . . . . . . . . . . . . . .\u2022")
    ev_native = embedded("Line 7c. Total. Add line 7a and line 7b.")
    line_7a = field(
        context, "ca.source_documents.2025_568.page_6.field_77", type="money", blank="zero"
    )
    line_7b = field(
        context, "ca.source_documents.2025_568.page_6.field_78", type="money", blank="zero"
    )
    total = line_7a + line_7b
    return value(total, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_80",
    type="money",
    mode="calculated",
    provides="schedule_m1_total_lines_6c_and_7c",
)
def schedule_m1_total_lines_6c_and_7c(context):
    ev_line = embedded(
        "8 Total. Add line 6c and line 7c . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    ev_native = embedded("Line 8. Total. Add line 6c and line 7c.")
    line_6c = field(
        context, "ca.source_documents.2025_568.page_6.field_76", type="money", blank="zero"
    )
    line_7c = field(
        context, "ca.source_documents.2025_568.page_6.field_79", type="money", blank="zero"
    )
    total = line_6c + line_7c
    return value(total, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_81",
    type="money",
    mode="calculated",
    provides="schedule_m1_income_loss",
)
def schedule_m1_income_loss(context):
    ev_line = embedded(
        "9 Income (loss) (Schedule K, line 21a.) Subtract line 8 from line 5."
    )
    ev_native = embedded(
        "Line 9. Income (loss) (Schedule K, line 21a.) Subtract line 8 from line 5."
    )
    line_5_raw = field(context, "ca.source_documents.2025_568.page_6.field_73", type="money")
    line_8_raw = field(context, "ca.source_documents.2025_568.page_6.field_80", type="money")
    if line_5_raw is None and line_8_raw is None:
        return no_value(evidence=[ev_line, ev_native])
    line_5 = field(
        context, "ca.source_documents.2025_568.page_6.field_73", type="money", blank="zero"
    )
    line_8 = field(
        context, "ca.source_documents.2025_568.page_6.field_80", type="money", blank="zero"
    )
    return value(line_5 - line_8, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_82",
    type="money",
    mode="user_entry",
)
def schedule_m2_balance_at_beginning_of_year_entry(context):
    ev_header = embedded(
        "Schedule M-2 Analysis of Members\u2019 Capital Accounts. Use California amounts."
    )
    ev_line = embedded("1 Balance at beginning of year")
    ev_native = embedded(
        "Schedule M-2. Analysis of Members\u2019 Capital Accounts. Line 1. Balance at beginning of year."
    )
    val = fact(
        context,
        "schedule_m2_balance_at_beginning_of_year",
        type="money",
        label="Schedule M-2, line 1 balance at beginning of year",
        description="Members' capital accounts balance at the beginning of the year on Schedule M-2, line 1 using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_line, ev_native])
    return value(val, evidence=[ev_header, ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_83",
    type="money",
    mode="user_entry",
)
def schedule_m2_capital_contributed_cash_entry(context):
    ev_header = embedded(
        "Schedule M-2 Analysis of Members\u2019 Capital Accounts. Use California amounts."
    )
    ev_group = embedded("2 Capital contributed during year")
    ev_native = embedded("Line 2. Capital contributed during year. Line 2a. Cash.")
    val = fact(
        context,
        "schedule_m2_capital_contributed_cash",
        type="money",
        label="Schedule M-2, line 2a capital contributed during year (cash)",
        description="Cash capital contributed during the year reported on Schedule M-2, line 2a using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_group, ev_native])
    return value(val, evidence=[ev_header, ev_group, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_84",
    type="money",
    mode="user_entry",
)
def schedule_m2_capital_contributed_property_entry(context):
    ev_header = embedded(
        "Schedule M-2 Analysis of Members\u2019 Capital Accounts. Use California amounts."
    )
    ev_group = embedded("2 Capital contributed during year")
    ev_native = embedded("Line 2b. Property.")
    val = fact(
        context,
        "schedule_m2_capital_contributed_property",
        type="money",
        label="Schedule M-2, line 2b capital contributed during year (property)",
        description="Property capital contributed during the year reported on Schedule M-2, line 2b using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_group, ev_native])
    return value(val, evidence=[ev_header, ev_group, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_85",
    type="money",
    mode="user_entry",
)
def schedule_m2_net_income_loss_per_books_entry(context):
    ev_line = embedded("3 Net income (loss) per books")
    ev_native = embedded("Line 3. Net income (loss) per books.")
    val = fact(
        context,
        "schedule_m2_net_income_loss_per_books",
        type="money",
        label="Schedule M-2, line 3 net income (loss) per books",
        description="Net income (loss) per books reported on Schedule M-2, line 3 using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    return value(val, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_86",
    type="money",
    mode="user_entry",
)
def schedule_m2_other_increases_entry(context):
    ev_line = embedded("4 Other increases. Itemize")
    ev_native = embedded("Line 4. Other increases. Itemize.")
    val = fact(
        context,
        "schedule_m2_other_increases",
        type="money",
        label="Schedule M-2, line 4 other increases",
        description="Other increases to members' capital accounts reported on Schedule M-2, line 4 using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m2_line_4_itemized_other_increases_statement",
            type="text",
            label="Itemized statement of other increases to members' capital accounts",
            evidence=[ev_line, ev_native],
            repeatable=True,
        )
        require(
            context,
            "schedule_m2_line_4_itemized_other_increases_statement",
            evidence=[ev_line, ev_native],
        )
    return value(val, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_87",
    type="money",
    mode="calculated",
    provides="schedule_m2_total_lines_1_through_4",
)
def schedule_m2_total_lines_1_through_4(context):
    ev_line = embedded("5 Total of line 1 through line 4")
    ev_native = embedded("Line 5. Total of line 1 through line 4.")
    line_1 = field(
        context, "ca.source_documents.2025_568.page_6.field_82", type="money", blank="zero"
    )
    line_2a = field(
        context, "ca.source_documents.2025_568.page_6.field_83", type="money", blank="zero"
    )
    line_2b = field(
        context, "ca.source_documents.2025_568.page_6.field_84", type="money", blank="zero"
    )
    line_3 = field(
        context, "ca.source_documents.2025_568.page_6.field_85", type="money", blank="zero"
    )
    line_4 = field(
        context, "ca.source_documents.2025_568.page_6.field_86", type="money", blank="zero"
    )
    total = line_1 + line_2a + line_2b + line_3 + line_4
    return value(total, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_88",
    type="money",
    mode="user_entry",
)
def schedule_m2_distributions_cash_entry(context):
    ev_line = embedded("6 Distributions: a Cash")
    ev_native = embedded("Line 6. Distributions. Line 6a. Cash.")
    val = fact(
        context,
        "schedule_m2_distributions_cash",
        type="money",
        label="Schedule M-2, line 6a distributions (cash)",
        description="Cash distributions reported on Schedule M-2, line 6a using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    return value(val, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_89",
    type="money",
    mode="user_entry",
)
def schedule_m2_distributions_property_entry(context):
    ev_line = embedded("b Property")
    ev_native = embedded("Line 6b. Property.")
    val = fact(
        context,
        "schedule_m2_distributions_property",
        type="money",
        label="Schedule M-2, line 6b distributions (property)",
        description="Property distributions reported on Schedule M-2, line 6b using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    return value(val, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_90",
    type="money",
    mode="user_entry",
)
def schedule_m2_other_decreases_entry(context):
    ev_line = embedded("7 Other decreases. Itemize")
    ev_native = embedded("Line 7. Other decreases. Itemize.")
    val = fact(
        context,
        "schedule_m2_other_decreases",
        type="money",
        label="Schedule M-2, line 7 other decreases",
        description="Other decreases to members' capital accounts reported on Schedule M-2, line 7 using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_native])
    if val != dollars(0):
        supporting(
            context,
            "schedule_m2_line_7_itemized_other_decreases_statement",
            type="text",
            label="Itemized statement of other decreases to members' capital accounts",
            evidence=[ev_line, ev_native],
            repeatable=True,
        )
        require(
            context,
            "schedule_m2_line_7_itemized_other_decreases_statement",
            evidence=[ev_line, ev_native],
        )
    return value(val, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_91",
    type="money",
    mode="calculated",
    provides="schedule_m2_total_lines_6_and_7",
)
def schedule_m2_total_lines_6_and_7(context):
    ev_line = embedded("8 Total of line 6 and line 7")
    ev_native = embedded("Line 8. Total of line 6 and line 7.")
    line_6a = field(
        context, "ca.source_documents.2025_568.page_6.field_88", type="money", blank="zero"
    )
    line_6b = field(
        context, "ca.source_documents.2025_568.page_6.field_89", type="money", blank="zero"
    )
    line_7 = field(
        context, "ca.source_documents.2025_568.page_6.field_90", type="money", blank="zero"
    )
    total = line_6a + line_6b + line_7
    return value(total, evidence=[ev_line, ev_native])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_92",
    type="money",
    mode="calculated",
    provides="schedule_m2_balance_at_end_of_year",
)
def schedule_m2_balance_at_end_of_year(context):
    ev_line = embedded("9 Balance at end of year. Subtract line 8 from line 5")
    ev_native = embedded("Line 9. Balance at end of year. Subtract line 8 from line 5.")
    line_5_raw = field(context, "ca.source_documents.2025_568.page_6.field_87", type="money")
    line_8_raw = field(context, "ca.source_documents.2025_568.page_6.field_91", type="money")
    if line_5_raw is None and line_8_raw is None:
        return no_value(evidence=[ev_line, ev_native])
    line_5 = field(
        context, "ca.source_documents.2025_568.page_6.field_87", type="money", blank="zero"
    )
    line_8 = field(
        context, "ca.source_documents.2025_568.page_6.field_91", type="money", blank="zero"
    )
    return value(line_5 - line_8, evidence=[ev_line, ev_native])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_93",
    type="text",
    mode="user_entry",
)
def schedule_o_liquidated_entity_name_entry(context):
    ev_form = embedded("Name of entity liquidated (if more than one, attach a schedule)")
    ev_native = embedded(
        "Schedule O. Amounts from Liquidation used to Capitalize a Limited Liability Company. Name of entity liquidated (if more than one, attach a schedule)."
    )
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_name = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the complete names and identi\ufb01cation numbers of all entities liquidated.",
    )
    initial_return = field(context, "ca.source_documents.2025_568.page_1.field_20", type="choice")
    if initial_return != "initial_return":
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidated_entity_name",
        type="text",
        label="Name of entity liquidated",
        description="Complete name of the entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H; if more than one entity was liquidated, attach a schedule).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_name])
    return value(val, evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_name])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_94",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_c_corporation(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(1) C Corporation")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "c_corporation":
        return value(
            "c_corporation",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_95",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_s_corporation(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(2) S Corporation")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "s_corporation":
        return value(
            "s_corporation",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_96",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_partnership(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(3) Partnership")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "partnership":
        return value(
            "partnership",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_97",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_limited_partnership(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(4) Limited Partnership")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "limited_partnership":
        return value(
            "limited_partnership",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_98",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_sole_proprietor(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(5) Sole Proprietor")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "sole_proprietor":
        return value(
            "sole_proprietor",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_99",
    type="choice",
    mode="choice",
)
def schedule_o_liquidated_entity_type_farmer(context):
    ev_header = embedded("Type of entity:")
    ev_option = embedded("(6) Farmer")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_type = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Check the appropriate box for the type of entity liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_header, ev_option, ev_instr_cond])
    selected = choice(
        context,
        "schedule_o_liquidated_entity_type",
        label="Type of entity liquidated",
        description="Type of entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
        options={
            "c_corporation": "C Corporation",
            "s_corporation": "S Corporation",
            "partnership": "Partnership",
            "limited_partnership": "Limited Partnership",
            "sole_proprietor": "Sole Proprietor",
            "farmer": "Farmer",
        },
    )
    if selected == "farmer":
        return value(
            "farmer",
            evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type],
        )
    return no_value(evidence=[ev_header, ev_option, ev_instr_cond, ev_instr_type])

@field_rule(
    target="ca.source_documents.2025_568.page_6.field_100",
    type="text",
    mode="user_entry",
)
def schedule_o_liquidated_entity_fein_entry(context):
    ev_form = embedded("Entity identification number(s): FEIN")
    ev_native = embedded(
        "Entity identification number(s): Federal Employer Identification Number. Enter 9 digits."
    )
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_id = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the complete names and identi\ufb01cation numbers of all entities liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidated_entity_fein",
        type="text",
        label="Liquidated entity FEIN",
        description="Federal Employer Identification Number (FEIN) of the entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
    )
    if val is None or val == "":
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_id])
    return value(val, evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_id])


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_101",
    type="text",
    mode="user_entry",
)
def schedule_o_liquidated_entity_ssn_or_itin_entry(context):
    ev_prefix = embedded("Entity identification number(s):")
    ev_form = embedded("SSN or ITIN")
    ev_native = embedded(
        "Social Security Number or Individual Taxpayer Identification Number. Enter 9 digits."
    )
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_id = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the complete names and identi\ufb01cation numbers of all entities liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidated_entity_ssn_or_itin",
        type="text",
        label="Liquidated entity SSN or ITIN",
        description="Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN) of the entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
    )
    if val is None or val == "":
        return no_value(
            evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
        )
    return value(
        val, evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_102",
    type="text",
    mode="user_entry",
)
def schedule_o_liquidated_entity_ca_corp_number_entry(context):
    ev_prefix = embedded("Entity identification number(s):")
    ev_form = embedded("CA Corp. No.")
    ev_native = embedded("California Corporation Number. Enter 12 digits.")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_id = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the complete names and identi\ufb01cation numbers of all entities liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidated_entity_ca_corp_number",
        type="text",
        label="Liquidated entity CA Corp. No.",
        description="California Corporation Number of the entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
    )
    if val is None or val == "":
        return no_value(
            evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
        )
    return value(
        val, evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_103",
    type="text",
    mode="user_entry",
)
def schedule_o_liquidated_entity_ca_sos_file_number_entry(context):
    ev_prefix = embedded("Entity identification number(s):")
    ev_form = embedded("CA SOS File No.")
    ev_native = embedded("California Secretary of State File Number. Enter 12 Digits.")
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_id = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the complete names and identi\ufb01cation numbers of all entities liquidated.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidated_entity_ca_sos_file_number",
        type="text",
        label="Liquidated entity CA SOS File No.",
        description="California Secretary of State File Number of the entity liquidated to capitalize the LLC on Schedule O (applicable if Initial return is checked in Question H).",
    )
    if val is None or val == "":
        return no_value(
            evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
        )
    return value(
        val, evidence=[ev_prefix, ev_form, ev_native, ev_instr_cond, ev_instr_id]
    )


@field_rule(
    target="ca.source_documents.2025_568.page_6.field_104",
    type="money",
    mode="user_entry",
)
def schedule_o_liquidation_gains_recognized_to_capitalize_llc_entry(context):
    ev_form = embedded("Amount of liquidation gains recognized to capitalize the LLC")
    ev_native = embedded(
        "Amount of liquidation gains recognized to capitalize the LLC."
    )
    ev_instr_cond = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Complete Schedule O if \u201cinitial return\u201d is checked in Question H of Form 568.",
    )
    ev_instr_gains = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0090",
        "Include the amount of\nliquidation gains recognized in order to capitalize the LLC.",
    )
    initial_return = field(
        context, "ca.source_documents.2025_568.page_1.field_20", type="choice"
    )
    if initial_return != "initial_return":
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond])
    val = fact(
        context,
        "schedule_o_liquidation_gains_recognized_to_capitalize_llc",
        type="money",
        label="Amount of liquidation gains recognized to capitalize the LLC",
        description="Amount of liquidation gains recognized in order to capitalize the LLC reported on Schedule O (applicable if Initial return is checked in Question H).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_gains])
    return value(val, evidence=[ev_form, ev_native, ev_instr_cond, ev_instr_gains])

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_1",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_gross_profit",
)
def schedule_iw_california_gross_profit(context):
    ev_line = embedded(
        "1 a Total California income from Form 568, Schedule B, line 3. See instructions"
    )
    ev_native = embedded(
        "Schedule IW. Limited Liability Company (L L C) Income Worksheet. Line 1a. Total California income from Form 568, Schedule B, line 3. See instructions."
    )
    ev_intro = embedded(
        "Use only amounts that are from\nsources derived from or attributable to California when completing lines 1-17 of this worksheet. If your business is both within and outside of California, see\nSchedule IW instructions to assign the correct amounts to California. If the LLC is wholly within California, the total income amount is assigned to California and\nis entered beginning with line 1a."
    )
    ev_smllc_and_exclude = embedded(
        "Disregarded entities that do not meet the filing requirements to complete Schedule B or Schedule K should prepare\nSchedule IW by entering the California amounts attributable to the disregarded entity from the member\u2019s federal Schedule B, C, D, E, F (Form 1040), or additional\nschedules associated with other activities. Do not enter amounts on this worksheet that have already been reported by another LLC to determine its fee."
    )
    ev_instr_exclude = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )

    m1_yes = field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
    if m1_yes == "yes":
        is_multistate = True
    else:
        has_non_ca = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have any gross receipts or income sourced outside California?",
            description="Whether the LLC does business both within and outside California or has gross receipts or income from sources outside California.",
        )
        is_multistate = True if has_non_ca else False

    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    smllc_without_schedule_b = False
    if u1_yes == "yes":
        sb_1a = field(context, "ca.source_documents.2025_568.page_4.field_19", type="money")
        sb_1b = field(context, "ca.source_documents.2025_568.page_4.field_20", type="money")
        sa_1 = field(context, "ca.source_documents.2025_568.page_4.field_1", type="money")
        sa_2 = field(context, "ca.source_documents.2025_568.page_4.field_2", type="money")
        sa_3 = field(context, "ca.source_documents.2025_568.page_4.field_3", type="money")
        sa_4 = field(context, "ca.source_documents.2025_568.page_4.field_4", type="money")
        sa_5 = field(context, "ca.source_documents.2025_568.page_4.field_5", type="money")
        sa_7 = field(context, "ca.source_documents.2025_568.page_4.field_7", type="money")
        if (
            sb_1a is None
            and sb_1b is None
            and sa_1 is None
            and sa_2 is None
            and sa_3 is None
            and sa_4 is None
            and sa_5 is None
            and sa_7 is None
        ):
            smllc_without_schedule_b = True

    if is_multistate or smllc_without_schedule_b:
        ca_gross_profit = fact(
            context,
            "schedule_iw_ca_gross_profit_from_schedule_r_or_federal_schedules",
            type="money",
            label="California-derived gross profit (from California Schedule R market assignment or member's federal Schedule C (Form 1040))",
            description="California-derived gross profit for Schedule IW, line 1a assigned using California Schedule R / R&TC Section 25136 market assignment (for multistate LLCs) or from the sole member's federal Schedule C (Form 1040) or related federal schedules (for a disregarded SMLLC without Schedule B completed), excluding any amounts already reported by another LLC to determine its California LLC fee.",
        )
        if ca_gross_profit is None:
            return no_value(
                evidence=[ev_line, ev_native, ev_intro, ev_smllc_and_exclude, ev_instr_exclude]
            )
        return value(
            ca_gross_profit,
            evidence=[ev_line, ev_native, ev_intro, ev_smllc_and_exclude, ev_instr_exclude],
        )

    sched_b_line_3 = field(context, "ca.source_documents.2025_568.page_4.field_23", type="money")
    if sched_b_line_3 is None:
        return no_value(
            evidence=[ev_line, ev_native, ev_intro, ev_smllc_and_exclude, ev_instr_exclude]
        )

    q_s_yes = field(context, "ca.source_documents.2025_568.page_2.field_27", type="choice")
    q_z_yes = field(context, "ca.source_documents.2025_568.page_2.field_45", type="choice")
    excluded_amount = dollars(0)
    if q_s_yes == "yes" or q_z_yes == "yes":
        excluded_input = fact(
            context,
            "schedule_iw_line_1a_income_already_subject_to_another_llc_fee",
            type="money",
            label="Portion of Schedule B, line 3 gross profit already reported by another LLC for its California LLC fee",
            description="Portion of Form 568, Schedule B, line 3 gross profit already reported by another LLC to determine its California LLC fee (to be excluded from Schedule IW, line 1a).",
        )
        if excluded_input is not None:
            excluded_amount = excluded_input

    return value(
        sched_b_line_3 - excluded_amount,
        evidence=[ev_line, ev_native, ev_intro, ev_smllc_and_exclude, ev_instr_exclude],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_2",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_cost_of_goods_sold",
)
def schedule_iw_california_cost_of_goods_sold(context):
    ev_line = embedded(
        "Enter the California cost of goods sold from Form 568, Schedule B, line 2 and from federal"
    )
    ev_native = embedded(
        "Line 1b. Enter the California cost of goods sold from Form 568, Schedule B, line 2 and from federal Schedule F (Form 1040) (plus California adjustments) associated with the receipts assigned to California on lines 1a and 4."
    )
    ev_intro = embedded(
        "Use only amounts that are from\nsources derived from or attributable to California when completing lines 1-17 of this worksheet. If your business is both within and outside of California, see\nSchedule IW instructions to assign the correct amounts to California. If the LLC is wholly within California, the total income amount is assigned to California and\nis entered beginning with line 1a."
    )
    ev_smllc_and_exclude = embedded(
        "Disregarded entities that do not meet the filing requirements to complete Schedule B or Schedule K should prepare\nSchedule IW by entering the California amounts attributable to the disregarded entity from the member\u2019s federal Schedule B, C, D, E, F (Form 1040), or additional\nschedules associated with other activities. Do not enter amounts on this worksheet that have already been reported by another LLC to determine its fee."
    )
    ev_instr_exclude = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_nonneg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Lines 1b, 2b, 3b, 3c, and 17 may not be negative numbers. LLCs that are disregarded\nentities compute the \u201cTotal Income\u201d on Schedule IW. Use the applicable lines.",
    )

    m1_yes = field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
    if m1_yes == "yes":
        is_multistate = True
    else:
        has_non_ca = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have any gross receipts or income sourced outside California?",
            description="Whether the LLC does business both within and outside California or has gross receipts or income from sources outside California.",
        )
        is_multistate = True if has_non_ca else False

    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    smllc_without_schedule_a = False
    if u1_yes == "yes":
        sa_1 = field(context, "ca.source_documents.2025_568.page_4.field_1", type="money")
        sa_2 = field(context, "ca.source_documents.2025_568.page_4.field_2", type="money")
        sa_3 = field(context, "ca.source_documents.2025_568.page_4.field_3", type="money")
        sa_4 = field(context, "ca.source_documents.2025_568.page_4.field_4", type="money")
        sa_5 = field(context, "ca.source_documents.2025_568.page_4.field_5", type="money")
        sa_7 = field(context, "ca.source_documents.2025_568.page_4.field_7", type="money")
        if (
            sa_1 is None
            and sa_2 is None
            and sa_3 is None
            and sa_4 is None
            and sa_5 is None
            and sa_7 is None
        ):
            smllc_without_schedule_a = True

    if is_multistate or smllc_without_schedule_a:
        ca_cogs_b_input = fact(
            context,
            "schedule_iw_ca_cogs_from_schedule_b_line_2",
            type="money",
            label="California-assigned cost of goods sold (from federal Form 1125-A / California Schedule R or member's federal Schedule C (Form 1040))",
            description="California cost of goods sold associated with receipts assigned to California on Schedule IW, line 1a (excluding COGS associated with receipts already reported by another LLC for its California LLC fee), from federal Form 1125-A / California Schedule R for multistate LLCs or from the sole member's federal Schedule C (Form 1040) for a disregarded SMLLC without Schedule A/B completed.",
        )
        ca_cogs_b = dollars(0) if ca_cogs_b_input is None else ca_cogs_b_input
    else:
        sched_b_line_2 = field(
            context, "ca.source_documents.2025_568.page_4.field_22", type="money", blank="zero"
        )
        q_s_yes = field(context, "ca.source_documents.2025_568.page_2.field_27", type="choice")
        q_z_yes = field(context, "ca.source_documents.2025_568.page_2.field_45", type="choice")
        excluded_cogs = dollars(0)
        if q_s_yes == "yes" or q_z_yes == "yes":
            excluded_cogs_input = fact(
                context,
                "schedule_iw_line_1b_cogs_already_subject_to_another_llc_fee",
                type="money",
                label="COGS associated with receipts already reported by another LLC for its California LLC fee",
                description="Portion of Form 568, Schedule B, line 2 cost of goods sold associated with receipts already reported by another LLC to determine its California LLC fee (to be excluded from Schedule IW, line 1b).",
            )
            if excluded_cogs_input is not None:
                excluded_cogs = excluded_cogs_input
        ca_cogs_b = sched_b_line_2 - excluded_cogs

    sched_f_cogs_input = fact(
        context,
        "schedule_iw_ca_cogs_from_federal_schedule_f",
        type="money",
        label="California cost of goods sold from federal Schedule F (Form 1040) (plus California adjustments) associated with line 4",
        description="California cost of goods sold from federal Schedule F (Form 1040), plus California adjustments, associated with farm receipts assigned to California on Schedule IW, line 4.",
    )
    ca_cogs_f = dollars(0) if sched_f_cogs_input is None else sched_f_cogs_input

    total = max(dollars(0), ca_cogs_b + ca_cogs_f)
    return value(
        total,
        evidence=[
            ev_line,
            ev_native,
            ev_intro,
            ev_smllc_and_exclude,
            ev_instr_exclude,
            ev_nonneg,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_3",
    type="money",
    mode="user_entry",
)
def schedule_iw_disregarded_entity_gross_income_entry(context):
    ev_part_1 = embedded(
        "2 a If the answer to Question U(1) on Form 568 Side 2, is \u201cYes\u201d, include the gross income of this"
    )
    ev_part_2 = embedded("disregarded entity that is not included in lines 1 and 8 through 16")
    ev_native = embedded(
        "Line 2a. If the answer to Question U(1) on Form 568 Side 2, is \u201cYes\u201d, include the gross income of this disregarded entity that is not included in lines 1 and 8 through 16."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_part_1, ev_part_2, ev_native])
    val = fact(
        context,
        "schedule_iw_disregarded_entity_gross_income",
        type="money",
        label="Schedule IW, line 2a gross income of disregarded entity not included in lines 1 and 8 through 16",
        description="California-sourced gross income of this disregarded entity that is not included in Schedule IW, lines 1 and 8 through 16 (excluding amounts already reported by another LLC to determine its fee).",
    )
    if val is None:
        return no_value(evidence=[ev_part_1, ev_part_2, ev_native, ev_instr])
    return value(val, evidence=[ev_part_1, ev_part_2, ev_native, ev_instr])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_4",
    type="money",
    mode="user_entry",
)
def schedule_iw_disregarded_entity_cost_of_goods_sold_entry(context):
    ev_part_1 = embedded(
        "b Enter the cost of goods sold of disregarded entities associated with the receipts assigned to"
    )
    ev_part_2 = embedded("California on line 2a")
    ev_native = embedded(
        "Line 2b. Enter the cost of goods sold of disregarded entities associated with the receipts assigned to California on line 2a."
    )
    ev_nonneg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Lines 1b, 2b, 3b, 3c, and 17 may not be negative numbers. LLCs that are disregarded\nentities compute the \u201cTotal Income\u201d on Schedule IW. Use the applicable lines.",
    )
    u1_yes = field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
    if u1_yes != "yes":
        return no_value(evidence=[ev_part_1, ev_part_2, ev_native])
    val = fact(
        context,
        "schedule_iw_disregarded_entity_cost_of_goods_sold",
        type="money",
        label="Schedule IW, line 2b cost of goods sold of disregarded entities associated with line 2a",
        description="Cost of goods sold of disregarded entities associated with the receipts assigned to California on Schedule IW, line 2a (may not be a negative number).",
    )
    if val is None:
        return no_value(evidence=[ev_part_1, ev_part_2, ev_native, ev_nonneg])
    return value(max(dollars(0), val), evidence=[ev_part_1, ev_part_2, ev_native, ev_nonneg])

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_5",
    type="money",
    mode="user_entry",
)
def schedule_iw_distributive_share_ordinary_income_entry(context):
    ev_form = embedded(
        "Line 3a. LLC\u2019s distributive share of ordinary income from pass-through entities."
    )
    ev_pass_through = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        'Pass-through Entities. LLCs with ownership interest in a pass-through entity, other\nthan an LLC, must report their distributive share of the pass-through entity\u2019s "Total\nIncome from all sources derived from or attributable to this state."',
    )
    ev_exclude = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    val = fact(
        context,
        "schedule_iw_distributive_share_ordinary_income",
        type="money",
        label="LLC's distributive share of ordinary income from pass-through entities",
        description="LLC's distributive share of California-sourced ordinary income from pass-through entities other than LLCs whose income was already subject to the California LLC fee.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_pass_through, ev_exclude])
    return value(val, evidence=[ev_form, ev_pass_through, ev_exclude])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_6",
    type="money",
    mode="user_entry",
)
def schedule_iw_distributive_share_cost_of_goods_sold_entry(context):
    ev_form = embedded(
        "Line 3b. Enter the LLC\u2019s distributive share of cost of goods sold from other pass-through entities associated with the receipt assigned to California on line 3a (see Schedule K-1s (565), Table 3, line 1a)."
    )
    ev_table_3 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Sum of all Table 3, lines 1a, add to line 3b",
    )
    ev_nonneg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Lines 1b, 2b, 3b, 3c, and 17 may not be negative numbers.",
    )
    val = fact(
        context,
        "schedule_iw_distributive_share_cost_of_goods_sold",
        type="money",
        label="LLC's distributive share of cost of goods sold from other pass-through entities",
        description="LLC's distributive share of cost of goods sold from other pass-through entities associated with the receipts assigned to California on Schedule IW, line 3a, including the sum of all Schedule K-1 (565), Table 3, line 1a amounts (may not be negative).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_table_3, ev_nonneg])
    return value(max(dollars(0), val), evidence=[ev_form, ev_table_3, ev_nonneg])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_7",
    type="money",
    mode="user_entry",
)
def schedule_iw_distributive_share_deductions_entry(context):
    ev_form = embedded(
        "Line 3c. Enter the LLC\u2019s distributive share of deductions from other pass-through entities associated with the receipt assigned to California on line 3a (see Schedule K-1s (565), Table 3, line 1b)."
    )
    ev_table_3 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Sum of all Table 3, lines 1b, add to line 3c",
    )
    ev_nonneg = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Lines 1b, 2b, 3b, 3c, and 17 may not be negative numbers.",
    )
    val = fact(
        context,
        "schedule_iw_distributive_share_deductions",
        type="money",
        label="LLC's distributive share of deductions from other pass-through entities",
        description="LLC's distributive share of deductions from other pass-through entities associated with the receipts assigned to California on Schedule IW, line 3a, including the sum of all Schedule K-1 (565), Table 3, line 1b amounts (may not be negative).",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_table_3, ev_nonneg])
    return value(max(dollars(0), val), evidence=[ev_form, ev_table_3, ev_nonneg])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_8",
    type="money",
    mode="user_entry",
)
def schedule_iw_gross_farm_income_entry(context):
    ev_form = embedded(
        "Line 4. Add gross farm income from federal Schedule F (Form 1040). Use California amounts."
    )
    val = fact(
        context,
        "schedule_iw_gross_farm_income",
        type="money",
        label="Gross farm income from federal Schedule F (Form 1040), California amounts",
        description="California-sourced gross farm income from federal Schedule F (Form 1040) using California amounts.",
    )
    if val is None:
        return no_value(evidence=[ev_form])
    return value(val, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_9",
    type="money",
    mode="calculated",
    provides="schedule_iw_other_income",
)
def schedule_iw_other_income_line_5(context):
    ev_form = embedded(
        "Line 5. Enter the total of other income (not loss) from Form 568, Schedule B, line 10."
    )
    ev_exclude_llc_fee = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_worldwide = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Use worldwide amounts determined under California law when completing these\nlines.",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_b_line_10 = field(
        context, "ca.source_documents.2025_568.page_4.field_30", type="money"
    )

    if is_multistate or (u1_yes and sched_b_line_10 is None):
        base_other_income = fact(
            context,
            "schedule_iw_ca_other_income_line_5",
            type="money",
            label="California-derived other income (not loss) from federal Form 1065 / Form 568, Schedule B, line 10",
            description="California-derived trade or business other income (not loss) for Schedule IW, line 5, excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        base_other_income = sched_b_line_10
        if base_other_income is not None and base_other_income > dollars(0):
            s_yes = (
                field(
                    context,
                    "ca.source_documents.2025_568.page_2.field_27",
                    type="choice",
                )
                == "yes"
            )
            z_yes = (
                field(
                    context,
                    "ca.source_documents.2025_568.page_2.field_45",
                    type="choice",
                )
                == "yes"
            )
            if s_yes or z_yes:
                already_subject = fact(
                    context,
                    "schedule_iw_other_income_already_subject_to_llc_fee",
                    type="money",
                    label="Portion of Form 568, Schedule B, line 10 other income already subject to the LLC fee by another LLC",
                    description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule B, line 10 that were already subject to the California LLC fee.",
                )
                excluded = (
                    dollars(0)
                    if already_subject is None
                    else max(dollars(0), already_subject)
                )
            else:
                excluded = dollars(0)
        else:
            excluded = dollars(0)

    if base_other_income is None:
        return no_value(
            evidence=[ev_form, ev_exclude_llc_fee, ev_smllc, ev_worldwide]
        )
    ca_other_income = base_other_income - excluded
    if ca_other_income <= dollars(0):
        return no_value(
            evidence=[ev_form, ev_exclude_llc_fee, ev_smllc, ev_worldwide]
        )
    return value(
        ca_other_income,
        evidence=[ev_form, ev_exclude_llc_fee, ev_smllc, ev_worldwide],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_10",
    type="money",
    mode="calculated",
    provides="schedule_iw_total_gains_d1",
)
def schedule_iw_total_gains_d1_line_6(context):
    ev_form = embedded(
        "Line 6. Enter the total gains (not losses) from Form 568, Schedule B, line 8."
    )
    ev_ca_sources = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0050",
        "Use only amounts that are from sources derived from or attributable to California\nwhen completing lines 1-17 of this worksheet. If the LLC business is wholly within\nCalifornia, the total income amount is assigned to California and is entered on\nSchedule IW. If the LLC conducts business within and outside of California, the LLC\nmust assign its total income, item by item, to California based on the following\nrules:",
    )
    ev_exclude_llc_fee = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0049",
        "Disregarded entities that do not meet the \ufb01ling requirements to complete Schedule\nB or Schedule K should prepare Schedule IW by entering the California amounts\nattributable to the disregarded entity from the member\u2019s federal Schedule B, C, D,\nE, F (Form 1040), or additional schedules associated with other activities.",
    )
    ev_worldwide = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0086",
        "Use worldwide amounts determined under California law when completing these\nlines.",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_b_line_8 = field(
        context, "ca.source_documents.2025_568.page_4.field_28", type="money"
    )

    if is_multistate or (u1_yes and sched_b_line_8 is None):
        base_gains = fact(
            context,
            "schedule_iw_ca_total_gains_d1_line_6",
            type="money",
            label="California-derived total ordinary gains (not losses) from Schedule D-1 / federal Form 4797",
            description="California-derived total gains (not losses) from sales of business property reported on Schedule D-1 (or federal Form 4797 / member's federal schedules for a disregarded entity) for Schedule IW, line 6, excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        base_gains = sched_b_line_8
        if base_gains is not None and base_gains > dollars(0):
            s_yes = (
                field(
                    context,
                    "ca.source_documents.2025_568.page_2.field_27",
                    type="choice",
                )
                == "yes"
            )
            z_yes = (
                field(
                    context,
                    "ca.source_documents.2025_568.page_2.field_45",
                    type="choice",
                )
                == "yes"
            )
            if s_yes or z_yes:
                already_subject = fact(
                    context,
                    "schedule_iw_total_gains_d1_already_subject_to_llc_fee",
                    type="money",
                    label="Portion of Form 568, Schedule B, line 8 gains already subject to the LLC fee by another LLC",
                    description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule B, line 8 (from Schedule D-1) that were already subject to the California LLC fee.",
                )
                excluded = (
                    dollars(0)
                    if already_subject is None
                    else max(dollars(0), already_subject)
                )
            else:
                excluded = dollars(0)
        else:
            excluded = dollars(0)

    if base_gains is None:
        return no_value(
            evidence=[
                ev_form,
                ev_ca_sources,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_worldwide,
            ]
        )
    ca_gains = base_gains - excluded
    if ca_gains <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_ca_sources,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_worldwide,
            ]
        )
    return value(
        ca_gains,
        evidence=[
            ev_form,
            ev_ca_sources,
            ev_exclude_llc_fee,
            ev_smllc,
            ev_worldwide,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_11",
    type="money",
    mode="calculated",
    provides="schedule_iw_total_lines_1a_through_6",
)
def schedule_iw_total_lines_1a_through_6(context):
    ev_form = embedded("Line 7. Add line 1a through line 6.")
    ev_total_income = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0049",
        "\u201cTotal income\u201d\nmeans gross income, plus the cost of goods sold that are paid or incurred in\nconnection with the trade or business of the taxpayer attributed to California.",
    )
    ev_pass_through = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Their distributive\nshare must include the matching cost of goods sold and any deductions that are\nsubtracted from gross ordinary income to obtain net ordinary income. The matching\ncost of goods sold must be entered on line 3b and any deductions on line 3c.",
    )
    line_1a = field(
        context, "ca.source_documents.2025_568.page_7.field_1", type="money", blank="zero"
    )
    line_1b = field(
        context, "ca.source_documents.2025_568.page_7.field_2", type="money", blank="zero"
    )
    line_2a = field(
        context, "ca.source_documents.2025_568.page_7.field_3", type="money", blank="zero"
    )
    line_2b = field(
        context, "ca.source_documents.2025_568.page_7.field_4", type="money", blank="zero"
    )
    line_3a = field(
        context, "ca.source_documents.2025_568.page_7.field_5", type="money", blank="zero"
    )
    line_3b = field(
        context, "ca.source_documents.2025_568.page_7.field_6", type="money", blank="zero"
    )
    line_3c = field(
        context, "ca.source_documents.2025_568.page_7.field_7", type="money", blank="zero"
    )
    line_4 = field(
        context, "ca.source_documents.2025_568.page_7.field_8", type="money", blank="zero"
    )
    line_5 = field(
        context, "ca.source_documents.2025_568.page_7.field_9", type="money", blank="zero"
    )
    line_6 = field(
        context, "ca.source_documents.2025_568.page_7.field_10", type="money", blank="zero"
    )
    total = (
        line_1a
        + line_1b
        + line_2a
        + line_2b
        + line_3a
        + line_3b
        + line_3c
        + line_4
        + line_5
        + line_6
    )
    return value(total, evidence=[ev_form, ev_total_income, ev_pass_through])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_12",
    type="money",
    mode="user_entry",
)
def schedule_iw_rental_real_estate_income_entry(context):
    ev_form = embedded(
        "Line 8. California rental real estate. Line 8a. Enter the total rental real estate income from federal Form 8825, line 20a."
    )
    ev_ca_real_prop = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "3. Sales from the sale, lease, rental, or licensing of real property if the real\nproperty is located in California.",
    )
    val = fact(
        context,
        "schedule_iw_rental_real_estate_income",
        type="money",
        label="California rental real estate income (federal Form 8825, line 20a)",
        description="Total California rental real estate gross income from federal Form 8825, line 20a for real property located in California.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_ca_real_prop])
    return value(val, evidence=[ev_form, ev_ca_real_prop])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_13",
    type="money",
    mode="user_entry",
)
def schedule_iw_gross_rents_from_k1_565_entry(context):
    ev_form = embedded(
        "Line 8b. Enter the total gross rents from all Schedule K-1s (565), Table 3, line 2."
    )
    ev_table_3 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Sum of all Table 3, lines 2, add to line 8b",
    )
    val = fact(
        context,
        "schedule_iw_gross_rents_from_k1_565",
        type="money",
        label="Total California gross rents from all Schedule K-1s (565), Table 3, line 2",
        description="Sum of all California rental real estate gross rents from Schedule K-1 (565), Table 3, line 2.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_table_3])
    return value(val, evidence=[ev_form, ev_table_3])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_14",
    type="money",
    mode="calculated",
    provides="schedule_iw_total_california_rental_real_estate",
)
def schedule_iw_total_california_rental_real_estate(context):
    ev_form = embedded("Line 8c. Add line 8a and line 8b.")
    line_8a = field(
        context, "ca.source_documents.2025_568.page_7.field_12", type="money", blank="zero"
    )
    line_8b = field(
        context, "ca.source_documents.2025_568.page_7.field_13", type="money", blank="zero"
    )
    return value(line_8a + line_8b, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_15",
    type="money",
    mode="calculated",
    provides="schedule_iw_other_california_rentals_line_9a",
)
def schedule_iw_other_california_rentals_line_9a(context):
    ev_form = embedded(
        "Line 9. Other California rentals. Line 9a. Enter the amount from Schedule K (568), line 3a."
    )
    ev_market = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "4. Sales from the rental, lease, or licensing of tangible personal property if the\nproperty is located in California.",
    )
    ev_exclude_llc_fee = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_3a_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_7", type="money"
    )
    sched_k_3a_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_8", type="money"
    )
    sched_k_3a = field(
        context, "ca.source_documents.2025_568.page_5.field_9", type="money"
    )
    sched_k_3a_blank = sched_k_3a is None or (
        sched_k_3a_fed is None and sched_k_3a_adj is None
    )

    if is_multistate or (u1_yes and sched_k_3a_blank):
        base_other_rentals = fact(
            context,
            "schedule_iw_ca_other_rentals_line_9a",
            type="money",
            label="California-derived gross income (not loss) from other rental activities (federal Form 1065, Schedule K, line 3a / federal Schedule E)",
            description="California-derived gross income (not loss) from other rental activities for Schedule IW, line 9a (from federal Form 1065, Schedule K, line 3a, Form 568, Schedule K, line 3a, or the single member's federal Schedule E), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_3a_blank:
            base_other_rentals = None
            excluded = dollars(0)
        else:
            base_other_rentals = sched_k_3a
            if base_other_rentals is not None and base_other_rentals > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_other_rentals_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 3a other rental income already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 3a that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_other_rentals is None:
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    ca_other_rentals = base_other_rentals - excluded
    if ca_other_rentals <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    return value(
        ca_other_rentals,
        evidence=[
            ev_form,
            ev_market,
            ev_exclude_llc_fee,
            ev_smllc,
            ev_sched_k,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_16",
    type="money",
    mode="user_entry",
)
def schedule_iw_other_rental_gross_income_from_k1_565_entry(context):
    ev_form = embedded(
        "Line 9b. Enter the amount from all Schedule K-1s (565), Table 3, line 3."
    )
    ev_table_3 = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Sum of all Table 3, lines 3, add to line 9b",
    )
    val = fact(
        context,
        "schedule_iw_other_rental_gross_income_from_k1_565",
        type="money",
        label="Total California other rental gross income from all Schedule K-1s (565), Table 3, line 3",
        description="Sum of all California other rental gross income amounts from Schedule K-1 (565), Table 3, line 3.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_table_3])
    return value(val, evidence=[ev_form, ev_table_3])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_17",
    type="money",
    mode="calculated",
    provides="schedule_iw_total_other_california_rentals",
)
def schedule_iw_total_other_california_rentals(context):
    ev_form = embedded("Line 9c. Add lines 9a and 9b.")
    line_9a = field(
        context, "ca.source_documents.2025_568.page_7.field_15", type="money", blank="zero"
    )
    line_9b = field(
        context, "ca.source_documents.2025_568.page_7.field_16", type="money", blank="zero"
    )
    return value(line_9a + line_9b, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_18",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_interest",
)
def schedule_iw_california_interest_line_10(context):
    ev_form = embedded(
        "Line 10. California interest. Enter the amount from Form 568, Schedule K, line 5."
    )
    ev_market = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "2. Sales of intangible property to California to the extent that the intangible\nproperty is used in California. For marketable securities, the sales are in\nCalifornia if the customer is in California.",
    )
    ev_exclude_llc_fee = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_5_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_25", type="money"
    )
    sched_k_5_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_26", type="money"
    )
    sched_k_5 = field(
        context, "ca.source_documents.2025_568.page_5.field_27", type="money"
    )
    sched_k_5_blank = sched_k_5 is None or (
        sched_k_5_fed is None and sched_k_5_adj is None
    )

    if is_multistate or (u1_yes and sched_k_5_blank):
        base_interest = fact(
            context,
            "schedule_iw_ca_interest_line_10",
            type="money",
            label="California-derived interest income (federal Form 1065, Schedule K, line 5 / federal Schedule B)",
            description="California-derived interest income for Schedule IW, line 10 (from federal Form 1065, Schedule K, line 5, Form 568, Schedule K, line 5, or the single member's federal Schedule B), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_5_blank:
            base_interest = None
            excluded = dollars(0)
        else:
            base_interest = sched_k_5
            if base_interest is not None and base_interest > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_interest_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 5 interest income already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 5 that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_interest is None:
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    ca_interest = base_interest - excluded
    if ca_interest <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    return value(
        ca_interest,
        evidence=[
            ev_form,
            ev_market,
            ev_exclude_llc_fee,
            ev_smllc,
            ev_sched_k,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_19",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_dividends",
)
def schedule_iw_california_dividends_line_11(context):
    ev_form = embedded(
        "Line 11. California dividends. Enter the amount from Form 568, Schedule K, line 6."
    )
    ev_market = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "2. Sales of intangible property to California to the extent that the intangible\nproperty is used in California. For marketable securities, the sales are in\nCalifornia if the customer is in California.",
    )
    ev_exclude_llc_fee = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0052",
        "Do not include any income on the worksheet that has already been\nsubject to the LLC fee.",
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_6_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_28", type="money"
    )
    sched_k_6_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_29", type="money"
    )
    sched_k_6 = field(
        context, "ca.source_documents.2025_568.page_5.field_30", type="money"
    )
    sched_k_6_blank = sched_k_6 is None or (
        sched_k_6_fed is None and sched_k_6_adj is None
    )

    if is_multistate or (u1_yes and sched_k_6_blank):
        base_dividends = fact(
            context,
            "schedule_iw_ca_dividends_line_11",
            type="money",
            label="California-derived dividends (federal Form 1065, Schedule K, line 6 / federal Schedule B)",
            description="California-derived dividend income for Schedule IW, line 11 (from federal Form 1065, Schedule K, line 6, Form 568, Schedule K, line 6, or the single member's federal Schedule B), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_6_blank:
            base_dividends = None
            excluded = dollars(0)
        else:
            base_dividends = sched_k_6
            if base_dividends is not None and base_dividends > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_dividends_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 6 dividends already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 6 that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_dividends is None:
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    ca_dividends = base_dividends - excluded
    if ca_dividends <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_market,
                ev_exclude_llc_fee,
                ev_smllc,
                ev_sched_k,
            ]
        )
    return value(
        ca_dividends,
        evidence=[
            ev_form,
            ev_market,
            ev_exclude_llc_fee,
            ev_smllc,
            ev_sched_k,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_20",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_royalties",
)
def schedule_iw_california_royalties_line_12(context):
    ev_form = embedded(
        "Line 12. California royalties. Enter the amount from Form 568, Schedule K, line 7."
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_7_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_31", type="money"
    )
    sched_k_7_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_32", type="money"
    )
    sched_k_7 = field(
        context, "ca.source_documents.2025_568.page_5.field_33", type="money"
    )
    sched_k_7_blank = sched_k_7 is None or (
        sched_k_7_fed is None and sched_k_7_adj is None
    )

    if is_multistate or (u1_yes and sched_k_7_blank):
        base_royalties = fact(
            context,
            "schedule_iw_ca_royalties_line_12",
            type="money",
            label="California-derived royalties (federal Form 1065, Schedule K, line 7 / federal Schedule E)",
            description="California-derived royalty income for Schedule IW, line 12 (from federal Form 1065, Schedule K, line 7, Form 568, Schedule K, line 7, or the single member's federal Schedule E), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_7_blank:
            base_royalties = None
            excluded = dollars(0)
        else:
            base_royalties = sched_k_7
            if base_royalties is not None and base_royalties > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_royalties_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 7 royalties already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 7 that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_royalties is None:
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    ca_royalties = base_royalties - excluded
    if ca_royalties <= dollars(0):
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    return value(ca_royalties, evidence=[ev_form, ev_smllc, ev_sched_k])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_21",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_capital_gains",
)
def schedule_iw_california_capital_gains_entry(context):
    ev_form = embedded(
        "Line 13. California capital gains. Enter the capital gains (not losses) included in the amounts from Form 568, Schedule K, lines 8 and 9."
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )
    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True
    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    net_st = semantic_value(context, "net_short_term_capital_gain_loss", type="money")
    net_lt = semantic_value(context, "net_long_term_capital_gain_loss", type="money")
    has_sched_d = net_st is not None or net_lt is not None

    if not is_multistate and has_sched_d:
        gross_gains = dollars(0)
        st_rows = [
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_1", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_2", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_3", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_4", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_5", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_6", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_7", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_8", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_9", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_10", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_11", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_12", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_13", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_14", type="money", blank="zero"),
            semantic_value(context, "short_term_capital_gain_loss.gain_or_loss_row_15", type="money", blank="zero"),
        ]
        for r in st_rows:
            if r > dollars(0):
                gross_gains = gross_gains + r
        st_l1_tot = semantic_value(context, "short_term_capital_gain_loss_line_1_total", type="money", blank="zero")
        st_inst = semantic_value(context, "schedule_d_568.short_term_installment_sale_gain", type="money", blank="zero")
        if st_inst > dollars(0):
            gross_gains = gross_gains + st_inst
        if net_st is not None:
            st_res = net_st - st_l1_tot - st_inst
            if st_res > dollars(0):
                gross_gains = gross_gains + st_res

        lt_rows = [
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_1", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_2", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_3", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_4", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_5", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_6", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_7", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_8", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_9", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_10", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_11", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_12", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_13", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_14", type="money", blank="zero"),
            semantic_value(context, "long_term_capital_gain_loss.gain_or_loss_row_15", type="money", blank="zero"),
        ]
        for r in lt_rows:
            if r > dollars(0):
                gross_gains = gross_gains + r
        lt_l5_tot = semantic_value(context, "long_term_capital_gain_loss_line_5_total", type="money", blank="zero")
        lt_inst = semantic_value(context, "long_term_capital_gain_from_installment_sales", type="money", blank="zero")
        if lt_inst > dollars(0):
            gross_gains = gross_gains + lt_inst
        if net_lt is not None:
            lt_l7_raw = fact(context, "share_of_net_long_term_capital_gain_loss", type="money", label="Share of net long-term capital gain (loss) from other pass-through entities")
            lt_l8_raw = fact(context, "capital_gain_distributions", type="money", label="Capital gain distributions")
            lt_l7 = lt_l7_raw if lt_l7_raw is not None else dollars(0)
            lt_l8 = lt_l8_raw if lt_l8_raw is not None else dollars(0)
            if lt_l7 > dollars(0):
                gross_gains = gross_gains + lt_l7
            if lt_l8 > dollars(0):
                gross_gains = gross_gains + lt_l8
            lt_res = net_lt - lt_l5_tot - lt_inst - lt_l7 - lt_l8
            if lt_res > dollars(0):
                gross_gains = gross_gains + lt_res

        excluded = dollars(0)
        if gross_gains > dollars(0):
            s_yes = field(context, "ca.source_documents.2025_568.page_2.field_27", type="choice") == "yes"
            z_yes = field(context, "ca.source_documents.2025_568.page_2.field_45", type="choice") == "yes"
            if s_yes or z_yes:
                already_subject = fact(
                    context,
                    "schedule_iw_capital_gains_already_subject_to_llc_fee",
                    type="money",
                    label="Capital gains already reported by another LLC to determine its California LLC fee",
                )
                if already_subject is not None and already_subject > dollars(0):
                    excluded = already_subject
        net_result = gross_gains - excluded
        if net_result <= dollars(0):
            return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
        return value(net_result, evidence=[ev_form, ev_smllc, ev_sched_k])

    if not is_multistate and not u1_yes:
        k8d = field(context, "ca.source_documents.2025_568.page_5.field_36", type="money")
        k9d = field(context, "ca.source_documents.2025_568.page_5.field_39", type="money")
        if (k8d is not None or k9d is not None) and (k8d is None or k8d >= dollars(0)) and (k9d is None or k9d >= dollars(0)):
            gross_k = (k8d if k8d is not None else dollars(0)) + (k9d if k9d is not None else dollars(0))
            if gross_k > dollars(0):
                excluded = dollars(0)
                s_yes = field(context, "ca.source_documents.2025_568.page_2.field_27", type="choice") == "yes"
                z_yes = field(context, "ca.source_documents.2025_568.page_2.field_45", type="choice") == "yes"
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_capital_gains_already_subject_to_llc_fee",
                        type="money",
                        label="Capital gains already reported by another LLC to determine its California LLC fee",
                    )
                    if already_subject is not None and already_subject > dollars(0):
                        excluded = already_subject
                net_k = gross_k - excluded
                if net_k > dollars(0):
                    return value(net_k, evidence=[ev_form, ev_smllc, ev_sched_k])
                return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])

    val = fact(
        context,
        "schedule_iw_ca_capital_gains_line_13",
        type="money",
        label="California capital gains (not losses) from Form 568, Schedule K, lines 8 and 9",
        description="California-derived capital gains (excluding capital losses and any amounts already subject to the California LLC fee) included in Form 568, Schedule K, lines 8 and 9.",
    )
    if val is None or val <= dollars(0):
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    return value(val, evidence=[ev_form, ev_smllc, ev_sched_k])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_22",
    type="money",
    mode="calculated",
    provides="schedule_iw_california_1231_gains",
)
def schedule_iw_california_1231_gains_line_14(context):
    ev_form = embedded(
        "Line 14. California 1231 gains. Enter the amount of total gains (not losses) from Form 568, Schedule K, line 10a."
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_10a_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_40", type="money"
    )
    sched_k_10a_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_41", type="money"
    )
    sched_k_10a = field(
        context, "ca.source_documents.2025_568.page_5.field_42", type="money"
    )
    sched_k_10a_blank = sched_k_10a is None or (
        sched_k_10a == dollars(0)
        and sched_k_10a_fed is None
        and sched_k_10a_adj is None
    )

    if is_multistate or (u1_yes and sched_k_10a_blank):
        base_1231_gains = fact(
            context,
            "schedule_iw_ca_1231_gains_line_14",
            type="money",
            label="California-derived total IRC Section 1231 gains (not losses) (federal Form 1065, Schedule K, line 10 / federal Form 4797)",
            description="California-derived total IRC Section 1231 gains (not losses) for Schedule IW, line 14 (from federal Form 1065, Schedule K, line 10, Form 568, Schedule K, line 10a, or the single member's federal Form 4797), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_10a_blank:
            base_1231_gains = None
            excluded = dollars(0)
        else:
            base_1231_gains = sched_k_10a
            if base_1231_gains is not None and base_1231_gains > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_1231_gains_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 10a Section 1231 gains already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 10a that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_1231_gains is None:
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    ca_1231_gains = base_1231_gains - excluded
    if ca_1231_gains <= dollars(0):
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    return value(ca_1231_gains, evidence=[ev_form, ev_smllc, ev_sched_k])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_23",
    type="money",
    mode="calculated",
    provides="schedule_iw_other_california_portfolio_income",
)
def schedule_iw_other_california_portfolio_income_line_15(context):
    ev_form = embedded(
        "Line 15. Other California portfolio income (not loss). Enter the amount from Form 568 Schedule K, line 11a."
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_11a_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_46", type="money"
    )
    sched_k_11a_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_47", type="money"
    )
    sched_k_11a = field(
        context, "ca.source_documents.2025_568.page_5.field_48", type="money"
    )
    sched_k_11a_blank = sched_k_11a is None or (
        sched_k_11a_fed is None and sched_k_11a_adj is None
    )

    if is_multistate or (u1_yes and sched_k_11a_blank):
        base_portfolio_income = fact(
            context,
            "schedule_iw_ca_other_portfolio_income_line_15",
            type="money",
            label="California-derived other portfolio income (not loss) (federal Form 1065, Schedule K, line 11 / federal Schedule B or E)",
            description="California-derived other portfolio income (not loss) for Schedule IW, line 15 (from federal Form 1065, Schedule K, line 11, Form 568, Schedule K, line 11a, or the single member's federal schedules), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_11a_blank:
            base_portfolio_income = None
            excluded = dollars(0)
        else:
            base_portfolio_income = sched_k_11a
            if base_portfolio_income is not None and base_portfolio_income > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_other_portfolio_income_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 11a other portfolio income already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 11a that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_portfolio_income is None:
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    ca_portfolio_income = base_portfolio_income - excluded
    if ca_portfolio_income <= dollars(0):
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    return value(ca_portfolio_income, evidence=[ev_form, ev_smllc, ev_sched_k])


@field_rule(
    target="ca.source_documents.2025_568.page_7.field_24",
    type="money",
    mode="calculated",
    provides="schedule_iw_other_california_income",
)
def schedule_iw_other_california_income_line_16(context):
    ev_form = embedded(
        "Line 16. Other California income (not loss) not included in line 5. Enter the amount from Form 568, Schedule K, line 11b."
    )
    ev_smllc = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0084",
        "If the single member of the LLC signs the consent, only complete Form 568, Side 1,\nSide 2, Side 3, Side 7 (Schedule IW), and pay the amount due.",
    )
    ev_sched_k = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0109",
        "Schedule K (568) must include all income and losses from the LLC activities as\ndetermined under California laws and regulations. Any differences reported\nbetween the federal and California amounts should be related to differences in the\ntax laws. Do not apply the apportionment formula to the income or losses on\nSchedule K (568).",
    )

    m1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_11", type="choice")
        == "yes"
    )
    is_multistate = m1_yes
    if not is_multistate:
        has_non_ca_receipts = fact(
            context,
            "llc_has_non_california_gross_receipts",
            type="boolean",
            label="Does the LLC have gross receipts from outside California?",
            description="Whether the LLC has gross receipts or sales sourced outside California (multistate operations).",
        )
        if has_non_ca_receipts:
            is_multistate = True

    u1_yes = (
        field(context, "ca.source_documents.2025_568.page_2.field_31", type="choice")
        == "yes"
    )
    sched_k_11b_fed = field(
        context, "ca.source_documents.2025_568.page_5.field_49", type="money"
    )
    sched_k_11b_adj = field(
        context, "ca.source_documents.2025_568.page_5.field_50", type="money"
    )
    sched_k_11b = field(
        context, "ca.source_documents.2025_568.page_5.field_51", type="money"
    )
    sched_k_11b_blank = sched_k_11b is None or (
        sched_k_11b_fed is None and sched_k_11b_adj is None
    )

    if is_multistate or (u1_yes and sched_k_11b_blank):
        base_other_income = fact(
            context,
            "schedule_iw_ca_other_income_line_16",
            type="money",
            label="California-derived other income (not loss) not included in line 5 (federal Form 1065, Schedule K, line 11 / federal Schedule 1)",
            description="California-derived other income (not loss) not included on Schedule IW, line 5, for Schedule IW, line 16 (from federal Form 1065, Schedule K, line 11, Form 568, Schedule K, line 11b, or the single member's federal schedules), excluding losses and any amount already reported by another LLC to determine its California LLC fee.",
        )
        excluded = dollars(0)
    else:
        if sched_k_11b_blank:
            base_other_income = None
            excluded = dollars(0)
        else:
            base_other_income = sched_k_11b
            if base_other_income is not None and base_other_income > dollars(0):
                s_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_27",
                        type="choice",
                    )
                    == "yes"
                )
                z_yes = (
                    field(
                        context,
                        "ca.source_documents.2025_568.page_2.field_45",
                        type="choice",
                    )
                    == "yes"
                )
                if s_yes or z_yes:
                    already_subject = fact(
                        context,
                        "schedule_iw_other_income_line_16_already_subject_to_llc_fee",
                        type="money",
                        label="Portion of Form 568, Schedule K, line 11b other income already subject to the LLC fee by another LLC",
                        description="Allocations, distributions, or gains from another LLC included on Form 568, Schedule K, line 11b that were already subject to the California LLC fee.",
                    )
                    excluded = (
                        dollars(0)
                        if already_subject is None
                        else max(dollars(0), already_subject)
                    )
                else:
                    excluded = dollars(0)
            else:
                excluded = dollars(0)

    if base_other_income is None:
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    ca_other_income = base_other_income - excluded
    if ca_other_income <= dollars(0):
        return no_value(evidence=[ev_form, ev_smllc, ev_sched_k])
    return value(ca_other_income, evidence=[ev_form, ev_smllc, ev_sched_k])

@field_rule(
    target="ca.source_documents.2025_568.page_7.field_25",
    type="money",
    mode="calculated",
    provides="schedule_iw_total_california_income",
)
def schedule_iw_total_california_income_line_17(context):
    ev_line = embedded(
        "17 Total California income. Add lines 7, 8c, 9c, 10, 11, 12, 13, 14, 15, and 16. Line 17 may not be a negative number."
    )
    ev_zero = embedded(
        "Enter here and on Form 568, Side 1, line 1. If less than zero enter -0-"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0053",
        "Enter the LLC’s “Total California Income” as computed on line 17 of Schedule IW.\nThe amount entered on Form 568, line 1, may not be a negative number.",
    )
    line_7 = field(
        context, "ca.source_documents.2025_568.page_7.field_11", type="money", blank="zero"
    )
    line_8c = field(
        context, "ca.source_documents.2025_568.page_7.field_14", type="money", blank="zero"
    )
    line_9c = field(
        context, "ca.source_documents.2025_568.page_7.field_17", type="money", blank="zero"
    )
    line_10 = field(
        context, "ca.source_documents.2025_568.page_7.field_18", type="money", blank="zero"
    )
    line_11 = field(
        context, "ca.source_documents.2025_568.page_7.field_19", type="money", blank="zero"
    )
    line_12 = field(
        context, "ca.source_documents.2025_568.page_7.field_20", type="money", blank="zero"
    )
    line_13 = field(
        context, "ca.source_documents.2025_568.page_7.field_21", type="money", blank="zero"
    )
    line_14 = field(
        context, "ca.source_documents.2025_568.page_7.field_22", type="money", blank="zero"
    )
    line_15 = field(
        context, "ca.source_documents.2025_568.page_7.field_23", type="money", blank="zero"
    )
    line_16 = field(
        context, "ca.source_documents.2025_568.page_7.field_24", type="money", blank="zero"
    )
    total = (
        line_7
        + line_8c
        + line_9c
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
    )
    return value(max(dollars(0), total), evidence=[ev_line, ev_zero, ev_instr])
