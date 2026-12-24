@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def tax_year_beginning_date(context):
    begin_date = fact(context, "tax_year_begin_date", type="date", label="Tax year beginning date")
    return value(begin_date, evidence=[embedded("beginning")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_2", type="date", mode="user_entry")
def tax_year_ending_date(context):
    end_date = fact(context, "tax_year_end_date", type="date", label="Tax year ending date")
    return value(end_date, evidence=[embedded("and ending")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def legal_name(context):
    name = fact(context, "legal_name", type="text", label="Legal name")
    return value(name, evidence=[embedded("Legal name")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def trade_name(context):
    name = fact(context, "trade_name", type="text", label="Trade name of business if different from legal name above")
    return value(name, evidence=[embedded("Trade name of business if different from legal name above")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def street_address(context):
    address = fact(context, "street_address", type="text", label="Address (number and street or rural route)")
    return value(address, evidence=[embedded("Address (number and street or rural route)")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def city(context):
    city_name = fact(context, "city", type="text", label="City, village, or post office")
    return value(city_name, evidence=[embedded("City, village, or post office")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def state(context):
    state_code = fact(context, "state", type="text", label="State")
    return value(state_code, evidence=[embedded("State")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def zip_code(context):
    zip_val = fact(context, "zip_code", type="text", label="ZIP code")
    return value(zip_val, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def principal_business_activity(context):
    activity = fact(context, "principal_business_activity", type="text", label="Principal business activity")
    return value(activity, evidence=[embedded("Principal business activity")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def taxpayer_identification_number(context):
    ident_number = fact(context, "taxpayer_id", type="text", label="Identification number (see instructions)")
    return value(ident_number, evidence=[embedded("Identification number (see instructions)")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_11", type="boolean", mode="user_entry")
def mailing_address_changed(context):
    changed = fact(
        context,
        "mailing_address_changed_indicator",
        type="boolean",
        label="Mark X here if you have changed your mailing address and have not previously notified us",
    )
    return value(changed, evidence=[embedded("Mark X here if you have changed your")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_12", type="date", mode="user_entry")
def business_start_date(context):
    start_date = fact(
        context,
        "business_start_date",
        type="date",
        label="Date business started",
    )
    return value(start_date, evidence=[embedded("Date business started")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def contact_person_phone_area_code(context):
    area_code = fact(
        context,
        "contact_person_phone_number.area_code",
        type="text",
        label="Contact person’s telephone number (area code)",
    )
    return value(area_code, evidence=[embedded("( )")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def contact_person_phone_local_number(context):
    local_number = fact(
        context,
        "contact_person_phone_number.local_number",
        type="text",
        label="Contact person’s telephone number",
    )
    return value(local_number, evidence=[embedded("Contact person’s telephone number")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def special_condition_code(context):
    code = fact(
        context,
        "special_condition_code",
        type="text",
        label="Enter your 2-digit special condition code if applicable",
    )
    return value(code, evidence=[embedded("code if applicable (see instructions).......")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_16", type="choice", mode="choice")
def entity_type_regular_partnership(context):
    selected = choice(
        context,
        "entity_type",
        label="Entity type",
        options={
            "regular_partnership": "Regular partnership",
            "llc_or_llp": "Limited liability company (LLC) or limited liability partnership (LLP)",
        },
    )
    cite = embedded("Regular partnership")
    if selected == "regular_partnership":
        return value("regular_partnership", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_17", type="choice", mode="choice")
def entity_type_llc_or_llp(context):
    selected = choice(
        context,
        "entity_type",
        label="Entity type",
        options={
            "regular_partnership": "Regular partnership",
            "llc_or_llp": "Limited liability company (LLC) or limited liability partnership (LLP)",
        },
    )
    cite = embedded("Limited liability company (LLC) or limited liability partnership (LLP)")
    if selected == "llc_or_llp":
        return value("llc_or_llp", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_18", type="boolean", mode="user_entry")
def amended_form_it204ll(context):
    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended Form IT-204-LL",
    )
    return value(is_amended, evidence=[embedded("Amended Form IT-204-LL")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_19", type="boolean", mode="user_entry")
def refund_claimed(context):
    refund = fact(
        context,
        "is_refund_claimed",
        type="boolean",
        label="Refund",
    )
    return value(refund, evidence=[embedded("Refund")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_20", type="boolean", mode="user_entry")
def final_form_it204ll(context):
    is_final = fact(
        context,
        "is_final_return",
        type="boolean",
        label="Final Form IT-204-LL",
    )
    return value(is_final, evidence=[embedded("Final Form IT-204-LL")])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_21", type="choice", mode="choice")
def has_ny_source_income_yes(context):
    selected = choice(
        context,
        "has_ny_source_income",
        label="Income, gain, loss, or deduction derived from New York sources during the tax year",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_22", type="choice", mode="choice")
def has_ny_source_income_no(context):
    selected = choice(
        context,
        "has_ny_source_income",
        label="Income, gain, loss, or deduction derived from New York sources during the tax year",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("No")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_23", type="choice", mode="choice")
def has_ny_real_property_interest_yes(context):
    selected = choice(
        context,
        "has_ny_real_property_interest",
        label="Interest in real property in New York State during the last three years",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_24", type="choice", mode="choice")
def has_ny_real_property_interest_no(context):
    selected = choice(
        context,
        "has_ny_real_property_interest",
        label="Interest in real property in New York State during the last three years",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("No")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_25", type="choice", mode="choice")
def has_controlling_interest_transfer_yes(context):
    selected = choice(
        context,
        "has_controlling_interest_transfer",
        label="Transfer or acquisition of the controlling interest in the entity during the last three years",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_26", type="choice", mode="choice")
def has_controlling_interest_transfer_no(context):
    selected = choice(
        context,
        "has_controlling_interest_transfer",
        label="Transfer or acquisition of the controlling interest in the entity during the last three years",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("No")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it204ll_2025_fill_in.page_1.field_27", type="money", mode="calculated", provides="ny_source_gross_income")
def ny_source_gross_income(context):
    llc_or_llp = field(context, "ny.source_documents.it204ll_2025_fill_in.page_1.field_17", type="choice")
    if llc_or_llp == "llc_or_llp":
        is_disregarded = fact(
            context,
            "is_disregarded_entity",
            type="boolean",
            label="Is the LLC a disregarded entity for federal income tax purposes?",
        )
        if is_disregarded:
            return no_value(evidence=[instruction("ny.source_documents.it204lli_2025.section_0012", "Skip Part 2 and continue with Part 3.")])

    has_ny_no = field(context, "ny.source_documents.it204ll_2025_fill_in.page_1.field_22", type="choice")
    if has_ny_no == "no":
        return value(
            dollars(0),
            evidence=[instruction("ny.source_documents.it204lli_2025.section_0014", "enter 0 on line 4.")],
        )

    line_1 = fact(
        context,
        "ny_source_gross_income_worksheet_line_1_b",
        type="money",
        label="New York source gross income from federal Form 1065, line 1c (worksheet line 1, column B)",
    )
    line_2 = fact(
        context,
        "ny_source_gross_income_worksheet_line_2_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 5 (worksheet line 2, column B)",
    )
    line_3 = fact(
        context,
        "ny_source_gross_income_worksheet_line_3_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 6a (worksheet line 3, column B)",
    )
    line_4 = fact(
        context,
        "ny_source_gross_income_worksheet_line_4_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 7 (worksheet line 4, column B)",
    )
    line_5 = fact(
        context,
        "ny_source_gross_income_worksheet_line_5_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, Schedule K, line 11 (worksheet line 5, column B)",
    )
    line_6 = fact(
        context,
        "ny_source_gross_income_worksheet_line_6_b",
        type="money",
        label="New York source gains (not losses) from federal Form 8949 and Form 1065, Schedule D (worksheet line 6, column B)",
    )
    line_7 = fact(
        context,
        "ny_source_gross_income_worksheet_line_7_b",
        type="money",
        label="New York source gains (not losses) from federal Form 4797 (worksheet line 7, column B)",
    )
    line_8 = fact(
        context,
        "ny_source_gross_income_worksheet_line_8_b",
        type="money",
        label="New York source gross income from federal Form 8825, line 18a (worksheet line 8, column B)",
    )
    line_9 = fact(
        context,
        "ny_source_gross_income_worksheet_line_9_b",
        type="money",
        label="New York source income (not loss) from federal Schedule F (Form 1040), line 9 (worksheet line 9, column B)",
    )
    line_10 = fact(
        context,
        "ny_source_gross_income_worksheet_line_10_b",
        type="money",
        label="New York source gross income from federal Schedule F (Form 1040), line 1b (worksheet line 10, column B)",
    )
    line_11 = fact(
        context,
        "ny_source_gross_income_worksheet_line_11_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, Schedule K, line 3a, not included above (worksheet line 11, column B)",
    )
    line_12 = fact(
        context,
        "ny_source_gross_income_worksheet_line_12_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, line 4, from estates and trusts not included above (worksheet line 12, column B)",
    )
    line_13 = fact(
        context,
        "ny_source_gross_income_worksheet_line_13_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, line 7, not included above (worksheet line 13, column B)",
    )
    line_14 = fact(
        context,
        "ny_source_gross_income_worksheet_line_14_b",
        type="money",
        label="New York source gross income from lower tiered partnerships (worksheet line 14, column B)",
    )

    cite = instruction("ny.source_documents.it204lli_2025.section_0013", "Total (add column B, lines 1 through 14)")
    form_cite = embedded("4 Enter the amount from line 15, column B, of the New York source gross income worksheet in")

    if (
        line_1 is None
        and line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
        and line_7 is None
        and line_8 is None
        and line_9 is None
        and line_10 is None
        and line_11 is None
        and line_12 is None
        and line_13 is None
        and line_14 is None
    ):
        return no_value(evidence=[cite, form_cite])

    total = sum([
        dollars(0) if line_1 is None else line_1,
        dollars(0) if line_2 is None else line_2,
        dollars(0) if line_3 is None else line_3,
        dollars(0) if line_4 is None else line_4,
        dollars(0) if line_5 is None else line_5,
        dollars(0) if line_6 is None else line_6,
        dollars(0) if line_7 is None else line_7,
        dollars(0) if line_8 is None else line_8,
        dollars(0) if line_9 is None else line_9,
        dollars(0) if line_10 is None else line_10,
        dollars(0) if line_11 is None else line_11,
        dollars(0) if line_12 is None else line_12,
        dollars(0) if line_13 is None else line_13,
        dollars(0) if line_14 is None else line_14,
    ])
    return value(total, evidence=[cite, form_cite])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="filing_fee_amount",
)
def nys_filing_fee(context):
    line_4 = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_27",
        type="money",
    )
    if line_4 is None:
        return no_value(
            evidence=[
                embedded(
                    "5 NYS filing fee – Enter the amount from the appropriate filing fee table in the instructions................"
                )
            ]
        )

    reg_part = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_16",
        type="choice",
    )
    if reg_part == "regular_partnership":
        fee = lookup(
            context,
            "ny.formit204ll.regular_partnership_filing_fee",
            keys=[line_4],
            type="money",
            column="filing_fee",
        )
        cite_reg_no_fee = instruction(
            "ny.source_documents.it204lli_2025.section_0014",
            "$1,000,000, or the partnership had no New York source gross\nincome, no NYS filing fee is due. Do not file this form.",
        )
        if line_4 < dollars(1000000) or fee is None:
            return no_value(evidence=[cite_reg_no_fee])
        cite_reg_fee = instruction(
            "ny.source_documents.it204lli_2025.section_0014",
            "Regular partnership: Find the amount of the New York source\ngross income, reported on line 4 of Form IT-204-LL, in the\ntable below, and enter the corresponding amount of the NYS\nfiling fee on line 5.",
        )
        return value(fee, evidence=[cite_reg_fee])

    fee = lookup(
        context,
        "ny.formit204ll.llc_llp_filing_fee",
        keys=[line_4],
        type="money",
        column="filing_fee",
    )
    cite_llc_fee = instruction(
        "ny.source_documents.it204lli_2025.section_0014",
        "LLC and LLP: Find the amount of the New York source gross\nincome, reported on line 4 of Form IT-204-LL, in the table below,\nand enter the corresponding amount of the NYS filing fee on line 5.",
    )
    if fee is not None:
        return value(fee, evidence=[cite_llc_fee])
    if line_4 == dollars(0):
        cite_zero = instruction(
            "ny.source_documents.it204lli_2025.section_0014",
            "If you entered 0 on line 4 of Form IT-204-LL, enter 25 on line 5.",
        )
        return value(dollars(25), evidence=[cite_zero])
    return no_value(evidence=[cite_llc_fee])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def disregarded_entity_owner_name(context):
    owner_name = fact(
        context,
        "disregarded_entity_owner_name",
        type="text",
        label="6a Enter the name of the entity or individual",
    )
    return value(
        owner_name,
        evidence=[
            embedded("6a Enter the name of the entity or individual.... 6a")
        ],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def disregarded_entity_owner_id(context):
    owner_id = fact(
        context,
        "disregarded_entity_owner_id",
        type="text",
        label="6b Enter the identification number (EIN or SSN) of the entity or individual",
    )
    return value(
        owner_id,
        evidence=[
            embedded("6b Enter the identification number (EIN or SSN) of the"),
            embedded("entity or individual........................................................ 6b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_31",
    type="money",
    mode="calculated",
    provides="disregarded_entity_filing_fee_amount",
)
def disregarded_entity_filing_fee(context):
    cite = embedded("7 LLC disregarded entity NYS filing fee – Enter 25 on this line")
    reg_part = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_16",
        type="choice",
    )
    if reg_part == "regular_partnership":
        return no_value(evidence=[cite])

    is_disregarded = fact(
        context,
        "is_disregarded_entity",
        type="boolean",
        label="Is the LLC a disregarded entity for federal income tax purposes?",
    )
    if is_disregarded:
        return value(dollars(25), evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_32",
    type="money",
    mode="calculated",
    provides="payment_amount",
)
def it204ll_payment_amount(context):
    line_5 = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_28",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_31",
        type="money",
    )
    cite = instruction(
        "ny.source_documents.it204lli_2025.section_0015",
        "Enter the amount from line 5 or line 7.",
    )
    form_cite = embedded("8 Payment amount (from line 5 or line 7; see instructions)")
    if line_7 is not None:
        return value(line_7, evidence=[cite, form_cite])
    if line_5 is not None:
        return value(line_5, evidence=[cite, form_cite])
    return no_value(evidence=[cite, form_cite])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_33",
    type="date",
    mode="user_entry",
)
def it204ll_paid_preparer_signature_date(context):
    date_val = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Paid preparer must complete (see instr.) Date",
    )
    return value(
        date_val,
        evidence=[
            embedded("Paid preparer must complete (see instr.)"),
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_nytprin(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    return value(nytprin, evidence=[embedded("Preparer’s NYTPRIN")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        firm_name,
        evidence=[embedded("Firm’s name (or yours, if self-employed)")],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_ptin_or_ssn(context):
    ptin_ssn = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    return value(ptin_ssn, evidence=[embedded("Preparer’s PTIN or SSN")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_37",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_address_line_1(context):
    address = fact(
        context,
        "preparer_address_line_1",
        type="text",
        label="Address",
    )
    return value(address, evidence=[embedded("Address")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_ein(context):
    ein = fact(
        context,
        "preparer_ein",
        type="text",
        label="Employer identification number",
    )
    return value(
        ein,
        evidence=[embedded("Employer identification number")],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_39",
    type="date",
    mode="user_entry",
)
def general_partner_signature_date(context):
    sig_date = fact(
        context,
        "general_partner_signature_date",
        type="date",
        label="Date",
    )
    return value(sig_date, evidence=[embedded("Date")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_40",
    type="text",
    mode="user_entry",
)
def general_partner_daytime_phone_area_code(context):
    area_code = fact(
        context,
        "general_partner_daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code)",
    )
    return value(
        area_code,
        evidence=[
            embedded("Daytime phone number"),
            instruction(
                "ny.source_documents.it204lli_2025.section_0016",
                "Enter your daytime telephone number including the area code.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_41",
    type="text",
    mode="user_entry",
)
def general_partner_daytime_phone_local_number(context):
    local_number = fact(
        context,
        "general_partner_daytime_phone_number.local_number",
        type="text",
        label="Daytime phone number",
    )
    return value(
        local_number,
        evidence=[
            embedded("Daytime phone number"),
            instruction(
                "ny.source_documents.it204lli_2025.section_0016",
                "Enter your daytime telephone number including the area code.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_42",
    type="text",
    mode="user_entry",
)
def preparer_address_line_2(context):
    address = fact(
        context,
        "preparer_address_line_2",
        type="text",
        label="Address",
    )
    return value(address, evidence=[embedded("Address")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_43",
    type="text",
    mode="calculated",
    provides="preparer_nytprin_exclusion_code",
)
def preparer_nytprin_exclusion_code(context):
    nytprin = field(
        context,
        "ny.source_documents.it204ll_2025_fill_in.page_1.field_34",
        type="text",
    )
    cite_inst = instruction(
        "ny.source_documents.it204lli_2025.section_0017",
        "If you are not required to have a NYTPRIN, enter\nin the NYTPRIN excl. code box one of the specified 2-digit\ncodes listed below that indicates why you are exempt from the\nregistration requirement.",
    )
    cite_form = embedded("excl. code")
    if nytprin:
        return no_value(evidence=[cite_inst, cite_form])

    code = choice(
        context,
        "paid_preparer_exemption_code",
        label="NYTPRIN exclusion code",
        options={
            "01": "01 Attorney",
            "02": "02 Employee of attorney",
            "03": "03 CPA",
            "04": "04 Employee of CPA",
            "05": "05 PA (Public Accountant)",
            "06": "06 Employee of PA",
            "07": "07 Enrolled agent",
            "08": "08 Employee of enrolled agent",
            "09": "09 Volunteer tax preparer",
            "10": "10 Employee of business preparing that business’ return",
        },
    )
    if code is None:
        return no_value(evidence=[cite_inst, cite_form])
    return value(code, evidence=[cite_inst, cite_form])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_44",
    type="text",
    mode="user_entry",
)
def general_partner_email(context):
    email = fact(
        context,
        "general_partner_email",
        type="text",
        label="Email:",
    )
    return value(email, evidence=[embedded("Email:")])

@field_rule(
    target="ny.source_documents.it204ll_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def it204ll_preparer_email(context):
    email = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:",
    )
    return value(email, evidence=[embedded("Email:")])
