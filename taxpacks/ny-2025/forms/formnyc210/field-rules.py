@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(val, evidence=[embedded("Your first name")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="MI",
    )
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name (for a combined claim, enter spouse’s name on line below)",
    )
    return value(
        val,
        evidence=[
            embedded("Your last name (for a combined claim, enter spouse’s name on line below)")
        ],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_4",
    type="date",
    mode="user_entry",
)
def taxpayer_birth_date(context):
    val = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth (mmddyyyy)",
    )
    return value(val, evidence=[embedded("Your date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    val = fact(
        context,
        "spouse.name.first",
        type="text",
        label="Spouse’s first name",
    )
    return value(val, evidence=[embedded("Spouse’s first name")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    val = fact(
        context,
        "spouse.name.middle_initial",
        type="text",
        label="MI",
    )
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    val = fact(
        context,
        "spouse.name.last",
        type="text",
        label="Spouse’s last name",
    )
    return value(val, evidence=[embedded("Spouse’s last name")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_9",
    type="date",
    mode="user_entry",
)
def spouse_birth_date(context):
    val = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s date of birth (mmddyyyy)",
    )
    return value(val, evidence=[embedded("Spouse’s date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security number",
    )
    return value(val, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_street(context):
    val = fact(
        context,
        "taxpayer.mailing_address.street",
        type="text",
        label="Mailing address (number and street or PO Box)",
    )
    return value(
        val,
        evidence=[embedded("Mailing address (number and street or PO Box)")],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_apartment(context):
    val = fact(
        context,
        "taxpayer.mailing_address.apartment",
        type="text",
        label="Apartment number",
    )
    return value(val, evidence=[embedded("Apartment number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_city(context):
    val = fact(
        context,
        "taxpayer.mailing_address.city",
        type="text",
        label="City, village, or post office",
    )
    return value(val, evidence=[embedded("City, village, or post office")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_state(context):
    val = fact(
        context,
        "taxpayer.mailing_address.state",
        type="text",
        label="State",
    )
    return value(val, evidence=[embedded("State")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_zip(context):
    val = fact(
        context,
        "taxpayer.mailing_address.zip",
        type="text",
        label="ZIP code",
    )
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_country(context):
    val = fact(
        context,
        "taxpayer.mailing_address.country",
        type="text",
        label="Country",
    )
    return value(val, evidence=[embedded("Country")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def taxpayer_residence_county(context):
    val = fact(
        context,
        "taxpayer.residence.county",
        type="text",
        label="NYS county of residence while living in NY City",
    )
    return value(
        val,
        evidence=[embedded("NYS county of residence while living in NY City")],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def taxpayer_qualifying_residence_street(context):
    val = fact(
        context,
        "taxpayer.qualifying_residence.street",
        type="text",
        label="Address of New York City residence that qualifies you for this credit, if different from above",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Address of New York City residence that qualifies you for this credit, if different from above"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def taxpayer_qualifying_residence_apartment(context):
    val = fact(
        context,
        "taxpayer.qualifying_residence.apartment",
        type="text",
        label="Apartment number",
    )
    return value(val, evidence=[embedded("Apartment number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def taxpayer_qualifying_residence_city(context):
    val = fact(
        context,
        "taxpayer.qualifying_residence.city",
        type="text",
        label="City",
    )
    return value(val, evidence=[embedded("City")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def taxpayer_qualifying_residence_zip(context):
    val = fact(
        context,
        "taxpayer.qualifying_residence.zip",
        type="text",
        label="ZIP code",
    )
    return value(val, evidence=[embedded("ZIP code")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_22",
    type="date",
    mode="user_entry",
)
def taxpayer_death_date(context):
    val = fact(
        context,
        "taxpayer.death_date",
        type="date",
        label="Taxpayer’s date of death (mmddyyyy)",
    )
    return value(
        val,
        evidence=[embedded("Taxpayer’s date of death (mmddyyyy)")],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_23",
    type="date",
    mode="user_entry",
)
def spouse_death_date(context):
    val = fact(
        context,
        "spouse.death_date",
        type="date",
        label="Spouse’s date of death (mmddyyyy)",
    )
    return value(
        val,
        evidence=[embedded("Spouse’s date of death (mmddyyyy)")],
    )

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_24",
    type="choice",
    mode="choice",
)
def claim_type_single(context):
    claim_type = choice(
        context,
        "taxpayer.claim_type",
        label="Type of claim",
        options={
            "married_filing_combined": "Married filing a combined claim",
            "married_filing_separately": "Married but filing a separate claim",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if claim_type == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_25",
    type="choice",
    mode="choice",
)
def claim_type_married_filing_separately(context):
    claim_type = choice(
        context,
        "taxpayer.claim_type",
        label="Type of claim",
        options={
            "married_filing_combined": "Married filing a combined claim",
            "married_filing_separately": "Married but filing a separate claim",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if claim_type == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[embedded("Married but filing a separate claim")],
        )
    return no_value(evidence=[embedded("Married but filing a separate claim")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_26",
    type="choice",
    mode="choice",
)
def claim_type_married_filing_combined(context):
    claim_type = choice(
        context,
        "taxpayer.claim_type",
        label="Type of claim",
        options={
            "married_filing_combined": "Married filing a combined claim",
            "married_filing_separately": "Married but filing a separate claim",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if claim_type == "married_filing_combined":
        return value(
            "married_filing_combined",
            evidence=[embedded("Married filing a combined claim")],
        )
    return no_value(evidence=[embedded("Married filing a combined claim")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_27",
    type="choice",
    mode="choice",
)
def claim_type_qualifying_surviving_spouse(context):
    claim_type = choice(
        context,
        "taxpayer.claim_type",
        label="Type of claim",
        options={
            "married_filing_combined": "Married filing a combined claim",
            "married_filing_separately": "Married but filing a separate claim",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if claim_type == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[embedded("Qualifying surviving spouse")],
        )
    return no_value(evidence=[embedded("Qualifying surviving spouse")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_28",
    type="choice",
    mode="choice",
)
def taxpayer_can_be_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_29",
    type="choice",
    mode="choice",
)
def taxpayer_can_be_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_30",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_nyc_resident_months(context):
    val = fact(
        context,
        "taxpayer.nyc_resident_months",
        type="whole_number",
        label="Number of months during 2025 that you lived in New York City",
    )
    return value(
        val,
        evidence=[
            embedded(
                "2 Enter, in the box to the right, the number of months during 2025 that you lived in"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_31",
    type="choice",
    mode="choice",
)
def spouse_can_be_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "spouse_can_be_claimed_as_dependent",
        label="Can your spouse be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_32",
    type="choice",
    mode="choice",
)
def spouse_can_be_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "spouse_can_be_claimed_as_dependent",
        label="Can your spouse be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_33",
    type="whole_number",
    mode="user_entry",
)
def spouse_nyc_resident_months(context):
    val = fact(
        context,
        "spouse.nyc_resident_months",
        type="whole_number",
        label="Number of months during 2025 your spouse lived in New York City",
    )
    return value(
        val,
        evidence=[
            embedded(
                "4 Enter, in the box to the right, the number of months during 2025 your spouse lived in"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_34",
    type="choice",
    mode="choice",
)
def refund_choice_direct_deposit(context):
    ans = choice(
        context,
        "taxpayer.refund_choice",
        label="Mark one refund choice",
        options={
            "direct_deposit": "Direct deposit",
            "paper_check": "Paper check",
        },
    )
    if ans == "direct_deposit":
        return value("direct_deposit", evidence=[embedded("direct deposit (fill in line 6)")])
    return no_value(evidence=[embedded("direct deposit (fill in line 6)")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_35",
    type="choice",
    mode="choice",
)
def refund_choice_paper_check(context):
    ans = choice(
        context,
        "taxpayer.refund_choice",
        label="Mark one refund choice",
        options={
            "direct_deposit": "Direct deposit",
            "paper_check": "Paper check",
        },
    )
    if ans == "paper_check":
        return value("paper_check", evidence=[embedded("paper check")])
    return no_value(evidence=[embedded("paper check")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_36",
    type="boolean",
    mode="user_entry",
)
def taxpayer_direct_deposit_account_outside_us(context):
    val = fact(
        context,
        "taxpayer.direct_deposit.account_outside_us",
        type="boolean",
        label="Refund funds would go to an account outside the U.S.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "If the funds for your refund would go to an account outside the U.S., mark an X in this box (see instructions)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_37",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_personal_checking(context):
    val = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if val == "personal_checking":
        return value("personal_checking", evidence=[embedded("Personal"), embedded("checking")])
    return no_value(evidence=[embedded("Personal"), embedded("checking")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_38",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_personal_savings(context):
    val = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if val == "personal_savings":
        return value("personal_savings", evidence=[embedded("Personal"), embedded("savings")])
    return no_value(evidence=[embedded("Personal"), embedded("savings")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_39",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_business_checking(context):
    val = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if val == "business_checking":
        return value("business_checking", evidence=[embedded("Business"), embedded("checking")])
    return no_value(evidence=[embedded("Business"), embedded("checking")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_40",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_business_savings(context):
    val = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if val == "business_savings":
        return value("business_savings", evidence=[embedded("Business"), embedded("savings")])
    return no_value(evidence=[embedded("Business"), embedded("savings")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_41",
    type="text",
    mode="user_entry",
)
def taxpayer_direct_deposit_routing_number(context):
    val = fact(
        context,
        "taxpayer.direct_deposit.routing_number",
        type="text",
        label="6b Routing number",
    )
    return value(val, evidence=[embedded("6b Routing number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_42",
    type="text",
    mode="user_entry",
)
def taxpayer_direct_deposit_account_number(context):
    val = fact(
        context,
        "taxpayer.direct_deposit.account_number",
        label="6c Account number",
        type="text",
    )
    return value(val, evidence=[embedded("6c Account number")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_43",
    type="choice",
    mode="choice",
)
def third_party_designee_authorized_yes(context):
    ans = choice(
        context,
        "taxpayer.third_party_designee.authorized",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value(
            "yes",
            evidence=[
                embedded("Third-party"),
                embedded("designee? (see instr.)"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Third-party"),
            embedded("designee? (see instr.)"),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_44",
    type="choice",
    mode="choice",
)
def third_party_designee_authorized_no(context):
    ans = choice(
        context,
        "taxpayer.third_party_designee.authorized",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value(
            "no",
            evidence=[
                embedded("Third-party"),
                embedded("designee? (see instr.)"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Third-party"),
            embedded("designee? (see instr.)"),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    val = fact(
        context,
        "taxpayer.third_party_designee.name",
        type="text",
        label="Print designee’s name",
    )
    return value(val, evidence=[embedded("Print designee’s name")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_46",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_area_code(context):
    val = fact(
        context,
        "taxpayer.third_party_designee.phone.area_code",
        type="text",
        label="Designee’s phone number (area code)",
    )
    return value(val, evidence=[embedded("Designee’s phone number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    val = fact(
        context,
        "taxpayer.third_party_designee.phone.number",
        type="text",
        label="Designee’s phone number",
    )
    return value(val, evidence=[embedded("Designee’s phone number")])

@field_rule(target='ny.source_documents.nyc210_2025_fill_in.page_1.field_48', type='text', mode='user_entry')
def third_party_designee_email(context):
    val = fact(context, 'taxpayer.third_party_designee.email', type='text', label='Designee’s email address')
    return value(val, evidence=[embedded('Email:')])

@field_rule(target='ny.source_documents.nyc210_2025_fill_in.page_1.field_49', type='text', mode='user_entry')
def third_party_designee_pin(context):
    val = fact(context, 'taxpayer.third_party_designee.pin', type='text', label='Personal identification number (PIN)')
    return value(val, evidence=[embedded('Personal identification'), embedded('number (PIN)')])

@field_rule(target='ny.source_documents.nyc210_2025_fill_in.page_1.field_50', type='text', mode='user_entry')
def preparer_nytprin(context):
    val = fact(context, 'preparer_nytprin', type='text', label='Preparer’s NYTPRIN')
    return value(val, evidence=[embedded('Preparer’s NYTPRIN')])

@field_rule(target='ny.source_documents.nyc210_2025_fill_in.page_1.field_51', type='text', mode='calculated', provides='preparer.nytprin_exclusion_code')
def preparer_nytprin_exclusion_code(context):
    nytprin = field(context, 'ny.source_documents.nyc210_2025_fill_in.page_1.field_50', type='text')
    ev = [embedded('NYTPRIN'), embedded('excl. code'), instruction('ny.source_documents.nyc210i_2025.section_0010', 'If you are not required to have a NYTPRIN, enter in\nthe NYTPRIN excl. code box one of the specified 2-digit codes\nlisted below that indicates why you are exempt from the registration\nrequirement.')]
    if nytprin is not None:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), instruction('ny.source_documents.nyc210i_2025.section_0010', 'If you are not required to have a NYTPRIN, enter in\nthe NYTPRIN excl. code box one of the specified 2-digit codes\nlisted below that indicates why you are exempt from the registration\nrequirement.')])
    exemption_type = choice(context, 'preparer.nytprin_exemption_type', label='Exemption type from NYTPRIN registration', options={'attorney': 'Attorney', 'employee_of_attorney': 'Employee of attorney', 'cpa': 'CPA', 'employee_of_cpa': 'Employee of CPA', 'pa': 'PA (Public Accountant)', 'employee_of_pa': 'Employee of PA', 'enrolled_agent': 'Enrolled agent', 'employee_of_enrolled_agent': 'Employee of enrolled agent', 'volunteer_tax_preparer': 'Volunteer tax preparer', 'employee_of_business_preparing_that_business_return': 'Employee of business preparing that business’ return'})
    if exemption_type is None:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), instruction('ny.source_documents.nyc210i_2025.section_0010', 'If you are not required to have a NYTPRIN, enter in\nthe NYTPRIN excl. code box one of the specified 2-digit codes\nlisted below that indicates why you are exempt from the registration\nrequirement.')])
    code = lookup(context, 'ny.formnyc210.nytprin_exclusion_codes', keys=[exemption_type], type='text', column='code')
    if code is None:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), instruction('ny.source_documents.nyc210i_2025.section_0010', 'If you are not required to have a NYTPRIN, enter in\nthe NYTPRIN excl. code box one of the specified 2-digit codes\nlisted below that indicates why you are exempt from the registration\nrequirement.')])
    return value(code, evidence=[embedded('NYTPRIN'), embedded('excl. code'), instruction('ny.source_documents.nyc210i_2025.section_0010', 'If you are not required to have a NYTPRIN, enter in\nthe NYTPRIN excl. code box one of the specified 2-digit codes\nlisted below that indicates why you are exempt from the registration\nrequirement.')])

@field_rule(target='ny.source_documents.nyc210_2025_fill_in.page_1.field_52', type='text', mode='user_entry')
def preparer_printed_name(context):
    val = fact(context, 'preparer.name', type='text', label='Preparer’s printed name')
    return value(val, evidence=[embedded('Preparer’s printed name')])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def preparer_ptin_or_ssn(context):
    val = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    return value(val, evidence=[embedded("Preparer’s PTIN or SSN")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    val = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        val,
        evidence=[embedded("Firm’s name (or yours, if self-employed)")],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def preparer_firm_address_line_1(context):
    val = fact(
        context,
        "preparer.firm.address.line_1",
        type="text",
        label="Address",
    )
    return value(val, evidence=[embedded("Address")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def preparer_firm_address_line_2(context):
    val = fact(
        context,
        "preparer.firm.address.line_2",
        type="text",
        label="Address (continued)",
    )
    return value(val, evidence=[embedded("Address")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_57",
    type="text",
    mode="user_entry",
)
def preparer_email(context):
    val = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:",
    )
    return value(val, evidence=[embedded("Email:")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def preparer_firm_ein(context):
    val = fact(
        context,
        "preparer.firm.ein",
        type="text",
        label="Employer identification number",
    )
    return value(val, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_59",
    type="date",
    mode="user_entry",
)
def preparer_date(context):
    val = fact(
        context,
        "preparer.date",
        type="date",
        label="Date",
    )
    return value(val, evidence=[embedded("Date")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def taxpayer_occupation(context):
    val = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(val, evidence=[embedded("Your occupation")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry",
)
def spouse_occupation(context):
    val = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint claim)",
    )
    return value(
        val,
        evidence=[embedded("Spouse’s signature and occupation (if joint claim)")],
    )


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_62",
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
    return value(val, evidence=[embedded("Date")])

@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_63",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_area_code(context):
    val = fact(
        context,
        "taxpayer.phone.area_code",
        type="text",
        label="Daytime phone number (area code)",
    )
    return value(val, evidence=[embedded("Daytime phone number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    val = fact(
        context,
        "taxpayer.phone.number",
        type="text",
        label="Daytime phone number",
    )
    return value(val, evidence=[embedded("Daytime phone number")])


@field_rule(
    target="ny.source_documents.nyc210_2025_fill_in.page_1.field_65",
    type="text",
    mode="user_entry",
)
def taxpayer_email(context):
    val = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Email:",
    )
    return value(val, evidence=[embedded("Email:")])
