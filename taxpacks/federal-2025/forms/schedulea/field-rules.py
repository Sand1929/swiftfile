@field_rule(target="federal.source_documents.f1040sa.page_1.field_1", type="text", mode="copied")
def name_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on Form 1040 or 1040-SR")
    if name is None:
        return no_value(evidence=[embedded("Name(s) shown on Form 1040 or 1040-SR")])
    return value(name, evidence=[embedded("Name(s) shown on Form 1040 or 1040-SR")])

@field_rule(target="federal.source_documents.f1040sa.page_1.field_2", type="text", mode="copied")
def your_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    if ssn is None:
        return no_value(evidence=[embedded("Your social security number")])
    return value(ssn, evidence=[embedded("Your social security number")])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_3",
    type="money",
    mode="calculated",
    provides="medical_and_dental_expenses",
)
def medical_and_dental_expenses(context):
    doc_evidence = instruction(
        "federal.source_documents.i1040sca.section_0005",
        "Enter the total of your medical and dental expenses after you\nreduce these expenses by any payments received from\ninsurance or other sources.",
    )
    ltc_evidence = instruction(
        "federal.source_documents.i1040sca.section_0005",
        "Limit on long-term care premiums you can include. The\namount you can include for qualified long-term care insurance\ncontracts (as defined in Pub. 502) depends on the age at the end\nof 2025 of the person for whom the premiums were paid. See the\nfollowing chart for details.",
    )
    form_evidence = embedded("Medical and dental expenses (see instructions)")

    other_expenses = record(
        context,
        "other_medical_and_dental_expenses",
        type="money",
        label="Medical and dental expenses other than qualified long-term care insurance premiums",
    )

    total_medical = None
    if other_expenses is not None:
        total_medical = other_expenses

    # Covered persons 1-5: only ask age & apply age-based cap when LTC premiums are actually paid.
    p1_premiums = record(
        context,
        "long_term_care_premiums_paid.person_1",
        type="money",
        label="Qualified long-term care insurance premiums paid for person 1",
    )
    if p1_premiums is not None and p1_premiums > dollars(0):
        p1_age = fact(
            context,
            "long_term_care_covered_person_age.person_1",
            type="whole_number",
            label="Covered person 1 age at the end of 2025",
        )
        if p1_age is not None:
            p1_limit = lookup(
                context,
                "federal.schedulea.long_term_care_premiums_limit",
                keys=[p1_age],
                type="money",
                column="max_amount",
            )
            if p1_limit is not None:
                capped1 = min(p1_premiums, p1_limit)
                total_medical = capped1 if total_medical is None else total_medical + capped1

    p2_premiums = record(
        context,
        "long_term_care_premiums_paid.person_2",
        type="money",
        label="Qualified long-term care insurance premiums paid for person 2",
    )
    if p2_premiums is not None and p2_premiums > dollars(0):
        p2_age = fact(
            context,
            "long_term_care_covered_person_age.person_2",
            type="whole_number",
            label="Covered person 2 age at the end of 2025",
        )
        if p2_age is not None:
            p2_limit = lookup(
                context,
                "federal.schedulea.long_term_care_premiums_limit",
                keys=[p2_age],
                type="money",
                column="max_amount",
            )
            if p2_limit is not None:
                capped2 = min(p2_premiums, p2_limit)
                total_medical = capped2 if total_medical is None else total_medical + capped2

    p3_premiums = record(
        context,
        "long_term_care_premiums_paid.person_3",
        type="money",
        label="Qualified long-term care insurance premiums paid for person 3",
    )
    if p3_premiums is not None and p3_premiums > dollars(0):
        p3_age = fact(
            context,
            "long_term_care_covered_person_age.person_3",
            type="whole_number",
            label="Covered person 3 age at the end of 2025",
        )
        if p3_age is not None:
            p3_limit = lookup(
                context,
                "federal.schedulea.long_term_care_premiums_limit",
                keys=[p3_age],
                type="money",
                column="max_amount",
            )
            if p3_limit is not None:
                capped3 = min(p3_premiums, p3_limit)
                total_medical = capped3 if total_medical is None else total_medical + capped3

    p4_premiums = record(
        context,
        "long_term_care_premiums_paid.person_4",
        type="money",
        label="Qualified long-term care insurance premiums paid for person 4",
    )
    if p4_premiums is not None and p4_premiums > dollars(0):
        p4_age = fact(
            context,
            "long_term_care_covered_person_age.person_4",
            type="whole_number",
            label="Covered person 4 age at the end of 2025",
        )
        if p4_age is not None:
            p4_limit = lookup(
                context,
                "federal.schedulea.long_term_care_premiums_limit",
                keys=[p4_age],
                type="money",
                column="max_amount",
            )
            if p4_limit is not None:
                capped4 = min(p4_premiums, p4_limit)
                total_medical = capped4 if total_medical is None else total_medical + capped4

    p5_premiums = record(
        context,
        "long_term_care_premiums_paid.person_5",
        type="money",
        label="Qualified long-term care insurance premiums paid for person 5",
    )
    if p5_premiums is not None and p5_premiums > dollars(0):
        p5_age = fact(
            context,
            "long_term_care_covered_person_age.person_5",
            type="whole_number",
            label="Covered person 5 age at the end of 2025",
        )
        if p5_age is not None:
            p5_limit = lookup(
                context,
                "federal.schedulea.long_term_care_premiums_limit",
                keys=[p5_age],
                type="money",
                column="max_amount",
            )
            if p5_limit is not None:
                capped5 = min(p5_premiums, p5_limit)
                total_medical = capped5 if total_medical is None else total_medical + capped5

    if total_medical is None:
        return no_value(evidence=[form_evidence, doc_evidence])

    return value(total_medical, evidence=[form_evidence, doc_evidence, ltc_evidence])

