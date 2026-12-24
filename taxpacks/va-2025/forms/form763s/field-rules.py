@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="First Name")
    return value(val, evidence=[embedded("First Name")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    val = fact(context, "taxpayer.name.middle_initial", type="text", label="MI")
    return value(val, evidence=[embedded("MI")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Last Name")
    return value(val, evidence=[embedded("Last Name")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_4", type="text", mode="user_entry")
def taxpayer_suffix(context):
    val = fact(context, "taxpayer_name_suffix", type="text", label="Suffix")
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_5", type="text", mode="user_entry")
def taxpayer_social_security_number(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(val, evidence=[embedded("Your Social Security Number")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_6", type="text", mode="user_entry")
def taxpayer_address_street(context):
    val = fact(
        context,
        "taxpayer.address.street",
        type="text",
        label="Present Home Address (Number and Street, Including Apartment Number or Rural Route)",
    )
    return value(
        val,
        evidence=[
            embedded("Present Home Address (Number and Street, Including Apartment Number or Rural Route)")
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_7", type="text", mode="user_entry")
def spouse_social_security_number(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security Number",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s Social Security Number")
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_8", type="text", mode="user_entry")
def taxpayer_address_city(context):
    val = fact(
        context,
        "taxpayer.address.city",
        type="text",
        label="City, Town or Post Office",
    )
    return value(
        val,
        evidence=[
            embedded("City, Town or Post Office")
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_9", type="text", mode="user_entry")
def taxpayer_address_state(context):
    val = fact(
        context,
        "taxpayer.address.state",
        type="text",
        label="State",
    )
    return value(
        val,
        evidence=[
            embedded("State")
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_10", type="text", mode="user_entry")
def taxpayer_address_zip(context):
    val = fact(
        context,
        "taxpayer.address.zip",
        type="text",
        label="ZIP Code",
    )
    return value(
        val,
        evidence=[
            embedded("ZIP Code")
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_11",
    type="boolean",
    mode="user_entry",
)
def taxpayer_preparer_discussion_authorized(context):
    val = fact(
        context,
        "taxpayer.preparer_discussion_authorized_indicator",
        type="boolean",
        label="I authorize the Department of Taxation to discuss my return with my preparer.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "I authorize the Department of Taxation to discuss my return with my preparer."
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_12",
    type="boolean",
    mode="user_entry",
)
def return_amended_claim_indicator(context):
    val = fact(
        context,
        "return.amended_claim_indicator",
        type="boolean",
        label="Amended Claim",
    )
    return value(val, evidence=[embedded("Amended Claim")])

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_birth_date_month(context):
    val = fact(
        context,
        "taxpayer.birth_date.month",
        type="text",
        label="Date of Birth Your Birthday (MM-DD-YYYY)",
    )
    return value(val, evidence=[embedded("(MM-DD-YYYY)")])

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_14",
    type="text",
    mode="user_entry",
)
def taxpayer_birth_date_day(context):
    val = fact(
        context,
        "taxpayer.birth_date.day",
        type="text",
        label="Date of Birth Your Birthday (MM-DD-YYYY)",
    )
    return value(val, evidence=[embedded("(MM-DD-YYYY)")])

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_15",
    type="text",
    mode="user_entry",
)
def taxpayer_birth_date_year(context):
    val = fact(
        context,
        "taxpayer.birth_date.year",
        type="text",
        label="Date of Birth Your Birthday (MM-DD-YYYY)",
    )
    return value(val, evidence=[embedded("(MM-DD-YYYY)")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_16", type="boolean", mode="user_entry")
def taxpayer_deceased_indicator(context):
    val = fact(
        context,
        "taxpayer.deceased_indicator",
        type="boolean",
        label="Primary Taxpayer Deceased",
        description="Check if the primary taxpayer is deceased (Include Federal Form 1310 if applicable)",
    )
    return value(val, evidence=[embedded("Primary Taxpayer Deceased"), embedded("(Include Federal Form 1310 if applicable)")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number", mode="user_entry")
def exemption_category_number(context):
    val = fact(
        context,
        "exemption.category_number",
        type="whole_number",
        label="Exemption category number (1-4)",
        description="Review categories 1 - 4 below and enter the category number for which you are claiming an exemption.",
    )
    return value(val, evidence=[
        embedded("STEP I - Select Exemption Category"),
        embedded("Review categories 1 - 4 below and enter the category number for which you are claiming an exemption."),
    ])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_18", type="choice", mode="choice")
def commuter_state_exemption_dc(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Commuter State Exemption:")
    if category != 1:
        return no_value(evidence=[cite])
    state = choice(
        context,
        "commuter_state_exemption.state",
        label="Commuter state exemption state",
        description="State or district where your wages are taxed (Commuter State Exemption)",
        options={"DC": "District of Columbia", "KY": "Kentucky"},
    )
    if state == "DC":
        return value("DC", evidence=[cite, embedded("District of Columbia")])
    return no_value(evidence=[cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_19", type="choice", mode="choice")
def commuter_state_exemption_ky(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Commuter State Exemption:")
    if category != 1:
        return no_value(evidence=[cite])
    state = choice(
        context,
        "commuter_state_exemption.state",
        label="Commuter state exemption state",
        description="State or district where your wages are taxed (Commuter State Exemption)",
        options={"DC": "District of Columbia", "KY": "Kentucky"},
    )
    if state == "KY":
        return value("KY", evidence=[cite, embedded("Kentucky")])
    return no_value(evidence=[cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_20", type="choice", mode="choice")
def domiciliary_state_exemption_maryland(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Domiciliary State Exemption Maryland")
    if category != 2:
        return no_value(evidence=[cite])
    state = choice(
        context,
        "domiciliary_state_exemption.state",
        label="Domiciliary state exemption state",
        description="State of which you were a domiciliary or legal resident (Domiciliary State Exemption)",
        options={"Maryland": "Maryland", "Pennsylvania": "Pennsylvania", "West Virginia": "West Virginia"},
    )
    if state == "Maryland":
        return value("Maryland", evidence=[cite, instruction("va.source_documents.2025_form_763_s.section_0002", "Maryland")])
    return no_value(evidence=[cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_21", type="choice", mode="choice")
def domiciliary_state_exemption_pennsylvania(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Domiciliary State Exemption Pennsylvania")
    if category != 2:
        return no_value(evidence=[cite])
    state = choice(
        context,
        "domiciliary_state_exemption.state",
        label="Domiciliary state exemption state",
        description="State of which you were a domiciliary or legal resident (Domiciliary State Exemption)",
        options={"Maryland": "Maryland", "Pennsylvania": "Pennsylvania", "West Virginia": "West Virginia"},
    )
    if state == "Pennsylvania":
        return value("Pennsylvania", evidence=[cite, instruction("va.source_documents.2025_form_763_s.section_0002", "Pennsylvania")])
    return no_value(evidence=[cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_22", type="choice", mode="choice")
def domiciliary_state_exemption_west_virginia(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Domiciliary State Exemption West Virginia")
    if category != 2:
        return no_value(evidence=[cite])
    state = choice(
        context,
        "domiciliary_state_exemption.state",
        label="Domiciliary state exemption state",
        description="State of which you were a domiciliary or legal resident (Domiciliary State Exemption)",
        options={"Maryland": "Maryland", "Pennsylvania": "Pennsylvania", "West Virginia": "West Virginia"},
    )
    if state == "West Virginia":
        return value("West Virginia", evidence=[cite, instruction("va.source_documents.2025_form_763_s.section_0002", "West Virginia")])
    return no_value(evidence=[cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_23", type="text", mode="calculated",
            provides="military_spouse_exemption.elected_state")
def military_spouse_exemption_elected_state(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = instruction(
        "va.source_documents.2025_form_763_s.section_0002",
        "If you\nare claiming this exemption, enter the 2 letter state abbreviation for the state you are electing",
    )
    if category != 3:
        return no_value(evidence=[cite])
    elected = field(context, "va.source_documents.2025_form_763_s.page_2.field_16", type="text")
    if elected is None:
        return no_value(evidence=[cite])
    return value(elected, evidence=[cite, embedded("Legal State of Residency for Servicemember Spouse 2 letter state abbreviation")])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_24", type="text", mode="user_entry")
def tax_withheld_in_error_domiciliary_state(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite = embedded("Your Legal State of Residency 2 letter abbreviation")
    if category != 4:
        return no_value(evidence=[cite])
    val = fact(
        context,
        "taxpayer.domiciliary_or_legal_state_of_residency",
        type="text",
        label="Domiciliary or legal state of residency (2-letter abbreviation)",
        description="Enter the 2 letter state abbreviation for your domiciliary or legal state of residency.",
    )
    return value(val, evidence=[cite, instruction(
        "va.source_documents.2025_form_763_s.section_0002",
        "Enter the 2 letter state abbreviation for your domiciliary or legal state of residency",
    )])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_25", type="money", mode="user_entry")
def refund_requested_amount(context):
    val = fact(
        context,
        "refund.requested_amount",
        type="money",
        label="Virginia tax withheld requested to be refunded",
        description="Amount of Virginia tax withheld requested to be refunded. If amended, enter the full refund amount as it should have been reported on the original return. Provide copies of your withholding statements.",
    )
    return value(
        val,
        evidence=[
            embedded("STEP II - Enter amount of Virginia Tax withheld requested to be refunded:"),
            embedded("If amended, enter the full refund amount as it should have been reported on the"),
            embedded("original return. You must provide copies of your withholding statements."),
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_26", type="boolean", mode="user_entry")
def state_of_residence_return_enclosed_indicator(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    cite_step_3 = embedded(
        "STEP III - Avoid delays: If you are a Resident of a State with an Individual Income Tax, enclose"
    )
    cite_step_3_cont = embedded(
        "a complete copy of your State of Residence Income Tax Return and check this box."
    )
    cite_cat_3 = instruction(
        "va.source_documents.2025_form_763_s.section_0011",
        "claiming Exemption Category\n3 on the front of this form.",
    )
    if category == 3:
        no_income_tax = field(
            context,
            "va.source_documents.2025_form_763_s.page_2.field_27",
            type="boolean",
        )
        if no_income_tax is True:
            return no_value(
                evidence=[
                    cite_step_3,
                    cite_cat_3,
                    instruction(
                        "va.source_documents.2025_form_763_s.section_0014",
                        "If your state of residency for tax purposes does not have an income tax, check here.",
                    ),
                ]
            )
        return_not_filed = field(
            context,
            "va.source_documents.2025_form_763_s.page_2.field_26",
            type="choice",
        )
        if return_not_filed == "no":
            return no_value(
                evidence=[
                    cite_step_3,
                    cite_cat_3,
                    instruction(
                        "va.source_documents.2025_form_763_s.section_0014",
                        "Did you file a state income tax return for the year in question with the state reported\nunder question 4 above?",
                    ),
                ]
            )
    val = fact(
        context,
        "return.state_of_residence_return_enclosed_indicator",
        type="boolean",
        label="State of residence income tax return enclosed",
        description="If you are a resident of a state with an individual income tax, enclose a complete copy of your State of Residence Income Tax Return and check this box.",
    )
    return value(val, evidence=[cite_step_3, cite_step_3_cont])

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_27", type="text", mode="user_entry")
def direct_deposit_routing_transit_number(context):
    val = fact(
        context,
        "direct_deposit.routing_transit_number",
        type="text",
        label="Bank routing transit number",
        description="Direct bank deposit routing transit number (domestic accounts only; leave blank to receive refund by check).",
    )
    return value(
        val,
        evidence=[
            embedded("DIRECT BANK DEPOSIT"),
            embedded("Your Bank Routing Transit Number"),
            instruction(
                "va.source_documents.2025_form_763_s.section_0005",
                "If the Direct Deposit section below is not completed, your refund will be issued by check.",
            ),
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_1.field_28", type="text", mode="user_entry")
def direct_deposit_account_number(context):
    val = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Bank account number",
        description="Direct bank deposit account number (domestic accounts only; leave blank to receive refund by check).",
    )
    return value(
        val,
        evidence=[
            embedded("DIRECT BANK DEPOSIT"),
            embedded("Your Bank Account Number"),
            instruction(
                "va.source_documents.2025_form_763_s.section_0005",
                "If the Direct Deposit section below is not completed, your refund will be issued by check.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_29",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    selected = choice(
        context,
        "direct_deposit_account_type",
        label="DIRECT BANK DEPOSIT Account Type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "checking":
        return value("checking", evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_30",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    selected = choice(
        context,
        "direct_deposit_account_type",
        label="DIRECT BANK DEPOSIT Account Type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "savings":
        return value("savings", evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_31",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    val = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        val,
        evidence=[
            instruction(
                "va.source_documents.2025_form_763_s.section_0009",
                "Date",
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_32",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    val = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Your Phone",
    )
    return value(
        val,
        evidence=[
            instruction(
                "va.source_documents.2025_form_763_s.section_0009",
                "Your Phone",
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_33",
    type="text",
    mode="user_entry",
)
def paid_preparer_name(context):
    val = fact(
        context,
        "paid_preparer.name",
        type="text",
        label="Preparer’s Name",
    )
    return value(
        val,
        evidence=[
            instruction(
                "va.source_documents.2025_form_763_s.section_0010",
                "Preparer’s Name",
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_34",
    type="date",
    mode="user_entry",
)
def paid_preparer_signature_date(context):
    val = fact(
        context,
        "paid_preparer.signature_date",
        type="date",
        label="Preparer's Signature Date",
        description="Date signed by the paid preparer (Preparer's Use Only).",
    )
    return value(
        val,
        evidence=[
            embedded("Date"),
            instruction("va.source_documents.2025_form_763_s.section_0010", "Date"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_35",
    type="text",
    mode="user_entry",
)
def paid_preparer_phone_number(context):
    val = fact(
        context,
        "paid_preparer.phone_number",
        type="text",
        label="Preparer’s Phone Number",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s Phone Number"),
            instruction(
                "va.source_documents.2025_form_763_s.section_0010",
                "Preparer’s Phone Number",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_36",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_name_and_address(context):
    val = fact(
        context,
        "paid_preparer.firm_name_and_address",
        type="text",
        label="Firm’s Name (or Yours if Self-employed) and Address",
    )
    return value(
        val,
        evidence=[
            embedded("Firm’s Name (or Yours if Self-employed) and Address"),
            instruction(
                "va.source_documents.2025_form_763_s.section_0010",
                "Firm’s Name (or Yours if Self-employed) and Address",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_37",
    type="text",
    mode="user_entry",
)
def paid_preparer_tin(context):
    val = fact(
        context,
        "paid_preparer.tin",
        type="text",
        label="Preparer’s FEIN/PTIN/SSN",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s FEIN/PTIN/SSN"),
            instruction(
                "va.source_documents.2025_form_763_s.section_0010",
                "Preparer’s FEIN/PTIN/SSN",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763_s.page_1.field_38",
    type="text",
    mode="user_entry",
)
def paid_preparer_code(context):
    val = fact(
        context,
        "paid_preparer.code",
        type="text",
        label="Preparer's Code",
        description="Paid preparer's filing election or preparer code (Preparer's Use Only).",
    )
    return value(
        val,
        evidence=[
            embedded("Code"),
            instruction("va.source_documents.2025_form_763_s.section_0010", "Code"),
        ],
    )

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_1", type="choice", mode="choice")
def spouse_active_military_service_yes(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Was your spouse in active military service for the taxable year in question?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    answer = choice(
        context,
        "spouse_military_service.active_service_indicator",
        label="Was your spouse in active military service?",
        description="Was your spouse in active military service for the taxable year in question?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "yes":
        return value("yes", evidence=[gate, cite, embedded("Yes")])
    return no_value(evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_2", type="choice", mode="choice")
def spouse_active_military_service_no(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Was your spouse in active military service for the taxable year in question?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    answer = choice(
        context,
        "spouse_military_service.active_service_indicator",
        label="Was your spouse in active military service?",
        description="Was your spouse in active military service for the taxable year in question?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "no":
        return value("no", evidence=[gate, cite, embedded("No")])
    return no_value(evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_3", type="date", mode="user_entry")
def spouse_military_discharge_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("the date your spouse left the service?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "spouse_military_service.discharge_date",
        type="date",
        label="Date your spouse left military service",
        description="If your spouse was discharged from full-time military service, the date your spouse left the service.",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_4", type="text", mode="user_entry")
def spouse_duty_station_1_location(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Location of Duty Station (include country if not USA)")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.location.duty_station_1",
        type="text",
        label="Duty station 1 location",
        description="Location of your spouse's first duty station (include country if not USA)",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_5", type="date", mode="user_entry")
def spouse_duty_station_1_start_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Started")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.start_date.duty_station_1",
        type="date",
        label="Duty station 1 assignment start date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_6", type="date", mode="user_entry")
def spouse_duty_station_1_end_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Ended")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.end_date.duty_station_1",
        type="date",
        label="Duty station 1 assignment end date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_7", type="text", mode="user_entry")
def spouse_duty_station_2_location(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Location of Duty Station (include country if not USA)")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.location.duty_station_2",
        type="text",
        label="Duty station 2 location",
        description="Location of your spouse's second duty station (include country if not USA)",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_8", type="date", mode="user_entry")
def spouse_duty_station_2_start_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Started")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.start_date.duty_station_2",
        type="date",
        label="Duty station 2 assignment start date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_9", type="date", mode="user_entry")
def spouse_duty_station_2_end_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Ended")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.end_date.duty_station_2",
        type="date",
        label="Duty station 2 assignment end date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_10", type="text", mode="user_entry")
def spouse_duty_station_3_location(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Location of Duty Station (include country if not USA)")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.location.duty_station_3",
        type="text",
        label="Duty station 3 location",
        description="Location of your spouse's third duty station (include country if not USA)",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_11", type="date", mode="user_entry")
def spouse_duty_station_3_start_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Started")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.start_date.duty_station_3",
        type="date",
        label="Duty station 3 assignment start date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_12", type="date", mode="user_entry")
def spouse_duty_station_3_end_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    row = instruction("va.source_documents.2025_form_763_s.section_0012", "If your spouse was in the military at any time for the taxable year in question, provide his or her duty station(s)")
    cite = embedded("Date Assignment Ended")
    if category != 3:
        return no_value(evidence=[gate, cite])
    active = field(context, "va.source_documents.2025_form_763_s.page_2.field_1", type="choice")
    discharge = field(context, "va.source_documents.2025_form_763_s.page_2.field_3", type="date")
    if active != "yes" and discharge is None:
        return no_value(evidence=[gate, row, cite])
    val = fact(
        context,
        "spouse_military_service.duty_station.end_date.duty_station_3",
        type="date",
        label="Duty station 3 assignment end date",
    )
    return value(val, evidence=[gate, row, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_13", type="text", mode="user_entry")
def marriage_state(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Where and when were you and your spouse married?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "marriage.state",
        type="text",
        label="State where you and your spouse were married",
        description="Where were you and your spouse married? State",
    )
    return value(val, evidence=[gate, cite, embedded("State________________")])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_14", type="date", mode="user_entry")
def marriage_date(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Where and when were you and your spouse married?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "marriage.date",
        type="date",
        label="Date you and your spouse were married",
        description="When were you and your spouse married? (MM/DD/YYYY)",
    )
    return value(val, evidence=[gate, cite, embedded("MM/DD/YYYY")])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_15", type="boolean", mode="user_entry")
def spouse_military_id_card_not_issued(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("If a military identification card has not been issued, check here.")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "spouse_military_service.military_id_card_not_issued_indicator",
        type="boolean",
        label="Military spouse ID card not issued?",
        description="Check if a military identification card issued to spouses of military personnel has not been issued to you.",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_16", type="text", mode="user_entry")
def military_spouse_elected_state(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("and on Line 3 on the first page of this")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.elected_state",
        type="text",
        label="State you are electing as residence (2-letter abbreviation)",
        description="Under federal law you may elect the residence or domicile of your servicemember spouse, your residence or domicile, or the permanent duty station of your servicemember spouse. Enter the 2 letter state abbreviation.",
    )
    return value(val, evidence=[gate, cite, instruction(
        "va.source_documents.2025_form_763_s.section_0012",
        "Please enter the 2 letter state abbreviation for the state you are electing",
    )])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_17", type="boolean", mode="user_entry")
def military_spouse_les_enclosed(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Leave & Earning Statement (LES) for the year in question")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.leave_and_earning_statement_enclosed_indicator",
        type="boolean",
        label="Enclosing Leave & Earning Statement (LES)?",
        description="Check if you are enclosing a Leave & Earning Statement (LES) for the year in question.",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_18", type="boolean", mode="user_entry")
def military_spouse_drivers_license_enclosed(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Current driver’s license from the military servicemember’s domicile state if electing the military")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.drivers_license_enclosed_indicator",
        type="boolean",
        label="Enclosing current driver's license?",
        description="Check if you are enclosing a current driver's license from the servicemember's domicile state (if electing it) or from your domicile state (if electing yours).",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_19", type="boolean", mode="user_entry")
def military_spouse_dd_form_2058_enclosed(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("DD Form 2058 (State of Legal Residence Certificate)")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.dd_form_2058_enclosed_indicator",
        type="boolean",
        label="Enclosing DD Form 2058?",
        description="Check if you are enclosing DD Form 2058 (State of Legal Residence Certificate).",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_20", type="boolean", mode="user_entry")
def military_spouse_other_documents_enclosed(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Other _______________________________________________________________________________")
    if category != 3:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.other_documents_enclosed_indicator",
        type="boolean",
        label="Enclosing other documents?",
        description="Check if you are enclosing other documentation supporting your elected residence.",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_21", type="text", mode="user_entry")
def military_spouse_other_documents_description(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Other _______________________________________________________________________________")
    if category != 3:
        return no_value(evidence=[gate, cite])
    other = field(context, "va.source_documents.2025_form_763_s.page_2.field_20", type="boolean")
    if other != True:
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.other_documents_description",
        type="text",
        label="Description of other documents enclosed",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_22", type="choice", mode="choice")
def virginia_business_or_income_property_yes(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Do you own a business or any income producing property in Virginia?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    answer = choice(
        context,
        "military_spouse_qualification.virginia_business_or_income_property_indicator",
        label="Do you own a business or income-producing property in Virginia?",
        description="Do you own a business or any income producing property in Virginia?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "yes":
        return value("yes", evidence=[gate, cite, embedded("Yes")])
    return no_value(evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_23", type="choice", mode="choice")
def virginia_business_or_income_property_no(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("Do you own a business or any income producing property in Virginia?")
    if category != 3:
        return no_value(evidence=[gate, cite])
    answer = choice(
        context,
        "military_spouse_qualification.virginia_business_or_income_property_indicator",
        label="Do you own a business or income-producing property in Virginia?",
        description="Do you own a business or any income producing property in Virginia?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "no":
        return value("no", evidence=[gate, cite, embedded("No")])
    return no_value(evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_24", type="text", mode="user_entry")
def virginia_business_or_income_property_description(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction("va.source_documents.2025_form_763_s.section_0011", "before claiming Exemption Category")
    cite = embedded("If yes, please describe.")
    if category != 3:
        return no_value(evidence=[gate, cite])
    owns = field(context, "va.source_documents.2025_form_763_s.page_2.field_22", type="choice")
    if owns != "yes":
        return no_value(evidence=[gate, cite])
    val = fact(
        context,
        "military_spouse_qualification.virginia_business_or_income_property_description",
        type="text",
        label="Description of your Virginia business or income-producing property",
    )
    return value(val, evidence=[gate, cite])

@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_25", type="choice", mode="choice")
def elected_state_return_filed_yes(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction(
        "va.source_documents.2025_form_763_s.section_0011",
        "before claiming Exemption Category\n3 on the front of this form.",
    )
    cite = embedded("Did you file a state income tax return for the year in question with the state reported")
    cite_cont = embedded("under question 4 above?")
    if category != 3:
        return no_value(evidence=[gate, cite, cite_cont])
    answer = choice(
        context,
        "military_spouse_qualification.elected_state_return_filed_indicator",
        label="Did you file a state income tax return with your elected state?",
        description="Did you file a state income tax return for the year in question with the state reported under question 4?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "yes":
        return value("yes", evidence=[gate, cite, cite_cont, embedded("Yes")])
    return no_value(evidence=[gate, cite, cite_cont])


@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_26", type="choice", mode="choice")
def elected_state_return_filed_no(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction(
        "va.source_documents.2025_form_763_s.section_0011",
        "before claiming Exemption Category\n3 on the front of this form.",
    )
    cite = embedded("Did you file a state income tax return for the year in question with the state reported")
    cite_cont = embedded("under question 4 above?")
    if category != 3:
        return no_value(evidence=[gate, cite, cite_cont])
    answer = choice(
        context,
        "military_spouse_qualification.elected_state_return_filed_indicator",
        label="Did you file a state income tax return with your elected state?",
        description="Did you file a state income tax return for the year in question with the state reported under question 4?",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "no":
        return value("no", evidence=[gate, cite, cite_cont, embedded("No")])
    return no_value(evidence=[gate, cite, cite_cont])


@field_rule(target="va.source_documents.2025_form_763_s.page_2.field_27", type="boolean", mode="user_entry")
def residence_state_no_income_tax_indicator(context):
    category = field(context, "va.source_documents.2025_form_763_s.page_1.field_17", type="whole_number")
    gate = instruction(
        "va.source_documents.2025_form_763_s.section_0011",
        "before claiming Exemption Category\n3 on the front of this form.",
    )
    cite = embedded(
        "If your state of residency for tax purposes does not have an income tax, check here.............................."
    )
    if category != 3:
        return no_value(evidence=[gate, cite])
    filed_return_yes = field(context, "va.source_documents.2025_form_763_s.page_2.field_25", type="choice")
    if filed_return_yes == "yes":
        return no_value(
            evidence=[
                gate,
                cite,
                instruction(
                    "va.source_documents.2025_form_763_s.section_0014",
                    "If you answered yes, enclose a copy of your state income tax return for the year in question.",
                ),
            ]
        )
    val = fact(
        context,
        "military_spouse_qualification.residence_state_no_income_tax_indicator",
        type="boolean",
        label="Elected state of residency has no income tax?",
        description="Check if your state of residency for tax purposes does not have an income tax.",
    )
    return value(val, evidence=[gate, cite])
