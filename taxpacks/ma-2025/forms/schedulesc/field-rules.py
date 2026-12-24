@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY",
    )
    return value(
        name,
        evidence=[
            embedded("Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_header(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_3",
    type="text",
    mode="user_entry",
)
def principal_residence_street_address(context):
    street = fact(
        context,
        "property_street_address",
        type="text",
        label="Street address of principal residence with a failed system",
    )
    return value(
        street,
        evidence=[
            embedded(
                "Street address of principal residence with a failed system (must be in Massachusetts; do not enter PO box)"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_4",
    type="text",
    mode="user_entry",
)
def principal_residence_city(context):
    city = fact(
        context,
        "property_city",
        type="text",
        label="City/Town",
    )
    return value(city, evidence=[embedded("City/Town")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_5",
    type="text",
    mode="user_entry",
)
def principal_residence_state(context):
    st = fact(
        context,
        "property_state",
        type="text",
        label="State",
    )
    return value(st, evidence=[embedded("State")])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_6",
    type="text",
    mode="user_entry",
)
def principal_residence_zip(context):
    zip_code = fact(
        context,
        "property_zip_code",
        type="text",
        label="Zip",
    )
    return value(zip_code, evidence=[embedded("Zip")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_7",
    type="text",
    mode="user_entry",
)
def principal_residence_phone_number(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone number",
    )
    return value(phone, evidence=[embedded("Phone number")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_8",
    type="date",
    mode="user_entry",
)
def certificate_of_compliance_issue_date(context):
    compliance_date = fact(
        context,
        "certificate_of_compliance_date",
        type="date",
        label="Date certificate of compliance or verification letter issued",
    )
    return value(
        compliance_date,
        evidence=[
            embedded(
                "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_9",
    type="text",
    mode="user_entry",
)
def approving_authority(context):
    authority = fact(
        context,
        "approving_authority_name",
        type="text",
        label="Name of approving authority",
    )
    return value(
        authority,
        evidence=[embedded("1b Name of approving authority")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_10",
    type="rate",
    mode="user_entry",
)
def ownership_costs_percentage(context):
    percentage = fact(
        context,
        "ownership_or_costs_paid_percentage",
        type="rate",
        label="Percentage of total actual costs paid",
    )
    return value(
        percentage,
        evidence=[
            embedded(
                "2 If you were the sole owner of the property, enter 100%; otherwise enter the percentage of the total actual costs that you paid"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_11",
    type="text",
    mode="user_entry",
)
def co_owners_or_condominium_info_line_1(context):
    info = fact(
        context,
        "co_owners_or_condominium_info.line_1",
        type="text",
        label="Co-owners or condominium information (line 1)",
    )
    return value(
        info,
        evidence=[
            embedded(
                "List names, addresses and pct. of ownership of any co-owners of above property. If a condominium, list legal name of condominium association and total number of owners"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_12",
    type="text",
    mode="user_entry",
)
def co_owners_or_condominium_info_line_2(context):
    info = fact(
        context,
        "co_owners_or_condominium_info.line_2",
        type="text",
        label="Co-owners or condominium information (line 2)",
    )
    return value(
        info,
        evidence=[
            embedded(
                "List names, addresses and pct. of ownership of any co-owners of above property. If a condominium, list legal name of condominium association and total number of owners"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_13",
    type="text",
    mode="user_entry",
)
def co_owners_or_condominium_info_line_3(context):
    info = fact(
        context,
        "co_owners_or_condominium_info.line_3",
        type="text",
        label="Co-owners or condominium information (line 3)",
    )
    return value(
        info,
        evidence=[
            embedded(
                "List names, addresses and pct. of ownership of any co-owners of above property. If a condominium, list legal name of condominium association and total number of owners"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_14",
    type="boolean",
    mode="user_entry",
)
def subsidized_loan_issued(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = fact(
        context,
        "is_subsidized_loan_issued",
        type="boolean",
        label="Subsidized loan issued under homeowner septic repair program",
    )
    return value(
        has_loan,
        evidence=[
            embedded(
                "Subsidized loan issued under homeowner septic repair program"
            ),
            subsidy_rule,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_15",
    type="text",
    mode="user_entry",
)
def subsidized_loan_participating_lender(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    lender = fact(
        context,
        "subsidized_loan_participating_lender",
        type="text",
        label="Name of participating lender",
    )
    return value(
        lender,
        evidence=[embedded("Name of participating lender")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_16",
    type="money",
    mode="user_entry",
)
def subsidized_loan_amount(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    amount = fact(
        context,
        "subsidized_loan_amount",
        type="money",
        label="Amount of loan",
    )
    return value(amount, evidence=[embedded("Amount of loan")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_17",
    type="whole_number",
    mode="user_entry",
)
def subsidized_loan_term_months(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    term = fact(
        context,
        "subsidized_loan_term_months",
        type="whole_number",
        label="Loan term (in months)",
    )
    return value(term, evidence=[embedded("Loan term (in months)")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_18",
    type="choice",
    mode="choice",
)
def subsidized_loan_interest_rate_0_percent(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    rate_choice = choice(
        context,
        "subsidized_loan_interest_rate",
        label="Subsidized loan interest rate",
        options={"0%": "0%", "3%": "3%", "5%": "5%"},
    )
    if rate_choice == "0%":
        return value(
            "0%",
            evidence=[
                embedded("Interest rate (fill in one only)"),
                embedded("0%"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Interest rate (fill in one only)"),
            embedded("0%"),
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_19",
    type="choice",
    mode="choice",
)
def subsidized_loan_interest_rate_3_percent(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    rate_choice = choice(
        context,
        "subsidized_loan_interest_rate",
        label="Subsidized loan interest rate",
        options={"0%": "0%", "3%": "3%", "5%": "5%"},
    )
    if rate_choice == "3%":
        return value(
            "3%",
            evidence=[
                embedded("Interest rate (fill in one only)"),
                embedded("3%"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Interest rate (fill in one only)"),
            embedded("3%"),
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_20",
    type="choice",
    mode="choice",
)
def subsidized_loan_interest_rate_5_percent(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    if has_loan is not True:
        return no_value(
            evidence=[
                embedded(
                    "Subsidized loan issued under homeowner septic repair program"
                )
            ]
        )
    rate_choice = choice(
        context,
        "subsidized_loan_interest_rate",
        label="Subsidized loan interest rate",
        options={"0%": "0%", "3%": "3%", "5%": "5%"},
    )
    if rate_choice == "5%":
        return value(
            "5%",
            evidence=[
                embedded("Interest rate (fill in one only)"),
                embedded("5%"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Interest rate (fill in one only)"),
            embedded("5%"),
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def betterment_loan_issued(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_betterment = fact(
        context,
        "is_betterment_loan_issued",
        type="boolean",
        label="Loan issued by municipality and assessed as a betterment to your property tax bill",
    )
    return value(
        has_betterment,
        evidence=[
            embedded(
                "Loan issued by municipality and assessed as a betterment (see instructions) to your property tax bill"
            ),
            subsidy_rule,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_22",
    type="text",
    mode="user_entry",
)
def betterment_municipality_name(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_betterment is not True:
        return no_value(
            evidence=[
                embedded(
                    "Loan issued by municipality and assessed as a betterment (see instructions) to your property tax bill"
                )
            ]
        )
    municipality = fact(
        context,
        "betterment_municipality_name",
        type="text",
        label="Name of municipality",
    )
    return value(
        municipality,
        evidence=[embedded("Name of municipality")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_23",
    type="money",
    mode="user_entry",
)
def betterment_amount(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_betterment is not True:
        return no_value(
            evidence=[
                embedded(
                    "Loan issued by municipality and assessed as a betterment (see instructions) to your property tax bill"
                )
            ]
        )
    amount = fact(
        context,
        "betterment_amount",
        type="money",
        label="Amount of betterment",
    )
    return value(amount, evidence=[embedded("Amount of betterment")])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_24",
    type="whole_number",
    mode="user_entry",
)
def betterment_repayment_years(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_betterment is not True:
        return no_value(
            evidence=[
                embedded(
                    "Loan issued by municipality and assessed as a betterment (see instructions) to your property tax bill"
                )
            ]
        )
    years = fact(
        context,
        "betterment_repayment_years",
        type="whole_number",
        label="Number of years to repay betterment",
    )
    return value(
        years,
        evidence=[embedded("Number of years to repay betterment")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_25",
    type="rate",
    mode="user_entry",
)
def betterment_interest_rate(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the efforts of the DEP, and the Massachusetts Housing Finance Agency (MHFA) and the state’s cities and towns, offers qualified owners interest subsidies in the form of low interest rate loans and betterments for the repair and replacement of failed septic systems.",
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_betterment is not True:
        return no_value(
            evidence=[
                embedded(
                    "Loan issued by municipality and assessed as a betterment (see instructions) to your property tax bill"
                )
            ]
        )
    rate = fact(
        context,
        "betterment_interest_rate",
        type="rate",
        label="Betterment interest rate",
    )
    return value(rate, evidence=[embedded("Interest rate")])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_26",
    type="text",
    mode="user_entry",
)
def septic_expenditure_description_row_1(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("a. Description"),
            ]
        )
    description = fact(
        context,
        "septic_expenditure_description.row_1",
        type="text",
        label="Septic expenditure description (row 1)",
    )
    return value(
        description,
        evidence=[embedded("a. Description")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_27",
    type="date",
    mode="user_entry",
)
def septic_expenditure_date_paid_row_1(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("b. Date paid"),
            ]
        )
    date_paid = fact(
        context,
        "septic_expenditure_date_paid.row_1",
        type="date",
        label="Septic expenditure date paid (row 1)",
    )
    return value(
        date_paid,
        evidence=[embedded("b. Date paid")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_28",
    type="money",
    mode="user_entry",
)
def septic_expenditure_actual_cost_row_1(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("c. Actual cost"),
            ]
        )
    actual_cost = fact(
        context,
        "septic_expenditure_actual_cost.row_1",
        type="money",
        label="Septic expenditure actual cost (row 1)",
    )
    return value(
        actual_cost,
        evidence=[embedded("c. Actual cost")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_29",
    type="text",
    mode="user_entry",
)
def septic_expenditure_description_row_2(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("a. Description"),
            ]
        )
    description = fact(
        context,
        "septic_expenditure_description.row_2",
        type="text",
        label="Septic expenditure description (row 2)",
    )
    return value(
        description,
        evidence=[embedded("a. Description")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_30",
    type="date",
    mode="user_entry",
)
def septic_expenditure_date_paid_row_2(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("b. Date paid"),
            ]
        )
    date_paid = fact(
        context,
        "septic_expenditure_date_paid.row_2",
        type="date",
        label="Septic expenditure date paid (row 2)",
    )
    return value(
        date_paid,
        evidence=[embedded("b. Date paid")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_31",
    type="money",
    mode="user_entry",
)
def septic_expenditure_actual_cost_row_2(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("c. Actual cost"),
            ]
        )
    actual_cost = fact(
        context,
        "septic_expenditure_actual_cost.row_2",
        type="money",
        label="Septic expenditure actual cost (row 2)",
    )
    return value(
        actual_cost,
        evidence=[embedded("c. Actual cost")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_32",
    type="text",
    mode="user_entry",
)
def septic_expenditure_description_row_3(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("a. Description"),
            ]
        )
    description = fact(
        context,
        "septic_expenditure_description.row_3",
        type="text",
        label="Septic expenditure description (row 3)",
    )
    return value(
        description,
        evidence=[embedded("a. Description")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_33",
    type="date",
    mode="user_entry",
)
def septic_expenditure_date_paid_row_3(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("b. Date paid"),
            ]
        )
    date_paid = fact(
        context,
        "septic_expenditure_date_paid.row_3",
        type="date",
        label="Septic expenditure date paid (row 3)",
    )
    return value(
        date_paid,
        evidence=[embedded("b. Date paid")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_34",
    type="money",
    mode="user_entry",
)
def septic_expenditure_actual_cost_row_3(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("c. Actual cost"),
            ]
        )
    actual_cost = fact(
        context,
        "septic_expenditure_actual_cost.row_3",
        type="money",
        label="Septic expenditure actual cost (row 3)",
    )
    return value(
        actual_cost,
        evidence=[embedded("c. Actual cost")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_35",
    type="text",
    mode="user_entry",
)
def septic_expenditure_description_row_4(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("a. Description"),
            ]
        )
    description = fact(
        context,
        "septic_expenditure_description.row_4",
        type="text",
        label="Septic expenditure description (row 4)",
    )
    return value(
        description,
        evidence=[embedded("a. Description")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_36",
    type="date",
    mode="user_entry",
)
def septic_expenditure_date_paid_row_4(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("b. Date paid"),
            ]
        )
    date_paid = fact(
        context,
        "septic_expenditure_date_paid.row_4",
        type="date",
        label="Septic expenditure date paid (row 4)",
    )
    return value(
        date_paid,
        evidence=[embedded("b. Date paid")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_37",
    type="money",
    mode="user_entry",
)
def septic_expenditure_actual_cost_row_4(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("c. Actual cost"),
            ]
        )
    actual_cost = fact(
        context,
        "septic_expenditure_actual_cost.row_4",
        type="money",
        label="Septic expenditure actual cost (row 4)",
    )
    return value(
        actual_cost,
        evidence=[embedded("c. Actual cost")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_38",
    type="text",
    mode="user_entry",
)
def septic_expenditure_description_row_5(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("a. Description"),
            ]
        )
    description = fact(
        context,
        "septic_expenditure_description.row_5",
        type="text",
        label="Septic expenditure description (row 5)",
    )
    return value(
        description,
        evidence=[embedded("a. Description")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_39",
    type="date",
    mode="user_entry",
)
def septic_expenditure_date_paid_row_5(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("b. Date paid"),
            ]
        )
    date_paid = fact(
        context,
        "septic_expenditure_date_paid.row_5",
        type="date",
        label="Septic expenditure date paid (row 5)",
    )
    return value(
        date_paid,
        evidence=[embedded("b. Date paid")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_40",
    type="money",
    mode="user_entry",
)
def septic_expenditure_actual_cost_row_5(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                embedded("c. Actual cost"),
            ]
        )
    actual_cost = fact(
        context,
        "septic_expenditure_actual_cost.row_5",
        type="money",
        label="Septic expenditure actual cost (row 5)",
    )
    return value(
        actual_cost,
        evidence=[embedded("c. Actual cost")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_41",
    type="money",
    mode="calculated",
    provides="septic_total_actual_costs",
)
def septic_total_actual_costs(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    line_5a_evidence_1 = embedded(
        "5a Total actual costs to repair or replace a failed cesspool or septic system or to connect to a municipal sewer"
    )
    line_5a_evidence_2 = embedded(
        "system. Add all amounts in line 4, col. c . . . . . . . . . . . . . . . . . . . . . . . 5a"
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                line_5a_evidence_1,
                line_5a_evidence_2,
            ]
        )
    cost_1 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_28",
        type="money",
        blank="zero",
    )
    cost_2 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_31",
        type="money",
        blank="zero",
    )
    cost_3 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_34",
        type="money",
        blank="zero",
    )
    cost_4 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_37",
        type="money",
        blank="zero",
    )
    cost_5 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_40",
        type="money",
        blank="zero",
    )
    total = cost_1 + cost_2 + cost_3 + cost_4 + cost_5
    return value(total, evidence=[line_5a_evidence_1, line_5a_evidence_2])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_42",
    type="money",
    mode="user_entry",
)
def septic_grants_or_reimbursements(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    line_5b_evidence = embedded(
        "5b Enter amounts of grants or reimbursements received for amounts shown in line 5a.. . . . . . . . . . . . 5b"
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                line_5b_evidence,
            ]
        )
    grants = fact(
        context,
        "septic_grants_or_reimbursements",
        type="money",
        label="Grants or reimbursements received for septic system costs",
    )
    return value(grants, evidence=[line_5b_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_1.field_43",
    type="money",
    mode="calculated",
    provides="septic_net_costs",
)
def septic_net_costs(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    line_5c_evidence = embedded(
        "5c Subtract line 5b from line 5a. . . . . . . . . . . . . . . . . . . . . . . . . . . . 5c"
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(
            evidence=[
                embedded(
                    "1a Date certificate of compliance or verification letter issued (mm/dd/yyyy). Retain a copy of certificate or letter"
                ),
                line_5c_evidence,
            ]
        )
    line_5a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_42",
        type="money",
        blank="zero",
    )
    return value(line_5a - line_5b, evidence=[line_5c_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_1",
    type="text",
    mode="copied",
)
def page_2_name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY",
    )
    return value(
        name,
        evidence=[
            embedded("Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_2",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn_header(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_3",
    type="money",
    mode="calculated",
    provides="septic_max_amount_computation",
)
def septic_max_amount_computation(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    line_6_evidence = embedded(
        "6 Maximum amount available for computation of the credit. Enter the smaller of line 5c or $30,000. . . . . . . . . . . . . .6"
    )
    cert_year_evidence = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If Certificate of Compliance or verification letter was issued in 2025, enter\nthe smaller of line 7 or $4,000 on line 8.",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(evidence=[line_6_evidence, cert_year_evidence])
    line_5c = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_43",
        type="money",
    )
    if line_5c is None:
        return no_value(evidence=[line_6_evidence])
    return value(max(dollars(0), min(line_5c, dollars(30000))), evidence=[line_6_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_4",
    type="money",
    mode="calculated",
    provides="septic_costs_available_for_credit",
)
def septic_costs_available_for_credit(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    line_7_evidence = embedded(
        "7 Amount of actual costs available for the credit. Multiply line 6 by .60 (60%) . . . . . . . . . . . . . . . . . . . . . . . . .7"
    )
    cert_year_evidence = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If Certificate of Compliance or verification letter was issued in 2025, enter\nthe smaller of line 7 or $4,000 on line 8.",
    )
    if cert_date is not None and (
        cert_date < date("2025-01-01") or cert_date > date("2025-12-31")
    ):
        return no_value(evidence=[line_7_evidence, cert_year_evidence])
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_3",
        type="money",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_evidence])
    return value(round_dollars(line_6 * 0.60), evidence=[line_7_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_5",
    type="money",
    mode="calculated",
    provides="septic_max_credit_available_current_year",
)
def septic_max_credit_available_current_year(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    ev_2025 = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If Certificate of Compliance or verification letter was issued in 2025, enter\nthe smaller of line 7 or $4,000 on line 8.",
    )
    ev_2023_2024 = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If the Certificate of Compliance or verification letter was issued in 2023 or\n2024, enter the smaller of Part 4. line 14, Year 2023 or 2024 col. a. or $4,000\non line 8.",
    )
    ev_2021_2022 = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If the Certificate of Compliance or verification letter was issued in 2021\nor 2022, enter the smaller of Part 4. line 14, Year 2021 or 2022, col. a. or\n$1,500 on line 8.",
    )
    ev_2020 = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "If the Certificate of Compliance or verification letter was issued in 2020,\nenter the smaller of 2024 Schedule SC, line 14, 2020 col. c. amount or\n$1,500 on line 8.",
    )
    ev_expired = instruction(
        "ma.source_documents.2025_schedule_sc.section_0002",
        "Any excess credit amount may be used in the five tax years fol-\nlowing the year in which the credit was initially claimed.",
    )
    if cert_date is not None:
        if cert_date >= date("2025-01-01") and cert_date <= date("2025-12-31"):
            line_7 = field(
                context,
                "ma.source_documents.2025_schedule_sc.page_2.field_4",
                type="money",
            )
            if line_7 is None:
                return no_value(evidence=[ev_2025])
            return value(min(line_7, dollars(4000)), evidence=[ev_2025])
        if cert_date >= date("2024-01-01") and cert_date <= date("2024-12-31"):
            carryover_2024 = field(
                context,
                "ma.source_documents.2025_schedule_sc.page_2.field_20",
                type="money",
            )
            if carryover_2024 is None:
                return no_value(evidence=[ev_2023_2024])
            return value(
                min(carryover_2024, dollars(4000)), evidence=[ev_2023_2024]
            )
        if cert_date >= date("2023-01-01") and cert_date <= date("2023-12-31"):
            carryover_2023 = field(
                context,
                "ma.source_documents.2025_schedule_sc.page_2.field_17",
                type="money",
            )
            if carryover_2023 is None:
                return no_value(evidence=[ev_2023_2024])
            return value(
                min(carryover_2023, dollars(4000)), evidence=[ev_2023_2024]
            )
        if cert_date >= date("2022-01-01") and cert_date <= date("2022-12-31"):
            carryover_2022 = field(
                context,
                "ma.source_documents.2025_schedule_sc.page_2.field_14",
                type="money",
            )
            if carryover_2022 is None:
                return no_value(evidence=[ev_2021_2022])
            return value(
                min(carryover_2022, dollars(1500)), evidence=[ev_2021_2022]
            )
        if cert_date >= date("2021-01-01") and cert_date <= date("2021-12-31"):
            carryover_2021 = field(
                context,
                "ma.source_documents.2025_schedule_sc.page_2.field_11",
                type="money",
            )
            if carryover_2021 is None:
                return no_value(evidence=[ev_2021_2022])
            return value(
                min(carryover_2021, dollars(1500)), evidence=[ev_2021_2022]
            )
        if cert_date >= date("2020-01-01") and cert_date <= date("2020-12-31"):
            carryover_2020 = fact(
                context,
                "septic_credit_carryover_available.2020",
                type="money",
                label="Unused 2020 Septic Credit available (from 2024 Schedule SC, line 14, 2020 col. c)",
                description="Unused 2020 Septic Credit carryover amount reported on 2024 Massachusetts Schedule SC, line 14, 2020 column c.",
            )
            if carryover_2020 is None:
                return no_value(evidence=[ev_2020])
            return value(min(carryover_2020, dollars(1500)), evidence=[ev_2020])
        if cert_date < date("2020-01-01"):
            return value(dollars(0), evidence=[ev_expired])
        return no_value(evidence=[ev_2025])
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_4",
        type="money",
    )
    if line_7 is not None and line_7 > dollars(0):
        return value(min(line_7, dollars(4000)), evidence=[ev_2025])
    carryover_2024 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
    )
    if carryover_2024 is not None and carryover_2024 > dollars(0):
        return value(
            min(carryover_2024, dollars(4000)), evidence=[ev_2023_2024]
        )
    carryover_2023 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
    )
    if carryover_2023 is not None and carryover_2023 > dollars(0):
        return value(
            min(carryover_2023, dollars(4000)), evidence=[ev_2023_2024]
        )
    carryover_2022 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
    )
    if carryover_2022 is not None and carryover_2022 > dollars(0):
        return value(
            min(carryover_2022, dollars(1500)), evidence=[ev_2021_2022]
        )
    carryover_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
    )
    if carryover_2021 is not None and carryover_2021 > dollars(0):
        return value(
            min(carryover_2021, dollars(1500)), evidence=[ev_2021_2022]
        )
    return no_value(evidence=[ev_2025])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_6",
    type="money",
    mode="calculated",
    provides="septic_adjusted_credit",
)
def septic_adjusted_credit(context):
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_5",
        type="money",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_10",
        type="rate",
    )
    line_9_evidence = embedded(
        "9 Adjusted Septic Credit. Multiply line 8 by the percentage in line 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9"
    )
    if line_8 is None or line_2 is None:
        return no_value(evidence=[line_9_evidence])
    return value(round_dollars(line_8 * line_2), evidence=[line_9_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_7",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy",
)
def septic_interest_subsidy(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_10_evidence = embedded(
        "10 Interest subsidy received, if any (from Part 5, line 36) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .10"
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_10_evidence])
    line_36 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_23",
        type="money",
    )
    if line_36 is None:
        return no_value(evidence=[line_10_evidence])
    return value(line_36, evidence=[line_10_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_8",
    type="money",
    mode="calculated",
    provides="septic_adjusted_credit_available",
)
def septic_adjusted_credit_available(context):
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_6",
        type="money",
    )
    source = embedded(
        "line 11. Adjusted Septic Credit available for 2025. Subtract line 10 from line 9. Not less than 0"
    )
    if line_9 is None:
        return no_value(evidence=[source])
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_7",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_9 - line_10), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_9",
    type="money",
    mode="calculated",
    provides="septic_credit_tax_limit",
)
def septic_credit_tax_limit(context):
    form_source = embedded(
        "line 12. Total tax from Form 1, line 28 or Form 1-NR/PY, line 32 less Limited Income Credit, and/or Credit for Taxes Paid to Other Jurisdictions, and/or certain other credits, if any. Not less than 0. See instructions"
    )
    inst_source = instruction(
        "ma.source_documents.2025_schedule_sc.section_0007",
        "If you are taking another credit in addition to the Septic Credit on your tax\nreturn, you must reduce the amount of tax reported in line 12 of Sched-\nule SC (from Form 1, line 28 or Form 1-NR/PY, line 32) by any Limited\nIncome Credit and/or Credit for Taxes Paid to Other Jurisdiction and any\nother credits you may be eligible for. These include but are not limited\nto the Solar and Wind Energy Credit, Lead Paint Credit, Economic Op-\nportunity Area Credit, Economic Development Incentive Program Credit,\nBrownfields Credit, Low-Income Housing Credit, Historic Rehabilitation\nCredit, Film Incentive Credit, Medical Device Credit, Farming and Fisher-\nies Credit, Low-Income Housing Donation Credit and Veterans Hire Credit.",
    )
    form_1_tax = semantic_value(context, "return.total_tax", type="money")
    form_1_nr_py_tax = semantic_value(context, "total_tax", type="money")

    if form_1_tax is not None:
        base_tax = form_1_tax
        limited_income_credit = semantic_value(
            context, "return.limited_income_credit", type="money", blank="zero"
        )
        other_jurisdictions_credit = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    elif form_1_nr_py_tax is not None:
        base_tax = form_1_nr_py_tax
        limited_income_credit = semantic_value(
            context, "limited_income_credit", type="money", blank="zero"
        )
        other_jurisdictions_credit = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    else:
        return no_value(evidence=[form_source, inst_source])

    energy_credit = semantic_value(
        context, "energy_credit_allowable", type="money", blank="zero"
    )
    lead_paint_credit = semantic_value(
        context, "lead_paint_credit_allowable", type="money", blank="zero"
    )
    farming_fisheries_credit = semantic_value(
        context, "part_3_credit_allowable", type="money", blank="zero"
    )
    other_credits_raw = fact(
        context,
        "other_credits_applied_before_septic_credit",
        type="money",
        label="Other nonrefundable credits applied before the Septic Credit",
        description="Other nonrefundable credits claimed prior to the Septic Credit from Massachusetts Schedule CMS or other Massachusetts credit schedules (such as Economic Opportunity Area, EDIP, Brownfields, Low-Income Housing, Historic Rehabilitation, Film Incentive, Medical Device, Low-Income Housing Donation, or Veterans Hire credits), excluding Solar and Wind Energy, Lead Paint, and Farming and Fisheries credits.",
    )
    other_credits = (
        other_credits_raw if other_credits_raw is not None else dollars(0)
    )

    total_prior_credits = (
        limited_income_credit
        + other_jurisdictions_credit
        + energy_credit
        + lead_paint_credit
        + farming_fisheries_credit
        + other_credits
    )
    return value(
        max(dollars(0), base_tax - total_prior_credits),
        evidence=[form_source, inst_source],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_10",
    type="money",
    mode="calculated",
    provides="septic_credit_allowable",
)
def septic_credit_allowable(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_8",
        type="money",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_9",
        type="money",
    )
    source = embedded(
        "line 13. Massachusetts Septic Credit allowable this year. Enter the smaller of line 11 or line 12 here and on Schedule CMS. You must enclose Schedule SC with your return. Failure to do so will result in this credit being disallowed on your tax return and an adjustment of your reported tax"
    )
    if line_11 is None or line_12 is None:
        return no_value(evidence=[source])
    return value(min(line_11, line_12), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_11",
    type="money",
    mode="user_entry",
)
def septic_credit_carryover_available_2021(context):
    ev = embedded(
        "line 14a. Total unused septic credit available from 2021 (2024 Schedule SC, line 14, column c)"
    )
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2021-01-01") or cert_date > date("2021-12-31")
    ):
        return no_value(evidence=[ev])
    amt = fact(
        context,
        "septic_credit_carryover_available.2021",
        type="money",
        label="2021 unused Septic Credit available",
        description="Total unused Septic Credit available from 2021 (from 2024 Schedule SC, line 14, column c).",
    )
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_12",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_used_row_1",
)
def septic_credit_carryover_used_2021(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
    )
    source = embedded(
        "line 14b.1 Portion of septic credit used this year (from 2025 Schedule SC, line 13)"
    )
    if col_a is None or line_13 is None:
        return no_value(evidence=[source])
    remaining = max(dollars(0), line_13)
    return value(min(col_a, remaining), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_13",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_unused_row_1",
)
def septic_credit_carryover_unused_2021(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
    )
    source = embedded(
        "line 14c. Unused septic credit from 2021. Subtract column b from column a"
    )
    if col_a is None:
        return no_value(evidence=[source])
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_14",
    type="money",
    mode="user_entry",
)
def septic_credit_carryover_available_2022(context):
    ev = embedded(
        "line 14a. Total unused septic credit available from 2022 (2024 Schedule SC, line 14, column c)"
    )
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2022-01-01") or cert_date > date("2022-12-31")
    ):
        return no_value(evidence=[ev])
    amt = fact(
        context,
        "septic_credit_carryover_available.2022",
        type="money",
        label="2022 unused Septic Credit available",
        description="Total unused Septic Credit available from 2022 (from 2024 Schedule SC, line 14, column c).",
    )
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_15",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_used_row_2",
)
def septic_credit_carryover_used_2022(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
    )
    source = embedded(
        "line 14b.2 Portion of septic credit used this year (from 2025 Schedule SC, line 13)"
    )
    if col_a is None or line_13 is None:
        return no_value(evidence=[source])
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    remaining = max(dollars(0), line_13 - used_2021)
    return value(min(col_a, remaining), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_16",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_unused_row_2",
)
def septic_credit_carryover_unused_2022(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
    )
    source = embedded(
        "line 14c. Unused septic credit from 2022. Subtract column b from column a"
    )
    if col_a is None:
        return no_value(evidence=[source])
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_17",
    type="money",
    mode="user_entry",
)
def septic_credit_carryover_available_2023(context):
    ev = embedded(
        "line 14a. Total unused septic credit available from 2023 (2024 Schedule SC, line 14, column c)"
    )
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2023-01-01") or cert_date > date("2023-12-31")
    ):
        return no_value(evidence=[ev])
    amt = fact(
        context,
        "septic_credit_carryover_available.2023",
        type="money",
        label="2023 unused Septic Credit available",
        description="Total unused Septic Credit available from 2023 (from 2024 Schedule SC, line 14, column c).",
    )
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_18",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_used_row_3",
)
def septic_credit_carryover_used_2023(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
    )
    source = embedded(
        "line 14b.3 Portion of septic credit used this year (from 2025 Schedule SC, line 13)"
    )
    if col_a is None or line_13 is None:
        return no_value(evidence=[source])
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
        blank="zero",
    )
    remaining = max(dollars(0), line_13 - (used_2021 + used_2022))
    return value(min(col_a, remaining), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_19",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_unused_row_3",
)
def septic_credit_carryover_unused_2023(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
    )
    source = embedded(
        "line 14c. Unused septic credit from 2023. Subtract column b from column a"
    )
    if col_a is None:
        return no_value(evidence=[source])
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_18",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_20",
    type="money",
    mode="user_entry",
)
def septic_credit_carryover_available_2024(context):
    ev = embedded(
        "line 14a. Total unused septic credit available from 2024 (2024 Schedule SC, line 14, column c)"
    )
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    if cert_date is not None and (
        cert_date < date("2024-01-01") or cert_date > date("2024-12-31")
    ):
        return no_value(evidence=[ev])
    amt = fact(
        context,
        "septic_credit_carryover_available.2024",
        type="money",
        label="2024 unused Septic Credit available",
        description="Total unused Septic Credit available from 2024 (from 2024 Schedule SC, line 14, column c).",
    )
    if amt is None:
        return no_value(evidence=[ev])
    return value(amt, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_21",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_used_row_4",
)
def septic_credit_carryover_used_2024(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
    )
    source = embedded(
        "line 14b.4 Portion of septic credit used this year (from 2025 Schedule SC, line 13)"
    )
    if col_a is None or line_13 is None:
        return no_value(evidence=[source])
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_18",
        type="money",
        blank="zero",
    )
    remaining = max(dollars(0), line_13 - (used_2021 + used_2022 + used_2023))
    return value(min(col_a, remaining), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_22",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_unused_row_4",
)
def septic_credit_carryover_unused_2024(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
    )
    source = embedded(
        "line 14c. Unused septic credit from 2024. Subtract column b from column a"
    )
    if col_a is None:
        return no_value(evidence=[source])
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_21",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_23",
    type="money",
    mode="copied",
)
def septic_credit_carryover_available_2025(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_4",
        type="money",
    )
    source = embedded(
        "line 14a. Total unused septic credit available from 2025 (2025 Schedule SC, line 7)"
    )
    if line_7 is None:
        return no_value(evidence=[source])
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
        blank="zero",
    )
    prior_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
        blank="zero",
    )
    prior_2022 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
        blank="zero",
    )
    prior_2023 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
        blank="zero",
    )
    prior_2024 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
        blank="zero",
    )
    has_prior = (
        prior_2021 > dollars(0)
        or prior_2022 > dollars(0)
        or prior_2023 > dollars(0)
        or prior_2024 > dollars(0)
    )
    if line_7 > line_13 or has_prior:
        return value(line_7, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_24",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_used_row_5",
)
def septic_credit_carryover_used_2025(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_23",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_10",
        type="money",
    )
    source = embedded(
        "line 14b.5 Portion of septic credit used this year (from 2025 Schedule SC, line 13)"
    )
    if col_a is None or line_13 is None:
        return no_value(evidence=[source])
    used_2021 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    used_2022 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
        blank="zero",
    )
    used_2023 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_18",
        type="money",
        blank="zero",
    )
    used_2024 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_21",
        type="money",
        blank="zero",
    )
    remaining = max(
        dollars(0),
        line_13 - (used_2021 + used_2022 + used_2023 + used_2024),
    )
    return value(min(col_a, remaining), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_25",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_unused_row_5",
)
def septic_credit_carryover_unused_2025(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_23",
        type="money",
    )
    source = embedded(
        "line 14c. Unused septic credit from 2025. Subtract column b from column a"
    )
    if col_a is None:
        return no_value(evidence=[source])
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_24",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_26",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_total_available",
)
def septic_credit_carryover_total_available(context):
    r1 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
    )
    r2 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
    )
    r3 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
    )
    r4 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
    )
    r5 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_23",
        type="money",
    )
    source = embedded("line 15. Total of line 14a entries")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None:
        return no_value(evidence=[source])
    r1_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_11",
        type="money",
        blank="zero",
    )
    r2_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_14",
        type="money",
        blank="zero",
    )
    r3_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_17",
        type="money",
        blank="zero",
    )
    r4_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_20",
        type="money",
        blank="zero",
    )
    r5_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_23",
        type="money",
        blank="zero",
    )
    return value(r1_z + r2_z + r3_z + r4_z + r5_z, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_27",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_total_used",
)
def septic_credit_carryover_total_used(context):
    r1 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
    )
    r2 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
    )
    r3 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_18",
        type="money",
    )
    r4 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_21",
        type="money",
    )
    r5 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_24",
        type="money",
    )
    source = embedded("line 15. Total of line 14b entries")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None:
        return no_value(evidence=[source])
    r1_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_12",
        type="money",
        blank="zero",
    )
    r2_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_15",
        type="money",
        blank="zero",
    )
    r3_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_18",
        type="money",
        blank="zero",
    )
    r4_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_21",
        type="money",
        blank="zero",
    )
    r5_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_24",
        type="money",
        blank="zero",
    )
    return value(r1_z + r2_z + r3_z + r4_z + r5_z, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_2.field_28",
    type="money",
    mode="calculated",
    provides="septic_credit_carryover_total_unused",
)
def septic_credit_carryover_total_unused(context):
    r1 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_13",
        type="money",
    )
    r2 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_16",
        type="money",
    )
    r3 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_19",
        type="money",
    )
    r4 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_22",
        type="money",
    )
    r5 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_25",
        type="money",
    )
    source = embedded("line 15. Total of line 14c entries")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None:
        return no_value(evidence=[source])
    r1_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_13",
        type="money",
        blank="zero",
    )
    r2_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_16",
        type="money",
        blank="zero",
    )
    r3_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_19",
        type="money",
        blank="zero",
    )
    r4_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_22",
        type="money",
        blank="zero",
    )
    r5_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_2.field_25",
        type="money",
        blank="zero",
    )
    return value(r1_z + r2_z + r3_z + r4_z + r5_z, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return_page_3(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY",
    )
    return value(
        name,
        evidence=[
            embedded("Name(s) as shown on Massachusetts Forms 1 or 1-NR/PY")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_3",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2020(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_16_evidence = embedded(
        "16 Total amount of loan or betterment outstanding during 2020."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_16_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2020",
        type="money",
        label="Total amount of loan or betterment outstanding during 2020",
    )
    return value(amount, evidence=[line_16_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_4",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2020(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_17_evidence = embedded(
        "17 Number of days the loan or betterment was issued during 2020"
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_17_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2020",
        type="whole_number",
        label="Number of days the loan or betterment was issued during 2020",
    )
    return value(days, evidence=[line_17_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_5",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_1",
)
def septic_interest_subsidy_market_interest_2020(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_18_evidence = embedded(
        "18 Amount in line 16 × (number of days in line 17 ÷ 365) × 5%."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_18_evidence])
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_3",
        type="money",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_4",
        type="whole_number",
    )
    if line_16 is None or line_17 is None:
        return no_value(evidence=[line_18_evidence])
    return value(round_dollars(line_16 * (line_17 / 365) * 0.05), evidence=[line_18_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_6",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2021(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_19_evidence = embedded(
        "19 Total amount of loan or betterment outstanding during 2021."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_19_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2021",
        type="money",
        label="Total amount of loan or betterment outstanding during 2021",
    )
    return value(amount, evidence=[line_19_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_7",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2021(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_20_evidence = embedded(
        "20 Number of days the loan or betterment was issued during 2021"
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_20_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2021",
        type="whole_number",
        label="Number of days the loan or betterment was issued during 2021",
    )
    return value(days, evidence=[line_20_evidence, subsidy_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_8",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_2",
)
def septic_interest_subsidy_market_interest_2021(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_21_evidence = embedded(
        "21 Amount in line 19 × (number of days in line 20 ÷ 365) × 4%."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_21_evidence])
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_6",
        type="money",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_7",
        type="whole_number",
    )
    if line_19 is None or line_20 is None:
        return no_value(evidence=[line_21_evidence])
    return value(round_dollars(line_19 * (line_20 / 365) * 0.04), evidence=[line_21_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_9",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2022(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_22_evidence = embedded(
        "22 Total amount of loan or betterment outstanding during 2022."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_22_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2022",
        type="money",
        label="Total amount of loan or betterment outstanding during 2022",
    )
    return value(amount, evidence=[line_22_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_10",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2022(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_23_evidence = embedded(
        "23 Number of days the loan or betterment was issued for during 2022."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_23_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2022",
        type="whole_number",
        label="Number of days the loan or betterment was issued for during 2022",
    )
    return value(days, evidence=[line_23_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_11",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_3",
)
def septic_interest_subsidy_market_interest_2022(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_24_evidence = embedded(
        "24 Amount in line 22 × (number of days in line 23 ÷ 365) × 5.5%.."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_24_evidence])
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_9",
        type="money",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_10",
        type="whole_number",
    )
    if line_22 is None or line_23 is None:
        return no_value(evidence=[line_24_evidence])
    return value(round_dollars(line_22 * (line_23 / 365) * 0.055), evidence=[line_24_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_12",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2023(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_25_evidence = embedded(
        "25 Total amount of loan or betterment outstanding during 2023."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_25_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2023",
        type="money",
        label="Total amount of loan or betterment outstanding during 2023",
    )
    return value(amount, evidence=[line_25_evidence, subsidy_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_13",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2023(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_26_evidence = embedded(
        "26 Number of days the loan or betterment was issued for during 2023."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_26_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2023",
        type="whole_number",
        label="Number of days the loan or betterment was issued for during 2023",
    )
    return value(days, evidence=[line_26_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_14",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_4",
)
def septic_interest_subsidy_market_interest_2023(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_27_evidence = embedded(
        "27 Amount in line 25 × (number of days in line 26 ÷ 365) × 8.25%."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_27_evidence])
    line_25 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_12",
        type="money",
    )
    line_26 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_13",
        type="whole_number",
    )
    if line_25 is None or line_26 is None:
        return no_value(evidence=[line_27_evidence])
    return value(round_dollars(line_25 * (line_26 / 365) * 0.0825), evidence=[line_27_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_15",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2024(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_28_evidence = embedded(
        "28 Total amount of loan or betterment outstanding during 2024."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_28_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2024",
        type="money",
        label="Total amount of loan or betterment outstanding during 2024",
    )
    return value(amount, evidence=[line_28_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_16",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2024(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_29_evidence = embedded(
        "29 Number of days the loan or betterment was issued for during 2024."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_29_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2024",
        type="whole_number",
        label="Number of days the loan or betterment was issued for during 2024",
    )
    return value(days, evidence=[line_29_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_17",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_5",
)
def septic_interest_subsidy_market_interest_2024(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_30_evidence = embedded(
        "30 Amount in line 28 × (number of days in line 29 ÷ 365) × 9%.."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_30_evidence])
    line_28 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_15",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_16",
        type="whole_number",
    )
    if line_28 is None or line_29 is None:
        return no_value(evidence=[line_30_evidence])
    return value(round_dollars(line_28 * (line_29 / 365) * 0.09), evidence=[line_30_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_18",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_loan_outstanding_2025(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_31_evidence = embedded(
        "31 Total amount of loan or betterment outstanding during 2025."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_31_evidence])
    amount = fact(
        context,
        "septic_interest_subsidy_loan_outstanding.2025",
        type="money",
        label="Total amount of loan or betterment outstanding during 2025",
    )
    return value(amount, evidence=[line_31_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_19",
    type="whole_number",
    mode="user_entry",
)
def septic_interest_subsidy_days_issued_2025(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_32_evidence = embedded(
        "32 Number of days the loan or betterment was issued for during 2025."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_32_evidence])
    days = fact(
        context,
        "septic_interest_subsidy_days_issued.2025",
        type="whole_number",
        label="Number of days the loan or betterment was issued for during 2025",
    )
    return value(days, evidence=[line_32_evidence, subsidy_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_20",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_market_interest_row_6",
)
def septic_interest_subsidy_market_interest_2025(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_33_evidence = embedded(
        "33 Amount in line 31 × (number of days in line 32 ÷ 365) × 8%."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_33_evidence])
    line_31 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_18",
        type="money",
    )
    line_32 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_19",
        type="whole_number",
    )
    if line_31 is None or line_32 is None:
        return no_value(evidence=[line_33_evidence])
    return value(round_dollars(line_31 * (line_32 / 365) * 0.08), evidence=[line_33_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_21",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_total_market_interest",
)
def septic_interest_subsidy_total_market_interest(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_34_evidence = embedded(
        "34 Total interest at market rate. Add lines 18, 21, 24, 27, 30 and 33."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(evidence=[subsidy_rule, line_34_evidence])
    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_5",
        type="money",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_8",
        type="money",
    )
    line_24 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_11",
        type="money",
    )
    line_27 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_14",
        type="money",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_17",
        type="money",
    )
    line_33 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_20",
        type="money",
    )
    if (
        line_18 is None
        and line_21 is None
        and line_24 is None
        and line_27 is None
        and line_30 is None
        and line_33 is None
    ):
        return no_value(evidence=[line_34_evidence])
    line_18_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_21_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_24_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_27_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_30_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_17",
        type="money",
        blank="zero",
    )
    line_33_z = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_20",
        type="money",
        blank="zero",
    )
    return value(
        line_18_z + line_21_z + line_24_z + line_27_z + line_30_z + line_33_z,
        evidence=[line_34_evidence],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_22",
    type="money",
    mode="user_entry",
)
def septic_interest_subsidy_total_interest_paid(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_35_evidence_1 = embedded(
        "35 Total interest actually paid on the loan or betterment. If claiming a carryover credit, enter the total"
    )
    line_35_evidence_2 = embedded(
        "interest paid during all periods listed above."
    )
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(
            evidence=[subsidy_rule, line_35_evidence_1, line_35_evidence_2]
        )
    interest_paid = fact(
        context,
        "septic_interest_subsidy_total_interest_paid",
        type="money",
        label="Total interest actually paid on the loan or betterment",
        description="Total interest actually paid on the subsidized loan or betterment (if claiming a carryover credit, include total interest paid during all periods listed in Part 5).",
    )
    return value(
        interest_paid,
        evidence=[line_35_evidence_1, line_35_evidence_2, subsidy_rule],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_sc.page_3.field_23",
    type="money",
    mode="calculated",
    provides="septic_interest_subsidy_amount",
)
def septic_interest_subsidy_amount(context):
    cert_date = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_8",
        type="date",
    )
    subsidy_rule = instruction(
        "ma.source_documents.2025_schedule_sc.section_0005",
        "For tax years 2022 and prior only, the Commonwealth, through the\nefforts of the DEP, and the Massachusetts Housing Finance Agency\n(MHFA) and the state’s cities and towns, offers qualified owners interest\nsubsidies in the form of low interest rate loans and betterments for the\nrepair and replacement of failed septic systems.",
    )
    line_36_evidence_1 = embedded(
        "36 Amount of interest subsidy. Subtract line 35 from line 34. Enter result here and in Part 3, line 10."
    )
    line_36_evidence_2 = embedded("Not less than 0.")
    if cert_date is not None and cert_date >= date("2023-01-01"):
        return no_value(evidence=[subsidy_rule])
    has_subsidized_loan = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_14",
        type="boolean",
    )
    has_betterment = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_1.field_21",
        type="boolean",
    )
    if has_subsidized_loan is False and has_betterment is False:
        return no_value(
            evidence=[subsidy_rule, line_36_evidence_1, line_36_evidence_2]
        )
    line_34 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_21",
        type="money",
    )
    if line_34 is None:
        return no_value(evidence=[line_36_evidence_1, line_36_evidence_2])
    line_35 = field(
        context,
        "ma.source_documents.2025_schedule_sc.page_3.field_22",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_34 - line_35),
        evidence=[line_36_evidence_1, line_36_evidence_2],
    )


@row_rule(collection="ma.schedulecms.section_1_rows")
def schedule_sc_cms_section_1_rows(context):
    ev = embedded(
        "CMS. You must enclose Schedule SC with your return. Failure to do so will result in this credit being"
    )
    cert_date = field(
        context, "ma.source_documents.2025_schedule_sc.page_1.field_8", type="date"
    )
    avail_2025 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_4", type="money", blank="zero"
    )
    line_8 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_5", type="money", blank="zero"
    )
    allowable = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_10", type="money", blank="zero"
    )
    avail_2021 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_11", type="money", blank="zero"
    )
    avail_2022 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_14", type="money", blank="zero"
    )
    avail_2023 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_17", type="money", blank="zero"
    )
    avail_2024 = field(
        context, "ma.source_documents.2025_schedule_sc.page_2.field_20", type="money", blank="zero"
    )
    avail_2020 = dollars(0)
    if cert_date is not None and cert_date >= date("2020-01-01") and cert_date <= date("2020-12-31"):
        avail_2020 = line_8
    rem = max(dollars(0), allowable)
    if avail_2020 > dollars(0):
        used_2020 = min(avail_2020, rem)
        rem = max(dollars(0), rem - used_2020)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2020-12-31"),
                "certificate_number": None,
                "available": avail_2020,
                "taken": used_2020,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2021 > dollars(0):
        used_2021 = min(avail_2021, rem)
        rem = max(dollars(0), rem - used_2021)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2021-12-31"),
                "certificate_number": None,
                "available": avail_2021,
                "taken": used_2021,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2022 > dollars(0):
        used_2022 = min(avail_2022, rem)
        rem = max(dollars(0), rem - used_2022)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2022-12-31"),
                "certificate_number": None,
                "available": avail_2022,
                "taken": used_2022,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2023 > dollars(0):
        used_2023 = min(avail_2023, rem)
        rem = max(dollars(0), rem - used_2023)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2023-12-31"),
                "certificate_number": None,
                "available": avail_2023,
                "taken": used_2023,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2024 > dollars(0):
        used_2024 = min(avail_2024, rem)
        rem = max(dollars(0), rem - used_2024)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2024-12-31"),
                "certificate_number": None,
                "available": avail_2024,
                "taken": used_2024,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2025 > dollars(0):
        used_2025 = min(avail_2025, rem)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("SEPTIC"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2025-12-31"),
                "certificate_number": None,
                "available": avail_2025,
                "taken": used_2025,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