@field_rule(target='federal.source_documents.f1040sa.page_1.field_4', type='money', mode='copied')
def adjusted_gross_income_line_2(context):
    agi = semantic_value(context, 'adjusted_gross_income', type='money')
    evidence = [embedded('Enter amount from Form 1040 or 1040-SR,'), embedded('line 11b')]
    if agi is None:
        return no_value(evidence=[embedded('Enter amount from Form 1040 or 1040-SR,'), embedded('line 11b')])
    return value(agi, evidence=[embedded('Enter amount from Form 1040 or 1040-SR,'), embedded('line 11b')])

@field_rule(target='federal.source_documents.f1040sa.page_1.field_5', type='money', mode='calculated', provides='medical_deduction_floor')
def medical_deduction_floor_line_3(context):
    line_2 = field(context, 'federal.source_documents.f1040sa.page_1.field_4', type='money')
    evidence = [embedded('Multiply line 2 by 7.5% (0.075)')]
    if line_2 is None:
        return no_value(evidence=[embedded('Multiply line 2 by 7.5% (0.075)')])
    floor = max(dollars(0), round_cents(line_2 * 0.075))
    return value(floor, evidence=[embedded('Multiply line 2 by 7.5% (0.075)')])

@field_rule(target='federal.source_documents.f1040sa.page_1.field_6', type='money', mode='calculated', provides='deductible_medical_and_dental_expenses')
def deductible_medical_and_dental_expenses_line_4(context):
    line_1 = field(context, 'federal.source_documents.f1040sa.page_1.field_3', type='money')
    line_3 = field(context, 'federal.source_documents.f1040sa.page_1.field_5', type='money')
    evidence = [embedded('Subtract line 3 from line 1. If line 3 is more than line 1, enter -0-')]
    if line_1 is None or line_3 is None:
        return no_value(evidence=[embedded('Subtract line 3 from line 1. If line 3 is more than line 1, enter -0-')])
    if line_3 >= line_1:
        return value(dollars(0), evidence=[embedded('Subtract line 3 from line 1. If line 3 is more than line 1, enter -0-')])
    return value(line_1 - line_3, evidence=[embedded('Subtract line 3 from line 1. If line 3 is more than line 1, enter -0-')])

