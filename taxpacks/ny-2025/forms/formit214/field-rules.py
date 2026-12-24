@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    return value(first_name, evidence=[embedded("Your first name")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name (for a joint claim, enter spouse’s name)",
    )
    return value(
        last_name,
        evidence=[embedded("Your last name (for a joint claim, enter spouse’s name)")],
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_4", type="date", mode="user_entry")
def taxpayer_dob(context):
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Your date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse’s first name",
    )
    return value(first_name, evidence=[embedded("Spouse’s first name")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def spouse_middle_initial(context):
    mi = fact(context, "spouse_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse’s last name",
    )
    return value(last_name, evidence=[embedded("Spouse’s last name")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_9", type="date", mode="user_entry")
def spouse_dob(context):
    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Spouse’s date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security number",
    )
    return value(ssn, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def mailing_address_street(context):
    street = fact(
        context,
        "mailing_address_street",
        type="text",
        label="Current mailing address (number and street or PO Box)",
    )
    return value(
        street,
        evidence=[embedded("Current mailing address (number and street or PO Box)")],
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def mailing_address_apt(context):
    apt = fact(
        context,
        "mailing_address_apt",
        type="text",
        label="Apartment number",
    )
    return value(apt, evidence=[embedded("Apartment number")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def nys_county_of_residence(context):
    county = fact(
        context,
        "nys_county_of_residence",
        type="text",
        label="New York State county of residence",
    )
    return value(
        county,
        evidence=[embedded("New York State county of residence")],
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def mailing_address_city(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City, village, or post office",
    )
    return value(
        city,
        evidence=[embedded("City, village, or post office")],
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def mailing_address_state(context):
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
    )
    return value(state, evidence=[embedded("State")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def mailing_address_zip(context):
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP code",
    )
    return value(zip_code, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def mailing_address_country(context):
    country = fact(
        context,
        "mailing_address_country",
        type="text",
        label="Country",
    )
    return value(country, evidence=[embedded("Country")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def qualifying_residence_street(context):
    street = fact(
        context,
        "qualifying_residence_street",
        type="text",
        label="Street address of New York residence that qualifies you for this credit, if different from above",
    )
    return value(
        street,
        evidence=[embedded("Street address of New York residence that qualifies you for this credit, if different from above")],
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def qualifying_residence_apt(context):
    apt = fact(
        context,
        "qualifying_residence_apt",
        type="text",
        label="Apartment number",
    )
    return value(apt, evidence=[embedded("Apartment number")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_20", type="text", mode="user_entry")
def qualifying_residence_city(context):
    city = fact(
        context,
        "qualifying_residence_city",
        type="text",
        label="City, village, or rural route",
    )
    return value(city, evidence=[embedded("City, village, or rural route")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def qualifying_residence_zip(context):
    zip_code = fact(
        context,
        "qualifying_residence_zip",
        type="text",
        label="ZIP code",
    )
    return value(zip_code, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_22", type="choice", mode="choice")
def nys_resident_all_year_yes(context):
    selected = choice(
        context,
        "nys_resident_all_year",
        label="Were you a New York State resident for all of 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("1 Were you a New York State resident for all of 2025"), embedded("Yes")])
    return no_value(evidence=[embedded("1 Were you a New York State resident for all of 2025"), embedded("Yes")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_23", type="choice", mode="choice")
def nys_resident_all_year_no(context):
    selected = choice(
        context,
        "nys_resident_all_year",
        label="Were you a New York State resident for all of 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[embedded("1 Were you a New York State resident for all of 2025"), embedded("No")])
    return no_value(evidence=[embedded("1 Were you a New York State resident for all of 2025"), embedded("No")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_24", type="choice", mode="choice")
def occupied_same_residence_six_months_yes(context):
    selected = choice(
        context,
        "occupied_same_residence_six_months",
        label="Did you occupy the same residence for at least six months during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("2 Did you occupy the same residence for at least six months during 2025?"), embedded("Yes")])
    return no_value(evidence=[embedded("2 Did you occupy the same residence for at least six months during 2025?"), embedded("Yes")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_25", type="choice", mode="choice")
def occupied_same_residence_six_months_no(context):
    selected = choice(
        context,
        "occupied_same_residence_six_months",
        label="Did you occupy the same residence for at least six months during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value("no", evidence=[embedded("2 Did you occupy the same residence for at least six months during 2025?"), embedded("No")])
    return no_value(evidence=[embedded("2 Did you occupy the same residence for at least six months during 2025?"), embedded("No")])

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_26", type="choice", mode="choice")
def owned_property_value_over_85000_yes(context):
    selected = choice(
        context,
        "owned_property_value_over_85000",
        label="Did you own real property with a current market value of more than $85,000 during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("3 Did you own real property with a current market value of more than $85,000 during 2025?"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("3 Did you own real property with a current market value of more than $85,000 during 2025?"),
            embedded("Yes"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_27", type="choice", mode="choice")
def owned_property_value_over_85000_no(context):
    selected = choice(
        context,
        "owned_property_value_over_85000",
        label="Did you own real property with a current market value of more than $85,000 during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("3 Did you own real property with a current market value of more than $85,000 during 2025?"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("3 Did you own real property with a current market value of more than $85,000 during 2025?"),
            embedded("No"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_28", type="choice", mode="choice")
def claimed_as_dependent_federal_return_yes(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("4 Can you be claimed as a dependent on another taxpayer’s 2025 federal return?"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("4 Can you be claimed as a dependent on another taxpayer’s 2025 federal return?"),
            embedded("Yes"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_29", type="choice", mode="choice")
def claimed_as_dependent_federal_return_no(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s 2025 federal return?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("4 Can you be claimed as a dependent on another taxpayer’s 2025 federal return?"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("4 Can you be claimed as a dependent on another taxpayer’s 2025 federal return?"),
            embedded("No"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_30", type="choice", mode="choice")
def resided_in_public_housing_yes(context):
    selected = choice(
        context,
        "resided_in_public_housing",
        label="Did you reside in public housing, or other residence completely exempted from real property taxes in 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("5 Did you reside in public housing, or other residence completely exempted from real property taxes in 2025? (see instr.)."),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("5 Did you reside in public housing, or other residence completely exempted from real property taxes in 2025? (see instr.)."),
            embedded("Yes"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_31", type="choice", mode="choice")
def resided_in_public_housing_no(context):
    selected = choice(
        context,
        "resided_in_public_housing",
        label="Did you reside in public housing, or other residence completely exempted from real property taxes in 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("5 Did you reside in public housing, or other residence completely exempted from real property taxes in 2025? (see instr.)."),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("5 Did you reside in public housing, or other residence completely exempted from real property taxes in 2025? (see instr.)."),
            embedded("No"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_32", type="choice", mode="choice")
def lived_in_nursing_home_yes(context):
    selected = choice(
        context,
        "lived_in_nursing_home",
        label="Did you live in a nursing home during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("6 Did you live in a nursing home during 2025? (If you mark an X in the Yes box, see instructions.)......................."),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6 Did you live in a nursing home during 2025? (If you mark an X in the Yes box, see instructions.)......................."),
            embedded("Yes"),
        ]
    )

@field_rule(target="ny.source_documents.it214_2025_fill_in.page_1.field_33", type="choice", mode="choice")
def lived_in_nursing_home_no(context):
    selected = choice(
        context,
        "lived_in_nursing_home",
        label="Did you live in a nursing home during 2025?",
        options={"no": "No", "yes": "Yes"},
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("6 Did you live in a nursing home during 2025? (If you mark an X in the Yes box, see instructions.)......................."),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6 Did you live in a nursing home during 2025? (If you mark an X in the Yes box, see instructions.)......................."),
            embedded("No"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def senior_first_name(context):
    first_name = fact(
        context,
        "senior_first_name",
        type="text",
        label="7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions). A – First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions)."),
            embedded("A – First name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def senior_last_name(context):
    last_name = fact(
        context,
        "senior_last_name",
        type="text",
        label="7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions). Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions)."),
            embedded("Last name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def senior_ssn(context):
    ssn = fact(
        context,
        "senior_ssn",
        type="text",
        label="7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions). B – Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions)."),
            embedded("B – Social Security number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_37",
    type="date",
    mode="user_entry",
)
def senior_dob(context):
    dob = fact(
        context,
        "senior_dob",
        type="date",
        label="7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions). C – Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("7 Complete below if you, your spouse (if married), or a dependent was 65 or older (see instructions)."),
            embedded("C – Date of birth"),
            embedded("(mmddyyyy)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def federal_adjusted_gross_income(context):
    ev = [
        embedded(
            "8 Federal adjusted gross income (FAGI) (see instructions) ............................................................................."
        ),
        embedded("8"),
    ]
    fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi is not None:
        return value(fagi, evidence=ev)
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="8 Federal adjusted gross income (FAGI) (see instructions)",
    )
    return value(fagi, evidence=ev)

@field_rule(target='ny.source_documents.it214_2025_fill_in.page_1.field_39', type='rate', mode='calculated', provides='fagi_rate')
def fagi_rate(context):
    line_8 = field(context, 'ny.source_documents.it214_2025_fill_in.page_1.field_38', type='money')
    rate_evidence = [embedded('9 Enter the rate that applies to your federal adjusted gross income (line 8) (see Table 1 on the last'), embedded('page of this form)........................................................................................................................................'), embedded('9')]
    if line_8 is None:
        return no_value(evidence=[embedded('9 Enter the rate that applies to your federal adjusted gross income (line 8) (see Table 1 on the last'), embedded('page of this form)........................................................................................................................................'), embedded('9')])
    if line_8 > dollars(18000):
        return no_value(evidence=[embedded('If line 8 is more than $18,000, stop; you do not qualify for this credit.')])
    rate_val = lookup(context, 'ny.formit214.table_1', keys=[line_8], type='rate', column='rate')
    if rate_val is None:
        return no_value(evidence=[embedded('9 Enter the rate that applies to your federal adjusted gross income (line 8) (see Table 1 on the last'), embedded('page of this form)........................................................................................................................................'), embedded('9')])
    return value(rate_val, evidence=[embedded('9 Enter the rate that applies to your federal adjusted gross income (line 8) (see Table 1 on the last'), embedded('page of this form)........................................................................................................................................'), embedded('9')])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_1.field_40",
    type="money",
    mode="calculated",
    provides="fagi_times_rate",
)
def fagi_times_rate(context):
    line_8 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_38",
        type="money",
    )
    line_9 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_39",
        type="rate",
    )
    source = embedded(
        "10 Multiply line 8 by line 9................................................................................................................................ 10"
    )
    if line_8 is None or line_9 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_8 * line_9), evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_1",
    type="money",
    mode="user_entry",
)
def total_rent_paid(context):
    rent = fact(
        context,
        "total_rent_paid",
        type="money",
        label="11 Enter the total amount of rent you paid during 2025. (Do not include any subsidized part of your rental charge.)",
    )
    return value(
        rent,
        evidence=[
            embedded("11 Enter the total amount of rent you paid during 2025. (Do not include any subsidized"),
            embedded("part of your rental charge.)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_2",
    type="money",
    mode="calculated",
    provides="adjusted_rent",
)
def adjusted_rent(context):
    line_11 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_1",
        type="money",
    )
    source = embedded("12 Adjusted rent – If line 11 includes charges for:")
    if line_11 is None or line_11 <= dollars(0):
        return no_value(evidence=[source])
    charges_included = choice(
        context,
        "rent_charges_included",
        label="Charges included in rent",
        options={
            "heat_gas_electricity_furnishings_board": "Heat, gas, electricity, furnishings, and board",
            "heat_gas_electricity_furnishings": "Heat, gas, electricity, and furnishings",
            "heat_gas_electricity": "Heat, gas, and electricity",
            "heat_or_heat_and_gas": "Heat or heat and gas",
            "none_of_the_above": "None of the above",
        },
    )
    if charges_included == "heat_gas_electricity_furnishings_board":
        return value(
            round_dollars(line_11 * 0.5),
            evidence=[embedded("50% (0.5) of line 11")],
        )
    if charges_included == "heat_gas_electricity_furnishings":
        return value(
            round_dollars(line_11 * 0.75),
            evidence=[embedded("75% (0.75) of line 11")],
        )
    if charges_included == "heat_gas_electricity":
        return value(
            round_dollars(line_11 * 0.8),
            evidence=[embedded("80% (0.8) of line 11")],
        )
    if charges_included == "heat_or_heat_and_gas":
        return value(
            round_dollars(line_11 * 0.85),
            evidence=[embedded("85% (0.85) of line 11")],
        )
    return value(
        line_11,
        evidence=[embedded("100% of line 11")],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_3",
    type="money",
    mode="calculated",
    provides="average_monthly_adjusted_rent",
)
def average_monthly_adjusted_rent(context):
    line_12 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_2",
        type="money",
    )
    source = embedded("13 Average monthly adjusted rent (divide line 12 by the number of months you paid rent)")
    if line_12 is None:
        return no_value(evidence=[source])
    months = fact(
        context,
        "months_rent_paid",
        type="whole_number",
        label="Number of months you paid rent in 2025",
    )
    if months is None or months <= 0:
        return no_value(evidence=[source])
    return value(round_dollars(line_12 / months), evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_4",
    type="money",
    mode="calculated",
    provides="renter_real_property_tax_equivalent",
)
def renter_real_property_tax_equivalent(context):
    line_12 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_13 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_3",
        type="money",
    )
    calc_source = embedded("14 Multiply line 12 by 25% (0.25); enter here and on line 18")
    stop_source = embedded("If line 13 is more than $450, stop; you do not qualify for this credit.")
    if line_12 is None:
        return no_value(evidence=[calc_source])
    if line_13 is not None and line_13 > dollars(450):
        return no_value(evidence=[stop_source])
    return value(round_dollars(line_12 * 0.25), evidence=[calc_source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def real_property_taxes_paid(context):
    taxes = fact(
        context,
        "real_property_taxes_paid",
        type="money",
        label="15 Real property taxes paid during 2025 (see instructions)",
    )
    return value(
        taxes,
        evidence=[
            embedded("15 Real property taxes paid during 2025 (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def special_assessments(context):
    assessments = fact(
        context,
        "special_assessments",
        type="money",
        label="16 Special assessments",
    )
    return value(
        assessments,
        evidence=[
            embedded("16 Special assessments"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="total_homeowner_real_property_taxes",
)
def total_homeowner_real_property_taxes(context):
    line_15 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_5",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_6",
        type="money",
    )
    source = embedded("17 Add lines 15 and 16; enter here and on line 18")
    if line_15 is None and line_16 is None:
        return no_value(evidence=[source])
    total = (line_15 or dollars(0)) + (line_16 or dollars(0))
    return value(total, evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="qualifying_real_property_tax",
)
def qualifying_real_property_tax(context):
    line_14 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_4",
        type="money",
    )
    line_17 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_7",
        type="money",
    )
    source = instruction(
        "ny.source_documents.it214i_2025.section_0012",
        "Line 18 – If you rented your residence for all of 2025, enter the amount\nfrom line 14.\n\nIf you owned your residence for all of 2025, enter the amount from\nline 17.\n\nIf you owned your residence for part of the tax year and rented your\nresidence for part of the tax year, add the amount from line 17 to the\namount from line 14. Enter the total on line 18.",
    )
    if line_14 is None and line_17 is None:
        return no_value(evidence=[source])
    total = (line_14 or dollars(0)) + (line_17 or dollars(0))
    return value(total, evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_9",
    type="money",
    mode="copied",
)
def fagi_times_rate_line_19(context):
    line_10 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_40",
        type="money",
    )
    source = embedded("19 Enter amount from line 10")
    if line_10 is None:
        return no_value(evidence=[source])
    return value(line_10, evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="real_property_tax_credit",
)
def credit_amount(context):
    line_18 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_8",
        type="money",
    )
    line_19 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_2.field_9",
        type="money",
    )
    line_20_source = embedded(
        "20 Credit amount (Enter the appropriate amount from table A or B on the last page of this form)"
    )
    stop_line_18 = embedded("If line 18 is zero or less, stop; no credit is allowed.")
    stop_line_19 = embedded(
        "If line 19 is equal to or more than line 18, stop; you do not qualify for this credit."
    )

    if line_18 is None:
        return no_value(evidence=[line_20_source])
    if line_18 <= dollars(0):
        return no_value(evidence=[stop_line_18])

    if line_19 is None:
        return no_value(evidence=[line_20_source])
    if line_19 >= line_18:
        return no_value(evidence=[stop_line_19])

    line_8 = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_38",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[line_20_source])

    senior_first = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_34",
        type="text",
    )
    senior_last = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_35",
        type="text",
    )
    senior_ssn = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_36",
        type="text",
    )
    senior_dob = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_37",
        type="date",
    )
    has_senior = (
        senior_first is not None
        or senior_last is not None
        or senior_ssn is not None
        or senior_dob is not None
    )

    max_credit = lookup(
        context,
        "ny.formit214.table_a_and_b",
        keys=[has_senior, line_8],
        type="money",
        column="credit_amount",
    )
    if max_credit is None:
        return no_value(evidence=[line_20_source])

    diff = line_18 - line_19
    credit = min(round_dollars(diff * 0.5), max_credit)
    return value(credit, evidence=[line_20_source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_11",
    type="choice",
    mode="choice",
)
def refund_choice_direct_deposit(context):
    selected = choice(
        context,
        "refund_choice",
        label="Refund choice",
        options={
            "direct_deposit": "direct deposit (fill in line 21)",
            "paper_check": "paper check",
        },
    )
    if selected == "direct_deposit":
        return value(
            "direct_deposit",
            evidence=[
                embedded("Mark an X in either the direct deposit or paper check box to indicate your refund choice."),
                embedded("direct deposit (fill in line 21)"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in either the direct deposit or paper check box to indicate your refund choice."),
            embedded("direct deposit (fill in line 21)"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_2.field_12",
    type="choice",
    mode="choice",
)
def refund_choice_paper_check(context):
    selected = choice(
        context,
        "refund_choice",
        label="Refund choice",
        options={
            "direct_deposit": "direct deposit (fill in line 21)",
            "paper_check": "paper check",
        },
    )
    if selected == "paper_check":
        return value(
            "paper_check",
            evidence=[
                embedded("Mark an X in either the direct deposit or paper check box to indicate your refund choice."),
                embedded("paper check"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in either the direct deposit or paper check box to indicate your refund choice."),
            embedded("paper check"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_1",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_3(context):
    ssn = field(
        context,
        "ny.source_documents.it214_2025_fill_in.page_1.field_5",
        type="text",
    )
    source = embedded("Your Social Security number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_2",
    type="boolean",
    mode="user_entry",
)
def refund_outside_us_account(context):
    outside_us = fact(
        context,
        "refund_outside_us_account",
        type="boolean",
        label="If the funds for your refund would go to an account outside the U.S., mark an X in this box (see instructions)",
    )
    return value(
        outside_us,
        evidence=[
            embedded("If the funds for your refund would go to an account outside the U.S., mark an X in this box (see instructions)")
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_3",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_personal_checking(context):
    selected = choice(
        context,
        "bank_account_type",
        label="21a Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if selected == "personal_checking":
        return value(
            "personal_checking",
            evidence=[
                embedded("21a Account type:"),
                embedded("Personal checking"),
            ],
        )
    return no_value(
        evidence=[
            embedded("21a Account type:"),
            embedded("Personal checking"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_4",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_personal_savings(context):
    selected = choice(
        context,
        "bank_account_type",
        label="21a Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if selected == "personal_savings":
        return value(
            "personal_savings",
            evidence=[
                embedded("21a Account type:"),
                embedded("Personal savings"),
            ],
        )
    return no_value(
        evidence=[
            embedded("21a Account type:"),
            embedded("Personal savings"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_5",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_business_checking(context):
    selected = choice(
        context,
        "bank_account_type",
        label="21a Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if selected == "business_checking":
        return value(
            "business_checking",
            evidence=[
                embedded("21a Account type:"),
                embedded("Business checking"),
            ],
        )
    return no_value(
        evidence=[
            embedded("21a Account type:"),
            embedded("Business checking"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_6",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_business_savings(context):
    selected = choice(
        context,
        "bank_account_type",
        label="21a Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        },
    )
    if selected == "business_savings":
        return value(
            "business_savings",
            evidence=[
                embedded("21a Account type:"),
                embedded("Business savings"),
            ],
        )
    return no_value(
        evidence=[
            embedded("21a Account type:"),
            embedded("Business savings"),
        ]
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_7",
    type="text",
    mode="user_entry",
)
def direct_deposit_routing_number(context):
    routing_number = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="21b Routing number",
    )
    return value(
        routing_number,
        evidence=[
            embedded("21b Routing number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_8",
    type="text",
    mode="user_entry",
)
def direct_deposit_account_number(context):
    account_number = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="21c Account number",
    )
    return value(
        account_number,
        evidence=[
            embedded("21c Account number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_9",
    type="choice",
    mode="choice",
)
def third_party_designee_yes(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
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
    target="ny.source_documents.it214_2025_fill_in.page_3.field_10",
    type="choice",
    mode="choice",
)
def third_party_designee_no(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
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
    target="ny.source_documents.it214_2025_fill_in.page_3.field_11",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    name = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Print designee’s name",
    )
    return value(
        name,
        evidence=[
            embedded("Print designee’s name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_12",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_area_code(context):
    area_code = fact(
        context,
        "third_party_designee_phone_area_code",
        type="text",
        label="Designee’s phone number (area code)",
    )
    return value(
        area_code,
        evidence=[
            embedded("Designee’s phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_13",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    phone = fact(
        context,
        "third_party_designee_phone_number",
        type="text",
        label="Designee’s phone number",
    )
    return value(
        phone,
        evidence=[
            embedded("Designee’s phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_14",
    type="text",
    mode="user_entry",
)
def third_party_designee_email(context):
    email = fact(
        context,
        "third_party_designee_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_15",
    type="text",
    mode="user_entry",
)
def third_party_designee_pin(context):
    pin = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)",
    )
    return value(
        pin,
        evidence=[
            embedded("Personal identification"),
            embedded("number (PIN)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_16",
    type="text",
    mode="user_entry",
)
def preparer_nytprin(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    return value(
        nytprin,
        evidence=[
            embedded("Preparer’s NYTPRIN"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_17",
    type="text",
    mode="user_entry",
)
def preparer_nytprin_excl_code(context):
    excl_code = fact(
        context,
        "preparer_nytprin_excl_code",
        type="text",
        label="NYTPRIN excl. code",
    )
    return value(
        excl_code,
        evidence=[
            embedded("NYTPRIN"),
            embedded("excl. code"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_18",
    type="text",
    mode="user_entry",
)
def preparer_printed_name(context):
    printed_name = fact(
        context,
        "preparer_printed_name",
        type="text",
        label="Preparer’s printed name",
    )
    return value(
        printed_name,
        evidence=[
            embedded("Preparer’s printed name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_19",
    type="text",
    mode="user_entry",
)
def preparer_ptin_or_ssn(context):
    ptin_or_ssn = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    return value(
        ptin_or_ssn,
        evidence=[
            embedded("Preparer’s PTIN or SSN"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_20",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm’s name (or yours, if self-employed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_21",
    type="text",
    mode="user_entry",
)
def preparer_address_street(context):
    address = fact(
        context,
        "preparer_address_street",
        type="text",
        label="Address",
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_22",
    type="text",
    mode="user_entry",
)
def preparer_address_city_state_zip(context):
    city_state_zip = fact(
        context,
        "preparer_address_city_state_zip",
        type="text",
        label="Address (city, state, and ZIP code)",
    )
    return value(
        city_state_zip,
        evidence=[
            embedded("Address"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_23",
    type="text",
    mode="user_entry",
)
def preparer_email(context):
    email = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_24",
    type="text",
    mode="user_entry",
)
def preparer_ein(context):
    ein = fact(
        context,
        "preparer_ein",
        type="text",
        label="Employer identification number",
    )
    return value(
        ein,
        evidence=[
            embedded("Employer identification number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_25",
    type="date",
    mode="user_entry",
)
def preparer_signature_date(context):
    sig_date = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_26",
    type="text",
    mode="user_entry",
)
def taxpayer_occupation(context):
    occupation = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(
        occupation,
        evidence=[
            embedded("Your occupation"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_27",
    type="text",
    mode="user_entry",
)
def spouse_occupation(context):
    occupation = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint claim)",
    )
    return value(
        occupation,
        evidence=[
            embedded("Spouse’s signature and occupation (if joint claim)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_28",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_29",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone_area_code(context):
    area_code = fact(
        context,
        "taxpayer_daytime_phone_area_code",
        type="text",
        label="Daytime phone number (area code)",
    )
    return value(
        area_code,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_30",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone_number(context):
    phone = fact(
        context,
        "taxpayer_daytime_phone_number",
        type="text",
        label="Daytime phone number",
    )
    return value(
        phone,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it214_2025_fill_in.page_3.field_31",
    type="text",
    mode="user_entry",
)
def taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
        ],
    )