@field_rule(target="federal.source_documents.f1040sa.page_1.field_7", type="boolean", mode="user_entry")
def elect_general_sales_taxes_box(context):
    elected = fact(
        context,
        "elect_general_sales_taxes_checkbox",
        type="boolean",
        label="Deduct general sales taxes instead of income taxes?",
        description="Check if you elect to deduct state and local general sales taxes instead of state and local income taxes. You can't deduct both.",
    )
    form_quote = embedded("If you elect to include general sales taxes instead")
    instr_quote = instruction(
        "federal.source_documents.i1040sca.section_0006",
        "If you elect to deduct state and local general sales taxes instead",
    )
    if elected is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(elected, evidence=[form_quote, instr_quote])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_8",
    type="money",
    mode="calculated",
    provides="state_and_local_income_or_sales_taxes",
)
def state_local_income_or_sales_taxes_line_5a(context):
    form_quote = embedded("State and local income taxes or general sales taxes. You may")
    income_quote = instruction(
        "federal.source_documents.i1040sca.section_0006",
        "If you don't elect to deduct general sales taxes, include on",
    )
    actual_quote = instruction(
        "federal.source_documents.i1040sca.section_0006",
        "Generally, you can deduct the actual state and local general",
    )
    ws_line1 = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "1. Enter your state general sales taxes from the 2025 Optional State Sales Tax Table",
    )
    ws_skip = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "Michigan, New Jersey, or Rhode Island, skip lines 2 through 5, enter -0- on line 6, and go to line 7.",
    )
    ws_no_local = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "No. Skip lines 3 through 5, enter -0- on line 6, and go to line 7.",
    )
    ws_line5 = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "5. Divide line 3 by line 4.",
    )
    ws_line6_no = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "No. Multiply line 2 by line 3.",
    )
    ws_line6_yes = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "Yes. Multiply line 1 by line 5.",
    )
    ws_line8 = instruction(
        "federal.source_documents.i1040sca.section_0007",
        "8. Deduction for general sales taxes. Add lines 1, 6, and 7.",
    )

    checked = field(context, "federal.source_documents.f1040sa.page_1.field_7", type="boolean")
    if checked is not True:
        income_taxes = record(
            context,
            "state_and_local_income_taxes_paid",
            type="money",
            label="State and local income taxes paid in 2025",
            description="Withholding from Forms W-2, W-2G, 1099, prior-year state/local income taxes paid in 2025, estimated payments, and mandatory state disability/family leave/unemployment fund contributions. Don't include penalties or interest.",
        )
        if income_taxes is None:
            return no_value(evidence=[form_quote, income_quote])
        return value(income_taxes, evidence=[form_quote, income_quote])

    method = choice(
        context,
        "general_sales_tax_method",
        label="How do you want to figure your general sales tax deduction?",
        options={
            "optional_tables": "Use the IRS optional sales tax tables",
            "actual_expenses": "Use actual sales taxes paid (receipts)",
        },
    )
    if method == "actual_expenses":
        actual = record(
            context,
            "actual_general_sales_taxes_paid",
            type="money",
            label="Actual state and local general sales taxes paid in 2025, from your receipts",
        )
        if actual is None:
            return no_value(evidence=[form_quote, actual_quote])
        return value(actual, evidence=[form_quote, actual_quote])

    state = choice(
        context,
        "sales_tax_state_of_residence",
        label="State you lived in during 2025",
        options={
            "alabama": "Alabama", "alaska": "Alaska", "arizona": "Arizona", "arkansas": "Arkansas",
            "california": "California", "colorado": "Colorado", "connecticut": "Connecticut",
            "district_of_columbia": "District of Columbia", "florida": "Florida", "georgia": "Georgia",
            "hawaii": "Hawaii", "idaho": "Idaho", "illinois": "Illinois", "indiana": "Indiana",
            "iowa": "Iowa", "kansas": "Kansas", "kentucky": "Kentucky", "louisiana": "Louisiana",
            "maine": "Maine", "maryland": "Maryland", "massachusetts": "Massachusetts",
            "michigan": "Michigan", "minnesota": "Minnesota", "mississippi": "Mississippi",
            "missouri": "Missouri", "nebraska": "Nebraska", "nevada": "Nevada",
            "new_jersey": "New Jersey", "new_mexico": "New Mexico", "new_york": "New York",
            "north_carolina": "North Carolina", "north_dakota": "North Dakota", "ohio": "Ohio",
            "oklahoma": "Oklahoma", "pennsylvania": "Pennsylvania", "rhode_island": "Rhode Island",
            "south_carolina": "South Carolina", "south_dakota": "South Dakota",
            "tennessee": "Tennessee", "texas": "Texas", "utah": "Utah", "vermont": "Vermont",
            "virginia": "Virginia", "washington": "Washington", "west_virginia": "West Virginia",
            "wisconsin": "Wisconsin", "wyoming": "Wyoming",
            "no_state_table": "Another state with no general sales tax table",
        },
    )
    family_size = choice(
        context,
        "sales_tax_family_size",
        label="Family size for the sales tax tables",
        description="Number of dependents listed on Form 1040 plus you and, if filing jointly, your spouse.",
        options={"1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "over_5": "More than 5"},
    )
    agi = field(context, "federal.source_documents.f1040sa.page_1.field_4", type="money")
    if agi is None or state is None or family_size is None:
        return no_value(evidence=[form_quote, ws_line1])
    nontaxable = fact(
        context,
        "sales_tax_table_nontaxable_income",
        type="money",
        label="Nontaxable items added to income for the sales tax tables",
        description="Tax-exempt interest, veterans' benefits, nontaxable combat pay, workers' compensation, nontaxable social security/railroad retirement, nontaxable IRA/pension/annuity distributions (not rollovers), public assistance.",
    )
    table_income = agi
    if nontaxable is not None:
        table_income = agi + nontaxable

    line_1 = lookup(
        context,
        "federal.schedulea.optional_state_sales_tax_tables",
        keys=[state, table_income, family_size],
        type="money",
        column="sales_tax_amount",
    )
    if line_1 is None:
        line_1 = dollars(0)

    line_7 = record(
        context,
        "sales_taxes_paid_on_specified_items",
        type="money",
        label="Sales taxes paid on motor vehicles, aircraft, boats, or homes (specified items)",
        description="Only at the general sales tax rate; don't include items used in a trade or business.",
    )
    if line_7 is None:
        line_7 = dollars(0)

    if state in ["connecticut", "district_of_columbia", "indiana", "kentucky", "maine", "maryland",
                 "massachusetts", "michigan", "new_jersey", "rhode_island"]:
        line_6 = dollars(0)
        return value(line_1 + line_6 + line_7, evidence=[form_quote, ws_line1, ws_skip, ws_line8])

    state_name = None
    if state == "alabama":
        state_name = "Alabama"
    elif state == "alaska":
        state_name = "Alaska"
    elif state == "arizona":
        state_name = "Arizona"
    elif state == "arkansas":
        state_name = "Arkansas"
    elif state == "colorado":
        state_name = "Colorado"
    elif state == "georgia":
        state_name = "Georgia"
    elif state == "illinois":
        state_name = "Illinois"
    elif state == "kansas":
        state_name = "Kansas"
    elif state == "louisiana":
        state_name = "Louisiana"
    elif state == "mississippi":
        state_name = "Mississippi"
    elif state == "missouri":
        state_name = "Missouri"
    elif state == "new_york":
        state_name = "New York"
    elif state == "north_carolina":
        state_name = "North Carolina"
    elif state == "south_carolina":
        state_name = "South Carolina"
    elif state == "tennessee":
        state_name = "Tennessee"
    elif state == "utah":
        state_name = "Utah"
    elif state == "virginia":
        state_name = "Virginia"

    line_2 = dollars(0)
    if state_name is not None:
        locality = choice(
            context,
            "sales_tax_locality",
            label="Locality you lived in during 2025 (for the local sales tax tables)",
            options={
                "Any locality that imposes a local sales tax": "Any locality that imposes a local sales tax",
                "Juneau, Kenai, Ketchikan, Kodiak, Sitka, Wasilla, or any locality that imposes a local sales tax": "Juneau, Kenai, Ketchikan, Kodiak, Sitka, Wasilla, or any locality that imposes a local sales tax",
                "Chandler, Gilbert, Glendale, Mesa, Peoria, Phoenix, Scottsdale, Tempe, Tucson, Yuma, or any other locality that imposes a local sales tax": "Chandler, Gilbert, Glendale, Mesa, Peoria, Phoenix, Scottsdale, Tempe, Tucson, Yuma, or any other locality that imposes a local sales tax",
                "Adams County, Boulder County, Centennial, Colorado Springs, Denver City, El Paso County, Larimer County, Pueblo City, Pueblo County, or any other locality that imposes a local sales tax": "Adams County, Boulder County, Centennial, Colorado Springs, Denver City, El Paso County, Larimer County, Pueblo City, Pueblo County, or any other locality that imposes a local sales tax",
                "Arapahoe County, Arvada, Aurora, Boulder, Fort Collins, Greeley, Jefferson County, Lakewood, Longmont, Thornton, or Westminster": "Arapahoe County, Arvada, Aurora, Boulder, Fort Collins, Greeley, Jefferson County, Lakewood, Longmont, Thornton, or Westminster",
                "Any other locality that imposes a local sales tax": "Any other locality that imposes a local sales tax",
                "Dekalb County (excluding Atlanta)": "Dekalb County (excluding Atlanta)",
                "Arlington Heights, Bloomington, Champaign, Chicago, Cicero, Decatur, Evanston, Palatine, Peoria, Schaumburg, Skokie, Springfield, or any other locality that imposes a local sales tax": "Arlington Heights, Bloomington, Champaign, Chicago, Cicero, Decatur, Evanston, Palatine, Peoria, Schaumburg, Skokie, Springfield, or any other locality that imposes a local sales tax",
                "Aurora, Elgin, Joliet, Waukegan": "Aurora, Elgin, Joliet, Waukegan",
                "Ascension Parish, Bossier Parish, Caddo Parish, Calcasieu Parish, Iberia Parish, Jefferson Parish, Lafayette Parish, Lafourche Parish, Livingston Parish, Orleans Parish, Ouachita Parish, Rapides Parish, St. Bernard Parish, St. Landry Parish, St. Tammany Parish, Tangipahoa Parish, or Terrebonne Parish": "Ascension Parish, Bossier Parish, Caddo Parish, Calcasieu Parish, Iberia Parish, Jefferson Parish, Lafayette Parish, Lafourche Parish, Livingston Parish, Orleans Parish, Ouachita Parish, Rapides Parish, St. Bernard Parish, St. Landry Parish, St. Tammany Parish, Tangipahoa Parish, or Terrebonne Parish",
                "East Baton Rouge Parish": "East Baton Rouge Parish",
                "City of Jackson only": "City of Jackson only",
                "City of Tupelo only": "City of Tupelo only",
                "Counties: Albany, Allegany, Broome, Cattaraugus, Cayuga, Chemung, Clinton, Cortland, Erie, Essex, Franklin, Fulton, Genesee, Herkimer, Jefferson, Lewis, Livingston, Madison, Monroe, Montgomery, Nassau, Niagara, Oneida, Onondaga, Ontario, Orange, Orleans, Oswego, Otsego, Putnam, Rensselaer, Rockland, St. Lawrence, Saratoga, Schenectady, Schoharie, Schuyler, Seneca, Steuben, Suffolk, Sullivan, Tompkins, Ulster, Warren, Washington, Wayne, Westchester, Wyoming, or Yates Cities: Auburn, Glens Falls, Gloversville, Ithaca, Johnstown, Mount Vernon, New Rochelle, Ogdensburg, Olean, Oneida (Madison County), Oswego, Rome, Salamanca, Saratoga Springs, Utica, White Plains, or Yonkers": "New York: listed counties and cities (Albany through Yates; Auburn through Yonkers)",
                "Counties: Chautauqua, Chenango, Columbia, Delaware, Dutchess, Greene, Hamilton, Tioga Cities: New York or Norwich (Chenango County)": "New York: Chautauqua, Chenango, Columbia, Delaware, Dutchess, Greene, Hamilton, Tioga counties; New York City or Norwich",
                "Abbeville County, Aiken County, Anderson County, Berkeley County, Clarendon County, Dorchester County, Fairfield County, Greenwood County, Hampton County, Horry County, Lexington County, Myrtle Beach, Newberry County, Orangeburg County, Pickens County, Richland County, Spartanburg County, Union County, York County, or any other locality that imposes a local sales tax": "South Carolina: Abbeville County through York County, or any other locality that imposes a local sales tax",
                "Allendale County, Bamberg County, Barnwell County, Calhoun County, Charleston County, Cherokee County, Chester County, Chesterfield County, Colleton County, Darlington County, Dillon County, Edgefield County, Florence County, Jasper County, Kershaw County, Lancaster County, Laurens County, Lee County, Marion County, Marlboro County, McCormick County, Saluda County, or Williamsburg County": "South Carolina: Allendale County through Williamsburg County",
                "Sumter County": "Sumter County",
                "not_listed": "My locality is not listed",
            },
        )
        if locality is not None and locality != "not_listed":
            local_table = lookup(
                context,
                "federal.schedulea.which_optional_local_sales_tax_table",
                keys=[state_name, locality],
                type="text",
                column="local_table",
            )
            if local_table is not None:
                if family_size == "1":
                    local_family_size = 1
                elif family_size == "2":
                    local_family_size = 2
                elif family_size == "3":
                    local_family_size = 3
                elif family_size == "4":
                    local_family_size = 4
                elif family_size == "5":
                    local_family_size = 5
                else:
                    local_family_size = 6
                local_amount = lookup(
                    context,
                    "federal.schedulea.optional_local_sales_tax_tables",
                    keys=[local_table, table_income, local_family_size],
                    type="money",
                    column="sales_tax_amount",
                )
                if local_amount is not None:
                    line_2 = local_amount

    imposes_local = fact(
        context,
        "sales_tax_locality_imposes_local_tax",
        type="boolean",
        label="Did your locality impose a local general sales tax in 2025?",
        description="California residents: answer No if your combined rate is 7.25%. Nevada residents: answer No if your combined rate is 6.85%.",
    )
    if imposes_local is not True:
        line_6 = dollars(0)
        return value(line_1 + line_6 + line_7, evidence=[form_quote, ws_line1, ws_no_local, ws_line8])

    line_3 = fact(
        context,
        "local_general_sales_tax_rate_percent",
        type="rate",
        label="Local general sales tax rate (as a decimal)",
        description="Enter as a decimal rate (for 2.5%, enter 0.025). California/Nevada: enter only the part of the combined rate above 0.0725/0.0685.",
    )
    if line_3 is None:
        return no_value(evidence=[form_quote, ws_line1, ws_line6_no])

    if line_2 != dollars(0):
        # IRS Optional Local Sales Tax Table (`line_2`) is per 1% (0.01) of local sales tax,
        # so multiply `line_2` by `line_3 * 100` when `line_3` is a canonical decimal rate.
        line_6 = round_cents(line_2 * (line_3 * 100))
        return value(line_1 + line_6 + line_7, evidence=[form_quote, ws_line1, ws_line6_no, ws_line8])

    line_4 = fact(
        context,
        "state_general_sales_tax_rate_percent",
        type="rate",
        label="State general sales tax rate (as a decimal)",
        description="The rate shown in the table heading for your state as a decimal (for 6%, enter 0.06).",
    )
    if line_4 is None or line_4 == 0:
        return no_value(evidence=[form_quote, ws_line5])
    line_5 = line_3 / line_4
    line_6 = round_cents(line_1 * line_5)
    return value(line_1 + line_6 + line_7, evidence=[form_quote, ws_line1, ws_line5, ws_line6_yes, ws_line8])


@field_rule(target="federal.source_documents.f1040sa.page_1.field_9", type="money", mode="user_entry")
def state_local_real_estate_taxes_line_5b(context):
    amount = fact(
        context,
        "state_and_local_real_estate_taxes",
        type="money",
        label="State and local real estate taxes paid",
        description="Taxes paid in 2025 on non-business real estate you own, assessed uniformly for general purposes. Exclude foreign taxes, service charges, and improvement assessments; reduce by 2025 refunds of 2025 taxes.",
    )
    form_quote = embedded("State and local real estate taxes (see instructions)")
    instr_quote = instruction(
        "federal.source_documents.i1040sca.section_0009",
        "Enter on line 5b the state and local taxes you paid on real estate",
    )
    if amount is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(amount, evidence=[form_quote, instr_quote])


@field_rule(target="federal.source_documents.f1040sa.page_1.field_10", type="money", mode="user_entry")
def state_local_personal_property_taxes_line_5c(context):
    amount = fact(
        context,
        "state_and_local_personal_property_taxes",
        type="money",
        label="State and local personal property taxes paid",
        description="Only taxes based on value alone and imposed yearly (for example, the value-based part of a car registration fee).",
    )
    form_quote = embedded("State and local personal property taxes")
    instr_quote = instruction(
        "federal.source_documents.i1040sca.section_0009",
        "Enter on line 5c the state and local personal property taxes you",
    )
    if amount is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(amount, evidence=[form_quote, instr_quote])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_state_and_local_taxes",
)
def total_state_local_taxes_line_5d(context):
    line_5a = field(context, "federal.source_documents.f1040sa.page_1.field_8", type="money", blank="zero")
    line_5b = field(context, "federal.source_documents.f1040sa.page_1.field_9", type="money", blank="zero")
    line_5c = field(context, "federal.source_documents.f1040sa.page_1.field_10", type="money", blank="zero")
    return value(line_5a + line_5b + line_5c, evidence=[embedded("Add lines 5a through 5c")])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_12",
    type="money",
    mode="calculated",
    provides="allowable_salt_deduction",
)
def allowable_salt_deduction_line_5e(context):
    form_a = embedded("Enter the smaller of line 5d or $40,000 ($20,000 if married filing")
    form_b = embedded("separately). If Form 1040 or 1040-SR, line 11b is more than $500,000")
    form_c = embedded("($250,000 if married filing separately), or if you completed Form 2555,")
    ws_before = instruction(
        "federal.source_documents.i1040sca.section_0012",
        "Is the amount on Schedule A, line 5d more than $10,000 ($5,000 if married filing separately)?",
    )
    ws_line1 = instruction("federal.source_documents.i1040sca.section_0012", "Enter $40,000")
    ws_line5 = instruction(
        "federal.source_documents.i1040sca.section_0012",
        "Enter $500,000 ($250,000 if married filing separately)",
    )
    ws_line7 = instruction("federal.source_documents.i1040sca.section_0012", "Multiply line 6 by 30% (0.30)")
    ws_line9 = instruction(
        "federal.source_documents.i1040sca.section_0012",
        "Enter the larger of the amount on line 8 or $10,000",
    )
    ws_line10 = instruction(
        "federal.source_documents.i1040sca.section_0012",
        "State and local tax deduction. Enter the smaller of the amount on line 9 (half the amount on line 9 if married filing",
    )

    line_5d = field(context, "federal.source_documents.f1040sa.page_1.field_11", type="money")
    agi = field(context, "federal.source_documents.f1040sa.page_1.field_4", type="money")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if line_5d is None or agi is None or status is None:
        return no_value(evidence=[form_a, form_b, form_c])
    excluded = semantic_value(context, "federal.schedule1a.line_2e", type="money")
    if excluded is None:
        e2a = fact(context, "federal.schedule1a.line_2a", type="money", label="Excluded income from Puerto Rico (Form 1040, Schedule 1-A, line 2a)")
        e2b = fact(context, "federal.schedule1a.line_2b", type="money", label="Foreign earned income exclusion from Form 2555, line 45")
        e2c = fact(context, "federal.schedule1a.line_2c", type="money", label="Foreign housing deduction from Form 2555, line 50")
        e2d = fact(context, "federal.schedule1a.line_2d", type="money", label="Excluded income from American Samoa (Form 4563, line 15)")
        excluded = (
            (e2a if e2a is not None else dollars(0))
            + (e2b if e2b is not None else dollars(0))
            + (e2c if e2c is not None else dollars(0))
            + (e2d if e2d is not None else dollars(0))
        )
    mfs = status == "married_filing_separately"

    if mfs:
        agi_threshold = dollars(250000)
        simple_cap = dollars(20000)
        small_limit = dollars(5000)
    else:
        agi_threshold = dollars(500000)
        simple_cap = dollars(40000)
        small_limit = dollars(10000)

    if agi <= agi_threshold and excluded == dollars(0):
        return value(min(line_5d, simple_cap), evidence=[form_a, form_b, form_c])

    if line_5d <= small_limit:
        return value(line_5d, evidence=[form_a, form_b, form_c, ws_before])

    line_1 = dollars(40000)
    line_4 = agi + excluded
    line_5 = agi_threshold
    if line_4 > line_5:
        line_6 = line_4 - line_5
        line_7 = round_cents(line_6 * 0.30)
        line_8 = line_1 - line_7
        line_9_base = max(line_8, dollars(10000))
    else:
        line_9_base = line_1
    if mfs:
        line_9 = round_cents(line_9_base * 0.50)
    else:
        line_9 = line_9_base
    line_10 = min(line_9, line_5d)
    return value(line_10, evidence=[form_a, form_b, form_c, ws_before, ws_line1, ws_line5, ws_line7, ws_line9, ws_line10])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_13",
    type="text",
    mode="user_entry",
)
def other_taxes_type_line_6(context):
    val = fact(
        context,
        "other_taxes_type",
        type="text",
        label="Other taxes. List type and amount: (type)",
    )
    cite_form = embedded("Other taxes. List type and amount:")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0011",
        "Enter only one total on line 6 but list the type and amount of each\ntax included.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_inst])
    return value(val, evidence=[cite_form, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_14",
    type="money",
    mode="user_entry",
)
def other_taxes_amount_line_6(context):
    amt = fact(
        context,
        "other_taxes_amount",
        type="money",
        label="Other taxes. List type and amount: (amount)",
    )
    cite_form = embedded("Other taxes. List type and amount:")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0011",
        "Enter only one total on line 6 but list the type and amount of each\ntax included.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_inst])
    return value(amt, evidence=[cite_form, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_taxes_paid",
)
def total_taxes_paid_line_7(context):
    cite_form = embedded("Add lines 5e and 6")
    cite_line_7 = embedded("7")

    f5e = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_12",
        type="money",
    )
    f6 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_14",
        type="money",
    )

    if f5e is None and f6 is None:
        return no_value(evidence=[cite_form, cite_line_7])

    val_5e = f5e if f5e is not None else dollars(0)
    val_6 = f6 if f6 is not None else dollars(0)

    total = val_5e + val_6
    return value(total, evidence=[cite_form, cite_line_7])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def mortgage_loan_not_used_for_home_purchase_build_improve_line_8(context):
    val = fact(
        context,
        "mortgage_loan_not_used_for_home_purchase_build_improve",
        type="boolean",
        label="Home mortgage interest and points. If you didn’t use all of your home mortgage loan(s) to buy, build, or improve your home, see instructions and check this box",
    )
    cite_form = embedded("Home mortgage interest and points. If you didn’t use all of your")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "Check the box on line 8 if you had one or more home\n"
        "mortgages in 2025 with an outstanding balance and you didn't\n"
        "use all of your home mortgage proceeds from those loans to buy,\n"
        "build, or substantially improve your home.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_inst])
    return value(val, evidence=[cite_form, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_17",
    type="money",
    mode="user_entry",
)
def home_mortgage_interest_and_points_form_1098_line_8a(context):
    amt = fact(
        context,
        "home_mortgage_interest_and_points_form_1098",
        type="money",
        label="Home mortgage interest and points reported to you on Form 1098. See instructions if limited",
    )
    cite_form = embedded("a Home mortgage interest and points reported to you on Form")
    cite_line_id = embedded("8a")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "Enter on line 8a mortgage interest and points reported to you on\n"
        "Form 1098 unless one or more of the limits on home mortgage\n"
        "interest apply to you.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_18",
    type="text",
    mode="user_entry",
)
def home_mortgage_interest_seller_identifying_information_line_8b(context):
    info = fact(
        context,
        "home_mortgage_interest_seller_identifying_information",
        type="text",
        label="Home mortgage interest not reported on Form 1098 - seller name, identifying no., and address",
    )
    cite_form = embedded("name, identifying no., and address .")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "If you paid home mortgage interest\n"
        "to the person from whom you bought the home and that person\n"
        "didn’t provide you a Form 1098, write that person's name,\n"
        "identifying number, and address on the dotted lines next to\n"
        "line 8b.",
    )
    if info is None:
        return no_value(evidence=[cite_form, cite_inst])
    return value(info, evidence=[cite_form, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_19",
    type="money",
    mode="user_entry",
)
def home_mortgage_interest_not_reported_on_form_1098_line_8b(context):
    amt = fact(
        context,
        "home_mortgage_interest_not_reported_on_form_1098",
        type="money",
        label="Home mortgage interest not reported to you on Form 1098. See instructions if limited",
    )
    cite_form = embedded("b Home mortgage interest not reported to you on Form 1098. See")
    cite_line_id = embedded("8b")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "If you paid home mortgage interest to a recipient who didn’t\n"
        "provide you a Form 1098, report your deductible mortgage\n"
        "interest on line 8b.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_20",
    type="money",
    mode="user_entry",
)
def points_not_reported_on_form_1098_line_8c(context):
    amt = fact(
        context,
        "points_not_reported_on_form_1098",
        type="money",
        label="Points not reported to you on Form 1098. See instructions for special rules",
    )
    cite_form = embedded("c Points not reported to you on Form 1098. See instructions for")
    cite_line_id = embedded("8c")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "Points are shown on your settlement statement. Points you paid\n"
        "only to borrow money are generally deductible over the life of the\n"
        "loan. See Pub. 936 to figure the amount you can deduct.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_21",
    type="text",
    mode="informational",
)
def reserved_for_future_use_line_8d(context):
    return None


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_22",
    type="money",
    mode="calculated",
    provides="total_home_mortgage_interest_and_points",
)
def total_home_mortgage_interest_and_points_line_8e(context):
    cite_form = embedded("e Add lines 8a through 8c")
    cite_line_id = embedded("8e")

    f8a = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_17",
        type="money",
    )
    f8b = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_19",
        type="money",
    )
    f8c = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_20",
        type="money",
    )

    if f8a is None and f8b is None and f8c is None:
        return no_value(evidence=[cite_form, cite_line_id])

    val_8a = f8a if f8a is not None else dollars(0)
    val_8b = f8b if f8b is not None else dollars(0)
    val_8c = f8c if f8c is not None else dollars(0)

    total = val_8a + val_8b + val_8c
    return value(total, evidence=[cite_form, cite_line_id])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_23",
    type="money",
    mode="user_entry",
)
def investment_interest_line_9(context):
    amt = fact(
        context,
        "investment_interest",
        type="money",
        label="Investment interest. Attach Form 4952 if required. See instructions",
    )
    cite_form = embedded("9 Investment interest. Attach Form 4952 if required. See instructions")
    cite_line_id = embedded("9")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0013",
        "Complete and attach Form 4952 to figure your deduction.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_24",
    type="money",
    mode="calculated",
    provides="total_interest_paid",
)
def total_interest_paid_line_10(context):
    cite_form = embedded("10 Add lines 8e and 9 .")
    cite_line_id = embedded("10")

    f8e = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_22",
        type="money",
    )
    f9 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_23",
        type="money",
    )

    if f8e is None and f9 is None:
        return no_value(evidence=[cite_form, cite_line_id])

    val_8e = f8e if f8e is not None else dollars(0)
    val_9 = f9 if f9 is not None else dollars(0)

    total = val_8e + val_9
    return value(total, evidence=[cite_form, cite_line_id])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_25",
    type="money",
    mode="user_entry",
)
def gifts_by_cash_or_check_line_11(context):
    amt = fact(
        context,
        "charitable_cash_contributions",
        type="money",
        label="Gifts by cash or check. If you made any gift of $250 or more, see instructions",
    )
    cite_form = embedded("11 Gifts by cash or check. If you made any gift of $250 or more,")
    cite_form_cont = embedded("see instructions .")
    cite_line_id = embedded("11")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0014",
        "Enter on line 11 the total value of gifts you made in cash or by\n"
        "check (including out-of-pocket expenses) unless a limit on\n"
        "deducting gifts applies to you.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_form_cont, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_form_cont, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_26",
    type="money",
    mode="user_entry",
)
def other_than_by_cash_or_check_line_12(context):
    amt = fact(
        context,
        "charitable_noncash_contributions",
        type="money",
        label="Other than by cash or check. If you made any gift of $250 or more, see instructions. You must attach Form 8283 if over $500",
    )
    cite_form = embedded("12 Other than by cash or check. If you made any gift of $250 or")
    cite_form_cont = embedded("more, see instructions. You must attach Form 8283 if over $500")
    cite_line_id = embedded("12")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0014",
        "Enter on line 12 the total value of your contributions of property\n"
        "other than by cash or check unless a limit on deducting gifts\n"
        "applies to you.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_form_cont, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_form_cont, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_27",
    type="money",
    mode="user_entry",
)
def carryover_from_prior_year_line_13(context):
    amt = fact(
        context,
        "charitable_contributions_carryover_from_prior_year",
        type="money",
        label="Carryover from prior year",
    )
    cite_form = embedded("Carryover from prior year")
    cite_line_id = embedded("13")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0014",
        "After applying those limits, enter\n"
        "the amount of your carryover that you are allowed to deduct this\n"
        "year.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_charitable_contributions",
)
def total_charitable_contributions_line_14(context):
    cite_form = embedded("Add lines 11 through 13")
    cite_line_id = embedded("14")

    f11 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_25",
        type="money",
    )
    f12 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_26",
        type="money",
    )
    f13 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_27",
        type="money",
    )

    if f11 is None and f12 is None and f13 is None:
        return no_value(evidence=[cite_form, cite_line_id])

    val_11 = f11 if f11 is not None else dollars(0)
    val_12 = f12 if f12 is not None else dollars(0)
    val_13 = f13 if f13 is not None else dollars(0)

    total = val_11 + val_12 + val_13
    return value(total, evidence=[cite_form, cite_line_id])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_29",
    type="money",
    mode="user_entry",
)
def casualty_and_theft_losses_line_15(context):
    amt = fact(
        context,
        "casualty_and_theft_losses",
        type="money",
        label="Casualty and theft loss(es) from a federally declared disaster (other than net qualified disaster losses). Attach Form 4684 and enter the amount from line 18 of that form. See instructions",
    )
    cite_form = embedded(
        "Casualty and theft loss(es) from a federally declared disaster (other than net qualified"
    )
    cite_form_2 = embedded(
        "disaster losses). Attach Form 4684 and enter the amount from line 18 of that form. See"
    )
    cite_form_3 = embedded("instructions")
    cite_line_id = embedded("15")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0015",
        "Complete and attach Form 4684 to figure the amount of your\n"
        "loss. Only enter the amount from Form 4684, line 18, on line 15.",
    )
    if amt is None:
        return no_value(
            evidence=[cite_form, cite_form_2, cite_form_3, cite_line_id, cite_inst]
        )
    return value(
        amt,
        evidence=[cite_form, cite_form_2, cite_form_3, cite_line_id, cite_inst],
    )


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_30",
    type="text",
    mode="user_entry",
)
def other_itemized_deductions_type_line_16(context):
    val = fact(
        context,
        "other_itemized_deductions_type",
        type="text",
        label="Other—from list in instructions. List type and amount: (type)",
    )
    cite_form = embedded("Other—from list in instructions. List type and amount:")
    cite_line_id = embedded("16")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0016",
        "List the type and amount of each expense from the following list\n"
        "next to line 16 and enter the total of these expenses on line 16.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(val, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_31",
    type="money",
    mode="user_entry",
)
def other_itemized_deductions_amount_line_16(context):
    amt = fact(
        context,
        "other_itemized_deductions_amount",
        type="money",
        label="Other—from list in instructions. List type and amount: (amount)",
    )
    cite_form = embedded("Other—from list in instructions. List type and amount:")
    cite_line_id = embedded("16")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0016",
        "List the type and amount of each expense from the following list\n"
        "next to line 16 and enter the total of these expenses on line 16.",
    )
    if amt is None:
        return no_value(evidence=[cite_form, cite_line_id, cite_inst])
    return value(amt, evidence=[cite_form, cite_line_id, cite_inst])


@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_32",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions",
)
def total_itemized_deductions_line_17(context):
    cite_form = embedded(
        "Add the amounts in the far right column for lines 4 through 16. Also, enter this amount"
    )
    cite_form_2 = embedded("on Form 1040 or 1040-SR, line 12e")
    cite_line_id = embedded("17")

    f4 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_6",
        type="money",
    )
    f7 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_15",
        type="money",
    )
    f10 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_24",
        type="money",
    )
    f14 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_28",
        type="money",
    )
    f15 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_29",
        type="money",
    )
    f16 = field(
        context,
        "federal.source_documents.f1040sa.page_1.field_31",
        type="money",
    )

    if (
        f4 is None
        and f7 is None
        and f10 is None
        and f14 is None
        and f15 is None
        and f16 is None
    ):
        return no_value(evidence=[cite_form, cite_form_2, cite_line_id])

    val_4 = f4 if f4 is not None else dollars(0)
    val_7 = f7 if f7 is not None else dollars(0)
    val_10 = f10 if f10 is not None else dollars(0)
    val_14 = f14 if f14 is not None else dollars(0)
    val_15 = f15 if f15 is not None else dollars(0)
    val_16 = f16 if f16 is not None else dollars(0)

    total = val_4 + val_7 + val_10 + val_14 + val_15 + val_16
    return value(total, evidence=[cite_form, cite_form_2, cite_line_id])

@field_rule(
    target="federal.source_documents.f1040sa.page_1.field_33",
    type="boolean",
    mode="user_entry",
)
def elect_to_itemize_less_than_standard_deduction_line_18(context):
    val = fact(
        context,
        "elect_to_itemize_less_than_standard_deduction",
        type="boolean",
        label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
    )
    cite_form = embedded(
        "If you elect to itemize deductions even though they are less than your standard"
    )
    cite_form_2 = embedded("deduction, check this box")
    cite_line_id = embedded("18")
    cite_inst = instruction(
        "federal.source_documents.i1040sca.section_0017",
        "If you elect to itemize for state tax or other purposes even though\n"
        "your itemized deductions are less than your standard deduction,\n"
        "check the box on line 18.",
    )
    if val is None:
        return no_value(evidence=[cite_form, cite_form_2, cite_line_id, cite_inst])
    return value(val, evidence=[cite_form, cite_form_2, cite_line_id, cite_inst])
