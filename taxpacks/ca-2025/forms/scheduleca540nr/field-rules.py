@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_on_return(context):
    name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    source = embedded("Name(s) as shown on tax return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
    )
    if ssn_or_itin is None or ssn_or_itin == "":
        ssn_or_itin = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    source = embedded("SSN or I T I N")
    if ssn_or_itin is None:
        return no_value(evidence=[source])
    return value(ssn_or_itin, evidence=[source])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_3', type='choice', mode='choice')
def taxpayer_residency_nonresident(context):
    residency = choice(context, 'taxpayer_ca_residency_status', label='Taxpayer California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'nonresident':
        return value('nonresident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_4', type='choice', mode='choice')
def taxpayer_residency_part_year_resident(context):
    residency = choice(context, 'taxpayer_ca_residency_status', label='Taxpayer California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'part_year_resident':
        return value('part_year_resident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_5', type='choice', mode='choice')
def taxpayer_residency_resident(context):
    residency = choice(context, 'taxpayer_ca_residency_status', label='Taxpayer California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'resident':
        return value('resident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_6', type='choice', mode='choice')
def spouse_residency_nonresident(context):
    residency = choice(context, 'spouse_ca_residency_status', label='Spouse California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'nonresident':
        return value('nonresident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_7', type='choice', mode='choice')
def spouse_residency_part_year_resident(context):
    residency = choice(context, 'spouse_ca_residency_status', label='Spouse California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'part_year_resident':
        return value('part_year_resident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_8', type='choice', mode='choice')
def spouse_residency_resident(context):
    residency = choice(context, 'spouse_ca_residency_status', label='Spouse California residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-Year Resident', 'resident': 'Resident'})
    evidence = [embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')]
    if residency == 'resident':
        return value('resident', evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])
    return no_value(evidence=[embedded('a Myself: Nonresident Part-Year Resident Resident b Spouse: Nonresident Part-Year Resident Resident\nYourself Spouse/RDP')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_9",
    type="text",
    mode="user_entry",
)
def taxpayer_domiciled_state(context):
    state_code = fact(
        context,
        "taxpayer_domiciled_state",
        type="text",
        label="2 a I was domiciled in (enter two letter code, see instructions) - Yourself",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 2 a. I was domiciled in (enter two letter code, see instructions). Yourself.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 2 a. I was domiciled in (enter two letter code, see instructions). Yourself.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_10",
    type="text",
    mode="user_entry",
)
def spouse_domiciled_state(context):
    state_code = fact(
        context,
        "spouse_domiciled_state",
        type="text",
        label="2 a I was domiciled in (enter two letter code, see instructions) - Spouse/RDP",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 2 a. Spouse/R D P. (enter two letter code).")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 2 a. Spouse/R D P. (enter two letter code).")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_military_stationed_state(context):
    state_code = fact(
        context,
        "taxpayer_military_stationed_state",
        type="text",
        label="2 b I was in the military and stationed in (enter two letter code) - Yourself",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 2 b. I was in the military and stationed in (enter two letter code). Yourself.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 2 b. I was in the military and stationed in (enter two letter code). Yourself.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_12",
    type="text",
    mode="user_entry",
)
def spouse_military_stationed_state(context):
    state_code = fact(
        context,
        "spouse_military_stationed_state",
        type="text",
        label="2 b I was in the military and stationed in (enter two letter code) - Spouse/RDP",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 2 b. Spouse/R D P. (enter two letter code).")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 2 b. Spouse/R D P. (enter two letter code).")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_became_ca_resident_prior_state(context):
    state_code = fact(
        context,
        "taxpayer_became_ca_resident_prior_state",
        type="text",
        label="3 I became a CA resident: state of prior residence - Yourself",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 3 . I became a California resident (enter state of prior residence and date (mm/dd/yyyy) of move). Yourself. Enter State of prior residence. Enter two letter abbreviation.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 3 . I became a California resident (enter state of prior residence and date (mm/dd/yyyy) of move). Yourself. Enter State of prior residence. Enter two letter abbreviation.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_14",
    type="date",
    mode="user_entry",
)
def taxpayer_became_ca_resident_date(context):
    move_date = fact(
        context,
        "taxpayer_became_ca_resident_date",
        type="date",
        label="3 I became a CA resident: date of move - Yourself",
    )
    if move_date is None:
        return no_value(
            evidence=[
                embedded("Line 3 . Yourself. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
            ]
        )
    return value(
        move_date,
        evidence=[
            embedded("Line 3 . Yourself. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_15",
    type="text",
    mode="user_entry",
)
def spouse_became_ca_resident_prior_state(context):
    state_code = fact(
        context,
        "spouse_became_ca_resident_prior_state",
        type="text",
        label="3 I became a CA resident: state of prior residence - Spouse/RDP",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 3 . Spouse/R D P prior state of residence. Enter two letter abbreviation.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 3 . Spouse/R D P prior state of residence. Enter two letter abbreviation.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_16",
    type="date",
    mode="user_entry",
)
def spouse_became_ca_resident_date(context):
    move_date = fact(
        context,
        "spouse_became_ca_resident_date",
        type="date",
        label="3 I became a CA resident: date of move - Spouse/RDP",
    )
    if move_date is None:
        return no_value(
            evidence=[
                embedded("Line 3 . Spouse/R D P date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
            ]
        )
    return value(
        move_date,
        evidence=[
            embedded("Line 3 . Spouse/R D P date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_17",
    type="text",
    mode="user_entry",
)
def taxpayer_became_ca_nonresident_new_state(context):
    state_code = fact(
        context,
        "taxpayer_became_ca_nonresident_new_state",
        type="text",
        label="4 I became a CA nonresident: new state of residence - Yourself",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 4 . I became a California nonresident (enter new state of residence and date (mm/dd/yyyy) of move). Yourself. Enter new state of residence. Enter two letter abbreviation.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 4 . I became a California nonresident (enter new state of residence and date (mm/dd/yyyy) of move). Yourself. Enter new state of residence. Enter two letter abbreviation.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_18",
    type="date",
    mode="user_entry",
)
def taxpayer_became_ca_nonresident_date(context):
    move_date = fact(
        context,
        "taxpayer_became_ca_nonresident_date",
        type="date",
        label="4 I became a CA nonresident: date of move - Yourself",
    )
    if move_date is None:
        return no_value(
            evidence=[
                embedded("Line 4 . Yourself. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
            ]
        )
    return value(
        move_date,
        evidence=[
            embedded("Line 4 . Yourself. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_19",
    type="text",
    mode="user_entry",
)
def spouse_became_ca_nonresident_new_state(context):
    state_code = fact(
        context,
        "spouse_became_ca_nonresident_new_state",
        type="text",
        label="4 I became a CA nonresident: new state of residence - Spouse/RDP",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Line 4 . Spouse/R D P new state of residence. Enter two letter abbreviation.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Line 4 . Spouse/R D P new state of residence. Enter two letter abbreviation.")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_20",
    type="date",
    mode="user_entry",
)
def spouse_became_ca_nonresident_date(context):
    move_date = fact(
        context,
        "spouse_became_ca_nonresident_date",
        type="date",
        label="4 I became a CA nonresident: date of move - Spouse/RDP",
    )
    if move_date is None:
        return no_value(
            evidence=[
                embedded("Line 4 . Spouse/R D P. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
            ]
        )
    return value(
        move_date,
        evidence=[
            embedded("Line 4 . Spouse/R D P. Enter date of move. Enter date as a 2 digit month / 2 digit day / 4 digit year.")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_21",
    type="text",
    mode="user_entry",
)
def taxpayer_ca_nonresident_entire_year_state(context):
    state_code = fact(
        context,
        "taxpayer_ca_nonresident_entire_year_state",
        type="text",
        label="5 I was a CA nonresident the entire year (enter state of residence) - Yourself",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 5. I was a California nonresident the entire year (enter state of residence). Yourself. Enter state of residence. Enter two letter abbreviation."
                )
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded(
                "Line 5. I was a California nonresident the entire year (enter state of residence). Yourself. Enter state of residence. Enter two letter abbreviation."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_22",
    type="text",
    mode="user_entry",
)
def spouse_ca_nonresident_entire_year_state(context):
    state_code = fact(
        context,
        "spouse_ca_nonresident_entire_year_state",
        type="text",
        label="5 I was a CA nonresident the entire year (enter state of residence) - Spouse/RDP",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 5 . Spouse/R D P state of residence. Enter two letter abbreviation."
                )
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded(
                "Line 5 . Spouse/R D P state of residence. Enter two letter abbreviation."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_23",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_days_spent_in_ca(context):
    days = fact(
        context,
        "taxpayer_days_spent_in_ca",
        type="whole_number",
        label="6 The number of days I spent in CA for any purpose was: Yourself",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 6 . The number of days I spent in California for any purpose was. Yourself: Enter the number of days."
                )
            ]
        )
    return value(
        days,
        evidence=[
            embedded(
                "Line 6 . The number of days I spent in California for any purpose was. Yourself: Enter the number of days."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_24",
    type="whole_number",
    mode="user_entry",
)
def spouse_days_spent_in_ca(context):
    days = fact(
        context,
        "spouse_days_spent_in_ca",
        type="whole_number",
        label="6 The number of days I spent in CA for any purpose was: Spouse/RDP",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Line 6 . Spouse/R D P. Enter the number of days.")
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Line 6 . Spouse/R D P. Enter the number of days.")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def taxpayer_owned_home_in_ca(context):
    owned = fact(
        context,
        "taxpayer_owned_home_in_ca",
        type="boolean",
        label="7 I owned a home/property in CA (enter Y for Yes, N for No) - Yourself",
    )
    if owned is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 7 . I owned a home/property in California (enter Y for Yes, N for No). Yourself."
                )
            ]
        )
    return value(
        owned,
        evidence=[
            embedded(
                "Line 7 . I owned a home/property in California (enter Y for Yes, N for No). Yourself."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_26",
    type="boolean",
    mode="user_entry",
)
def spouse_owned_home_in_ca(context):
    owned = fact(
        context,
        "spouse_owned_home_in_ca",
        type="boolean",
        label="7 I owned a home/property in CA (enter Y for Yes, N for No) - Spouse/RDP",
    )
    if owned is None:
        return no_value(
            evidence=[
                embedded("Line 7 . Spouse/R D P. (enter Y for Yes, N for No).")
            ]
        )
    return value(
        owned,
        evidence=[
            embedded("Line 7 . Spouse/R D P. (enter Y for Yes, N for No).")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_27",
    type="date",
    mode="user_entry",
)
def taxpayer_prior_ca_residency_start_date(context):
    start_date = fact(
        context,
        "taxpayer_prior_ca_residency_start_date",
        type="date",
        label="8 Before 2025: I was a CA resident for the period of - Yourself: Beginning date",
    )
    if start_date is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 8 . Before 2025: I was a California resident for the period of: Yourself. Beginning date. Enter date as a 2 digit month / 2 digit day / 4 digit year."
                )
            ]
        )
    return value(
        start_date,
        evidence=[
            embedded(
                "Line 8 . Before 2025: I was a California resident for the period of: Yourself. Beginning date. Enter date as a 2 digit month / 2 digit day / 4 digit year."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_28",
    type="date",
    mode="user_entry",
)
def taxpayer_prior_ca_residency_end_date(context):
    end_date = fact(
        context,
        "taxpayer_prior_ca_residency_end_date",
        type="date",
        label="8 Before 2025: I was a CA resident for the period of - Yourself: Ending date",
    )
    if end_date is None:
        return no_value(
            evidence=[
                embedded(
                    "Yourself. Ending date.  Enter date as a 2 digit month / 2 digit day / 4 digit year."
                )
            ]
        )
    return value(
        end_date,
        evidence=[
            embedded(
                "Yourself. Ending date.  Enter date as a 2 digit month / 2 digit day / 4 digit year."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_29",
    type="date",
    mode="user_entry",
)
def spouse_prior_ca_residency_start_date(context):
    start_date = fact(
        context,
        "spouse_prior_ca_residency_start_date",
        type="date",
        label="8 Before 2025: I was a CA resident for the period of - Spouse/RDP: Beginning date",
    )
    if start_date is None:
        return no_value(
            evidence=[
                embedded(
                    "Line 8 . Spouse/R D P. Beginning date of California residency. Enter date as a 2 digit month / 2 digit day / 4 digit year."
                )
            ]
        )
    return value(
        start_date,
        evidence=[
            embedded(
                "Line 8 . Spouse/R D P. Beginning date of California residency. Enter date as a 2 digit month / 2 digit day / 4 digit year."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_30",
    type="date",
    mode="user_entry",
)
def spouse_prior_ca_residency_end_date(context):
    end_date = fact(
        context,
        "spouse_prior_ca_residency_end_date",
        type="date",
        label="8 Before 2025: I was a CA resident for the period of - Spouse/RDP: Ending date",
    )
    if end_date is None:
        return no_value(
            evidence=[
                embedded(
                    "Spouse/R D P.  Ending date.  Enter date as a 2 digit month / 2 digit day / 4 digit year."
                )
            ]
        )
    return value(
        end_date,
        evidence=[
            embedded(
                "Spouse/R D P.  Ending date.  Enter date as a 2 digit month / 2 digit day / 4 digit year."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_31",
    type="money",
    mode="user_entry",
)
def w2_wages_federal_amount(context):
    amount = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="1 a Total amount from federal Form(s) W-2, box 1. See instructions - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1 a Total amount from federal Form(s) W-2,"),
                embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1 a Total amount from federal Form(s) W-2,"),
            embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_32",
    type="money",
    mode="user_entry",
)
def w2_wages_subtractions(context):
    amount = fact(
        context,
        "w2_wages_subtractions",
        type="money",
        label="1 a Total amount from federal Form(s) W-2, box 1. See instructions - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1 a Total amount from federal Form(s) W-2,"),
                embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1 a Total amount from federal Form(s) W-2,"),
            embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_33",
    type="money",
    mode="user_entry",
)
def w2_wages_additions(context):
    amount = fact(
        context,
        "w2_wages_additions",
        type="money",
        label="1 a Total amount from federal Form(s) W-2, box 1. See instructions - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1 a Total amount from federal Form(s) W-2,"),
                embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1 a Total amount from federal Form(s) W-2,"),
            embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_34",
    type="money",
    mode="calculated",
    provides="w2_wages_ca_law_amount",
)
def w2_wages_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_31", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_32", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_33", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_31", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_32", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_33", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_35",
    type="money",
    mode="user_entry",
)
def w2_wages_ca_amount(context):
    amount = fact(
        context,
        "w2_wages_ca_amount",
        type="money",
        label="1 a Total amount from federal Form(s) W-2, box 1. See instructions - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1 a Total amount from federal Form(s) W-2,"),
                embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1 a Total amount from federal Form(s) W-2,"),
            embedded("box 1. See instructions . . . . . . . . . . . . . . . 1a"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_36",
    type="money",
    mode="user_entry",
)
def household_employee_wages_federal_amount(context):
    amount = fact(
        context,
        "household_employee_wages_federal_amount",
        type="money",
        label="1 b Household employee wages not reported on federal Form(s) W-2 - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Household employee wages not reported"),
                embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Household employee wages not reported"),
            embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_37",
    type="money",
    mode="user_entry",
)
def household_employee_wages_subtractions(context):
    amount = fact(
        context,
        "household_employee_wages_subtractions",
        type="money",
        label="1 b Household employee wages not reported on federal Form(s) W-2 - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Household employee wages not reported"),
                embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Household employee wages not reported"),
            embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_38",
    type="money",
    mode="user_entry",
)
def household_employee_wages_additions(context):
    amount = fact(
        context,
        "household_employee_wages_additions",
        type="money",
        label="1 b Household employee wages not reported on federal Form(s) W-2 - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Household employee wages not reported"),
                embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Household employee wages not reported"),
            embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_39",
    type="money",
    mode="calculated",
    provides="household_employee_wages_ca_law_amount",
)
def household_employee_wages_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_36", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_37", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_38", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_36", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_37", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_38", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_40",
    type="money",
    mode="user_entry",
)
def household_employee_wages_ca_amount(context):
    amount = fact(
        context,
        "household_employee_wages_ca_amount",
        type="money",
        label="1 b Household employee wages not reported on federal Form(s) W-2 - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Household employee wages not reported"),
                embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Household employee wages not reported"),
            embedded("on federal Form(s) W-2 . . . . . . . . . . . . . . . 1b"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_41",
    type="money",
    mode="user_entry",
)
def unreported_tip_income_federal_amount(context):
    amount = fact(
        context,
        "unreported_tip_income_federal_amount",
        type="money",
        label="1 c Tip income not reported on line 1a - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Tip income not reported on line 1a . . . . . . 1c"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Tip income not reported on line 1a . . . . . . 1c"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_42",
    type="money",
    mode="user_entry",
)
def unreported_tip_income_subtractions(context):
    amount = fact(
        context,
        "unreported_tip_income_subtractions",
        type="money",
        label="1 c Tip income not reported on line 1a - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Tip income not reported on line 1a . . . . . . 1c"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Tip income not reported on line 1a . . . . . . 1c"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_43",
    type="money",
    mode="user_entry",
)
def unreported_tip_income_additions(context):
    amount = fact(
        context,
        "unreported_tip_income_additions",
        type="money",
        label="1 c Tip income not reported on line 1a - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Tip income not reported on line 1a . . . . . . 1c"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Tip income not reported on line 1a . . . . . . 1c"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_44",
    type="money",
    mode="calculated",
    provides="unreported_tip_income_ca_law_amount",
)
def unreported_tip_income_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_41", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_42", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_43", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_41", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_42", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_43", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_45",
    type="money",
    mode="user_entry",
)
def unreported_tip_income_ca_amount(context):
    amount = fact(
        context,
        "unreported_tip_income_ca_amount",
        type="money",
        label="1 c Tip income not reported on line 1a - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Tip income not reported on line 1a . . . . . . 1c"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Tip income not reported on line 1a . . . . . . 1c"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_46",
    type="money",
    mode="user_entry",
)
def medicaid_waiver_payments_federal_amount(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_federal_amount",
        type="money",
        label="1 d Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("d Medicaid waiver payments not reported"),
                embedded("on federal Form(s) W-2. See instructions . 1d"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("d Medicaid waiver payments not reported"),
            embedded("on federal Form(s) W-2. See instructions . 1d"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_47",
    type="money",
    mode="user_entry",
)
def medicaid_waiver_payments_subtractions(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_subtractions",
        type="money",
        label="1 d Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("d Medicaid waiver payments not reported"),
                embedded("on federal Form(s) W-2. See instructions . 1d"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("d Medicaid waiver payments not reported"),
            embedded("on federal Form(s) W-2. See instructions . 1d"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_48",
    type="money",
    mode="user_entry",
)
def medicaid_waiver_payments_additions(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_additions",
        type="money",
        label="1 d Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("d Medicaid waiver payments not reported"),
                embedded("on federal Form(s) W-2. See instructions . 1d"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("d Medicaid waiver payments not reported"),
            embedded("on federal Form(s) W-2. See instructions . 1d"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_49",
    type="money",
    mode="calculated",
    provides="medicaid_waiver_payments_ca_law_amount",
)
def medicaid_waiver_payments_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_46", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_47", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_48", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_46", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_47", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_48", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_50",
    type="money",
    mode="user_entry",
)
def medicaid_waiver_payments_ca_amount(context):
    amount = fact(
        context,
        "medicaid_waiver_payments_ca_amount",
        type="money",
        label="1 d Medicaid waiver payments not reported on federal Form(s) W-2. See instructions - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("d Medicaid waiver payments not reported"),
                embedded("on federal Form(s) W-2. See instructions . 1d"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("d Medicaid waiver payments not reported"),
            embedded("on federal Form(s) W-2. See instructions . 1d"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_51",
    type="money",
    mode="user_entry",
)
def taxable_dependent_care_benefits_federal_amount(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_federal_amount",
        type="money",
        label="1 e Taxable dependent care benefits from federal Form 2441, line 26 - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Taxable dependent care benefits from"),
                embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Taxable dependent care benefits from"),
            embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_52",
    type="money",
    mode="user_entry",
)
def taxable_dependent_care_benefits_subtractions(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_subtractions",
        type="money",
        label="1 e Taxable dependent care benefits from federal Form 2441, line 26 - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Taxable dependent care benefits from"),
                embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Taxable dependent care benefits from"),
            embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_53",
    type="money",
    mode="user_entry",
)
def taxable_dependent_care_benefits_additions(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_additions",
        type="money",
        label="1 e Taxable dependent care benefits from federal Form 2441, line 26 - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Taxable dependent care benefits from"),
                embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Taxable dependent care benefits from"),
            embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_54",
    type="money",
    mode="calculated",
    provides="taxable_dependent_care_benefits_ca_law_amount",
)
def taxable_dependent_care_benefits_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_51", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_52", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_53", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_51", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_52", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_53", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_55",
    type="money",
    mode="user_entry",
)
def taxable_dependent_care_benefits_ca_amount(context):
    amount = fact(
        context,
        "taxable_dependent_care_benefits_ca_amount",
        type="money",
        label="1 e Taxable dependent care benefits from federal Form 2441, line 26 - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Taxable dependent care benefits from"),
                embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Taxable dependent care benefits from"),
            embedded("federal Form 2441, line 26 . . . . . . . . . . . . 1e"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_56",
    type="money",
    mode="user_entry",
)
def employer_provided_adoption_benefits_federal_amount(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_federal_amount",
        type="money",
        label="1 f Employer-provided adoption benefits from federal Form 8839, line 31 - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("f Employer-provided adoption benefits"),
                embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("f Employer-provided adoption benefits"),
            embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_57",
    type="money",
    mode="user_entry",
)
def employer_provided_adoption_benefits_subtractions(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_subtractions",
        type="money",
        label="1 f Employer-provided adoption benefits from federal Form 8839, line 31 - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("f Employer-provided adoption benefits"),
                embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("f Employer-provided adoption benefits"),
            embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_58",
    type="money",
    mode="user_entry",
)
def employer_provided_adoption_benefits_additions(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_additions",
        type="money",
        label="1 f Employer-provided adoption benefits from federal Form 8839, line 31 - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("f Employer-provided adoption benefits"),
                embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("f Employer-provided adoption benefits"),
            embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_59",
    type="money",
    mode="calculated",
    provides="employer_provided_adoption_benefits_ca_law_amount",
)
def employer_provided_adoption_benefits_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_56", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_57", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_58", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_56", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_57", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_58", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_60",
    type="money",
    mode="user_entry",
)
def employer_provided_adoption_benefits_ca_amount(context):
    amount = fact(
        context,
        "employer_provided_adoption_benefits_ca_amount",
        type="money",
        label="1 f Employer-provided adoption benefits from federal Form 8839, line 31 - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("f Employer-provided adoption benefits"),
                embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("f Employer-provided adoption benefits"),
            embedded("from federal Form 8839, line 31 . . . . . . . . 1f"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_61",
    type="money",
    mode="user_entry",
)
def wages_from_form_8919_federal_amount(context):
    amount = fact(
        context,
        "wages_from_form_8919_federal_amount",
        type="money",
        label="1 g Wages from federal Form 8919, line 6 - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_62",
    type="money",
    mode="user_entry",
)
def wages_from_form_8919_subtractions(context):
    amount = fact(
        context,
        "wages_from_form_8919_subtractions",
        type="money",
        label="1 g Wages from federal Form 8919, line 6 - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_63",
    type="money",
    mode="user_entry",
)
def wages_from_form_8919_additions(context):
    amount = fact(
        context,
        "wages_from_form_8919_additions",
        type="money",
        label="1 g Wages from federal Form 8919, line 6 - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_64",
    type="money",
    mode="calculated",
    provides="wages_from_form_8919_ca_law_amount",
)
def wages_from_form_8919_ca_law_amount(context):
    col_a_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_61",
        type="money",
    )
    col_b_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_62",
        type="money",
    )
    col_c_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_63",
        type="money",
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_61",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_62",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_63",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_65",
    type="money",
    mode="user_entry",
)
def wages_from_form_8919_ca_amount(context):
    amount = fact(
        context,
        "wages_from_form_8919_ca_amount",
        type="money",
        label="1 g Wages from federal Form 8919, line 6 - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Wages from federal Form 8919, line 6 . . . 1g"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_66",
    type="text",
    mode="user_entry",
)
def other_earned_income_type(context):
    income_type = fact(
        context,
        "other_earned_income_type",
        type="text",
        label="1 h Other earned income. See instr. Enter type & amount. - Type",
    )
    if income_type is None:
        return no_value(
            evidence=[
                embedded("h Other earned income. See instr. Enter type & amount."),
            ]
        )
    return value(
        income_type,
        evidence=[
            embedded("h Other earned income. See instr. Enter type & amount."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_67",
    type="money",
    mode="user_entry",
)
def other_earned_income_federal_amount(context):
    amount = fact(
        context,
        "other_earned_income_federal_amount",
        type="money",
        label="1 h Other earned income. See instr. Enter type & amount. - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("h Other earned income. See instr. Enter type & amount."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("h Other earned income. See instr. Enter type & amount."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_68",
    type="money",
    mode="user_entry",
)
def other_earned_income_subtractions(context):
    amount = fact(
        context,
        "other_earned_income_subtractions",
        type="money",
        label="1 h Other earned income. See instr. Enter type & amount. - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("h Other earned income. See instr. Enter type & amount."),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("h Other earned income. See instr. Enter type & amount."),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_69",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_other_earned_income_additions",
)
def other_earned_income_additions(context):
    moving_not_more = semantic_value(
        context,
        "moving_expense.line_3_not_more_than_line_4",
        type="boolean",
    )
    excess_reimbursement = dollars(0)
    if moving_not_more is True:
        is_military = choice(
            context,
            "taxpayer.is_military_member",
            label="Are you a military member?",
            options={"yes": "Yes", "no": "No"},
        )
        if is_military != "yes":
            reimbursements = fact(
                context,
                "moving_expense.reimbursements_not_in_w2",
                type="money",
                label="Employer or government moving expense reimbursements not included in W-2 box 1 (form FTB 3913, line 4)",
            )
            if reimbursements is None:
                reimbursements = dollars(0)
            total_expenses = semantic_value(
                context,
                "moving_expense.total_expenses",
                type="money",
                blank="zero",
            )
            excess_reimbursement = max(reimbursements - total_expenses, dollars(0))
    other_additions = fact(
        context,
        "other_earned_income_additions",
        type="money",
        label="1 h Other earned income - other California additions (excluding form FTB 3913)",
    )
    other_additions_val = other_additions if other_additions is not None else dollars(0)
    moving_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        'After completing form FTB 3913, if you are a non-\nmilitary taxpayer and checked the "No" box on line 5 of form FTB 3913, enter the amount from form FTB 3913,\nline 5 on Schedule CA (540NR), Part II, Section A, line 1h, column C.',
    )
    other_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0008",
        "If there is more than one item to report on line\n1h, attach a statement that lists each item and enter the total of all individual items in column B or column C as\ninstructed below.",
    )
    if excess_reimbursement == dollars(0) and other_additions_val == dollars(0):
        return no_value(evidence=[moving_evidence, other_evidence])
    return value(
        excess_reimbursement + other_additions_val,
        evidence=[moving_evidence, other_evidence],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_70",
    type="money",
    mode="calculated",
    provides="other_earned_income_ca_law_amount",
)
def other_earned_income_ca_law_amount(context):
    col_a_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_67",
        type="money",
    )
    col_b_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_68",
        type="money",
    )
    col_c_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_69",
        type="money",
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_67",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_68",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_69",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_71",
    type="money",
    mode="user_entry",
)
def other_earned_income_ca_amount(context):
    amount = fact(
        context,
        "other_earned_income_ca_amount",
        type="money",
        label="1 h Other earned income. See instr. Enter type & amount. - Column E CA Amounts",
    )
    if amount is None:
        col_c = field(
            context,
            "ca.source_documents.2025_540nr_ca.page_1.field_69",
            type="money",
        )
        res_status = choice(
            context,
            "taxpayer_ca_residency_status",
            label="1 My California (CA) Residency (Check one) a Myself",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "resident": "Resident",
            },
        )
        if col_c is not None and col_c > dollars(0) and res_status in ("part_year_resident", "resident"):
            return value(
                col_c,
                evidence=[
                    embedded("h Other earned income. See instr. Enter type & amount."),
                    embedded("CA Amounts"),
                ],
            )
        return no_value(
            evidence=[
                embedded("h Other earned income. See instr. Enter type & amount."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("h Other earned income. See instr. Enter type & amount."),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_72",
    type="money",
    mode="user_entry",
)
def nontaxable_combat_pay_election_additions(context):
    amount = fact(
        context,
        "nontaxable_combat_pay_election_additions",
        type="money",
        label="1 i Nontaxable combat pay election. See instr. - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("i Nontaxable combat pay election. See instr. . 1i"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("i Nontaxable combat pay election. See instr. . 1i"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_73",
    type="money",
    mode="calculated",
    provides="nontaxable_combat_pay_election_ca_law_amount",
)
def nontaxable_combat_pay_election_ca_law_amount(context):
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_72",
        type="money",
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_c is None:
        return no_value(evidence=[calc_evidence])
    return value(col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_74",
    type="money",
    mode="user_entry",
)
def nontaxable_combat_pay_election_ca_amount(context):
    amount = fact(
        context,
        "nontaxable_combat_pay_election_ca_amount",
        type="money",
        label="1 i Nontaxable combat pay election. See instr. - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("i Nontaxable combat pay election. See instr. . 1i"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("i Nontaxable combat pay election. See instr. . 1i"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_75",
    type="money",
    mode="calculated",
    provides="total_wages_federal_amount",
)
def total_wages_federal_amount(context):
    f31_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_31", type="money")
    f36_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_36", type="money")
    f41_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_41", type="money")
    f46_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_46", type="money")
    f51_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_51", type="money")
    f56_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_56", type="money")
    f61_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_61", type="money")
    f67_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_67", type="money")
    line_evidence = embedded("z Add line 1a through line 1i . . . . . . . . . . . . 1z")
    col_evidence = embedded("Federal Amounts")
    if (
        f31_raw is None
        and f36_raw is None
        and f41_raw is None
        and f46_raw is None
        and f51_raw is None
        and f56_raw is None
        and f61_raw is None
        and f67_raw is None
    ):
        return no_value(evidence=[line_evidence, col_evidence])
    f31 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_31", type="money", blank="zero")
    f36 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_36", type="money", blank="zero")
    f41 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_41", type="money", blank="zero")
    f46 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_46", type="money", blank="zero")
    f51 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_51", type="money", blank="zero")
    f56 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_56", type="money", blank="zero")
    f61 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_61", type="money", blank="zero")
    f67 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_67", type="money", blank="zero")
    total = f31 + f36 + f41 + f46 + f51 + f56 + f61 + f67
    return value(total, evidence=[line_evidence, col_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_76",
    type="money",
    mode="calculated",
    provides="total_wages_subtractions",
)
def total_wages_subtractions(context):
    f32_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_32", type="money")
    f37_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_37", type="money")
    f42_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_42", type="money")
    f47_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_47", type="money")
    f52_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_52", type="money")
    f57_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_57", type="money")
    f62_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_62", type="money")
    f68_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_68", type="money")
    line_evidence = embedded("z Add line 1a through line 1i . . . . . . . . . . . . 1z")
    col_evidence = embedded("Subtractions")
    if (
        f32_raw is None
        and f37_raw is None
        and f42_raw is None
        and f47_raw is None
        and f52_raw is None
        and f57_raw is None
        and f62_raw is None
        and f68_raw is None
    ):
        return no_value(evidence=[line_evidence, col_evidence])
    f32 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_32", type="money", blank="zero")
    f37 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_37", type="money", blank="zero")
    f42 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_42", type="money", blank="zero")
    f47 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_47", type="money", blank="zero")
    f52 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_52", type="money", blank="zero")
    f57 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_57", type="money", blank="zero")
    f62 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_62", type="money", blank="zero")
    f68 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_68", type="money", blank="zero")
    total = f32 + f37 + f42 + f47 + f52 + f57 + f62 + f68
    return value(total, evidence=[line_evidence, col_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_77",
    type="money",
    mode="calculated",
    provides="total_wages_additions",
)
def total_wages_additions(context):
    f33_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_33", type="money")
    f38_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_38", type="money")
    f43_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_43", type="money")
    f48_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_48", type="money")
    f53_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_53", type="money")
    f58_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_58", type="money")
    f63_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_63", type="money")
    f69_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_69", type="money")
    f72_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_72", type="money")
    line_evidence = embedded("z Add line 1a through line 1i . . . . . . . . . . . . 1z")
    col_evidence = embedded("Additions")
    if (
        f33_raw is None
        and f38_raw is None
        and f43_raw is None
        and f48_raw is None
        and f53_raw is None
        and f58_raw is None
        and f63_raw is None
        and f69_raw is None
        and f72_raw is None
    ):
        return no_value(evidence=[line_evidence, col_evidence])
    f33 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_33", type="money", blank="zero")
    f38 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_38", type="money", blank="zero")
    f43 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_43", type="money", blank="zero")
    f48 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_48", type="money", blank="zero")
    f53 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_53", type="money", blank="zero")
    f58 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_58", type="money", blank="zero")
    f63 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_63", type="money", blank="zero")
    f69 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_69", type="money", blank="zero")
    f72 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_72", type="money", blank="zero")
    total = f33 + f38 + f43 + f48 + f53 + f58 + f63 + f69 + f72
    return value(total, evidence=[line_evidence, col_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_78",
    type="money",
    mode="calculated",
    provides="total_wages_ca_law_amount",
)
def total_wages_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_75", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_76", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_77", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_75", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_76", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_77", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_79",
    type="money",
    mode="calculated",
    provides="total_wages_ca_amount",
)
def total_wages_ca_amount(context):
    f35_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_35", type="money")
    f40_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_40", type="money")
    f45_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_45", type="money")
    f50_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_50", type="money")
    f55_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_55", type="money")
    f60_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_60", type="money")
    f65_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_65", type="money")
    f71_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_71", type="money")
    f74_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_74", type="money")
    line_evidence = embedded("z Add line 1a through line 1i . . . . . . . . . . . . 1z")
    col_evidence = embedded("CA Amounts")
    if (
        f35_raw is None
        and f40_raw is None
        and f45_raw is None
        and f50_raw is None
        and f55_raw is None
        and f60_raw is None
        and f65_raw is None
        and f71_raw is None
        and f74_raw is None
    ):
        return no_value(evidence=[line_evidence, col_evidence])
    f35 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_35", type="money", blank="zero")
    f40 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_40", type="money", blank="zero")
    f45 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_45", type="money", blank="zero")
    f50 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_50", type="money", blank="zero")
    f55 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_55", type="money", blank="zero")
    f60 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_60", type="money", blank="zero")
    f65 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_65", type="money", blank="zero")
    f71 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_71", type="money", blank="zero")
    f74 = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_74", type="money", blank="zero")
    total = f35 + f40 + f45 + f50 + f55 + f60 + f65 + f71 + f74
    return value(total, evidence=[line_evidence, col_evidence])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_80",
    type="money",
    mode="user_entry",
)
def tax_exempt_interest(context):
    amount = fact(
        context,
        "tax_exempt_interest",
        type="money",
        label="2 Taxable interest. a",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2 Taxable interest. a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_81",
    type="money",
    mode="user_entry",
)
def taxable_interest_federal_amount(context):
    amount = fact(
        context,
        "taxable_interest",
        type="money",
        label="2 Taxable interest. 2b - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2 Taxable interest. a 2b"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_82",
    type="money",
    mode="user_entry",
)
def taxable_interest_subtractions(context):
    amount = fact(
        context,
        "taxable_interest_subtractions",
        type="money",
        label="2 Taxable interest. 2b - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2 Taxable interest. a 2b"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_83",
    type="money",
    mode="user_entry",
)
def taxable_interest_additions(context):
    amount = fact(
        context,
        "taxable_interest_additions",
        type="money",
        label="2 Taxable interest. 2b - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2 Taxable interest. a 2b"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_84",
    type="money",
    mode="calculated",
    provides="taxable_interest_ca_law_amount",
)
def taxable_interest_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_81", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_82", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_83", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_81", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_82", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_83", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_85",
    type="money",
    mode="user_entry",
)
def taxable_interest_ca_amount(context):
    amount = fact(
        context,
        "taxable_interest_ca_amount",
        type="money",
        label="2 Taxable interest. 2b - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2 Taxable interest. a 2b"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2 Taxable interest. a 2b"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_86",
    type="money",
    mode="user_entry",
)
def qualified_dividends(context):
    amount = fact(
        context,
        "qualified_dividends",
        type="money",
        label="3 Ordinary dividends. See instr. a",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3 Ordinary dividends."),
                embedded("See instr."),
                embedded("a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends."),
            embedded("See instr."),
            embedded("a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_87",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_federal_amount(context):
    amount = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="3 Ordinary dividends. See instr. 3b - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3 Ordinary dividends."),
                embedded("See instr."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends."),
            embedded("See instr."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_88",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_subtractions(context):
    amount = fact(
        context,
        "ordinary_dividends_subtractions",
        type="money",
        label="3 Ordinary dividends. See instr. 3b - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3 Ordinary dividends."),
                embedded("See instr."),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends."),
            embedded("See instr."),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_89",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_additions(context):
    amount = fact(
        context,
        "ordinary_dividends_additions",
        type="money",
        label="3 Ordinary dividends. See instr. 3b - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3 Ordinary dividends."),
                embedded("See instr."),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends."),
            embedded("See instr."),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_90",
    type="money",
    mode="calculated",
    provides="ordinary_dividends_ca_law_amount",
)
def ordinary_dividends_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_87", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_88", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_89", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_87", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_88", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_89", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_91",
    type="money",
    mode="user_entry",
)
def ordinary_dividends_ca_amount(context):
    amount = fact(
        context,
        "ordinary_dividends_ca_amount",
        type="money",
        label="3 Ordinary dividends. See instr. 3b - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3 Ordinary dividends."),
                embedded("See instr."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3 Ordinary dividends."),
            embedded("See instr."),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_92",
    type="money",
    mode="user_entry",
)
def total_ira_distributions(context):
    amount = fact(
        context,
        "total_ira_distributions",
        type="money",
        label="4 IRA distributions. See instr. a",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4 IRA distributions."),
                embedded("See instr."),
                embedded("a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instr."),
            embedded("a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_93",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_federal_amount(context):
    amount = fact(
        context,
        "taxable_ira_distributions_federal_amount",
        type="money",
        label="4 IRA distributions. See instr. 4b - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4 IRA distributions."),
                embedded("See instr."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instr."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_94",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_subtractions(context):
    amount = fact(
        context,
        "taxable_ira_distributions_subtractions",
        type="money",
        label="4 IRA distributions. See instr. 4b - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4 IRA distributions."),
                embedded("See instr."),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instr."),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_95",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_additions(context):
    amount = fact(
        context,
        "taxable_ira_distributions_additions",
        type="money",
        label="4 IRA distributions. See instr. 4b - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4 IRA distributions."),
                embedded("See instr."),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instr."),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_96",
    type="money",
    mode="calculated",
    provides="taxable_ira_distributions_ca_law_amount",
)
def taxable_ira_distributions_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_93", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_94", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_95", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_93", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_94", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_95", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_97",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions_ca_amount(context):
    amount = fact(
        context,
        "taxable_ira_distributions_ca_amount",
        type="money",
        label="4 IRA distributions. See instr. 4b - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4 IRA distributions."),
                embedded("See instr."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4 IRA distributions."),
            embedded("See instr."),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_98",
    type="money",
    mode="user_entry",
)
def total_pensions_and_annuities(context):
    amount = fact(
        context,
        "total_pensions_and_annuities",
        type="money",
        label="5 Pensions and annuities. See instr. a",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5 Pensions and annuities."),
                embedded("See instr."),
                embedded("a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and annuities."),
            embedded("See instr."),
            embedded("a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_99",
    type="money",
    mode="user_entry",
)
def taxable_pensions_and_annuities_federal_amount(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_federal_amount",
        type="money",
        label="5 Pensions and annuities. See instr. 5b - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5 Pensions and annuities."),
                embedded("See instr."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and annuities."),
            embedded("See instr."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_100",
    type="money",
    mode="user_entry",
)
def taxable_pensions_and_annuities_subtractions(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_subtractions",
        type="money",
        label="5 Pensions and annuities. See instr. 5b - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5 Pensions and annuities."),
                embedded("See instr."),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and annuities."),
            embedded("See instr."),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_101",
    type="money",
    mode="user_entry",
)
def taxable_pensions_and_annuities_additions(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_additions",
        type="money",
        label="5 Pensions and annuities. See instr. 5b - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5 Pensions and annuities."),
                embedded("See instr."),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and annuities."),
            embedded("See instr."),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_102",
    type="money",
    mode="calculated",
    provides="taxable_pensions_and_annuities_ca_law_amount",
)
def taxable_pensions_and_annuities_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_99", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_100", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_101", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_99", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_100", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_101", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_103",
    type="money",
    mode="user_entry",
)
def taxable_pensions_and_annuities_ca_amount(context):
    amount = fact(
        context,
        "taxable_pensions_and_annuities_ca_amount",
        type="money",
        label="5 Pensions and annuities. See instr. 5b - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5 Pensions and annuities."),
                embedded("See instr."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5 Pensions and annuities."),
            embedded("See instr."),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_104",
    type="money",
    mode="user_entry",
)
def total_social_security_benefits(context):
    amount = fact(
        context,
        "total_social_security_benefits",
        type="money",
        label="6 Social security benefits. a",
        description="Total social security benefits (line 6a)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("6 Social security"),
                embedded("benefits."),
                embedded("a"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("6 Social security"),
            embedded("benefits."),
            embedded("a"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_105",
    type="money",
    mode="user_entry",
)
def taxable_social_security_benefits_federal_amount(context):
    amount = fact(
        context,
        "taxable_social_security_benefits_federal_amount",
        type="money",
        label="6 Social security benefits. 6b - Column A Federal Amounts",
        description="Taxable social security benefits from your federal return (line 6b)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("6 Social security"),
                embedded("benefits."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("6 Social security"),
            embedded("benefits."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_106",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_taxable_social_security_benefits_subtractions",
)
def taxable_social_security_benefits_subtractions_540nr(context):
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_105", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0008",
        "Enter in column B the amount of taxable U.S. social security beneﬁts or equivalent Tier 1 railroad retirement beneﬁts\nshown on line 6b, column A.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_107', type='money', mode='user_entry')
def capital_gain_or_loss_federal_amount(context):
    amount = fact(context, 'capital_gain_or_loss_federal_amount', type='money', label='7 a Capital gain or (loss). See instructions 7a - Column A Federal Amounts', description='Capital gain or (loss) from your federal return (line 7a)')
    evidence = [embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_108', type='money', mode='copied')
def capital_gain_or_loss_subtractions(context):
    amount = semantic_value(context, 'capital_gain_adjustment_subtraction', type='money')
    evidence = [embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')]
    if amount is None:
        return no_value(evidence=[embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')])
    return value(amount, evidence=[embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_109', type='money', mode='copied')
def capital_gain_or_loss_additions(context):
    amount = semantic_value(context, 'capital_gain_adjustment_addition', type='money')
    evidence = [embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')]
    if amount is None:
        return no_value(evidence=[embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')])
    return value(amount, evidence=[embedded('Capital gain or (loss). See instructions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0008', 'If there\nare diﬀerences, use Schedule D (540NR), California Capital Gain or Loss Adjustment, to calculate the amount to enter\non line 7a.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_110', type='money', mode='calculated', provides='capital_gain_or_loss_ca_law_amount')
def capital_gain_or_loss_ca_law_amount(context):
    col_a_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_107', type='money')
    col_b_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_108', type='money')
    col_c_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_109', type='money')
    calc_evidence = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    if col_a_raw is None and col_b_raw is None and (col_c_raw is None):
        return no_value(evidence=[calc_evidence])
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_107', type='money', blank='zero')
    col_b = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_108', type='money', blank='zero')
    col_c = field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_109', type='money', blank='zero')
    return value(col_a - col_b + col_c, evidence=[calc_evidence])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_1.field_111', type='money', mode='user_entry')
def capital_gain_or_loss_ca_amount(context):
    amount = fact(context, 'capital_gain_or_loss_ca_amount', type='money', label='7 a Capital gain or (loss). See instructions 7a - Column E CA Amounts', description='California-source capital gain or (loss); nonresidents and part-year residents use the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents')
    evidence = [embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('CA Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('CA Amounts')])
    return value(amount, evidence=[embedded('7 a Capital gain or (loss). See instructions . . . 7a'), embedded('CA Amounts')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_112",
    type="money",
    mode="user_entry",
)
def taxable_state_local_refunds_federal_amount(context):
    amount = fact(
        context,
        "taxable_state_local_refunds_federal_amount",
        type="money",
        label="Section B — Additional Income 1 Taxable refunds, credits, or offsets of state and local income taxes - Column A Federal Amounts",
        description="Taxable refunds, credits, or offsets of state and local income taxes from your federal return (Section B, line 1)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("1 Taxable refunds, credits, or offsets of state"),
                embedded("and local income taxes . . . . . . . . . . . . . . . . . 1"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("1 Taxable refunds, credits, or offsets of state"),
            embedded("and local income taxes . . . . . . . . . . . . . . . . . 1"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_113",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_taxable_state_local_refunds_subtractions",
)
def taxable_state_local_refunds_subtractions_540nr(context):
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_112", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "California does not tax the state income tax refund. Enter in column B the amount of state tax refund entered in\ncolumn A.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_114",
    type="money",
    mode="user_entry",
)
def alimony_received_federal_amount(context):
    amount = fact(
        context,
        "alimony_received_federal_amount",
        type="money",
        label="Section B — Additional Income 2 a Alimony received. 2a - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("2 a Alimony"),
                embedded("received."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("2 a Alimony"),
            embedded("received."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_115",
    type="money",
    mode="user_entry",
)
def alimony_received_additions(context):
    amount = fact(
        context,
        "alimony_received_additions",
        type="money",
        label="Section B — Additional Income 2 a Alimony received. 2a - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("2 a Alimony"),
                embedded("received."),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("2 a Alimony"),
            embedded("received."),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_116",
    type="money",
    mode="calculated",
    provides="alimony_received_ca_law_amount",
)
def alimony_received_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_114", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_115", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_114", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_1.field_115", type="money", blank="zero")
    return value(col_a + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_117",
    type="money",
    mode="user_entry",
)
def alimony_received_ca_amount(context):
    amount = fact(
        context,
        "alimony_received_ca_amount",
        type="money",
        label="Section B — Additional Income 2 a Alimony received. 2a - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("2 a Alimony"),
                embedded("received."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("2 a Alimony"),
            embedded("received."),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_1.field_118",
    type="date",
    mode="user_entry",
)
def divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "divorce_or_separation_agreement_date",
        type="date",
        label="Section B — Additional Income 2 b Date of original divorce or separation agreement. See instr.",
    )
    if agreement_date is None:
        return no_value(
            evidence=[
                embedded("b Date of original divorce or"),
                embedded("separation agreement. See instr."),
            ]
        )
    return value(
        agreement_date,
        evidence=[
            embedded("b Date of original divorce or"),
            embedded("separation agreement. See instr."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_1",
    type="money",
    mode="user_entry",
)
def business_income_or_loss_federal_amount(context):
    amount = fact(
        context,
        "business_income_or_loss_federal_amount",
        type="money",
        label="Section B — Additional Income 3 Business income or (loss). See instructions. - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("3 Business income or (loss). See instructions. . . . 3"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("3 Business income or (loss). See instructions. . . . 3"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_2",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_business_income_or_loss_subtractions",
)
def business_income_or_loss_subtractions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded("3 Business income or (loss). See instructions. . . . 3")
    e3 = embedded("Subtractions")
    adj = semantic_value(context, "schedule_c_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        act_type_c_sub = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_c_sub != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_c" or sched is None:
                fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
                fed_f = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_16", type="money")
                fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
                if sched == "schedule_c" or fed_c is not None or (fed_e is None and fed_f is None):
                    ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "business_income_or_loss_subtractions",
        type="money",
        label="Section B — Additional Income 3 Business income or (loss). See instructions. - Column B Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_3",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_business_income_or_loss_additions",
)
def business_income_or_loss_additions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded("3 Business income or (loss). See instructions. . . . 3")
    e3 = embedded("Additions")
    adj = semantic_value(context, "schedule_c_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_c_add = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_c_add != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_c" or sched is None:
                fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
                fed_f = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_16", type="money")
                fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
                if sched == "schedule_c" or fed_c is not None or (fed_e is None and fed_f is None):
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "business_income_or_loss_additions",
        type="money",
        label="Section B — Additional Income 3 Business income or (loss). See instructions. - Column C Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_4",
    type="money",
    mode="calculated",
    provides="business_income_or_loss_ca_law_amount",
)
def business_income_or_loss_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_2", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_3", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_2", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_3", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_5",
    type="money",
    mode="user_entry",
)
def business_income_or_loss_ca_amount(context):
    amount = fact(
        context,
        "business_income_or_loss_ca_amount",
        type="money",
        label="Section B — Additional Income 3 Business income or (loss). See instructions. - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("3 Business income or (loss). See instructions. . . . 3"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("3 Business income or (loss). See instructions. . . . 3"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_6', type='money', mode='user_entry')
def other_gains_or_losses_federal_amount(context):
    amount = fact(context, 'other_gains_or_losses_federal_amount', type='money', label='Other gains or (losses) - federal amount', description='Section B line 4, Column A: other gains or (losses) from your federal return')
    evidence = [embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_7', type='money', mode='copied')
def other_gains_or_losses_subtractions(context):
    amount = semantic_value(context, 'ordinary_gain_or_loss_adjustment_subtraction', type='money')
    evidence = [embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')]
    if amount is None:
        return no_value(evidence=[embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')])
    return value(amount, evidence=[embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_8', type='money', mode='copied')
def other_gains_or_losses_additions(context):
    amount = semantic_value(context, 'ordinary_gain_or_loss_adjustment_addition', type='money')
    evidence = [embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')]
    if amount is None:
        return no_value(evidence=[embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')])
    return value(amount, evidence=[embedded('Other gains or (losses)'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Therefore, you may have to adjust the\namount of other gains or losses. Get Schedule D-1, Sales of Business Property, for more information.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_9', type='money', mode='calculated', provides='other_gains_or_losses_ca_law_amount')
def other_gains_or_losses_ca_law_amount(context):
    col_a_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_6', type='money')
    col_b_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_7', type='money')
    col_c_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_8', type='money')
    calc_evidence = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    if col_a_raw is None and col_b_raw is None and (col_c_raw is None):
        return no_value(evidence=[calc_evidence])
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_6', type='money', blank='zero')
    col_b = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_7', type='money', blank='zero')
    col_c = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_8', type='money', blank='zero')
    return value(col_a - col_b + col_c, evidence=[calc_evidence])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_10', type='money', mode='user_entry')
def other_gains_or_losses_ca_amount(context):
    amount = fact(context, 'other_gains_or_losses_ca_amount', type='money', label='Other gains or (losses) - California amount', description='Gains and losses from all sources while a California resident, plus California-source gains and losses while a nonresident')
    evidence = [embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'California nonresident amounts – Enter gains and losses from sources within California while a nonresident.')]
    if amount is None:
        return no_value(evidence=[embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'California nonresident amounts – Enter gains and losses from sources within California while a nonresident.')])
    return value(amount, evidence=[embedded('Section B — Additional Income'), embedded('4 Other gains or (losses) . . . . . . . . . . . . . . . . . 4'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'California nonresident amounts – Enter gains and losses from sources within California while a nonresident.')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_11",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_etc_federal_amount(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_federal_amount",
        type="money",
        label="Section B — Additional Income 5 Rental real estate, royalties, partnerships, S corporations, trusts, etc - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded(
                    "5 Rental real estate, royalties, partnerships,\n"
                    "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
                ),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded(
                "5 Rental real estate, royalties, partnerships,\n"
                "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
            ),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_12",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_rental_real_estate_royalties_etc_subtractions",
)
def rental_real_estate_royalties_partnerships_etc_subtractions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded(
        "5 Rental real estate, royalties, partnerships,\n"
        "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
    )
    e3 = embedded("Subtractions")
    adj = semantic_value(context, "schedule_e_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        sched = choice(
            context,
            "ftb3885a.activity_schedule",
            label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
            options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
        )
        if sched == "schedule_e":
            ftb3885a_sub = dep_sub + amort_sub
        elif sched is None:
            fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
            fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
            if fed_c is None and fed_e is not None:
                ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_subtractions",
        type="money",
        label="Section B — Additional Income 5 Rental real estate, royalties, partnerships, S corporations, trusts, etc - Column B Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_13",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_rental_real_estate_royalties_etc_additions",
)
def rental_real_estate_royalties_partnerships_etc_additions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded(
        "5 Rental real estate, royalties, partnerships,\n"
        "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
    )
    e3 = embedded("Additions")
    adj = semantic_value(context, "schedule_e_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_5anr = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_5anr != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_e":
                ftb3885a_add = dep_add + amort_add
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
                fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
                if fed_c is None and fed_e is not None:
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_additions",
        type="money",
        label="Section B — Additional Income 5 Rental real estate, royalties, partnerships, S corporations, trusts, etc - Column C Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_14",
    type="money",
    mode="calculated",
    provides="rental_real_estate_royalties_partnerships_etc_ca_law_amount",
)
def rental_real_estate_royalties_partnerships_etc_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_12", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_13", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_11",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_12",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_13",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_15",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_etc_ca_amount(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_ca_amount",
        type="money",
        label="Section B — Additional Income 5 Rental real estate, royalties, partnerships, S corporations, trusts, etc - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded(
                    "5 Rental real estate, royalties, partnerships,\n"
                    "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
                ),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded(
                "5 Rental real estate, royalties, partnerships,\n"
                "S corporations, trusts, etc . . . . . . . . . . . . . . . 5"
            ),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_16",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss_federal_amount(context):
    amount = fact(
        context,
        "farm_income_or_loss_federal_amount",
        type="money",
        label="Section B — Additional Income 6 Farm income or (loss) - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_17",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_farm_income_or_loss_subtractions",
)
def farm_income_or_loss_subtractions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6")
    e3 = embedded("Subtractions")
    adj = semantic_value(context, "schedule_f_activities_california_adjustment", type="money")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    ftb3885a_sub = dollars(0)
    if adj is None and (dep_sub + amort_sub) > dollars(0):
        act_type_f_sub = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_f_sub != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_f":
                ftb3885a_sub = dep_sub + amort_sub
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
                fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
                fed_f = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_16", type="money")
                if fed_c is None and fed_e is None and fed_f is not None:
                    ftb3885a_sub = dep_sub + amort_sub
    if adj is not None:
        if adj < dollars(0):
            return value(abs(adj), evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "farm_income_or_loss_subtractions",
        type="money",
        label="Section B — Additional Income 6 Farm income or (loss) - Column B Subtractions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_sub
    if amount is None and ftb3885a_sub == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_18",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_farm_income_or_loss_additions",
)
def farm_income_or_loss_additions(context):
    e1 = embedded("Section B — Additional Income")
    e2 = embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6")
    e3 = embedded("Additions")
    adj = semantic_value(context, "schedule_f_activities_california_adjustment", type="money")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    ftb3885a_add = dollars(0)
    if adj is None and (dep_add + amort_add) > dollars(0):
        act_type_f_add = choice(
            context,
            "activity_type",
            label="Activity type for depreciation/amortization",
            options={"nonpassive": "Nonpassive", "passive": "Passive"},
        )
        if act_type_f_add != "passive":
            sched = choice(
                context,
                "ftb3885a.activity_schedule",
                label="Federal schedule to which form FTB 3885A depreciation/amortization adjustment applies",
                options={"schedule_c": "Schedule C (Business)", "schedule_e": "Schedule E (Rental/Partnership/S-Corp)", "schedule_f": "Schedule F (Farm)"},
            )
            if sched == "schedule_f":
                ftb3885a_add = dep_add + amort_add
            elif sched is None:
                fed_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_1", type="money")
                fed_e = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_11", type="money")
                fed_f = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_16", type="money")
                if fed_c is None and fed_e is None and fed_f is not None:
                    ftb3885a_add = dep_add + amort_add
    if adj is not None:
        if adj > dollars(0):
            return value(adj, evidence=[e1, e2, e3])
        return no_value(evidence=[e1, e2, e3])
    amount = fact(
        context,
        "farm_income_or_loss_additions",
        type="money",
        label="Section B — Additional Income 6 Farm income or (loss) - Column C Additions",
    )
    total = (amount if amount is not None else dollars(0)) + ftb3885a_add
    if amount is None and ftb3885a_add == dollars(0):
        return no_value(evidence=[e1, e2, e3])
    return value(total, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_19",
    type="money",
    mode="calculated",
    provides="farm_income_or_loss_ca_law_amount",
)
def farm_income_or_loss_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_16", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_17", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_18", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_16",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_17",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_18",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_20",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss_ca_amount(context):
    amount = fact(
        context,
        "farm_income_or_loss_ca_amount",
        type="money",
        label="Section B — Additional Income 6 Farm income or (loss) - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("6 Farm income or (loss) . . . . . . . . . . . . . . . . . . 6"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_21",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_federal_amount(context):
    amount = fact(
        context,
        "unemployment_compensation_federal_amount",
        type="money",
        label="Unemployment compensation - federal amount",
        description="Section B line 7, Column A: unemployment compensation reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("7 Unemployment compensation . . . . . . . . . . . . 7"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("7 Unemployment compensation . . . . . . . . . . . . 7"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_22",
    type="money",
    mode="calculated",
    provides="ca_540nr_schedule_ca_unemployment_compensation_subtractions",
)
def unemployment_compensation_subtractions_540nr(context):
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_21", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "California excludes unemployment compensation from taxable income. Enter on line 7, column B, the amount of\nunemployment compensation shown in column A.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_23",
    type="money",
    mode="user_entry",
)
def federal_net_operating_loss_federal_amount(context):
    amount = fact(
        context,
        "federal_net_operating_loss_federal_amount",
        type="money",
        label="Federal net operating loss (enter as a positive amount)",
        description="Section B, line 8a, Column A: federal net operating loss from your federal return, entered as a positive amount (printed in parentheses on the form)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8 Other income:"),
                embedded("a Federal net operating loss . . . . . . . . . . . . . 8a"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8 Other income:"),
            embedded("a Federal net operating loss . . . . . . . . . . . . . 8a"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_24",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_federal_net_operating_loss_additions",
)
def federal_net_operating_loss_additions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_23", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "a. Federal Net Operating Loss – Enter the amount of the federal NOL included on line 8a, column A, as a positive\n"
        "number in column C.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Additions")])
    return value(abs(col_a), evidence=[source, embedded("Additions")])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_25",
    type="money",
    mode="user_entry",
)
def gambling_income_federal_amount(context):
    amount = fact(
        context,
        "gambling_income_federal_amount",
        type="money",
        label="Gambling income - federal amount",
        description="Section B, line 8b, Column A: gambling income reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_26",
    type="money",
    mode="user_entry",
)
def gambling_income_subtractions(context):
    amount = fact(
        context,
        "gambling_income_subtractions",
        type="money",
        label="Gambling income - California subtractions",
        description="Section B, line 8b, Column B: California lottery winnings included in federal gambling income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_27",
    type="money",
    mode="calculated",
    provides="gambling_income_ca_law_amount",
)
def gambling_income_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_25", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_26", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_25",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_26",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_28",
    type="money",
    mode="user_entry",
)
def gambling_income_ca_amount(context):
    amount = fact(
        context,
        "gambling_income_ca_amount",
        type="money",
        label="Gambling income - California amount",
        description="Section B, line 8b, Column E: gambling income earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("b Gambling . . . . . . . . . . . . . . . . . . . . . . . . . 8b"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_29",
    type="money",
    mode="user_entry",
)
def cancellation_of_debt_federal_amount(context):
    amount = fact(
        context,
        "cancellation_of_debt_federal_amount",
        type="money",
        label="Cancellation of debt - federal amount",
        description="Section B, line 8c, Column A: cancellation of debt income reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_30",
    type="money",
    mode="user_entry",
)
def cancellation_of_debt_subtractions(context):
    amount = fact(
        context,
        "cancellation_of_debt_subtractions",
        type="money",
        label="Cancellation of debt - California subtractions",
        description="Section B, line 8c, Column B: California subtractions for cancellation of debt income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_31",
    type="money",
    mode="user_entry",
)
def cancellation_of_debt_additions(context):
    amount = fact(
        context,
        "cancellation_of_debt_additions",
        type="money",
        label="Cancellation of debt - California additions",
        description="Section B, line 8c, Column C: California additions for cancellation of debt income (such as mortgage forgiveness debt relief or employer student loan payments)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_32",
    type="money",
    mode="calculated",
    provides="cancellation_of_debt_ca_law_amount",
)
def cancellation_of_debt_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_29", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_30", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_31", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_29",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_30",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_31",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_33",
    type="money",
    mode="user_entry",
)
def cancellation_of_debt_ca_amount(context):
    amount = fact(
        context,
        "cancellation_of_debt_ca_amount",
        type="money",
        label="Cancellation of debt - California amount",
        description="Section B, line 8c, Column E: cancellation of debt income earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("c Cancellation of debt . . . . . . . . . . . . . . . . . . 8c"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_34",
    type="money",
    mode="user_entry",
)
def foreign_earned_income_exclusion_federal_amount(context):
    amount = fact(
        context,
        "foreign_earned_income_exclusion_federal_amount",
        type="money",
        label="Foreign earned income exclusion from federal Form 2555 (enter as a positive amount)",
        description="Section B, line 8d, Column A: foreign earned income exclusion from federal Form 2555, entered as a positive amount (printed in parentheses on the form)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("d Foreign earned income exclusion"),
                embedded("from federal Form 2555 . . . . . . . . . . . . . . 8d"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("d Foreign earned income exclusion"),
            embedded("from federal Form 2555 . . . . . . . . . . . . . . 8d"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_35",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_foreign_earned_income_exclusion_additions",
)
def foreign_earned_income_exclusion_additions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_34", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Federal foreign earned income and housing exclusion – Enter in column C, as a positive number, the amount\n"
        "excluded from federal income on federal Schedule 1 (Form 1040), line 8d.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Additions")])
    return value(abs(col_a), evidence=[source, embedded("Additions")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_36",
    type="money",
    mode="user_entry",
)
def income_from_form_8853_federal_amount(context):
    amount = fact(
        context,
        "income_from_form_8853_federal_amount",
        type="money",
        label="Income from federal Form 8853 - federal amount",
        description="Section B, line 8e, Column A: income from federal Form 8853 reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_37",
    type="money",
    mode="user_entry",
)
def income_from_form_8853_additions(context):
    amount = fact(
        context,
        "income_from_form_8853_additions",
        type="money",
        label="Income from federal Form 8853 - California additions",
        description="Section B, line 8e, Column C: amount rolled over from an Archer MSA to an HSA",
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Enter the amount rolled over from an Archer MSA to an HSA on line 8e, column C.",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
                embedded("Additions"),
                source,
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
            embedded("Additions"),
            source,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_38",
    type="money",
    mode="calculated",
    provides="income_from_form_8853_ca_law_amount",
)
def income_from_form_8853_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_36", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_37", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_36",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_37",
        type="money",
        blank="zero",
    )
    return value(col_a + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_39",
    type="money",
    mode="user_entry",
)
def income_from_form_8853_ca_amount(context):
    amount = fact(
        context,
        "income_from_form_8853_ca_amount",
        type="money",
        label="Income from federal Form 8853 - California amount",
        description="Section B, line 8e, Column E: income from federal Form 8853 earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("e Income from federal Form 8853 . . . . . . . . 8e"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_40",
    type="money",
    mode="user_entry",
)
def income_from_form_8889_federal_amount(context):
    amount = fact(
        context,
        "income_from_form_8889_federal_amount",
        type="money",
        label="Income from federal Form 8889 - federal amount",
        description="Section B, line 8f, Column A: income from federal Form 8889 (HSA distributions for unqualified medical expenses) reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("f Income from federal Form 8889 . . . . . . . . 8f"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("f Income from federal Form 8889 . . . . . . . . 8f"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_41",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_income_from_form_8889_subtractions",
)
def income_from_form_8889_subtractions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_40", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Distributions from an HSA not used for qualiﬁed medical\n"
        "expenses, and included in federal income, are not taxable for California purposes. Enter the distribution not used for\n"
        "qualiﬁed medical expenses on line 8f, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_42",
    type="money",
    mode="user_entry",
)
def alaska_permanent_fund_dividends_federal_amount(context):
    amount = fact(
        context,
        "alaska_permanent_fund_dividends_federal_amount",
        type="money",
        label="Alaska Permanent Fund dividends - federal amount",
        description="Section B, line 8g, Column A: Alaska Permanent Fund dividends reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Alaska Permanent Fund dividends . . . . . . 8g"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Alaska Permanent Fund dividends . . . . . . 8g"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_43",
    type="money",
    mode="calculated",
    provides="alaska_permanent_fund_dividends_ca_law_amount",
)
def alaska_permanent_fund_dividends_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_42", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_44",
    type="money",
    mode="user_entry",
)
def alaska_permanent_fund_dividends_ca_amount(context):
    amount = fact(
        context,
        "alaska_permanent_fund_dividends_ca_amount",
        type="money",
        label="Alaska Permanent Fund dividends - California amount",
        description="Section B, line 8g, Column E: Alaska Permanent Fund dividends received while a California resident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("g Alaska Permanent Fund dividends . . . . . . 8g"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("g Alaska Permanent Fund dividends . . . . . . 8g"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_45",
    type="money",
    mode="user_entry",
)
def jury_duty_pay_federal_amount(context):
    amount = fact(
        context,
        "jury_duty_pay_federal_amount",
        type="money",
        label="Jury duty pay - federal amount",
        description="Section B, line 8h, Column A: jury duty pay reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("h Jury duty pay . . . . . . . . . . . . . . . . . . . . . . 8h"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("h Jury duty pay . . . . . . . . . . . . . . . . . . . . . . 8h"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_46",
    type="money",
    mode="calculated",
    provides="jury_duty_pay_ca_law_amount",
)
def jury_duty_pay_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_45", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_47",
    type="money",
    mode="user_entry",
)
def jury_duty_pay_ca_amount(context):
    amount = fact(
        context,
        "jury_duty_pay_ca_amount",
        type="money",
        label="Jury duty pay - California amount",
        description="Section B, line 8h, Column E: jury duty pay earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("h Jury duty pay . . . . . . . . . . . . . . . . . . . . . . 8h"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("h Jury duty pay . . . . . . . . . . . . . . . . . . . . . . 8h"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_48",
    type="money",
    mode="user_entry",
)
def prizes_and_awards_federal_amount(context):
    amount = fact(
        context,
        "prizes_and_awards_federal_amount",
        type="money",
        label="Prizes and awards - federal amount",
        description="Section B, line 8i, Column A: prizes and awards reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("i Prizes and awards . . . . . . . . . . . . . . . . . . . 8i"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("i Prizes and awards . . . . . . . . . . . . . . . . . . . 8i"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_49",
    type="money",
    mode="calculated",
    provides="prizes_and_awards_ca_law_amount",
)
def prizes_and_awards_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_48", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_50",
    type="money",
    mode="user_entry",
)
def prizes_and_awards_ca_amount(context):
    amount = fact(
        context,
        "prizes_and_awards_ca_amount",
        type="money",
        label="Prizes and awards - California amount",
        description="Section B, line 8i, Column E: prizes and awards earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("i Prizes and awards . . . . . . . . . . . . . . . . . . . 8i"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("i Prizes and awards . . . . . . . . . . . . . . . . . . . 8i"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_51",
    type="money",
    mode="user_entry",
)
def not_for_profit_activity_income_federal_amount(context):
    amount = fact(
        context,
        "not_for_profit_activity_income_federal_amount",
        type="money",
        label="Activity not engaged in for profit income - federal amount",
        description="Section B, line 8j, Column A: activity not engaged in for profit income reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("j Activity not engaged in for profit income . . . .8j"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("j Activity not engaged in for profit income . . . .8j"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_52",
    type="money",
    mode="calculated",
    provides="not_for_profit_activity_income_ca_law_amount",
)
def not_for_profit_activity_income_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_51", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_53",
    type="money",
    mode="user_entry",
)
def not_for_profit_activity_income_ca_amount(context):
    amount = fact(
        context,
        "not_for_profit_activity_income_ca_amount",
        type="money",
        label="Activity not engaged in for profit income - California amount",
        description="Section B, line 8j, Column E: activity not engaged in for profit income earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("j Activity not engaged in for profit income . . . .8j"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("j Activity not engaged in for profit income . . . .8j"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_54",
    type="money",
    mode="user_entry",
)
def stock_options_federal_amount(context):
    amount = fact(
        context,
        "stock_options_federal_amount",
        type="money",
        label="Stock options - federal amount",
        description="Section B, line 8k, Column A: stock options income reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_55",
    type="money",
    mode="user_entry",
)
def stock_options_additions(context):
    amount = fact(
        context,
        "stock_options_additions",
        type="money",
        label="Stock options - California additions",
        description="Section B, line 8k, Column C: California additions for stock options income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_56",
    type="money",
    mode="calculated",
    provides="stock_options_ca_law_amount",
)
def stock_options_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_54", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_55", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_54",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_55",
        type="money",
        blank="zero",
    )
    return value(col_a + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_57",
    type="money",
    mode="user_entry",
)
def stock_options_ca_amount(context):
    amount = fact(
        context,
        "stock_options_ca_amount",
        type="money",
        label="Stock options - California amount",
        description="Section B, line 8k, Column E: stock options income earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("k Stock options . . . . . . . . . . . . . . . . . . . . . . 8k"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_58",
    type="money",
    mode="user_entry",
)
def personal_property_rental_income_federal_amount(context):
    amount = fact(
        context,
        "personal_property_rental_income_federal_amount",
        type="money",
        label="Personal property rental income (for profit, not a business) - federal amount",
        description="Section B, line 8l, Column A: income from the rental of personal property if you engaged in the rental for profit but were not in the business of renting such property",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Income from the rental of personal"),
                embedded("property if you engaged in the rental"),
                embedded("for profit but were not in the business"),
                embedded("of renting such property . . . . . . . . . . . . . . 8l"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Income from the rental of personal"),
            embedded("property if you engaged in the rental"),
            embedded("for profit but were not in the business"),
            embedded("of renting such property . . . . . . . . . . . . . . 8l"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_59",
    type="money",
    mode="calculated",
    provides="personal_property_rental_income_ca_law_amount",
)
def personal_property_rental_income_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_58", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_60",
    type="money",
    mode="user_entry",
)
def personal_property_rental_income_ca_amount(context):
    amount = fact(
        context,
        "personal_property_rental_income_ca_amount",
        type="money",
        label="Personal property rental income (for profit, not a business) - California amount",
        description="Section B, line 8l, Column E: personal property rental income earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Income from the rental of personal"),
                embedded("property if you engaged in the rental"),
                embedded("for profit but were not in the business"),
                embedded("of renting such property . . . . . . . . . . . . . . 8l"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Income from the rental of personal"),
            embedded("property if you engaged in the rental"),
            embedded("for profit but were not in the business"),
            embedded("of renting such property . . . . . . . . . . . . . . 8l"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_61",
    type="money",
    mode="user_entry",
)
def olympic_paralympic_medals_usoc_prize_money_federal_amount(context):
    amount = fact(
        context,
        "olympic_paralympic_medals_usoc_prize_money_federal_amount",
        type="money",
        label="Olympic and Paralympic medals and USOC prize money - federal amount",
        description="Section B, line 8m, Column A: Olympic and Paralympic medals and USOC prize money reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("m Olympic and Paralympic medals"),
                embedded("and USOC prize money . . . . . . . . . . . . . . . 8m"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("m Olympic and Paralympic medals"),
            embedded("and USOC prize money . . . . . . . . . . . . . . . 8m"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_62",
    type="money",
    mode="calculated",
    provides="olympic_paralympic_medals_usoc_prize_money_ca_law_amount",
)
def olympic_paralympic_medals_usoc_prize_money_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_61", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_63",
    type="money",
    mode="user_entry",
)
def olympic_paralympic_medals_usoc_prize_money_ca_amount(context):
    amount = fact(
        context,
        "olympic_paralympic_medals_usoc_prize_money_ca_amount",
        type="money",
        label="Olympic and Paralympic medals and USOC prize money - California amount",
        description="Section B, line 8m, Column E: Olympic and Paralympic medals and USOC prize money earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("m Olympic and Paralympic medals"),
                embedded("and USOC prize money . . . . . . . . . . . . . . . 8m"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("m Olympic and Paralympic medals"),
            embedded("and USOC prize money . . . . . . . . . . . . . . . 8m"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_64",
    type="money",
    mode="user_entry",
)
def irc_section_951_inclusion_federal_amount(context):
    amount = fact(
        context,
        "irc_section_951_inclusion_federal_amount",
        type="money",
        label="IRC Section 951(a) inclusion - federal amount",
        description="Section B, line 8n, Column A: IRC Section 951(a) inclusion reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("n IRC Section 951(a) inclusion . . . . . . . . . . 8n"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("n IRC Section 951(a) inclusion . . . . . . . . . . 8n"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_65",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_irc_section_951_inclusion_subtractions",
)
def irc_section_951_inclusion_subtractions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_64", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "n. IRC Section 951(a) Inclusion – Under federal law, if you are a U.S. shareholder of a CFC, you must include IRC\n"
        "Section 951(a) amount in your income. California law does not conform. If you included the amount as income for\n\n"
        "federal purposes on line 8n, column A, enter the amount on line 8n, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_66",
    type="money",
    mode="user_entry",
)
def irc_section_951a_inclusion_federal_amount(context):
    amount = fact(
        context,
        "irc_section_951a_inclusion_federal_amount",
        type="money",
        label="IRC Section 951A(a) inclusion - federal amount",
        description="Section B, line 8o, Column A: IRC Section 951A(a) global intangible low-taxed income (GILTI) inclusion reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("o IRC Section 951A(a) inclusion . . . . . . . . . 8o"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("o IRC Section 951A(a) inclusion . . . . . . . . . 8o"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_67",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_irc_section_951a_inclusion_subtractions",
)
def irc_section_951a_inclusion_subtractions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_66", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "o. IRC Section 951A(a) Inclusion – Under federal law, if you are a U.S. shareholder of a CFC, you must include\n"
        "your GILTI in your income. California law does not conform. If you included GILTI as income for federal purposes on\n"
        "line 8o, column A, enter the amount on line 8o, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_68",
    type="money",
    mode="user_entry",
)
def irc_section_461l_excess_business_loss_adjustment_federal_amount(context):
    amount = fact(
        context,
        "irc_section_461l_excess_business_loss_adjustment_federal_amount",
        type="money",
        label="IRC Section 461(l) excess business loss adjustment - federal amount",
        description="Section B, line 8p, Column A: federal IRC Section 461(l) excess business loss adjustment reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("p IRC Section 461(l) excess business"),
                embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("p IRC Section 461(l) excess business"),
            embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_69",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_irc_section_461l_excess_business_loss_adjustment_subtractions",
)
def irc_section_461l_excess_business_loss_adjustment_subtractions_540nr(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_68", type="money"
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Enter the amount of the federal excess business loss adjustment included on line 8p, column A, on line 8p, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_70",
    type="money",
    mode="user_entry",
)
def irc_section_461l_excess_business_loss_adjustment_additions(context):
    amount = fact(
        context,
        "irc_section_461_l_excess_business_loss_adjustment_additions",
        type="money",
        label="IRC Section 461(l) excess business loss adjustment - California additions (form FTB 3461, line 16 or 17)",
        description="Section B, line 8p, Column C: California excess business loss adjustment from form FTB 3461, line 16 or line 17",
    )
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Enter the amount from form FTB 3461, line 16 or line 17, whichever applies, on\n"
        "line 8p, column C. Attach form FTB 3461 to the tax return.",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("p IRC Section 461(l) excess business"),
                embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
                embedded("Additions"),
                source,
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("p IRC Section 461(l) excess business"),
            embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
            embedded("Additions"),
            source,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_71",
    type="money",
    mode="calculated",
    provides="irc_section_461l_excess_business_loss_adjustment_ca_law_amount",
)
def irc_section_461l_excess_business_loss_adjustment_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_68", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_69", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_70", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_68",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_69",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_70",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_72",
    type="money",
    mode="user_entry",
)
def irc_section_461l_excess_business_loss_adjustment_ca_amount(context):
    amount = fact(
        context,
        "irc_section_461l_excess_business_loss_adjustment_ca_amount",
        type="money",
        label="IRC Section 461(l) excess business loss adjustment - California amount",
        description="Section B, line 8p, Column E: California IRC Section 461(l) excess business loss adjustment while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("p IRC Section 461(l) excess business"),
                embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("p IRC Section 461(l) excess business"),
            embedded("loss adjustment . . . . . . . . . . . . . . . . . . . . 8p"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_73",
    type="money",
    mode="user_entry",
)
def taxable_distributions_from_able_account_federal_amount(context):
    amount = fact(
        context,
        "taxable_distributions_from_able_account_federal_amount",
        type="money",
        label="Taxable distributions from an ABLE account - federal amount",
        description="Section B, line 8q, Column A: taxable distributions from an ABLE account reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("q Taxable distributions from an ABLE"),
                embedded("account . . . . . . . . . . . . . . . . . . . . . . . . . . . 8q"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("q Taxable distributions from an ABLE"),
            embedded("account . . . . . . . . . . . . . . . . . . . . . . . . . . . 8q"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_74",
    type="money",
    mode="calculated",
    provides="taxable_distributions_from_able_account_ca_law_amount",
)
def taxable_distributions_from_able_account_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_73", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_75",
    type="money",
    mode="user_entry",
)
def taxable_distributions_from_able_account_ca_amount(context):
    amount = fact(
        context,
        "taxable_distributions_from_able_account_ca_amount",
        type="money",
        label="Taxable distributions from an ABLE account - California amount",
        description="Section B, line 8q, Column E: taxable distributions from an ABLE account received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("q Taxable distributions from an ABLE"),
                embedded("account . . . . . . . . . . . . . . . . . . . . . . . . . . . 8q"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("q Taxable distributions from an ABLE"),
            embedded("account . . . . . . . . . . . . . . . . . . . . . . . . . . . 8q"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_76",
    type="money",
    mode="user_entry",
)
def unreported_scholarship_fellowship_grants_federal_amount(context):
    amount = fact(
        context,
        "unreported_scholarship_fellowship_grants_federal_amount",
        type="money",
        label="Scholarship and fellowship grants not reported on Form(s) W-2 - federal amount",
        description="Section B, line 8r, Column A: scholarship and fellowship grants not reported on federal Form(s) W-2 reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("r Scholarship and fellowship grants"),
                embedded("not reported on federal"),
                embedded("Form(s) W-2. . . . . . . . . . . . . . . . . . . . . . . 8r"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("r Scholarship and fellowship grants"),
            embedded("not reported on federal"),
            embedded("Form(s) W-2. . . . . . . . . . . . . . . . . . . . . . . 8r"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_77",
    type="money",
    mode="calculated",
    provides="unreported_scholarship_fellowship_grants_ca_law_amount",
)
def unreported_scholarship_fellowship_grants_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_76", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_78",
    type="money",
    mode="user_entry",
)
def unreported_scholarship_fellowship_grants_ca_amount(context):
    amount = fact(
        context,
        "unreported_scholarship_fellowship_grants_ca_amount",
        type="money",
        label="Scholarship and fellowship grants not reported on Form(s) W-2 - California amount",
        description="Section B, line 8r, Column E: scholarship and fellowship grants not reported on federal Form(s) W-2 earned or received while a California resident and from California sources while a nonresident",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("r Scholarship and fellowship grants"),
                embedded("not reported on federal"),
                embedded("Form(s) W-2. . . . . . . . . . . . . . . . . . . . . . . 8r"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("r Scholarship and fellowship grants"),
            embedded("not reported on federal"),
            embedded("Form(s) W-2. . . . . . . . . . . . . . . . . . . . . . . 8r"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_79",
    type="money",
    mode="user_entry",
)
def nontaxable_medicaid_waiver_payments_federal_amount(context):
    amount = fact(
        context,
        "nontaxable_medicaid_waiver_payments_federal_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: s Nontaxable amount of Medicaid waiver payments included on federal Form 1040, line 1a or line 1d (subtracted) - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("8 Other income:"),
                embedded("s Nontaxable amount of Medicaid"),
                embedded("waiver payments included on federal"),
                embedded("Form 1040, line 1a or line 1d . . . . . . . . . . 8s"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("8 Other income:"),
            embedded("s Nontaxable amount of Medicaid"),
            embedded("waiver payments included on federal"),
            embedded("Form 1040, line 1a or line 1d . . . . . . . . . . 8s"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_80",
    type="money",
    mode="calculated",
    provides="nontaxable_medicaid_waiver_payments_ca_law_amount",
)
def nontaxable_medicaid_waiver_payments_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_79", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(abs(col_a), evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_81",
    type="money",
    mode="user_entry",
)
def nontaxable_medicaid_waiver_payments_ca_amount(context):
    amount = fact(
        context,
        "nontaxable_medicaid_waiver_payments_ca_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: s Nontaxable amount of Medicaid waiver payments included on federal Form 1040, line 1a or line 1d (subtracted) - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("8 Other income:"),
                embedded("s Nontaxable amount of Medicaid"),
                embedded("waiver payments included on federal"),
                embedded("Form 1040, line 1a or line 1d . . . . . . . . . . 8s"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("8 Other income:"),
            embedded("s Nontaxable amount of Medicaid"),
            embedded("waiver payments included on federal"),
            embedded("Form 1040, line 1a or line 1d . . . . . . . . . . 8s"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_82",
    type="money",
    mode="user_entry",
)
def pension_or_annuity_from_nonqualified_plan_federal_amount(context):
    amount = fact(
        context,
        "pension_or_annuity_from_nonqualified_plan_federal_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: t Pension or annuity from a nonqualified deferred compensation plan or a nongovernmental IRC Section 457 plan - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("8 Other income:"),
                embedded("t Pension or annuity from a"),
                embedded("nonqualified deferred compensation"),
                embedded("plan or a nongovernmental IRC"),
                embedded("Section 457 plan . . . . . . . . . . . . . . . . . . . . 8t"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("8 Other income:"),
            embedded("t Pension or annuity from a"),
            embedded("nonqualified deferred compensation"),
            embedded("plan or a nongovernmental IRC"),
            embedded("Section 457 plan . . . . . . . . . . . . . . . . . . . . 8t"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_83",
    type="money",
    mode="calculated",
    provides="pension_or_annuity_from_nonqualified_plan_ca_law_amount",
)
def pension_or_annuity_from_nonqualified_plan_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_82", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_84",
    type="money",
    mode="user_entry",
)
def pension_or_annuity_from_nonqualified_plan_ca_amount(context):
    amount = fact(
        context,
        "pension_or_annuity_from_nonqualified_plan_ca_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: t Pension or annuity from a nonqualified deferred compensation plan or a nongovernmental IRC Section 457 plan - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section B — Additional Income"),
                embedded("8 Other income:"),
                embedded("t Pension or annuity from a"),
                embedded("nonqualified deferred compensation"),
                embedded("plan or a nongovernmental IRC"),
                embedded("Section 457 plan . . . . . . . . . . . . . . . . . . . . 8t"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section B — Additional Income"),
            embedded("8 Other income:"),
            embedded("t Pension or annuity from a"),
            embedded("nonqualified deferred compensation"),
            embedded("plan or a nongovernmental IRC"),
            embedded("Section 457 plan . . . . . . . . . . . . . . . . . . . . 8t"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_85",
    type="money",
    mode="user_entry",
)
def wages_earned_while_incarcerated_federal_amount(context):
    amount = fact(
        context,
        "wages_earned_while_incarcerated_federal_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: u Wages earned while incarcerated - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("u Wages earned while incarcerated . . . . . . . 8u"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("u Wages earned while incarcerated . . . . . . . 8u"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_86",
    type="money",
    mode="calculated",
    provides="wages_earned_while_incarcerated_ca_law_amount",
)
def wages_earned_while_incarcerated_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_85", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_87",
    type="money",
    mode="user_entry",
)
def wages_earned_while_incarcerated_ca_amount(context):
    amount = fact(
        context,
        "wages_earned_while_incarcerated_ca_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: u Wages earned while incarcerated - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("u Wages earned while incarcerated . . . . . . . 8u"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("u Wages earned while incarcerated . . . . . . . 8u"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_88",
    type="money",
    mode="user_entry",
)
def digital_assets_ordinary_income_federal_amount(context):
    amount = fact(
        context,
        "digital_assets_ordinary_income_federal_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: v Digital assets received as ordinary income not reported elsewhere - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("v Digital assets received as ordinary"),
                embedded("income not reported elsewhere. . . . . . . . . 8v"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary"),
            embedded("income not reported elsewhere. . . . . . . . . 8v"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_89",
    type="money",
    mode="user_entry",
)
def digital_assets_ordinary_income_subtractions(context):
    amount = fact(
        context,
        "digital_assets_ordinary_income_subtractions",
        type="money",
        label="Section B — Additional Income 8 Other income: v Digital assets received as ordinary income not reported elsewhere - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("v Digital assets received as ordinary"),
                embedded("income not reported elsewhere. . . . . . . . . 8v"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary"),
            embedded("income not reported elsewhere. . . . . . . . . 8v"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_90",
    type="money",
    mode="user_entry",
)
def digital_assets_ordinary_income_additions(context):
    amount = fact(
        context,
        "digital_assets_ordinary_income_additions",
        type="money",
        label="Section B — Additional Income 8 Other income: v Digital assets received as ordinary income not reported elsewhere - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("v Digital assets received as ordinary"),
                embedded("income not reported elsewhere. . . . . . . . . 8v"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary"),
            embedded("income not reported elsewhere. . . . . . . . . 8v"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_91",
    type="money",
    mode="calculated",
    provides="digital_assets_ordinary_income_ca_law_amount",
)
def digital_assets_ordinary_income_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_88", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_89", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_2.field_90", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_88",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_89",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_2.field_90",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_92",
    type="money",
    mode="user_entry",
)
def digital_assets_ordinary_income_ca_amount(context):
    amount = fact(
        context,
        "digital_assets_ordinary_income_ca_amount",
        type="money",
        label="Section B — Additional Income 8 Other income: v Digital assets received as ordinary income not reported elsewhere - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("v Digital assets received as ordinary"),
                embedded("income not reported elsewhere. . . . . . . . . 8v"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("v Digital assets received as ordinary"),
            embedded("income not reported elsewhere. . . . . . . . . 8v"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_93', type='text', mode='user_entry')
def other_income_type(context):
    income_type = fact(context, 'other_income_type', type='text', label='Other income - type', description='Section B, line 8z: type of other income reported')
    source = [embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.')]
    if income_type is None:
        return no_value(evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.')])
    return value(income_type, evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_94', type='money', mode='user_entry')
def other_income_federal_amount(context):
    amount = fact(context, 'other_income_federal_amount', type='money', label='Other income - federal amount', description='Section B, line 8z, Column A: other income reported on your federal return')
    source = [embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_95', type='money', mode='calculated')
def other_income_subtractions(context):
    source = [embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('Subtractions')]
    child_3803 = semantic_value(context, 'child_income_exceeding_base_amount', type='money')
    ftb3803_sub = dollars(0)
    fed_8814 = fact(context, 'federal_form_8814_line_6', type='money', label='Federal Form 8814, line 6 amount')
    fed_8814_amt = fed_8814 if fed_8814 is not None else dollars(0)
    child_3803_amt = child_3803 if child_3803 is not None else dollars(0)
    if fed_8814_amt > child_3803_amt:
        ftb3803_sub = fed_8814_amt - child_3803_amt
    amount = fact(context, 'other_income_subtractions', type='money', label='Other income - California subtractions', description='Section B, line 8z, Column B: California subtractions for other income')
    total = (amount if amount is not None else dollars(0)) + ftb3803_sub
    if amount is None and ftb3803_sub == dollars(0):
        return no_value(evidence=source)
    return value(total, evidence=source)

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_96', type='money', mode='calculated', provides='schedule_ca_540nr_other_income_additions')
def other_income_additions_540nr(context):
    ftb5870a_part2_a = semantic_value(context, 'ca.form5870a.part_2.section_a.line_2', type='money')
    ftb5870a_part2_b = semantic_value(context, 'ca.form5870a.part_2.section_b.line_4', type='money')
    child_3803 = semantic_value(context, 'child_income_exceeding_base_amount', type='money')
    ftb3803_add = dollars(0)
    if child_3803 is not None and child_3803 > dollars(0):
        fed_8814 = fact(context, 'federal_form_8814_line_6', type='money', label='Federal Form 8814, line 6 amount')
        fed_8814_amt = fed_8814 if fed_8814 is not None else dollars(0)
        if child_3803 > fed_8814_amt:
            ftb3803_add = child_3803 - fed_8814_amt
    other_additions = fact(context, 'other_income_additions', type='money', label='Other income - other California additions (excluding form FTB 5870A)', description='Section B, line 8z, Column C: California additions for other income not reported on form FTB 5870A, Part II')
    source = [embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Identify the type of income reported in the space provided. If there is more than one item to report on line 8z, attach a\nstatement that lists each item and enter the total of all individual items in column B or column C as instructed below.')]
    if ftb5870a_part2_a is None and ftb5870a_part2_b is None and ftb3803_add == dollars(0) and (other_additions is None):
        return no_value(evidence=source)
    total = (ftb5870a_part2_a if ftb5870a_part2_a is not None else dollars(0)) + (ftb5870a_part2_b if ftb5870a_part2_b is not None else dollars(0)) + ftb3803_add + (other_additions if other_additions is not None else dollars(0))
    return value(total, evidence=source)

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_97', type='money', mode='calculated', provides='other_income_ca_law_amount')
def other_income_ca_law_amount(context):
    col_a_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_94', type='money')
    col_b_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_95', type='money')
    col_c_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_96', type='money')
    calc_evidence = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    if col_a_raw is None and col_b_raw is None and (col_c_raw is None):
        return no_value(evidence=[calc_evidence])
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_94', type='money', blank='zero')
    col_b = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_95', type='money', blank='zero')
    col_c = field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_96', type='money', blank='zero')
    return value(col_a - col_b + col_c, evidence=[calc_evidence])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_2.field_98', type='money', mode='user_entry')
def other_income_ca_amount(context):
    amount = fact(context, 'other_income_ca_amount', type='money', label='Other income - California amount', description='Section B, line 8z, Column E: other income earned or received while a California resident and from California sources while a nonresident')
    source = [embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'Identify the type of income reported in the space provided. If there is more than one item to report on line 8z, attach a\nstatement that lists each item and enter the total of all individual items in column E.')]
    if amount is None:
        return no_value(evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'Identify the type of income reported in the space provided. If there is more than one item to report on line 8z, attach a\nstatement that lists each item and enter the total of all individual items in column E.')])
    return value(amount, evidence=[embedded('Section B — Additional Income'), embedded('8 Other income:'), embedded('z Other income. List type and amount.'), embedded('CA Amounts'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'Identify the type of income reported in the space provided. If there is more than one item to report on line 8z, attach a\nstatement that lists each item and enter the total of all individual items in column E.')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_99",
    type="money",
    mode="calculated",
    provides="total_other_income_federal_amount",
)
def total_other_income_federal_amount(context):
    f23_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_23", type="money")
    f25_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_25", type="money")
    f29_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_29", type="money")
    f34_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_34", type="money")
    f36_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_36", type="money")
    f40_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_40", type="money")
    f42_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_42", type="money")
    f45_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_45", type="money")
    f48_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_48", type="money")
    f51_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_51", type="money")
    f54_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_54", type="money")
    f58_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_58", type="money")
    f61_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_61", type="money")
    f64_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_64", type="money")
    f66_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_66", type="money")
    f68_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_68", type="money")
    f73_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_73", type="money")
    f76_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_76", type="money")
    f79_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_79", type="money")
    f82_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_82", type="money")
    f85_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_85", type="money")
    f88_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_88", type="money")
    f94_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_94", type="money")
    line_ev_1 = embedded("9 a Total other income. Add line 8a")
    line_ev_2 = embedded("through line 8z . . . . . . . . . . . . . . . . . . . . . 9a")
    col_ev = embedded("Federal Amounts")
    if (
        f23_raw is None
        and f25_raw is None
        and f29_raw is None
        and f34_raw is None
        and f36_raw is None
        and f40_raw is None
        and f42_raw is None
        and f45_raw is None
        and f48_raw is None
        and f51_raw is None
        and f54_raw is None
        and f58_raw is None
        and f61_raw is None
        and f64_raw is None
        and f66_raw is None
        and f68_raw is None
        and f73_raw is None
        and f76_raw is None
        and f79_raw is None
        and f82_raw is None
        and f85_raw is None
        and f88_raw is None
        and f94_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f23 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_23", type="money", blank="zero")
    f25 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_25", type="money", blank="zero")
    f29 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_29", type="money", blank="zero")
    f34 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_34", type="money", blank="zero")
    f36 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_36", type="money", blank="zero")
    f40 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_40", type="money", blank="zero")
    f42 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_42", type="money", blank="zero")
    f45 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_45", type="money", blank="zero")
    f48 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_48", type="money", blank="zero")
    f51 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_51", type="money", blank="zero")
    f54 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_54", type="money", blank="zero")
    f58 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_58", type="money", blank="zero")
    f61 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_61", type="money", blank="zero")
    f64 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_64", type="money", blank="zero")
    f66 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_66", type="money", blank="zero")
    f68 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_68", type="money", blank="zero")
    f73 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_73", type="money", blank="zero")
    f76 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_76", type="money", blank="zero")
    f79 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_79", type="money", blank="zero")
    f82 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_82", type="money", blank="zero")
    f85 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_85", type="money", blank="zero")
    f88 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_88", type="money", blank="zero")
    f94 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_94", type="money", blank="zero")
    total = (
        (-abs(f23))
        + f25
        + f29
        + (-abs(f34))
        + f36
        + f40
        + f42
        + f45
        + f48
        + f51
        + f54
        + f58
        + f61
        + f64
        + f66
        + f68
        + f73
        + f76
        + (-abs(f79))
        + f82
        + f85
        + f88
        + f94
    )
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_100",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_total_other_income_subtractions",
)
def total_other_income_subtractions(context):
    f26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_26", type="money")
    f30_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_30", type="money")
    f41_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_41", type="money")
    f65_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_65", type="money")
    f67_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_67", type="money")
    f69_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_69", type="money")
    f89_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_89", type="money")
    f95_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_95", type="money")
    line_ev_1 = embedded("9 a Total other income. Add line 8a")
    line_ev_2 = embedded("through line 8z . . . . . . . . . . . . . . . . . . . . . 9a")
    col_ev = embedded("Subtractions")
    if (
        f26_raw is None
        and f30_raw is None
        and f41_raw is None
        and f65_raw is None
        and f67_raw is None
        and f69_raw is None
        and f89_raw is None
        and f95_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f26 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_26", type="money", blank="zero")
    f30 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_30", type="money", blank="zero")
    f41 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_41", type="money", blank="zero")
    f65 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_65", type="money", blank="zero")
    f67 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_67", type="money", blank="zero")
    f69 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_69", type="money", blank="zero")
    f89 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_89", type="money", blank="zero")
    f95 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_95", type="money", blank="zero")
    total = f26 + f30 + f41 + f65 + f67 + f69 + f89 + f95
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_101",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_total_other_income_additions",
)
def total_other_income_additions(context):
    f24_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_24", type="money")
    f31_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_31", type="money")
    f35_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_35", type="money")
    f37_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_37", type="money")
    f55_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_55", type="money")
    f70_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_70", type="money")
    f90_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_90", type="money")
    f96_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_96", type="money")
    line_ev_1 = embedded("9 a Total other income. Add line 8a")
    line_ev_2 = embedded("through line 8z . . . . . . . . . . . . . . . . . . . . . 9a")
    col_ev = embedded("Additions")
    if (
        f24_raw is None
        and f31_raw is None
        and f35_raw is None
        and f37_raw is None
        and f55_raw is None
        and f70_raw is None
        and f90_raw is None
        and f96_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f24 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_24", type="money", blank="zero")
    f31 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_31", type="money", blank="zero")
    f35 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_35", type="money", blank="zero")
    f37 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_37", type="money", blank="zero")
    f55 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_55", type="money", blank="zero")
    f70 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_70", type="money", blank="zero")
    f90 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_90", type="money", blank="zero")
    f96 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_96", type="money", blank="zero")
    total = f24 + f31 + f35 + f37 + f55 + f70 + f90 + f96
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_102",
    type="money",
    mode="calculated",
    provides="total_other_income_ca_law_amount",
)
def total_other_income_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_99", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_100", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_101", type="money")
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_99", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_100", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_101", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_2.field_103",
    type="money",
    mode="calculated",
    provides="total_other_income_ca_amount",
)
def total_other_income_ca_amount(context):
    f28_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_28", type="money")
    f33_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_33", type="money")
    f39_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_39", type="money")
    f44_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_44", type="money")
    f47_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_47", type="money")
    f50_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_50", type="money")
    f53_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_53", type="money")
    f57_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_57", type="money")
    f60_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_60", type="money")
    f63_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_63", type="money")
    f72_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_72", type="money")
    f75_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_75", type="money")
    f78_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_78", type="money")
    f81_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_81", type="money")
    f84_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_84", type="money")
    f87_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_87", type="money")
    f92_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_92", type="money")
    f98_raw = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_98", type="money")
    line_ev_1 = embedded("9 a Total other income. Add line 8a")
    line_ev_2 = embedded("through line 8z . . . . . . . . . . . . . . . . . . . . . 9a")
    col_ev = embedded("CA Amounts")
    if (
        f28_raw is None
        and f33_raw is None
        and f39_raw is None
        and f44_raw is None
        and f47_raw is None
        and f50_raw is None
        and f53_raw is None
        and f57_raw is None
        and f60_raw is None
        and f63_raw is None
        and f72_raw is None
        and f75_raw is None
        and f78_raw is None
        and f81_raw is None
        and f84_raw is None
        and f87_raw is None
        and f92_raw is None
        and f98_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f28 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_28", type="money", blank="zero")
    f33 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_33", type="money", blank="zero")
    f39 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_39", type="money", blank="zero")
    f44 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_44", type="money", blank="zero")
    f47 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_47", type="money", blank="zero")
    f50 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_50", type="money", blank="zero")
    f53 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_53", type="money", blank="zero")
    f57 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_57", type="money", blank="zero")
    f60 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_60", type="money", blank="zero")
    f63 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_63", type="money", blank="zero")
    f72 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_72", type="money", blank="zero")
    f75 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_75", type="money", blank="zero")
    f78 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_78", type="money", blank="zero")
    f81 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_81", type="money", blank="zero")
    f84 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_84", type="money", blank="zero")
    f87 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_87", type="money", blank="zero")
    f92 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_92", type="money", blank="zero")
    f98 = field(context, "ca.source_documents.2025_540nr_ca.page_2.field_98", type="money", blank="zero")
    total = (
        f28
        + f33
        + f39
        + f44
        + f47
        + f50
        + f53
        + f57
        + f60
        + f63
        + f72
        + f75
        + f78
        + (-abs(f81))
        + f84
        + f87
        + f92
        + f98
    )
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_1",
    type="money",
    mode="calculated",
    provides="ca540nr_disaster_loss_deduction_subtractions",
)
def disaster_loss_deduction_subtractions_540nr(context):
    dis_codes = ("DIS", "dis", "Dis", "dIs", "diS", "DIs", "DiS", "dIS")
    total = dollars(0)
    row_1_used = semantic_value(context, "prior_year_nol_amount_used_row_1", type="money")
    if row_1_used is not None and row_1_used > dollars(0):
        row_1_type = fact(
            context,
            "prior_year_nol_type_row_1",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 1, form FTB 3805V, Part III, line 2)",
        )
        if row_1_type in dis_codes:
            total = total + row_1_used
    row_2_used = semantic_value(context, "prior_year_nol_amount_used_row_2", type="money")
    if row_2_used is not None and row_2_used > dollars(0):
        row_2_type = fact(
            context,
            "prior_year_nol_type_row_2",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 2, form FTB 3805V, Part III, line 2)",
        )
        if row_2_type in dis_codes:
            total = total + row_2_used
    row_3_used = semantic_value(context, "prior_year_nol_amount_used_row_3", type="money")
    if row_3_used is not None and row_3_used > dollars(0):
        row_3_type = fact(
            context,
            "prior_year_nol_type_row_3",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 3, form FTB 3805V, Part III, line 2)",
        )
        if row_3_type in dis_codes:
            total = total + row_3_used
    row_4_used = semantic_value(context, "prior_year_nol_amount_used_row_4", type="money")
    if row_4_used is not None and row_4_used > dollars(0):
        row_4_type = fact(
            context,
            "prior_year_nol_type_row_4",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 4, form FTB 3805V, Part III, line 2)",
        )
        if row_4_type in dis_codes:
            total = total + row_4_used
    line_ev_1 = embedded("b1 Disaster loss deduction from form")
    line_ev_2 = embedded("FTB 3805V . . . . . . . . . . . . . . . . . . . . . 9b1")
    col_ev = embedded("Subtractions")
    inst_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "If you have a California disaster loss carryover deduction and there is income in the current taxable year, enter the\n"
        "total amount of disaster loss carryover deduction from your 2025 form FTB 3805V, Part III, line 2, column (f), as a\n"
        "positive number in column B.",
    )
    if total > dollars(0):
        return value(total, evidence=[line_ev_1, line_ev_2, col_ev, inst_ev])
    return no_value(evidence=[line_ev_1, line_ev_2, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_2",
    type="money",
    mode="calculated",
    provides="disaster_loss_deduction_ca_law_amount",
)
def disaster_loss_deduction_ca_law_amount(context):
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_1", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "For each line, Section B, line 9b1 through line 9b3, enter the amount from column B in column D as a negative\n"
        "number.",
    )
    if col_b is None:
        return no_value(evidence=[source])
    return value(-abs(col_b), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_3",
    type="money",
    mode="calculated",
    provides="disaster_loss_deduction_ca_amount",
)
def disaster_loss_deduction_ca_amount(context):
    resident_amount = fact(
        context,
        "disaster_loss_deduction_ca_resident_amount",
        type="money",
        label="Disaster loss deduction from form FTB 3805V while a California resident",
        description="Disaster loss carryover deduction from form FTB 3805V attributable to your California resident period (Part-Year Resident Worksheet, Section B, line 9b1, column A; enter as a positive amount)",
    )
    nonresident_amount = fact(
        context,
        "disaster_loss_deduction_ca_nonresident_amount",
        type="money",
        label="Disaster loss deduction from form FTB 3805V from California sources while a nonresident",
        description="Disaster loss carryover deduction from form FTB 3805V attributable to California sources while a nonresident (Part-Year Resident Worksheet, Section B, line 9b1, column B; enter as a positive amount)",
    )
    line_ev_1 = embedded("b1 Disaster loss deduction from form")
    line_ev_2 = embedded("FTB 3805V . . . . . . . . . . . . . . . . . . . . . 9b1")
    col_ev = embedded("CA Amounts")
    ws_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0036",
        "Column C: For each line, combine column A and column B of the worksheet. Transfer the amounts in column C of the\n"
        "worksheet to Schedule CA (540NR), column E, Part II, Section A, line 1a through line 7a, and Section B, line 1\n"
        "through line 10.",
    )
    sign_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "For each line, Section B, line 9b1 through line 9b3, enter the amount from column B in column D as a negative\n"
        "number.",
    )
    if resident_amount is None and nonresident_amount is None:
        col_b_dis = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_1", type="money")
        if col_b_dis is not None and col_b_dis > dollars(0):
            return value(-abs(col_b_dis), evidence=[line_ev_1, line_ev_2, col_ev, ws_ev, sign_ev])
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev, ws_ev, sign_ev])
    res_val = abs(resident_amount) if resident_amount is not None else dollars(0)
    nonres_val = abs(nonresident_amount) if nonresident_amount is not None else dollars(0)
    return value(-(res_val + nonres_val), evidence=[line_ev_1, line_ev_2, col_ev, ws_ev, sign_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_4",
    type="money",
    mode="calculated",
    provides="ca_540nr_nol_deduction_ftb_3805v_subtractions",
)
def nol_deduction_ftb_3805v_subtractions_540nr(context):
    dis_codes = ("DIS", "dis", "Dis", "dIs", "diS", "DIs", "DiS", "dIS")
    total = dollars(0)
    row_1_used = semantic_value(context, "prior_year_nol_amount_used_row_1", type="money")
    if row_1_used is not None and row_1_used > dollars(0):
        row_1_type = fact(
            context,
            "prior_year_nol_type_row_1",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 1, form FTB 3805V, Part III, line 2)",
        )
        if row_1_type not in dis_codes:
            total = total + row_1_used
    row_2_used = semantic_value(context, "prior_year_nol_amount_used_row_2", type="money")
    if row_2_used is not None and row_2_used > dollars(0):
        row_2_type = fact(
            context,
            "prior_year_nol_type_row_2",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 2, form FTB 3805V, Part III, line 2)",
        )
        if row_2_type not in dis_codes:
            total = total + row_2_used
    row_3_used = semantic_value(context, "prior_year_nol_amount_used_row_3", type="money")
    if row_3_used is not None and row_3_used > dollars(0):
        row_3_type = fact(
            context,
            "prior_year_nol_type_row_3",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 3, form FTB 3805V, Part III, line 2)",
        )
        if row_3_type not in dis_codes:
            total = total + row_3_used
    row_4_used = semantic_value(context, "prior_year_nol_amount_used_row_4", type="money")
    if row_4_used is not None and row_4_used > dollars(0):
        row_4_type = fact(
            context,
            "prior_year_nol_type_row_4",
            type="text",
            label="Prior Year NOLs - (c) Type of NOL (Row 4, form FTB 3805V, Part III, line 2)",
        )
        if row_4_type not in dis_codes:
            total = total + row_4_used
    line_ev = embedded("b2 NOL deduction from form FTB 3805V. . 9b2")
    col_ev = embedded("Subtractions")
    inst_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "If\n"
        "you have a California NOL carryover from prior years, enter the total allowable California NOL carryover deduction for\n"
        "the current year from form FTB 3805V, Part III, line 2, column (f), as a positive number in column B.",
    )
    if total > dollars(0):
        return value(total, evidence=[line_ev, col_ev, inst_ev])
    return no_value(evidence=[line_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_5",
    type="money",
    mode="calculated",
    provides="nol_deduction_ftb_3805v_ca_law_amount",
)
def nol_deduction_ftb_3805v_ca_law_amount(context):
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_4", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "For each line, Section B, line 9b1 through line 9b3, enter the amount from column B in column D as a negative\n"
        "number.",
    )
    if col_b is None:
        return no_value(evidence=[source])
    return value(-abs(col_b), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_6",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_nol_deduction_ftb_3805v_ca_amount",
)
def nol_deduction_ftb_3805v_ca_amount(context):
    amount = fact(
        context,
        "nol_deduction_ftb_3805v_ca_amount",
        type="money",
        label="NOL deduction from form FTB 3805V - California amount",
        description="Section B, line 9b2, Column E: California-source portion of the NOL carryover deduction from form FTB 3805V",
    )
    line_ev = embedded("b2 NOL deduction from form FTB 3805V. . 9b2")
    col_ev = embedded("CA Amounts")
    if amount is None:
        col_b_nol = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_4", type="money")
        if col_b_nol is not None and col_b_nol > dollars(0):
            return value(-abs(col_b_nol), evidence=[line_ev, col_ev])
        return no_value(evidence=[line_ev, col_ev])
    return value(-abs(amount), evidence=[line_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_7",
    type="money",
    mode="user_entry",
)
def nol_deduction_other_forms_subtractions(context):
    amount = fact(
        context,
        "nol_deduction_other_forms_subtractions",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 - Subtractions",
        description="Section B, line 9b3, Column B: total NOL figured on form FTB 3805Z, FTB 3807, or FTB 3809, line 3b",
    )
    line_ev_1 = embedded("b3 NOL deduction from form")
    line_ev_2 = embedded("FTB 3805Z, FTB 3807, or FTB 3809 . . 9b3")
    col_ev = embedded("Subtractions")
    inst_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0009",
        "Enter in column B the total NOL \ufb01gured on the following forms:\n\n"
        "\u2022 FTB 3805Z, Enterprise Zone Deduction and Credit Summary, line 3b\n"
        "\u2022 FTB 3807, Local Agency Military Base Recovery Area Deduction and Credit Summary, line 3b\n"
        "\u2022 FTB 3809, Targeted Tax Area Deduction and Credit Summary, line 3b",
    )
    if amount is None:
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev, inst_ev])
    return value(amount, evidence=[line_ev_1, line_ev_2, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_8",
    type="money",
    mode="calculated",
    provides="nol_deduction_other_forms_ca_law_amount",
)
def nol_deduction_other_forms_ca_law_amount(context):
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_7", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "For each line, Section B, line 9b1 through line 9b3, enter the amount from column B in column D as a negative\n"
        "number.",
    )
    if col_b is None:
        return no_value(evidence=[source])
    return value(-abs(col_b), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_9",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_nol_deduction_other_forms_ca_amount",
)
def nol_deduction_other_forms_ca_amount(context):
    amount = fact(
        context,
        "nol_deduction_other_forms_ca_amount",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809 - California amount",
        description="Section B, line 9b3, Column E: California-source NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809",
    )
    line_ev_1 = embedded("b3 NOL deduction from form")
    line_ev_2 = embedded("FTB 3805Z, FTB 3807, or FTB 3809 . . 9b3")
    col_ev = embedded("CA Amounts")
    if amount is None:
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    return value(-abs(amount), evidence=[line_ev_1, line_ev_2, col_ev])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_10', type='money', mode='calculated', provides='total_income_federal_amount')
def line_10_total_income_federal_amount(context):
    e1 = embedded('10 Total. Add Section A, line 1z through line 7a,')
    e2 = embedded('Federal Amounts')
    e3 = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0006', 'Combine the amounts in Section A, line 1z through line 7a, and Section B, line 1 through line 7, and line 9a, as\napplicable. Enter the total on line 10.')
    raws = [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_75', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_81', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_87', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_93', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_99', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_107', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_114', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_1', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_6', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_11', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_16', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_99', type='money')]
    present = False
    for r in [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_75', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_81', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_87', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_93', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_99', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_107', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_114', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_1', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_6', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_11', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_16', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_99', type='money')]:
        if r is not None:
            present = True
    if not present:
        return no_value(evidence=[e1, e2, e3])
    total = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_75', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_81', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_87', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_93', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_99', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_107', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_114', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_1', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_6', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_11', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_16', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_99', type='money', blank='zero')])
    return value(total, evidence=[e1, e2, e3])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_11', type='money', mode='calculated', provides='schedule_ca_540nr_total_income_subtractions')
def line_10_total_income_subtractions(context):
    e1 = embedded('10 Total. Add Section A, line 1z through line 7a,')
    e2 = embedded('Subtractions')
    e3 = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Add Section A, line 1z through line 7a, and Section B, line 1 through line 7, line 9a and line 9b1 through line 9b3 in\ncolumn B.')
    raws = [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_76', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_82', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_88', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_94', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_100', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_108', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_2', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_7', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_12', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_17', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_100', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_1', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_4', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_7', type='money')]
    present = False
    for r in [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_76', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_82', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_88', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_94', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_100', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_108', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_2', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_7', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_12', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_17', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_100', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_1', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_4', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_7', type='money')]:
        if r is not None:
            present = True
    if not present:
        return no_value(evidence=[e1, e2, e3])
    total = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_76', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_82', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_88', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_94', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_100', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_108', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_2', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_7', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_12', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_17', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_100', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_1', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_4', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_7', type='money', blank='zero')])
    return value(total, evidence=[e1, e2, e3])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_12', type='money', mode='calculated', provides='schedule_ca_540nr_total_income_additions')
def line_10_total_income_additions(context):
    e1 = embedded('10 Total. Add Section A, line 1z through line 7a,')
    e2 = embedded('Additions')
    e3 = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0009', 'Add Section A, line 1z through line 7a, and Section B, line 1 through line 7, and line 9a in column C.')
    raws = [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_77', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_83', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_89', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_95', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_101', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_109', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_115', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_3', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_8', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_13', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_18', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_101', type='money')]
    present = False
    for r in [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_77', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_83', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_89', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_95', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_101', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_109', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_115', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_3', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_8', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_13', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_18', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_101', type='money')]:
        if r is not None:
            present = True
    if not present:
        return no_value(evidence=[e1, e2, e3])
    total = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_77', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_83', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_89', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_95', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_101', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_109', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_115', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_3', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_8', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_13', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_18', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_101', type='money', blank='zero')])
    return value(total, evidence=[e1, e2, e3])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_13', type='money', mode='calculated', provides='total_income_ca_law_amount')
def line_10_total_income_ca_law_amount(context):
    e1 = embedded('10 Total. Add Section A, line 1z through line 7a,')
    e2 = embedded('in each column.')
    e3 = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    raws = [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_78', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_84', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_90', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_96', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_102', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_110', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_116', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_4', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_9', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_14', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_19', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_102', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_2', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_5', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_8', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money')]
    present = False
    for r in [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_78', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_84', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_90', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_96', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_102', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_110', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_116', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_4', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_9', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_14', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_19', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_102', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_2', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_5', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_8', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money')]:
        if r is not None:
            present = True
    if not present:
        return no_value(evidence=[e1, e2, e3])
    added = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_78', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_84', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_90', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_96', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_102', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_110', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_116', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_4', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_9', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_14', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_19', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_102', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_2', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_5', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_8', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_105', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_112', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_21', type='money', blank='zero')])
    subtracted = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_106', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_113', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_22', type='money', blank='zero')])
    return value(added - subtracted, evidence=[e1, e2, e3])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_14', type='money', mode='calculated', provides='total_income_ca_amount')
def line_10_total_income_ca_amount(context):
    e1 = embedded('10 Total. Add Section A, line 1z through line 7a,')
    e2 = embedded('CA Amounts')
    e3 = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0016', 'Add Section A, line 1z through line 7a, and Section B, line 1 through line 7, line 9a, and line 9b1 through line 9b3, in\ncolumn E. Enter the result on this line.')
    raws = [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_79', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_85', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_91', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_97', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_103', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_111', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_117', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_5', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_10', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_15', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_20', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_103', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_3', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_6', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_9', type='money')]
    present = False
    for r in [field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_79', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_85', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_91', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_97', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_103', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_111', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_117', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_5', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_10', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_15', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_20', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_103', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_3', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_6', type='money'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_9', type='money')]:
        if r is not None:
            present = True
    if not present:
        return no_value(evidence=[e1, e2, e3])
    total = sum([field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_79', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_85', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_91', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_97', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_103', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_111', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_1.field_117', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_5', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_10', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_15', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_20', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_2.field_103', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_3', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_6', type='money', blank='zero'), field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_9', type='money', blank='zero')])
    return value(total, evidence=[e1, e2, e3])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_15",
    type="money",
    mode="user_entry",
)
def educator_expenses_federal_amount_line_11(context):
    amount = fact(
        context,
        "educator_expenses_federal_amount",
        type="money",
        label="Educator expenses - federal amount",
        description="Section C line 11, Column A: educator expenses deducted on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("11 Educator expenses . . . . . . . . . . . . . . . . . . . 11"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("11 Educator expenses . . . . . . . . . . . . . . . . . . . 11"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_16",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_educator_expenses_subtractions",
)
def educator_expenses_subtractions_line_11(context):
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_15", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        "• Line 11 Educator Expenses – California law does not conform to federal law regarding educator expenses.\nEnter the amount from line 11, column A on line 11, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Subtractions")])
    return value(col_a, evidence=[source, embedded("Subtractions")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_17",
    type="money",
    mode="user_entry",
)
def business_expenses_reservists_artists_officials_federal_amount(context):
    amount = fact(
        context,
        "business_expenses_reservists_artists_officials_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 12 Certain business expenses of reservists, performing artists, and fee-basis government officials - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded(
                    "12 Certain business expenses of reservists,\n"
                    "performing artists, and fee-basis\n"
                    "government officials . . . . . . . . . . . . . . . . . . 12"
                ),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded(
                "12 Certain business expenses of reservists,\n"
                "performing artists, and fee-basis\n"
                "government officials . . . . . . . . . . . . . . . . . . 12"
            ),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_18",
    type="money",
    mode="user_entry",
)
def business_expenses_reservists_artists_officials_subtractions(context):
    amount = fact(
        context,
        "business_expenses_reservists_artists_officials_subtractions",
        type="money",
        label="Section C — Adjustments to Income 12 Certain business expenses of reservists, performing artists, and fee-basis government officials - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded(
                    "12 Certain business expenses of reservists,\n"
                    "performing artists, and fee-basis\n"
                    "government officials . . . . . . . . . . . . . . . . . . 12"
                ),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded(
                "12 Certain business expenses of reservists,\n"
                "performing artists, and fee-basis\n"
                "government officials . . . . . . . . . . . . . . . . . . 12"
            ),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_19",
    type="money",
    mode="user_entry",
)
def business_expenses_reservists_artists_officials_additions(context):
    amount = fact(
        context,
        "business_expenses_reservists_artists_officials_additions",
        type="money",
        label="Section C — Adjustments to Income 12 Certain business expenses of reservists, performing artists, and fee-basis government officials - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded(
                    "12 Certain business expenses of reservists,\n"
                    "performing artists, and fee-basis\n"
                    "government officials . . . . . . . . . . . . . . . . . . 12"
                ),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded(
                "12 Certain business expenses of reservists,\n"
                "performing artists, and fee-basis\n"
                "government officials . . . . . . . . . . . . . . . . . . 12"
            ),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_20",
    type="money",
    mode="calculated",
    provides="business_expenses_reservists_artists_officials_ca_law_amount",
)
def business_expenses_reservists_artists_officials_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_17", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_18", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_19", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_17",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_18",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_19",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_21",
    type="money",
    mode="user_entry",
)
def business_expenses_reservists_artists_officials_ca_amount(context):
    amount = fact(
        context,
        "business_expenses_reservists_artists_officials_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 12 Certain business expenses of reservists, performing artists, and fee-basis government officials - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded(
                    "12 Certain business expenses of reservists,\n"
                    "performing artists, and fee-basis\n"
                    "government officials . . . . . . . . . . . . . . . . . . 12"
                ),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded(
                "12 Certain business expenses of reservists,\n"
                "performing artists, and fee-basis\n"
                "government officials . . . . . . . . . . . . . . . . . . 12"
            ),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_22",
    type="money",
    mode="user_entry",
)
def hsa_deduction_federal_amount_line_13(context):
    amount = fact(
        context,
        "hsa_deduction_federal_amount",
        type="money",
        label="Health savings account deduction - federal amount",
        description="Section C line 13, Column A: health savings account deduction claimed on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("13 Health savings account deduction. . . . . . . . 13"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("13 Health savings account deduction. . . . . . . . 13"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_23",
    type="money",
    mode="calculated",
    provides="hsa_deduction_subtractions",
)
def hsa_deduction_subtractions_line_13(context):
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_22", type="money")
    source = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        "• Line 13 Health Savings Account Deduction – Federal law allows a deduction for contributions to an HSA\naccount. California law does not conform. Enter the amount from line 13, column A, on line 13, column B.",
    )
    if col_a is None:
        return no_value(evidence=[source, embedded("Health savings account deduction")])
    return value(col_a, evidence=[source, embedded("Health savings account deduction")])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_24",
    type="money",
    mode="user_entry",
)
def moving_expenses_federal_amount_line_14(context):
    e1 = embedded("Section C — Adjustments to Income")
    e2 = embedded("14 Moving expenses. Attach form FTB 3913.")
    e3 = embedded("See instructions . . . . . . . . . . . . . . . . . . . . . 14")
    e4 = embedded("Federal Amounts")
    amount = fact(
        context,
        "moving_expenses_federal_amount",
        type="money",
        label="Moving expenses - federal amount",
        description="Section C, line 14, Column A: moving expenses deducted on your federal return",
    )
    if amount is None:
        return no_value(evidence=[e1, e2, e3, e4])
    return value(amount, evidence=[e1, e2, e3, e4])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_25",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_moving_expenses_additions",
)
def moving_expenses_additions_line_14(context):
    e1 = embedded("14 Moving expenses. Attach form FTB 3913.")
    e2 = embedded("Additions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        "• Line 14 Moving Expenses – California law does not conform to federal law regarding the suspension of the\n"
        "deduction for moving expenses, except for members of the Armed Forces on active duty.",
    )
    e4 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        "If you are a non-military taxpayer and checked the \"Yes\" box on line 5 of form FTB 3913, enter the amount from\n"
        "form FTB 3913, line 5 on Schedule CA (540NR), Part II, line 14, column C.",
    )
    deduction = semantic_value(context, "moving_expense.deduction", type="money")
    if deduction is None:
        return no_value(evidence=[e1, e2, e4])
    is_military = choice(
        context,
        "taxpayer.is_military_member",
        label="Are you a military member?",
        options={"yes": "Yes", "no": "No"},
    )
    if is_military == "yes":
        return no_value(evidence=[e1, e2, e3, e4])
    return value(deduction, evidence=[e1, e2, e3, e4])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_26",
    type="money",
    mode="calculated",
    provides="moving_expenses_ca_law_amount",
)
def moving_expenses_ca_law_amount_line_14(context):
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_24", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_25", type="money"
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_24",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_25",
        type="money",
        blank="zero",
    )
    return value(col_a + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_27",
    type="money",
    mode="user_entry",
)
def moving_expenses_ca_amount_line_14(context):
    e1 = embedded("Section C — Adjustments to Income")
    e2 = embedded("14 Moving expenses. Attach form FTB 3913.")
    e3 = embedded("See instructions . . . . . . . . . . . . . . . . . . . . . 14")
    e4 = embedded("CA Amounts")
    e5 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0017",
        "• Into California in connection with your new job, enter the amount from line 14, column D, on line 14, column E.\n"
        "• Out of California in connection with your new job, enter -0- on line 14, column E.",
    )
    amount = fact(
        context,
        "moving_expenses_ca_amount",
        type="money",
        label="Moving expenses - California amount",
        description="Section C, line 14, Column E: California moving expenses adjustment (line 14, column D if moved into California; $0 or prorated by California-source compensation ratio if moved out of California)",
    )
    if amount is None:
        return no_value(evidence=[e1, e2, e3, e4, e5])
    return value(amount, evidence=[e1, e2, e3, e4, e5])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_28",
    type="money",
    mode="user_entry",
)
def deductible_part_of_self_employment_tax_federal_amount(context):
    amount = fact(
        context,
        "deductible_part_of_self_employment_tax_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 15 Deductible part of self-employment tax. See instructions - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("15 Deductible part of self-employment tax."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("15 Deductible part of self-employment tax."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_29",
    type="money",
    mode="user_entry",
)
def deductible_part_of_self_employment_tax_subtractions(context):
    amount = fact(
        context,
        "deductible_part_of_self_employment_tax_subtractions",
        type="money",
        label="Section C — Adjustments to Income 15 Deductible part of self-employment tax. See instructions - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("15 Deductible part of self-employment tax."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("15 Deductible part of self-employment tax."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_30",
    type="money",
    mode="calculated",
    provides="deductible_part_of_self_employment_tax_ca_law_amount",
)
def deductible_part_of_self_employment_tax_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_28", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_29", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_28",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_29",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_31",
    type="money",
    mode="user_entry",
)
def deductible_part_of_self_employment_tax_ca_amount(context):
    amount = fact(
        context,
        "deductible_part_of_self_employment_tax_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 15 Deductible part of self-employment tax. See instructions - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("15 Deductible part of self-employment tax."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("15 Deductible part of self-employment tax."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 15"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_32",
    type="money",
    mode="user_entry",
)
def self_employed_sep_simple_qualified_plans_federal_amount(context):
    amount = fact(
        context,
        "self_employed_sep_simple_qualified_plans_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 16 Self-employed SEP, SIMPLE, and qualified plans. - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16 Self-employed SEP, SIMPLE, and"),
                embedded("qualified plans. . . . . . . . . . . . . . . . . . . . . . . 16"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16 Self-employed SEP, SIMPLE, and"),
            embedded("qualified plans. . . . . . . . . . . . . . . . . . . . . . . 16"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_33",
    type="money",
    mode="calculated",
    provides="self_employed_sep_simple_qualified_plans_ca_law_amount",
)
def self_employed_sep_simple_qualified_plans_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_32", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_34",
    type="money",
    mode="user_entry",
)
def self_employed_sep_simple_qualified_plans_ca_amount(context):
    amount = fact(
        context,
        "self_employed_sep_simple_qualified_plans_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 16 Self-employed SEP, SIMPLE, and qualified plans. - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16 Self-employed SEP, SIMPLE, and"),
                embedded("qualified plans. . . . . . . . . . . . . . . . . . . . . . . 16"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16 Self-employed SEP, SIMPLE, and"),
            embedded("qualified plans. . . . . . . . . . . . . . . . . . . . . . . 16"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_35",
    type="money",
    mode="user_entry",
)
def self_employed_health_insurance_deduction_federal_amount(context):
    amount = fact(
        context,
        "self_employed_health_insurance_deduction_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 17 Self-employed health insurance deduction. See instructions - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("17 Self-employed health insurance deduction."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("17 Self-employed health insurance deduction."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_36",
    type="money",
    mode="user_entry",
)
def self_employed_health_insurance_deduction_subtractions(context):
    amount = fact(
        context,
        "self_employed_health_insurance_deduction_subtractions",
        type="money",
        label="Section C — Adjustments to Income 17 Self-employed health insurance deduction. See instructions - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("17 Self-employed health insurance deduction."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("17 Self-employed health insurance deduction."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_37",
    type="money",
    mode="calculated",
    provides="self_employed_health_insurance_deduction_ca_law_amount",
)
def self_employed_health_insurance_deduction_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_35", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_36", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_35",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_36",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_38",
    type="money",
    mode="user_entry",
)
def self_employed_health_insurance_deduction_ca_amount(context):
    amount = fact(
        context,
        "self_employed_health_insurance_deduction_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 17 Self-employed health insurance deduction. See instructions - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("17 Self-employed health insurance deduction."),
                embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("17 Self-employed health insurance deduction."),
            embedded("See instructions.. . . . . . . . . . . . . . . . . . . . . 17"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_39",
    type="money",
    mode="user_entry",
)
def penalty_on_early_withdrawal_of_savings_federal_amount(context):
    amount = fact(
        context,
        "penalty_on_early_withdrawal_of_savings_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 18 Penalty on early withdrawal of savings - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("18 Penalty on early withdrawal of savings . . . . 18"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("18 Penalty on early withdrawal of savings . . . . 18"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_40",
    type="money",
    mode="calculated",
    provides="penalty_on_early_withdrawal_of_savings_ca_law_amount",
)
def penalty_on_early_withdrawal_of_savings_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_39", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_41",
    type="money",
    mode="user_entry",
)
def penalty_on_early_withdrawal_of_savings_ca_amount(context):
    amount = fact(
        context,
        "penalty_on_early_withdrawal_of_savings_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 18 Penalty on early withdrawal of savings - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("18 Penalty on early withdrawal of savings . . . . 18"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("18 Penalty on early withdrawal of savings . . . . 18"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_42",
    type="money",
    mode="user_entry",
)
def alimony_paid_federal_amount(context):
    amount = fact(
        context,
        "alimony_paid_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 19 a Alimony paid. 19a - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid."),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("19 a Alimony paid."),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_43",
    type="money",
    mode="user_entry",
)
def alimony_paid_additions(context):
    amount = fact(
        context,
        "alimony_paid_additions",
        type="money",
        label="Section C — Adjustments to Income 19 a Alimony paid. 19a - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid."),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("19 a Alimony paid."),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_44",
    type="money",
    mode="calculated",
    provides="alimony_paid_ca_law_amount",
)
def alimony_paid_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_42", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_43", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_42",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_43",
        type="money",
        blank="zero",
    )
    return value(col_a + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_45",
    type="money",
    mode="user_entry",
)
def alimony_paid_ca_amount(context):
    amount = fact(
        context,
        "alimony_paid_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 19 a Alimony paid. 19a - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid."),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("19 a Alimony paid."),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_46",
    type="text",
    mode="user_entry",
)
def alimony_recipient_ssn_part_1(context):
    ssn_part_1 = fact(
        context,
        "alimony_recipient_ssn.part_1",
        type="text",
        label="Section C — Adjustments to Income 19 b Enter recipient’s: SSN (first 3 digits)",
    )
    if ssn_part_1 is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid. b Enter recipient’s:"),
                embedded("SSN"),
            ]
        )
    return value(
        ssn_part_1,
        evidence=[
            embedded("19 a Alimony paid. b Enter recipient’s:"),
            embedded("SSN"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_47",
    type="text",
    mode="user_entry",
)
def alimony_recipient_ssn_part_2(context):
    ssn_part_2 = fact(
        context,
        "alimony_recipient_ssn.part_2",
        type="text",
        label="Section C — Adjustments to Income 19 b Enter recipient’s: SSN (middle 2 digits)",
    )
    if ssn_part_2 is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid. b Enter recipient’s:"),
                embedded("SSN"),
            ]
        )
    return value(
        ssn_part_2,
        evidence=[
            embedded("19 a Alimony paid. b Enter recipient’s:"),
            embedded("SSN"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_48",
    type="text",
    mode="user_entry",
)
def alimony_recipient_ssn_part_3(context):
    ssn_part_3 = fact(
        context,
        "alimony_recipient_ssn.part_3",
        type="text",
        label="Section C — Adjustments to Income 19 b Enter recipient’s: SSN (last 4 digits)",
    )
    if ssn_part_3 is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid. b Enter recipient’s:"),
                embedded("SSN"),
            ]
        )
    return value(
        ssn_part_3,
        evidence=[
            embedded("19 a Alimony paid. b Enter recipient’s:"),
            embedded("SSN"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_49",
    type="text",
    mode="user_entry",
)
def alimony_recipient_last_name(context):
    last_name = fact(
        context,
        "alimony_recipient_last_name",
        type="text",
        label="Section C — Adjustments to Income 19 b Enter recipient’s: Last name",
    )
    if last_name is None:
        return no_value(
            evidence=[
                embedded("19 a Alimony paid. b Enter recipient’s:"),
                embedded("Last name"),
            ]
        )
    return value(
        last_name,
        evidence=[
            embedded("19 a Alimony paid. b Enter recipient’s:"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_50",
    type="date",
    mode="user_entry",
)
def alimony_paid_divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "alimony_paid_divorce_or_separation_agreement_date",
        type="date",
        label="Section C — Adjustments to Income 19 c Date of original divorce or separation agreement. See instr.",
    )
    if agreement_date is None:
        return no_value(
            evidence=[
                embedded("c Date of original divorce or separation agreement."),
                embedded("See instr."),
            ]
        )
    return value(
        agreement_date,
        evidence=[
            embedded("c Date of original divorce or separation agreement."),
            embedded("See instr."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_51",
    type="money",
    mode="user_entry",
)
def ira_deduction_federal_amount(context):
    amount = fact(
        context,
        "ira_deduction_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 20 IRA deduction - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("20 IRA deduction"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_52",
    type="money",
    mode="user_entry",
)
def ira_deduction_subtractions(context):
    amount = fact(
        context,
        "ira_deduction_subtractions",
        type="money",
        label="Section C — Adjustments to Income 20 IRA deduction - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("20 IRA deduction"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_53",
    type="money",
    mode="user_entry",
)
def ira_deduction_additions(context):
    amount = fact(
        context,
        "ira_deduction_additions",
        type="money",
        label="Section C — Adjustments to Income 20 IRA deduction - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("20 IRA deduction"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_54",
    type="money",
    mode="calculated",
    provides="ira_deduction_ca_law_amount",
)
def ira_deduction_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_51", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_52", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_53", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_51",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_52",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_53",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_55",
    type="money",
    mode="user_entry",
)
def ira_deduction_ca_amount(context):
    amount = fact(
        context,
        "ira_deduction_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 20 IRA deduction - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("20 IRA deduction"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("20 IRA deduction"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_56",
    type="money",
    mode="user_entry",
)
def student_loan_interest_deduction_federal_amount(context):
    amount = fact(
        context,
        "student_loan_interest_deduction_federal_amount",
        type="money",
        label="Student loan interest deduction - federal amount",
        description="Section C, line 21, Column A: student loan interest deduction from your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("21 Student loan interest deduction . . . . . . . . . 21"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("21 Student loan interest deduction . . . . . . . . . 21"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_57",
    type="money",
    mode="calculated",
    provides="student_loan_interest_deduction_additions_amount",
)
def student_loan_interest_deduction_additions_amount(context):
    line_21_instr = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0010",
        "• Line 21 Student Loan Interest Deduction – California law conforms to federal law regarding student loan\n"
        "interest deduction except for non-California domiciled military taxpayers. Military taxpayers, use the Student Loan\n"
        "Interest Deduction Worksheet to compute the amount to enter on line 21. For more information, get FTB Pub.\n"
        "1032.",
    )
    ws_line_1 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "1. Enter the total amount from Schedule CA (540NR), line 21, column A. If the amount on line 1 is zero, STOP.\n"
        "You are not allowed a deduction for California.",
    )
    ws_line_2 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "2. Enter the total interest you paid in 2025 on qualiﬁed student loans but not more than $2,500 here.",
    )
    ws_line_3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "3. Add federal Schedule 1 (Form 1040), line 21 (student loan interest deduction) to federal Form 1040 or 1040-\n"
        "SR, line 11b (AGI). Enter the result here.",
    )
    ws_line_4 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "4. Enter the total military income included in federal AGI (get FTB Pub. 1032).",
    )
    ws_line_5 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "5. Subtract line 4 from line 3.",
    )
    ws_line_6 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "6. Enter the amount shown below for your ﬁling status.\n"
        "○ Single, head of household, or qualifying surviving spouse/RDP – $85,000\n"
        "○ Married/RDP ﬁling jointly – $170,000",
    )
    ws_line_7 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "7. Is the amount on line 5 more than the amount on line 6?\n"
        "○ No. Skip line 7 and line 8, enter -0- on line 9, and go to line 10.\n"
        "○ Yes. Subtract line 6 from line 5.",
    )
    ws_line_8 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "8. Divide line 7 by $15,000 ($30,000 if married/RDP ﬁling jointly). Enter the result as a decimal (rounded to at\n"
        "least three places). If the result is 1.000 or more, enter 1.000.",
    )
    ws_line_9 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "9. Multiply line 2 by line 8.",
    )
    ws_line_10 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "10. Student loan interest deduction. Subtract line 9 from line 2. Enter the result here and on Schedule CA\n"
        "(540NR), line 21, column D.",
    )
    ws_line_11 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "11. Student loan interest adjustment. If line 1 is less than line 10, enter the diﬀerence here and on Schedule\n"
        "CA (540NR), line 21, column C.",
    )

    taxpayer_domicile = field(
        context, "ca.source_documents.2025_540nr_ca.page_1.field_9", type="text"
    )
    spouse_domicile = field(
        context, "ca.source_documents.2025_540nr_ca.page_1.field_10", type="text"
    )
    taxpayer_military_stationed = field(
        context, "ca.source_documents.2025_540nr_ca.page_1.field_11", type="text"
    )
    spouse_military_stationed = field(
        context, "ca.source_documents.2025_540nr_ca.page_1.field_12", type="text"
    )
    taxpayer_non_ca_military = (
        taxpayer_military_stationed is not None
        and taxpayer_military_stationed != ""
        and taxpayer_domicile not in ("CA", "ca")
    )
    spouse_non_ca_military = (
        spouse_military_stationed is not None
        and spouse_military_stationed != ""
        and spouse_domicile not in ("CA", "ca")
    )
    if not (taxpayer_non_ca_military or spouse_non_ca_military):
        return no_value(evidence=[line_21_instr])

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None or filing_status == "married_filing_separately":
        return no_value(evidence=[line_21_instr, ws_line_6])

    line_1 = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_56", type="money"
    )
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[line_21_instr, ws_line_1])

    interest_paid = fact(
        context,
        "qualified_student_loan_interest_paid",
        type="money",
        label="Total interest paid in 2025 on qualified student loans",
    )
    if interest_paid is None or interest_paid <= dollars(0):
        return no_value(evidence=[line_21_instr, ws_line_2])
    line_2 = min(interest_paid, dollars(2500))

    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI)",
        description="Federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b",
    )
    if federal_agi is None:
        federal_agi = field(
            context, "ca.source_documents.2025_540nr_ca.page_4.field_24", type="money"
        )
    if federal_agi is None:
        return no_value(evidence=[line_21_instr, ws_line_3])
    line_3 = line_1 + federal_agi

    military_income = fact(
        context,
        "military_pay_included_in_federal_agi",
        type="money",
        label="Military pay included in federal AGI",
        description="Total military income included in federal AGI (see FTB Pub. 1032)",
    )
    if military_income is None:
        return no_value(evidence=[line_21_instr, ws_line_4])
    line_4 = military_income
    line_5 = line_3 - line_4

    if filing_status == "married_filing_jointly":
        line_6 = dollars(170000)
        phaseout_range = dollars(30000)
    else:
        line_6 = dollars(85000)
        phaseout_range = dollars(15000)

    if line_5 > line_6:
        line_7 = line_5 - line_6
        line_8 = min(round_rate(line_7 / phaseout_range, 3), 1)
        line_9 = round_dollars(line_2 * line_8)
    else:
        line_9 = dollars(0)

    line_10 = line_2 - line_9
    if line_1 < line_10:
        return value(
            line_10 - line_1,
            evidence=[
                embedded("21 Student loan interest deduction . . . . . . . . . 21"),
                embedded("Additions"),
                line_21_instr,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
                ws_line_8,
                ws_line_9,
                ws_line_10,
                ws_line_11,
            ],
        )
    return no_value(
        evidence=[
            line_21_instr,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
            ws_line_6,
            ws_line_7,
            ws_line_8,
            ws_line_9,
            ws_line_10,
            ws_line_11,
        ]
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_58",
    type="money",
    mode="calculated",
    provides="student_loan_interest_deduction_ca_law_amount",
)
def student_loan_interest_deduction_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_56", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_57", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    ws_line_10 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0011",
        "10. Student loan interest deduction. Subtract line 9 from line 2. Enter the result here and on Schedule CA\n"
        "(540NR), line 21, column D.",
    )
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_56",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_57",
        type="money",
        blank="zero",
    )
    if col_c_raw is not None:
        return value(
            col_a + col_c,
            evidence=[
                embedded("21 Student loan interest deduction . . . . . . . . . 21"),
                embedded("Total Amounts"),
                embedded("Using CA Law"),
                calc_evidence,
                ws_line_10,
            ],
        )
    return value(
        col_a + col_c,
        evidence=[
            embedded("21 Student loan interest deduction . . . . . . . . . 21"),
            embedded("Total Amounts"),
            embedded("Using CA Law"),
            calc_evidence,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_59",
    type="money",
    mode="user_entry",
)
def student_loan_interest_deduction_ca_amount(context):
    amount = fact(
        context,
        "student_loan_interest_deduction_ca_amount",
        type="money",
        label="Student loan interest deduction - California amount",
        description="Section C, line 21, Column E: California student loan interest deduction",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("21 Student loan interest deduction . . . . . . . . . 21"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("21 Student loan interest deduction . . . . . . . . . 21"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_60",
    type="text",
    mode="informational",
)
def reserved_for_future_use_line_22(context):
    return None


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_61",
    type="money",
    mode="user_entry",
)
def archer_msa_deduction_federal_amount(context):
    amount = fact(
        context,
        "archer_msa_deduction_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 23 Archer MSA deduction - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("23 Archer MSA deduction . . . . . . . . . . . . . . . . 23"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("23 Archer MSA deduction . . . . . . . . . . . . . . . . 23"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_62",
    type="money",
    mode="calculated",
    provides="archer_msa_deduction_ca_law_amount",
)
def archer_msa_deduction_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_61", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_63",
    type="money",
    mode="user_entry",
)
def archer_msa_deduction_ca_amount(context):
    amount = fact(
        context,
        "archer_msa_deduction_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 23 Archer MSA deduction - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("23 Archer MSA deduction . . . . . . . . . . . . . . . . 23"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("23 Archer MSA deduction . . . . . . . . . . . . . . . . 23"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_64",
    type="money",
    mode="user_entry",
)
def jury_duty_pay_adjustment_federal_amount(context):
    amount = fact(
        context,
        "jury_duty_pay_adjustment_federal_amount",
        type="money",
        label="Jury duty pay adjustment - federal amount",
        description="Section C, line 24a, Column A: jury duty pay adjustment reported on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("a Jury duty pay . . . . . . . . . . . . . . . . . . . . 24a"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("a Jury duty pay . . . . . . . . . . . . . . . . . . . . 24a"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_65",
    type="money",
    mode="calculated",
    provides="jury_duty_pay_adjustment_ca_law_amount",
)
def jury_duty_pay_adjustment_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_64", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_66",
    type="money",
    mode="user_entry",
)
def jury_duty_pay_adjustment_ca_amount(context):
    amount = fact(
        context,
        "jury_duty_pay_adjustment_ca_amount",
        type="money",
        label="Jury duty pay adjustment - California amount",
        description="Section C, line 24a, Column E: California amount of jury duty pay adjustment",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("a Jury duty pay . . . . . . . . . . . . . . . . . . . . 24a"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("a Jury duty pay . . . . . . . . . . . . . . . . . . . . 24a"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_67",
    type="money",
    mode="user_entry",
)
def personal_property_rental_expenses_federal_amount(context):
    amount = fact(
        context,
        "personal_property_rental_expenses_federal_amount",
        type="money",
        label="Personal property rental expenses - federal amount",
        description="Section C, line 24b, Column A: deductible expenses related to line 8l income from the rental of personal property engaged in for profit",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("b Deductible expenses related to income"),
                embedded("reported on line 8l from the rental of"),
                embedded("personal property engaged in for"),
                embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("b Deductible expenses related to income"),
            embedded("reported on line 8l from the rental of"),
            embedded("personal property engaged in for"),
            embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_68",
    type="money",
    mode="user_entry",
)
def personal_property_rental_expenses_subtractions(context):
    amount = fact(
        context,
        "personal_property_rental_expenses_subtractions",
        type="money",
        label="Personal property rental expenses - California subtractions",
        description="Section C, line 24b, Column B: California subtractions for deductible expenses related to line 8l personal property rental income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("b Deductible expenses related to income"),
                embedded("reported on line 8l from the rental of"),
                embedded("personal property engaged in for"),
                embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("b Deductible expenses related to income"),
            embedded("reported on line 8l from the rental of"),
            embedded("personal property engaged in for"),
            embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_69",
    type="money",
    mode="user_entry",
)
def personal_property_rental_expenses_additions(context):
    amount = fact(
        context,
        "personal_property_rental_expenses_additions",
        type="money",
        label="Personal property rental expenses - California additions",
        description="Section C, line 24b, Column C: California additions for deductible expenses related to line 8l personal property rental income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("b Deductible expenses related to income"),
                embedded("reported on line 8l from the rental of"),
                embedded("personal property engaged in for"),
                embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("b Deductible expenses related to income"),
            embedded("reported on line 8l from the rental of"),
            embedded("personal property engaged in for"),
            embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_70",
    type="money",
    mode="calculated",
    provides="personal_property_rental_expenses_ca_law_amount",
)
def personal_property_rental_expenses_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_67", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_68", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_69", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_67",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_68",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_69",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_71",
    type="money",
    mode="user_entry",
)
def personal_property_rental_expenses_ca_amount(context):
    amount = fact(
        context,
        "personal_property_rental_expenses_ca_amount",
        type="money",
        label="Personal property rental expenses - California amount",
        description="Section C, line 24b, Column E: California amount of deductible expenses related to line 8l personal property rental income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("b Deductible expenses related to income"),
                embedded("reported on line 8l from the rental of"),
                embedded("personal property engaged in for"),
                embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("b Deductible expenses related to income"),
            embedded("reported on line 8l from the rental of"),
            embedded("personal property engaged in for"),
            embedded("profit. . . . . . . . . . . . . . . . . . . . . . . . . . . 24b"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_72",
    type="money",
    mode="user_entry",
)
def nontaxable_olympic_paralympic_medals_usoc_prize_money_federal_amount(context):
    amount = fact(
        context,
        "nontaxable_olympic_paralympic_medals_usoc_prize_money_federal_amount",
        type="money",
        label="Nontaxable Olympic/Paralympic medals and USOC prize money - federal amount",
        description="Section C, line 24c, Column A: nontaxable amount of the value of Olympic and Paralympic medals and USOC prize money reported on line 8m",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("c Nontaxable amount of the value of"),
                embedded("Olympic and Paralympic medals and"),
                embedded("USOC prize money reported on line 8m 24c"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("c Nontaxable amount of the value of"),
            embedded("Olympic and Paralympic medals and"),
            embedded("USOC prize money reported on line 8m 24c"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_73",
    type="text",
    mode="informational",
)
def nontaxable_olympic_paralympic_medals_usoc_prize_money_subtractions_blank(context):
    return None


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_74",
    type="money",
    mode="user_entry",
)
def reforestation_amortization_and_expenses_federal_amount(context):
    amount = fact(
        context,
        "reforestation_amortization_and_expenses_federal_amount",
        type="money",
        label="Reforestation amortization and expenses - federal amount",
        description="Section C, line 24d, Column A: reforestation amortization and expenses deducted on your federal return",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("24 Other adjustments:"),
                embedded("d Reforestation amortization and"),
                embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("24 Other adjustments:"),
            embedded("d Reforestation amortization and"),
            embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_75",
    type="money",
    mode="user_entry",
)
def reforestation_amortization_and_expenses_subtractions(context):
    amount = fact(
        context,
        "reforestation_amortization_and_expenses_subtractions",
        type="money",
        label="Reforestation amortization and expenses - California subtractions",
        description="Section C, line 24d, Column B: amount from column A for non-California qualified timber property",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("24 Other adjustments:"),
                embedded("d Reforestation amortization and"),
                embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("24 Other adjustments:"),
            embedded("d Reforestation amortization and"),
            embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_76",
    type="money",
    mode="calculated",
    provides="reforestation_amortization_and_expenses_ca_law_amount",
)
def reforestation_amortization_and_expenses_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_74", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_75", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_74",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_75",
        type="money",
        blank="zero",
    )
    return value(col_a - col_b, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_77",
    type="money",
    mode="user_entry",
)
def reforestation_amortization_and_expenses_ca_amount(context):
    amount = fact(
        context,
        "reforestation_amortization_and_expenses_ca_amount",
        type="money",
        label="Reforestation amortization and expenses - California amount",
        description="Section C, line 24d, Column E: California amount of reforestation amortization and expenses",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("24 Other adjustments:"),
                embedded("d Reforestation amortization and"),
                embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("24 Other adjustments:"),
            embedded("d Reforestation amortization and"),
            embedded("expenses. . . . . . . . . . . . . . . . . . . . . . . . 24d"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_78",
    type="money",
    mode="user_entry",
)
def supplemental_unemployment_benefits_repayment_federal_amount(context):
    amount = fact(
        context,
        "supplemental_unemployment_benefits_repayment_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: e Repayment of supplemental unemployment benefits under the federal Trade Act of 1974 - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("24 Other adjustments:"),
                embedded("e Repayment of supplemental"),
                embedded("unemployment benefits under the"),
                embedded("federal Trade Act of 1974 . . . . . . . . . . . 24e"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("24 Other adjustments:"),
            embedded("e Repayment of supplemental"),
            embedded("unemployment benefits under the"),
            embedded("federal Trade Act of 1974 . . . . . . . . . . . 24e"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_79",
    type="money",
    mode="calculated",
    provides="supplemental_unemployment_benefits_repayment_ca_law_amount",
)
def supplemental_unemployment_benefits_repayment_ca_law_amount(context):
    col_a = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_78", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_80",
    type="money",
    mode="user_entry",
)
def supplemental_unemployment_benefits_repayment_ca_amount(context):
    amount = fact(
        context,
        "supplemental_unemployment_benefits_repayment_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: e Repayment of supplemental unemployment benefits under the federal Trade Act of 1974 - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("24 Other adjustments:"),
                embedded("e Repayment of supplemental"),
                embedded("unemployment benefits under the"),
                embedded("federal Trade Act of 1974 . . . . . . . . . . . 24e"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("24 Other adjustments:"),
            embedded("e Repayment of supplemental"),
            embedded("unemployment benefits under the"),
            embedded("federal Trade Act of 1974 . . . . . . . . . . . 24e"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_81",
    type="money",
    mode="user_entry",
)
def contributions_to_irc_section_501c18d_pension_plans_federal_amount(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501c18d_pension_plans_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: f Contributions to IRC Section 501(c)(18)(D) pension plans - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("f"),
                embedded("Contributions to IRC"),
                embedded("Section 501(c)(18)(D) pension plans"),
                embedded("24f"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("f"),
            embedded("Contributions to IRC"),
            embedded("Section 501(c)(18)(D) pension plans"),
            embedded("24f"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_82",
    type="money",
    mode="user_entry",
)
def contributions_to_irc_section_501c18d_pension_plans_subtractions(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501_c_18_d_pension_plans_subtractions",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: f Contributions to IRC Section 501(c)(18)(D) pension plans - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("f"),
                embedded("Contributions to IRC"),
                embedded("Section 501(c)(18)(D) pension plans"),
                embedded("24f"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("f"),
            embedded("Contributions to IRC"),
            embedded("Section 501(c)(18)(D) pension plans"),
            embedded("24f"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_83",
    type="money",
    mode="user_entry",
)
def contributions_to_irc_section_501c18d_pension_plans_additions(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501_c_18_d_pension_plans_additions",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: f Contributions to IRC Section 501(c)(18)(D) pension plans - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("f"),
                embedded("Contributions to IRC"),
                embedded("Section 501(c)(18)(D) pension plans"),
                embedded("24f"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("f"),
            embedded("Contributions to IRC"),
            embedded("Section 501(c)(18)(D) pension plans"),
            embedded("24f"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_84",
    type="money",
    mode="calculated",
    provides="contributions_to_irc_section_501c18d_pension_plans_ca_law_amount",
)
def contributions_to_irc_section_501c18d_pension_plans_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_81", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_82", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_83", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_81",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_82",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_83",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_85",
    type="money",
    mode="user_entry",
)
def contributions_to_irc_section_501c18d_pension_plans_ca_amount(context):
    amount = fact(
        context,
        "contributions_to_irc_section_501c18d_pension_plans_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: f Contributions to IRC Section 501(c)(18)(D) pension plans - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("f"),
                embedded("Contributions to IRC"),
                embedded("Section 501(c)(18)(D) pension plans"),
                embedded("24f"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("f"),
            embedded("Contributions to IRC"),
            embedded("Section 501(c)(18)(D) pension plans"),
            embedded("24f"),
            embedded("CA Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_86",
    type="money",
    mode="user_entry",
)
def contributions_by_chaplains_to_irc_section_403b_plans_federal_amount(context):
    amount = fact(
        context,
        "contributions_by_chaplains_to_irc_section_403b_plans_federal_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: g Contributions by certain chaplains to IRC Section 403(b) plans - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("g Contributions by certain chaplains to"),
                embedded("IRC Section 403(b) plans"),
                embedded("24g"),
                embedded("Federal Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("g Contributions by certain chaplains to"),
            embedded("IRC Section 403(b) plans"),
            embedded("24g"),
            embedded("Federal Amounts"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_87",
    type="money",
    mode="user_entry",
)
def contributions_by_chaplains_to_irc_section_403b_plans_subtractions(context):
    amount = fact(
        context,
        "contributions_by_chaplains_to_irc_section_403b_plans_subtractions",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: g Contributions by certain chaplains to IRC Section 403(b) plans - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("g Contributions by certain chaplains to"),
                embedded("IRC Section 403(b) plans"),
                embedded("24g"),
                embedded("Subtractions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("g Contributions by certain chaplains to"),
            embedded("IRC Section 403(b) plans"),
            embedded("24g"),
            embedded("Subtractions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_88",
    type="money",
    mode="user_entry",
)
def contributions_by_chaplains_to_irc_section_403b_plans_additions(context):
    amount = fact(
        context,
        "contributions_by_chaplains_to_irc_section_403b_plans_additions",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: g Contributions by certain chaplains to IRC Section 403(b) plans - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("g Contributions by certain chaplains to"),
                embedded("IRC Section 403(b) plans"),
                embedded("24g"),
                embedded("Additions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("g Contributions by certain chaplains to"),
            embedded("IRC Section 403(b) plans"),
            embedded("24g"),
            embedded("Additions"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_89",
    type="money",
    mode="calculated",
    provides="contributions_by_chaplains_to_irc_section_403b_plans_ca_law_amount",
)
def contributions_by_chaplains_to_irc_section_403b_plans_ca_law_amount(context):
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_86", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_87", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_88", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[calc_evidence])
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_86",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_87",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_88",
        type="money",
        blank="zero",
    )
    return value((col_a - col_b) + col_c, evidence=[calc_evidence])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_3.field_90",
    type="money",
    mode="user_entry",
)
def contributions_by_chaplains_to_irc_section_403b_plans_ca_amount(context):
    amount = fact(
        context,
        "contributions_by_chaplains_to_irc_section_403b_plans_ca_amount",
        type="money",
        label="Section C — Adjustments to Income 24 Other adjustments: g Contributions by certain chaplains to IRC Section 403(b) plans - Column E CA Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section C — Adjustments to Income"),
                embedded("24 Other adjustments:"),
                embedded("g Contributions by certain chaplains to"),
                embedded("IRC Section 403(b) plans"),
                embedded("24g"),
                embedded("CA Amounts"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section C — Adjustments to Income"),
            embedded("24 Other adjustments:"),
            embedded("g Contributions by certain chaplains to"),
            embedded("IRC Section 403(b) plans"),
            embedded("24g"),
            embedded("CA Amounts"),
        ],
    )

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_91', type='money', mode='user_entry')
def attorney_fees_discrimination_claims_federal_amount(context):
    amount = fact(context, 'attorney_fees_discrimination_claims_federal_amount', type='money', label='Attorney fees for unlawful discrimination claims - federal amount', description='Section C line 24h, Column A: attorney fees and court costs for actions involving certain unlawful discrimination claims, from your federal return')
    ev = [embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_92', type='money', mode='calculated', provides='attorney_fees_discrimination_claims_ca_law_amount')
def attorney_fees_discrimination_claims_ca_law_amount(context):
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_3.field_91', type='money')
    calc_evidence = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_3.field_93', type='money', mode='user_entry')
def attorney_fees_discrimination_claims_ca_amount(context):
    amount = fact(context, 'attorney_fees_discrimination_claims_ca_amount', type='money', label='Attorney fees for unlawful discrimination claims - California amount', description='Section C line 24h, Column E: California amount')
    ev = [embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('CA Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('CA Amounts')])
    return value(amount, evidence=[embedded('24 Other adjustments:'), embedded('h Attorney fees and court costs for'), embedded('actions involving certain unlawful'), embedded('discrimination claims . . . . . . . . . . . . . . 24h'), embedded('CA Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_1', type='money', mode='user_entry')
def attorney_fees_irs_award_federal_amount(context):
    amount = fact(context, 'attorney_fees_irs_award_federal_amount', type='money', label='Attorney fees related to an IRS whistleblower award - federal amount', description='Section C line 24i, Column A: attorney fees and court costs paid in connection with an IRS award, from your federal return')
    ev = [embedded('i Attorney fees and court costs you paid in'), embedded('connection with an award from the IRS for'), embedded('information you provided that helped the'), embedded('IRS detect tax law violations . . . . . . . . . 24i'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('i Attorney fees and court costs you paid in'), embedded('connection with an award from the IRS for'), embedded('information you provided that helped the'), embedded('IRS detect tax law violations . . . . . . . . . 24i'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('i Attorney fees and court costs you paid in'), embedded('connection with an award from the IRS for'), embedded('information you provided that helped the'), embedded('IRS detect tax law violations . . . . . . . . . 24i'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_2', type='money', mode='calculated', provides='attorney_fees_irs_award_subtractions')
def attorney_fees_irs_award_subtractions_540nr(context):
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_1', type='money')
    src = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0012', 'California law does not conform to federal law\nregarding the deduction of these attorney fees and court costs. Enter the amount from column A in column B.')
    if col_a is None:
        return no_value(evidence=[src])
    return value(col_a, evidence=[src])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_3', type='money', mode='user_entry')
def housing_deduction_form_2555_federal_amount(context):
    amount = fact(context, 'housing_deduction_form_2555_federal_amount', type='money', label='Foreign housing deduction from federal Form 2555 - federal amount', description='Section C line 24j, Column A: housing deduction from federal Form 2555')
    ev = [embedded('j Housing deduction from federal'), embedded('Form 2555 . . . . . . . . . . . . . . . . . . . . . . . 24j'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('j Housing deduction from federal'), embedded('Form 2555 . . . . . . . . . . . . . . . . . . . . . . . 24j'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('j Housing deduction from federal'), embedded('Form 2555 . . . . . . . . . . . . . . . . . . . . . . . 24j'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_4', type='money', mode='calculated', provides='ca_schedule_ca_540nr_housing_deduction_form_2555_subtractions')
def housing_deduction_form_2555_subtractions_540nr(context):
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_3', type='money')
    src = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0012', 'j. Housing deduction from federal Form 2555 – If you claimed the foreign housing deduction for federal\npurposes, enter the amount from column A in column B.')
    if col_a is None:
        return no_value(evidence=[src])
    return value(col_a, evidence=[src])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_5', type='money', mode='user_entry')
def excess_deductions_section_67e_expenses_federal_amount(context):
    amount = fact(context, 'excess_deductions_section_67e_expenses_federal_amount', type='money', label='Excess deductions of IRC Section 67(e) expenses - federal amount', description='Section C line 24k, Column A: excess deductions from federal Schedule K-1 (Form 1041)')
    ev = [embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_6', type='money', mode='calculated', provides='excess_deductions_section_67e_expenses_ca_law_amount')
def excess_deductions_section_67e_expenses_ca_law_amount(context):
    col_a = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_5', type='money')
    calc_evidence = instruction('ca.source_documents.2025_540nr_ca_instructions.section_0013', '1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.')
    if col_a is None:
        return no_value(evidence=[calc_evidence])
    return value(col_a, evidence=[calc_evidence])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_7', type='money', mode='user_entry')
def excess_deductions_section_67e_expenses_ca_amount(context):
    amount = fact(context, 'excess_deductions_section_67e_expenses_ca_amount', type='money', label='Excess deductions of IRC Section 67(e) expenses - California amount', description='Section C line 24k, Column E: California amount')
    ev = [embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('CA Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('CA Amounts')])
    return value(amount, evidence=[embedded('k Excess deductions of IRC Section 67(e)'), embedded('expenses from federal Schedule K-1'), embedded('(Form 1041) . . . . . . . . . . . . . . . . . . . . . 24k'), embedded('CA Amounts')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_8",
    type="text",
    mode="user_entry",
)
def other_adjustments_type(context):
    adjustment_type = fact(
        context,
        "other_adjustments_type",
        type="text",
        label="Other adjustments - type",
        description="Section C, line 24z: type of other adjustments reported",
    )
    e1 = embedded("z Other adjustments. List type and amount.")
    e2 = embedded("24z")
    if adjustment_type is None:
        return no_value(evidence=[e1, e2])
    return value(adjustment_type, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_9",
    type="money",
    mode="user_entry",
)
def other_adjustments_federal_amount(context):
    amount = fact(
        context,
        "other_adjustments_federal_amount",
        type="money",
        label="Other adjustments - federal amount",
        description="Section C, line 24z, Column A: other adjustments reported on your federal return",
    )
    e1 = embedded("z Other adjustments. List type and amount.")
    e2 = embedded("24z")
    e3 = embedded("Federal Amounts")
    if amount is None:
        return no_value(evidence=[e1, e2, e3])
    return value(amount, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_10",
    type="money",
    mode="user_entry",
)
def other_adjustments_subtractions(context):
    amount = fact(
        context,
        "other_adjustments_subtractions",
        type="money",
        label="Other adjustments - California subtractions",
        description="Section C, line 24z, Column B: California subtractions for other adjustments",
    )
    e1 = embedded("z Other adjustments. List type and amount.")
    e2 = embedded("24z")
    e3 = embedded("Subtractions")
    if amount is None:
        return no_value(evidence=[e1, e2, e3])
    return value(amount, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_11",
    type="money",
    mode="user_entry",
)
def other_adjustments_additions(context):
    amount = fact(
        context,
        "other_adjustments_additions",
        type="money",
        label="Other adjustments - California additions",
        description="Section C, line 24z, Column C: California additions for other adjustments",
    )
    e1 = embedded("z Other adjustments. List type and amount.")
    e2 = embedded("24z")
    e3 = embedded("Additions")
    if amount is None:
        return no_value(evidence=[e1, e2, e3])
    return value(amount, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_12",
    type="money",
    mode="calculated",
    provides="other_adjustments_ca_law_amount",
)
def other_adjustments_ca_law_amount(context):
    line_24c_col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_3.field_72", type="money"
    )
    col_a_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_4.field_9", type="money"
    )
    col_b_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_4.field_10", type="money"
    )
    col_c_raw = field(
        context, "ca.source_documents.2025_540nr_ca.page_4.field_11", type="money"
    )
    calc_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    line_24c_evidence = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0012",
        "If you have an amount in column A, enter that\n"
        "amount on line 24z, column D. Complete line 24z, column E as applicable.",
    )
    if (
        line_24c_col_a_raw is None
        and col_a_raw is None
        and col_b_raw is None
        and col_c_raw is None
    ):
        return no_value(evidence=[calc_evidence, line_24c_evidence])
    line_24c_col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_3.field_72",
        type="money",
        blank="zero",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_9",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_10",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_11",
        type="money",
        blank="zero",
    )
    return value(
        (col_a - col_b) + col_c + line_24c_col_a,
        evidence=[calc_evidence, line_24c_evidence],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_13",
    type="money",
    mode="user_entry",
)
def other_adjustments_ca_amount(context):
    amount = fact(
        context,
        "other_adjustments_ca_amount",
        type="money",
        label="Other adjustments - California amount",
        description="Section C, line 24z, Column E: California amount of other adjustments (including applicable line 24c Olympic/Paralympic medals and USOC prize money exclusion)",
    )
    e1 = embedded("z Other adjustments. List type and amount.")
    e2 = embedded("24z")
    e3 = embedded("CA Amounts")
    e4 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0012",
        "If you have an amount in column A, enter that\n"
        "amount on line 24z, column D. Complete line 24z, column E as applicable.",
    )
    if amount is None:
        return no_value(evidence=[e1, e2, e3, e4])
    return value(amount, evidence=[e1, e2, e3, e4])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_14",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_federal_amount",
)
def total_other_adjustments_federal_amount(context):
    f64_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_64", type="money")
    f67_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_67", type="money")
    f72_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_72", type="money")
    f74_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_74", type="money")
    f78_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_78", type="money")
    f81_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_81", type="money")
    f86_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_86", type="money")
    f91_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_91", type="money")
    f1_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_1", type="money")
    f3_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_3", type="money")
    f5_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_5", type="money")
    f9_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_9", type="money")
    line_ev_1 = embedded("25 Total other adjustments. Add line 24a")
    line_ev_2 = embedded("through line 24z . . . . . . . . . . . . . . . . . . . . . 25")
    col_ev = embedded("Federal Amounts")
    if (
        f64_raw is None
        and f67_raw is None
        and f72_raw is None
        and f74_raw is None
        and f78_raw is None
        and f81_raw is None
        and f86_raw is None
        and f91_raw is None
        and f1_raw is None
        and f3_raw is None
        and f5_raw is None
        and f9_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f64 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_64", type="money", blank="zero")
    f67 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_67", type="money", blank="zero")
    f72 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_72", type="money", blank="zero")
    f74 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_74", type="money", blank="zero")
    f78 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_78", type="money", blank="zero")
    f81 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_81", type="money", blank="zero")
    f86 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_86", type="money", blank="zero")
    f91 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_91", type="money", blank="zero")
    f1 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_1", type="money", blank="zero")
    f3 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_3", type="money", blank="zero")
    f5 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_5", type="money", blank="zero")
    f9 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_9", type="money", blank="zero")
    total = f64 + f67 + f72 + f74 + f78 + f81 + f86 + f91 + f1 + f3 + f5 + f9
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_15",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_subtractions_540nr",
)
def total_other_adjustments_subtractions_540nr(context):
    f68_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_68", type="money")
    f73_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_73", type="money")
    f75_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_75", type="money")
    f82_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_82", type="money")
    f87_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_87", type="money")
    f2_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_2", type="money")
    f4_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_4", type="money")
    f10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_10", type="money")
    line_ev_1 = embedded("25 Total other adjustments. Add line 24a")
    line_ev_2 = embedded("through line 24z . . . . . . . . . . . . . . . . . . . . . 25")
    col_ev = embedded("Subtractions")
    if (
        f68_raw is None
        and f73_raw is None
        and f75_raw is None
        and f82_raw is None
        and f87_raw is None
        and f2_raw is None
        and f4_raw is None
        and f10_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f68 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_68", type="money", blank="zero")
    f73 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_73", type="money", blank="zero")
    f75 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_75", type="money", blank="zero")
    f82 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_82", type="money", blank="zero")
    f87 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_87", type="money", blank="zero")
    f2 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_2", type="money", blank="zero")
    f4 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_4", type="money", blank="zero")
    f10 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_10", type="money", blank="zero")
    total = f68 + f73 + f75 + f82 + f87 + f2 + f4 + f10
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_16",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_additions_540nr",
)
def total_other_adjustments_additions_540nr(context):
    f69_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_69", type="money")
    f83_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_83", type="money")
    f88_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_88", type="money")
    f11_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_11", type="money")
    line_ev_1 = embedded("25 Total other adjustments. Add line 24a")
    line_ev_2 = embedded("through line 24z . . . . . . . . . . . . . . . . . . . . . 25")
    col_ev = embedded("Additions")
    if (
        f69_raw is None
        and f83_raw is None
        and f88_raw is None
        and f11_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f69 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_69", type="money", blank="zero")
    f83 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_83", type="money", blank="zero")
    f88 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_88", type="money", blank="zero")
    f11 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_11", type="money", blank="zero")
    total = f69 + f83 + f88 + f11
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_17",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_ca_law_amount",
)
def total_other_adjustments_ca_law_amount(context):
    col_a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_14", type="money")
    col_b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_15", type="money")
    col_c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_16", type="money")
    line_ev_1 = embedded("25 Total other adjustments. Add line 24a")
    line_ev_2 = embedded("through line 24z . . . . . . . . . . . . . . . . . . . . . 25")
    col_ev_1 = embedded("Total Amounts")
    col_ev_2 = embedded("Using CA Law")
    calc_ev = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0013",
        "1. Subtract the amounts in column B from the amounts in column A.\n"
        "2. Add the amounts in column C to the result of the calculation made in 1 above.\n"
        "3. Enter the total in column D.",
    )
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev_1, col_ev_2, calc_ev])
    col_a = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_14", type="money", blank="zero")
    col_b = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_15", type="money", blank="zero")
    col_c = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_16", type="money", blank="zero")
    return value((col_a - col_b) + col_c, evidence=[line_ev_1, line_ev_2, col_ev_1, col_ev_2, calc_ev])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_18",
    type="money",
    mode="calculated",
    provides="total_other_adjustments_ca_amount",
)
def total_other_adjustments_ca_amount(context):
    f66_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_66", type="money")
    f71_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_71", type="money")
    f77_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_77", type="money")
    f80_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_80", type="money")
    f85_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_85", type="money")
    f90_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_90", type="money")
    f93_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_93", type="money")
    f7_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_7", type="money")
    f13_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_13", type="money")
    line_ev_1 = embedded("25 Total other adjustments. Add line 24a")
    line_ev_2 = embedded("through line 24z . . . . . . . . . . . . . . . . . . . . . 25")
    col_ev = embedded("CA Amounts")
    if (
        f66_raw is None
        and f71_raw is None
        and f77_raw is None
        and f80_raw is None
        and f85_raw is None
        and f90_raw is None
        and f93_raw is None
        and f7_raw is None
        and f13_raw is None
    ):
        return no_value(evidence=[line_ev_1, line_ev_2, col_ev])
    f66 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_66", type="money", blank="zero")
    f71 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_71", type="money", blank="zero")
    f77 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_77", type="money", blank="zero")
    f80 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_80", type="money", blank="zero")
    f85 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_85", type="money", blank="zero")
    f90 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_90", type="money", blank="zero")
    f93 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_93", type="money", blank="zero")
    f7 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_7", type="money", blank="zero")
    f13 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_13", type="money", blank="zero")
    total = f66 + f71 + f77 + f80 + f85 + f90 + f93 + f7 + f13
    return value(total, evidence=[line_ev_1, line_ev_2, col_ev])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_19", type="money", mode="calculated", provides="total_adjustments_to_income_federal_amount")
def line_26_total_adjustments_federal_amount(context):
    e1 = embedded("26 Add line 11 through line 23 and line 25 in")
    e2 = embedded("each column, A through E . . . . . . . . . . . . . 26")
    e3 = embedded("Federal Amounts")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0006", "Add line 11 through line 23 and line 25.")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_15", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_17", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_22", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_24", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_28", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_32", type="money")
    r7 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_35", type="money")
    r8 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_39", type="money")
    r9 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_42", type="money")
    r10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_51", type="money")
    r11 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_56", type="money")
    r12 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_61", type="money")
    r13 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_14", type="money")
    if (r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None
            and r7 is None and r8 is None and r9 is None and r10 is None and r11 is None
            and r12 is None and r13 is None):
        return no_value(evidence=[e1, e2, e3, e4])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_15", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_17", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_22", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_24", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_28", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_32", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_35", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_39", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_42", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_51", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_56", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_61", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_14", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_20", type="money", mode="calculated", provides="total_adjustments_to_income_subtractions_540nr")
def line_26_total_adjustments_subtractions(context):
    e1 = embedded("26 Add line 11 through line 23 and line 25 in")
    e2 = embedded("each column, A through E . . . . . . . . . . . . . 26")
    e3 = embedded("Subtractions")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0012", "Line 26 – Add line 11 through line 23 and line 25 in column B and column C. Enter the totals on this line in the\nappropriate columns.")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_16", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_18", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_23", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_29", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_36", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_52", type="money")
    r7 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_15", type="money")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None and r7 is None:
        return no_value(evidence=[e1, e2, e3, e4])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_16", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_18", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_23", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_29", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_36", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_52", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_15", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_21", type="money", mode="calculated", provides="total_adjustments_to_income_additions_540nr")
def line_26_total_adjustments_additions(context):
    e1 = embedded("26 Add line 11 through line 23 and line 25 in")
    e2 = embedded("each column, A through E . . . . . . . . . . . . . 26")
    e3 = embedded("Additions")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0012", "Line 26 – Add line 11 through line 23 and line 25 in column B and column C. Enter the totals on this line in the\nappropriate columns.")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_19", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_25", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_43", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_53", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_57", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_16", type="money")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None:
        return no_value(evidence=[e1, e2, e3, e4])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_19", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_25", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_43", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_53", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_57", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_16", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_22", type="money", mode="calculated", provides="total_adjustments_to_income_ca_law_amount")
def line_26_total_adjustments_ca_law_amount(context):
    e1 = embedded("26 Add line 11 through line 23 and line 25 in")
    e2 = embedded("each column, A through E . . . . . . . . . . . . . 26")
    e3 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0013", "1. Subtract the amounts in column B from the amounts in column A.\n2. Add the amounts in column C to the result of the calculation made in 1 above.\n3. Enter the total in column D.")
    a11 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_15", type="money")
    b11 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_16", type="money")
    a13 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_22", type="money")
    b13 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_23", type="money")
    d12 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_20", type="money")
    d14 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_26", type="money")
    d15 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_30", type="money")
    d16 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_33", type="money")
    d17 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_37", type="money")
    d18 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_40", type="money")
    d19 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_44", type="money")
    d20 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_54", type="money")
    d21 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_58", type="money")
    d23 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_62", type="money")
    d25 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_17", type="money")
    if (a11 is None and b11 is None and a13 is None and b13 is None and d12 is None and d14 is None
            and d15 is None and d16 is None and d17 is None and d18 is None and d19 is None
            and d20 is None and d21 is None and d23 is None and d25 is None):
        return no_value(evidence=[e1, e2, e3])
    line_11 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_15", type="money", blank="zero") - field(context, "ca.source_documents.2025_540nr_ca.page_3.field_16", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_22", type="money", blank="zero") - field(context, "ca.source_documents.2025_540nr_ca.page_3.field_23", type="money", blank="zero")
    others = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_20", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_26", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_30", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_33", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_37", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_40", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_44", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_54", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_58", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_62", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_17", type="money", blank="zero"),
    ])
    return value(line_11 + line_13 + others, evidence=[e1, e2, e3])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_23", type="money", mode="calculated", provides="total_adjustments_to_income_ca_amount")
def line_26_total_adjustments_ca_amount(context):
    e1 = embedded("26 Add line 11 through line 23 and line 25 in")
    e2 = embedded("each column, A through E . . . . . . . . . . . . . 26")
    e3 = embedded("CA Amounts")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0017", "Add line 11 through line 23 and line 25 in column E. Enter the result on this line.")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_21", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_27", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_31", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_34", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_38", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_41", type="money")
    r7 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_45", type="money")
    r8 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_55", type="money")
    r9 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_59", type="money")
    r10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_63", type="money")
    r11 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_18", type="money")
    if (r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None
            and r7 is None and r8 is None and r9 is None and r10 is None and r11 is None):
        return no_value(evidence=[e1, e2, e3, e4])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_21", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_27", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_31", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_34", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_38", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_41", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_45", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_55", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_59", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_3.field_63", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_18", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2, e3, e4])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_24", type="money", mode="calculated", provides="adjusted_gross_income_federal_amount")
def line_27_agi_federal_amount(context):
    e1 = embedded("Total Subtract line 26 from line 10 in each")
    e2 = embedded("column, A through E. See instructions")
    e3 = embedded("Federal Amounts")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0006", "Subtract line 26 from line 10.")
    l10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_10", type="money")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_19", type="money")
    if l10_raw is None and l26_raw is None:
        return no_value(evidence=[e1, e2, e3, e4])
    l10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_10", type="money", blank="zero")
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_19", type="money", blank="zero")
    return value(l10 - l26, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_25", type="money", mode="calculated", provides="nonresident_adjusted_gross_income_subtractions")
def line_27_agi_subtractions(context):
    e1 = embedded("Total Subtract line 26 from line 10 in each")
    e2 = embedded("column, A through E. See instructions")
    e3 = embedded("Subtractions")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0012", "Subtract line 26 from line 10 in column B and column C. Enter the totals on this line in the appropriate column.")
    l10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_11", type="money")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_20", type="money")
    if l10_raw is None and l26_raw is None:
        return no_value(evidence=[e1, e2, e3, e4])
    l10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_11", type="money", blank="zero")
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_20", type="money", blank="zero")
    return value(l10 - l26, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_26", type="money", mode="calculated", provides="nonresident_adjusted_gross_income_additions")
def line_27_agi_additions(context):
    e1 = embedded("Total Subtract line 26 from line 10 in each")
    e2 = embedded("column, A through E. See instructions")
    e3 = embedded("Additions")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0012", "Subtract line 26 from line 10 in column B and column C. Enter the totals on this line in the appropriate column.")
    l10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_12", type="money")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_21", type="money")
    if l10_raw is None and l26_raw is None:
        return no_value(evidence=[e1, e2, e3, e4])
    l10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_12", type="money", blank="zero")
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_21", type="money", blank="zero")
    return value(l10 - l26, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_27", type="money", mode="calculated", provides="adjusted_gross_income_ca_law_amount")
def line_27_agi_ca_law_amount(context):
    e1 = embedded("Total Subtract line 26 from line 10 in each")
    e2 = embedded("column, A through E. See instructions")
    e3 = embedded("Using CA Law")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0013", "The total on line 27, column D should be the same as the amount on Form 540NR, line 17.")
    l10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_13", type="money")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_22", type="money")
    if l10_raw is None and l26_raw is None:
        return no_value(evidence=[e1, e2, e3, e4])
    l10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_13", type="money", blank="zero")
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_22", type="money", blank="zero")
    return value(l10 - l26, evidence=[e1, e2, e3, e4])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_28", type="money", mode="calculated", provides="adjusted_gross_income_ca_amount")
def line_27_agi_ca_amount(context):
    e1 = embedded("Total Subtract line 26 from line 10 in each")
    e2 = embedded("column, A through E. See instructions")
    e3 = embedded("CA Amounts")
    e4 = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0017", "Subtract line 26 from Section B, line 10 in column E. This is your California AGI.")
    l10_raw = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_14", type="money")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_23", type="money")
    if l10_raw is None and l26_raw is None:
        return no_value(evidence=[e1, e2, e3, e4])
    l10 = field(context, "ca.source_documents.2025_540nr_ca.page_3.field_14", type="money", blank="zero")
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_23", type="money", blank="zero")
    return value(l10 - l26, evidence=[e1, e2, e3, e4])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_29",
    type="boolean",
    mode="user_entry",
)
def part_iii_itemize_california_not_federal_box(context):
    e1 = embedded("Part Three.")
    e2 = embedded(
        "Check the box if you did NOT itemize for federal but will itemize for California"
    )
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0018",
        "Important: If you did not itemize deductions on your federal tax return but will itemize deductions on your California\n"
        "tax return, ﬁrst complete federal Schedule A (Form 1040), Itemized Deductions. Then check the box at the top of\n"
        "Schedule CA (540NR), Part III and complete line 1 through line 30.",
    )
    federal_itemized = fact(
        context,
        "federal_itemized_deductions",
        type="boolean",
        label="Itemized deductions on federal tax return",
        description="Did you itemize deductions on your federal tax return?",
    )
    if federal_itemized is False:
        will_itemize_ca = fact(
            context,
            "itemize_deductions_for_california_not_federal_indicator",
            type="boolean",
            label="Will itemize deductions for California",
            description="Will you itemize deductions on your California tax return even though you did not itemize for federal?",
        )
        if will_itemize_ca is True:
            return value(boolean(True), evidence=[e1, e2, e3])
    return no_value(evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_30",
    type="money",
    mode="user_entry",
)
def part_iii_medical_and_dental_expenses(context):
    e1 = embedded("Medical and Dental Expenses")
    e2 = embedded("Medical and dental expenses")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0018",
        "Enter on line 1 through line 16 the same amounts you entered on your federal Schedule A (Form 1040), line 1 through\n"
        "line 16.",
    )
    amount = fact(
        context,
        "medical_and_dental_expenses",
        type="money",
        label="Medical and dental expenses",
        description="Medical and dental expenses from federal Schedule A (Form 1040), line 1",
    )
    if amount is None:
        return no_value(evidence=[e1, e2, e3])
    return value(amount, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_31",
    type="money",
    mode="calculated",
    provides="medical_expenses_federal_agi",
)
def part_iii_medical_expenses_federal_agi(context):
    e1 = embedded("Enter amount from federal Form 1040 or 1040-SR, line 11b")
    e2 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0018",
        "Enter on line 1 through line 16 the same amounts you entered on your federal Schedule A (Form 1040), line 1 through\n"
        "line 16.",
    )
    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI) from Form 540NR, line 13",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540nr_ca.page_4.field_24",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[e1, e2])
    return value(federal_agi, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_32",
    type="money",
    mode="calculated",
    provides="medical_expenses_agi_limitation",
)
def part_iii_medical_expenses_agi_limitation(context):
    e1 = embedded("Medical and Dental Expenses")
    e2 = embedded("Multiply line 2 by 7.5% (0.075)")
    line_2 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_31",
        type="money",
    )
    if line_2 is None:
        return no_value(evidence=[e1, e2])
    limitation = max(round_dollars(line_2 * 0.075), dollars(0))
    return value(limitation, evidence=[e1, e2])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_33",
    type="money",
    mode="calculated",
    provides="deductible_medical_and_dental_expenses_federal_amount",
)
def deductible_medical_and_dental_expenses_federal_amount_line_4(context):
    ev1 = embedded("Subtract line 3 from line 1. If line 3 is more than line 1, enter 0.")
    ev2 = embedded("Federal Amounts")
    line_1 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_30", type="money")
    if line_1 is None:
        return no_value(evidence=[ev1, ev2])
    line_3 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_32", type="money", blank="zero")
    if line_3 > line_1:
        return value(dollars(0), evidence=[ev1, ev2])
    return value(line_1 - line_3, evidence=[ev1, ev2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_34",
    type="money",
    mode="user_entry",
)
def deductible_medical_and_dental_expenses_additions_line_4(context):
    ev1 = embedded("Subtract line 3 from line 1. If line 3 is more than line 1, enter 0.")
    ev2 = embedded("Additions")
    ev3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0019",
        "Enter the diﬀerence\nbetween the medical and dental expense deduction allowed for California and federal on line 4, column C.",
    )
    amount = fact(
        context,
        "deductible_medical_and_dental_expenses_additions",
        type="money",
        label="Medical and dental expenses - California additions",
        description="Line 4, Column C: difference between the medical and dental expense deduction allowed for California and federal (e.g., self-employed health insurance reclassified, or qualified HSA-paid expenses exceeding 7.5% of federal AGI)",
    )
    if amount is None:
        return no_value(evidence=[ev1, ev2, ev3])
    return value(amount, evidence=[ev1, ev2, ev3])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_35",
    type="money",
    mode="user_entry",
)
def part_iii_state_and_local_income_or_sales_taxes_federal_amount(context):
    e1 = embedded("5a State and local income tax or general sales taxes.")
    e2 = embedded("Federal Amounts")
    amount = fact(
        context,
        "state_and_local_income_or_sales_taxes_federal_amount",
        type="money",
        label="State and local income tax or general sales taxes (federal amount)",
        description="Part III, line 5a, Column A: state and local income tax or general sales taxes from federal Schedule A (Form 1040), line 5a",
    )
    if amount is None:
        return no_value(evidence=[e1, e2])
    return value(amount, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_36",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_state_and_local_income_or_sales_taxes_subtractions",
)
def part_iii_state_and_local_income_or_sales_taxes_subtractions(context):
    e1 = embedded("5a State and local income tax or general sales taxes.")
    e2 = embedded("Subtractions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0020",
        "California does not allow a deduction for state and local income tax (including limited partnership tax and income or\n"
        "franchise tax paid by corporations) and State Disability Insurance (SDI) or state and local general sales tax. Enter that\n"
        "amount on line 5a, column B.",
    )
    col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_35",
        type="money",
    )
    if col_a is None:
        return no_value(evidence=[e1, e2, e3])
    return value(col_a, evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_37",
    type="money",
    mode="user_entry",
)
def part_iii_state_and_local_real_estate_taxes_federal_amount(context):
    e1 = embedded("5b State and local real estate taxes")
    e2 = embedded("Federal Amounts")
    amount = fact(
        context,
        "state_and_local_real_estate_taxes_federal_amount",
        type="money",
        label="State and local real estate taxes (federal amount)",
        description="Part III, line 5b, Column A: state and local real estate taxes from federal Schedule A (Form 1040), line 5b",
    )
    if amount is None:
        return no_value(evidence=[e1, e2])
    return value(amount, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_38",
    type="money",
    mode="user_entry",
)
def part_iii_state_and_local_personal_property_taxes_federal_amount(context):
    e1 = embedded("5c State and local personal property taxes")
    e2 = embedded("Federal Amounts")
    amount = fact(
        context,
        "state_and_local_personal_property_taxes_federal_amount",
        type="money",
        label="State and local personal property taxes (federal amount)",
        description="Part III, line 5c, Column A: state and local personal property taxes from federal Schedule A (Form 1040), line 5c",
    )
    if amount is None:
        return no_value(evidence=[e1, e2])
    return value(amount, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_39",
    type="money",
    mode="calculated",
    provides="total_state_and_local_taxes_federal_amount",
)
def part_iii_total_state_and_local_taxes_federal_amount(context):
    e1 = embedded("5d Add line 5a through line 5c.")
    e2 = embedded("Federal Amounts")
    f5a_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_35",
        type="money",
    )
    f5b_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_37",
        type="money",
    )
    f5c_raw = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_38",
        type="money",
    )
    if f5a_raw is None and f5b_raw is None and f5c_raw is None:
        return no_value(evidence=[e1, e2])
    f5a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_35",
        type="money",
        blank="zero",
    )
    f5b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_37",
        type="money",
        blank="zero",
    )
    f5c = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_38",
        type="money",
        blank="zero",
    )
    return value(f5a + f5b + f5c, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_40",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limitation_federal_amount",
)
def part_iii_state_and_local_taxes_limitation_federal_amount(context):
    e1 = embedded(
        "Enter the smaller of line 5d or $40,000 ($20,000 if married filing separately) in column A."
    )
    e2 = embedded("Federal Amounts")
    line_5d = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_39",
        type="money",
    )
    if line_5d is None:
        return no_value(evidence=[e1, e2])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[e1, e2])
    if filing_status == "married_filing_separately":
        base_cap = dollars(20000)
        phase_start = dollars(250000)
        floor_cap = dollars(5000)
    else:
        base_cap = dollars(40000)
        phase_start = dollars(500000)
        floor_cap = dollars(10000)
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (Form 540NR, line 13)",
    )
    if fagi is None:
        fagi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (Form 1040, line 11)",
        )
    if fagi is not None and fagi > phase_start:
        limit = max(floor_cap, base_cap - round_dollars((fagi - phase_start) * 0.30))
    else:
        limit = base_cap
    return value(min(line_5d, limit), evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_41",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limitation_subtractions",
)
def part_iii_state_and_local_taxes_limitation_subtractions(context):
    e1 = embedded("Enter the amount from line 5a, column B in line 5e, column B.")
    e2 = embedded("Subtractions")
    line_5a_col_b = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_36",
        type="money",
    )
    if line_5a_col_b is None:
        return no_value(evidence=[e1, e2])
    return value(line_5a_col_b, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_42",
    type="money",
    mode="calculated",
    provides="state_and_local_taxes_limitation_additions",
)
def part_iii_state_and_local_taxes_limitation_additions(context):
    e1 = embedded(
        "Enter the difference from line 5d and line 5e, column A in line 5e, column C"
    )
    e2 = embedded("Additions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0021",
        "If your deduction was\n"
        "limited under federal law, enter an adjustment on line 5e, column C for the amount over the federal limit.",
    )
    line_5d = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_39",
        type="money",
    )
    line_5e_col_a = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_40",
        type="money",
    )
    if line_5d is None or line_5e_col_a is None:
        return no_value(evidence=[e1, e2, e3])
    return value(max(line_5d - line_5e_col_a, dollars(0)), evidence=[e1, e2, e3])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_43', type='text', mode='user_entry')
def other_taxes_list_type_part_iii(context):
    val = fact(context, 'other_taxes_type', type='text', label='Part III Adjustments to Federal Itemized Deductions - Taxes You Paid 6 Other taxes. List type')
    evidence = [embedded('6 Other taxes. List type 6')]
    if val is None:
        return no_value(evidence=[embedded('6 Other taxes. List type 6')])
    return value(val, evidence=[embedded('6 Other taxes. List type 6')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_44', type='money', mode='user_entry')
def other_taxes_federal_amount_part_iii(context):
    amount = fact(context, 'other_taxes_federal_amount', type='money', label='Part III Adjustments to Federal Itemized Deductions - Taxes You Paid 6 Other taxes - Column A Federal Amounts')
    evidence = [embedded('Line 6. Other taxes. Enter amount. Column A. Federal Amounts.')]
    if amount is None:
        return no_value(evidence=[embedded('Line 6. Other taxes. Enter amount. Column A. Federal Amounts.')])
    return value(amount, evidence=[embedded('Line 6. Other taxes. Enter amount. Column A. Federal Amounts.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_45', type='money', mode='user_entry')
def other_taxes_subtractions_part_iii(context):
    amount = fact(context, 'other_taxes_subtractions', type='money', label='Part III Adjustments to Federal Itemized Deductions - Taxes You Paid 6 Other taxes - Column B Subtractions')
    evidence = [embedded('Line 6. Column B. Subtractions.')]
    if amount is None:
        return no_value(evidence=[embedded('Line 6. Column B. Subtractions.')])
    return value(amount, evidence=[embedded('Line 6. Column B. Subtractions.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_46', type='money', mode='user_entry')
def other_taxes_additions_part_iii(context):
    amount = fact(context, 'other_taxes_additions', type='money', label='Part III Adjustments to Federal Itemized Deductions - Taxes You Paid 6 Other taxes - Column C Additions')
    evidence = [embedded('Line 6. Column C. Additions.')]
    if amount is None:
        return no_value(evidence=[embedded('Line 6. Column C. Additions.')])
    return value(amount, evidence=[embedded('Line 6. Column C. Additions.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_47', type='money', mode='calculated', provides='total_taxes_paid_federal_amount')
def total_taxes_paid_federal_amount_line_7(context):
    ev = [embedded('7\nAdd line 5e and line 6'), embedded('Federal Amounts\n(from federal\nSchedule A (Form 1040))')]
    l5e_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_40', type='money')
    l6_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_44', type='money')
    if l5e_raw is None and l6_raw is None:
        return no_value(evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Federal Amounts\n(from federal\nSchedule A (Form 1040))')])
    l5e = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_40', type='money', blank='zero')
    l6 = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_44', type='money', blank='zero')
    return value(l5e + l6, evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Federal Amounts\n(from federal\nSchedule A (Form 1040))')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_48', type='money', mode='calculated', provides='ca_540nr_total_taxes_paid_subtractions')
def total_taxes_paid_subtractions_line_7(context):
    ev = [embedded('7\nAdd line 5e and line 6'), embedded('Subtractions\nSee instructions')]
    l5e_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_41', type='money')
    l6_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_45', type='money')
    if l5e_raw is None and l6_raw is None:
        return no_value(evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Subtractions\nSee instructions')])
    l5e = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_41', type='money', blank='zero')
    l6 = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_45', type='money', blank='zero')
    return value(l5e + l6, evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Subtractions\nSee instructions')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_49', type='money', mode='calculated', provides='ca_540nr_total_taxes_paid_additions')
def total_taxes_paid_additions_line_7(context):
    ev = [embedded('7\nAdd line 5e and line 6'), embedded('Additions\nSee instructions')]
    l5e_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_42', type='money')
    l6_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_46', type='money')
    if l5e_raw is None and l6_raw is None:
        return no_value(evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Additions\nSee instructions')])
    l5e = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_42', type='money', blank='zero')
    l6 = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_46', type='money', blank='zero')
    return value(l5e + l6, evidence=[embedded('7\nAdd line 5e and line 6'), embedded('Additions\nSee instructions')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_50', type='money', mode='user_entry')
def home_mortgage_interest_1098_federal_line_8a(context):
    ev = [embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Federal Amounts')]
    amount = fact(context, 'home_mortgage_interest_and_points_form_1098_federal_amount', type='money', label='Home mortgage interest and points reported on Form 1098 (federal amount)', description='Part III line 8a, Column A: amount from federal Schedule A (Form 1040), line 8a')
    if amount is None:
        return no_value(evidence=[embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_51', type='money', mode='user_entry')
def home_mortgage_interest_1098_additions_line_8a(context):
    ev = [embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')]
    amount = fact(context, 'home_mortgage_interest_and_points_form_1098_additions', type='money', label='California addition for Form 1098 mortgage interest and points', description='Part III line 8a, Column C: mortgage interest over the federal limit or federal mortgage interest credit')
    if amount is None:
        return no_value(evidence=[embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')])
    return value(amount, evidence=[embedded('8a Home mortgage interest and points reported to you on federal Form 1098'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_52', type='money', mode='user_entry')
def home_mortgage_interest_not_1098_federal_line_8b(context):
    ev = [embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Federal Amounts')]
    amount = fact(context, 'home_mortgage_interest_not_on_form_1098_federal_amount', type='money', label='Home mortgage interest not reported on Form 1098 (federal amount)', description='Part III line 8b, Column A: amount from federal Schedule A (Form 1040), line 8b')
    if amount is None:
        return no_value(evidence=[embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_53', type='money', mode='user_entry')
def home_mortgage_interest_not_1098_additions_line_8b(context):
    ev = [embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')]
    amount = fact(context, 'home_mortgage_interest_not_on_form_1098_additions', type='money', label='California addition for mortgage interest not reported on Form 1098', description='Part III line 8b, Column C: amount over the federal limit')
    if amount is None:
        return no_value(evidence=[embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')])
    return value(amount, evidence=[embedded('8b Home mortgage interest not reported to you on federal Form 1098.'), embedded('Additions'), instruction('ca.source_documents.2025_540nr_ca_instructions.section_0023', 'If your\ndeduction was limited under federal law, enter an adjustment on line 8, column C for the amount over the federal limit.')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_54', type='money', mode='user_entry')
def points_not_1098_federal_line_8c(context):
    ev = [embedded('8c Points not reported to you on federal Form 1098.'), embedded('Federal Amounts')]
    amount = fact(context, 'points_not_on_form_1098_federal_amount', type='money', label='Points not reported on Form 1098 (federal amount)', description='Part III line 8c, Column A: amount from federal Schedule A (Form 1040), line 8c')
    if amount is None:
        return no_value(evidence=[embedded('8c Points not reported to you on federal Form 1098.'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('8c Points not reported to you on federal Form 1098.'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_55', type='money', mode='user_entry')
def points_not_1098_additions_line_8c(context):
    ev = [embedded('8c Points not reported to you on federal Form 1098.'), embedded('Additions')]
    amount = fact(context, 'points_not_on_form_1098_additions', type='money', label='California addition for points not reported on Form 1098', description='Part III line 8c, Column C')
    if amount is None:
        return no_value(evidence=[embedded('8c Points not reported to you on federal Form 1098.'), embedded('Additions')])
    return value(amount, evidence=[embedded('8c Points not reported to you on federal Form 1098.'), embedded('Additions')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_56', type='text', mode='informational')
def reserved_for_future_use_line_8d(context):
    return None

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_57', type='money', mode='calculated', provides='total_home_mortgage_interest_and_points_federal_amount')
def total_home_mortgage_interest_federal_line_8e(context):
    ev = [embedded('8e Add line 8a through line 8c.'), embedded('Federal Amounts')]
    a_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_50', type='money')
    b_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_52', type='money')
    c_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_54', type='money')
    if a_raw is None and b_raw is None and (c_raw is None):
        return no_value(evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Federal Amounts')])
    a = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_50', type='money', blank='zero')
    b = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_52', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_54', type='money', blank='zero')
    return value(a + b + c, evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_58', type='money', mode='user_entry')
def total_home_mortgage_interest_subtractions_line_8e(context):
    ev = [embedded('8e Add line 8a through line 8c.'), embedded('Subtractions')]
    amount = fact(context, 'total_home_mortgage_interest_and_points_subtractions', type='money', label='California subtraction for home mortgage interest and points', description='Part III line 8e, Column B')
    if amount is None:
        return no_value(evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Subtractions')])
    return value(amount, evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Subtractions')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_4.field_59', type='money', mode='calculated', provides='total_home_mortgage_interest_and_points_additions_540nr')
def total_home_mortgage_interest_additions_line_8e(context):
    ev = [embedded('8e Add line 8a through line 8c.'), embedded('Additions')]
    a_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_51', type='money')
    b_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_53', type='money')
    c_raw = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_55', type='money')
    if a_raw is None and b_raw is None and (c_raw is None):
        return no_value(evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Additions')])
    a = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_51', type='money', blank='zero')
    b = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_53', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_540nr_ca.page_4.field_55', type='money', blank='zero')
    return value(a + b + c, evidence=[embedded('8e Add line 8a through line 8c.'), embedded('Additions')])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_60",
    type="money",
    mode="user_entry",
)
def investment_interest_federal_amount_line_9(context):
    e1 = embedded("Investment interest.")
    e2 = embedded("Federal Amounts")
    amount = fact(
        context,
        "investment_interest_federal_amount",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Interest You Paid 9 Investment interest - Column A Federal Amounts",
        description="Investment interest deduction from federal Schedule A (Form 1040), line 9",
    )
    if amount is None:
        return no_value(evidence=[e1, e2])
    return value(amount, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_61",
    type="money",
    mode="calculated",
    provides="investment_interest_subtractions_540nr",
)
def investment_interest_subtractions_line_9(context):
    e1 = embedded("Investment interest.")
    e2 = embedded("Subtractions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0024",
        "Your California deduction for investment interest expense may be diﬀerent from your federal deduction. Use form FTB\n"
        "3526, Investment Interest Expense Deduction, to ﬁgure the amount to enter on line 9, column B or column C.",
    )
    ca_deduction = semantic_value(
        context,
        "investment_interest_expense_deduction",
        type="money",
    )
    if ca_deduction is None:
        return no_value(evidence=[e1, e2, e3])
    fed_deduction = fact(
        context,
        "federal_investment_interest_expense_deduction",
        type="money",
        label="Federal investment interest expense deduction (federal Form 4952, line 8)",
        description="Enter the amount from federal Form 4952, line 8.",
    )
    if fed_deduction is None:
        fed_deduction = field(
            context,
            "ca.source_documents.2025_540nr_ca.page_4.field_60",
            type="money",
            blank="zero",
        )
    if fed_deduction > ca_deduction:
        return value(fed_deduction - ca_deduction, evidence=[e1, e2, e3])
    return no_value(evidence=[e1, e2, e3])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_62",
    type="money",
    mode="calculated",
    provides="ca_scheduleca540nr_investment_interest_additions",
)
def investment_interest_additions_line_9(context):
    e1 = embedded("Investment interest.")
    e2 = embedded("Additions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0024",
        "Your California deduction for investment interest expense may be diﬀerent from your federal deduction. Use form FTB\n"
        "3526, Investment Interest Expense Deduction, to ﬁgure the amount to enter on line 9, column B or column C.",
    )
    ca_deduction = semantic_value(
        context,
        "investment_interest_expense_deduction",
        type="money",
    )
    if ca_deduction is None:
        return no_value(evidence=[e1, e2, e3])
    fed_deduction = fact(
        context,
        "federal_investment_interest_expense_deduction",
        type="money",
        label="Federal investment interest expense deduction (federal Form 4952, line 8)",
        description="Enter the amount from federal Form 4952, line 8.",
    )
    if fed_deduction is None:
        fed_deduction = field(
            context,
            "ca.source_documents.2025_540nr_ca.page_4.field_60",
            type="money",
            blank="zero",
        )
    if ca_deduction > fed_deduction:
        return value(ca_deduction - fed_deduction, evidence=[e1, e2, e3])
    return no_value(evidence=[e1, e2, e3])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_63", type="money", mode="calculated", provides="total_interest_paid_federal_amount")
def total_interest_paid_federal_amount_line_10(context):
    ev1 = embedded("10 Add line 8e and line 9")
    ev2 = embedded("Federal Amounts")
    l8e_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_57", type="money")
    l9_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_60", type="money")
    if l8e_raw is None and l9_raw is None:
        return no_value(evidence=[ev1, ev2])
    l8e = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_57", type="money", blank="zero")
    l9 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_60", type="money", blank="zero")
    return value(l8e + l9, evidence=[ev1, ev2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_64", type="money", mode="calculated", provides="ca_scheduleca540nr_total_interest_paid_subtractions")
def total_interest_paid_subtractions_line_10(context):
    ev1 = embedded("10 Add line 8e and line 9")
    ev2 = embedded("Subtractions")
    l8e_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_58", type="money")
    l9_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_61", type="money")
    if l8e_raw is None and l9_raw is None:
        return no_value(evidence=[ev1, ev2])
    l8e = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_58", type="money", blank="zero")
    l9 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_61", type="money", blank="zero")
    return value(l8e + l9, evidence=[ev1, ev2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_65", type="money", mode="calculated", provides="ca_scheduleca540nr_total_interest_paid_additions")
def total_interest_paid_additions_line_10(context):
    ev1 = embedded("10 Add line 8e and line 9")
    ev2 = embedded("Additions")
    l8e_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_59", type="money")
    l9_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_62", type="money")
    if l8e_raw is None and l9_raw is None:
        return no_value(evidence=[ev1, ev2])
    l8e = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_59", type="money", blank="zero")
    l9 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_62", type="money", blank="zero")
    return value(l8e + l9, evidence=[ev1, ev2])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_66",
    type="money",
    mode="user_entry",
)
def gifts_by_cash_or_check_federal_amount_line_11(context):
    amount = fact(
        context,
        "gifts_by_cash_or_check_federal_amount",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 11 Gifts by cash or check - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Gifts to Charity. Line 11. Gifts by cash or check. Column A. Federal Amounts."),
                embedded("11 Gifts by cash or check 11"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Gifts to Charity. Line 11. Gifts by cash or check. Column A. Federal Amounts."),
            embedded("11 Gifts by cash or check 11"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_67",
    type="money",
    mode="calculated",
)
def gifts_by_cash_or_check_subtractions_line_11(context):
    ev = [
        embedded("Line 11. Column B. Subtractions."),
        embedded("11 Gifts by cash or check 11"),
    ]
    amount = fact(
        context,
        "gifts_by_cash_or_check_subtractions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 11 Gifts by cash or check - Column B Subtractions",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    # Cal. R&TC § 17240 limits cash charitable deductions to 50% of federal AGI (vs federal 60%).
    fed_cash = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_66", type="money")
    if fed_cash is not None and fed_cash > dollars(0):
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b",
        )
        if fed_agi is None:
            fed_agi = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_24", type="money")
        if fed_agi is not None:
            ca_limit = round_dollars(max(dollars(0), fed_agi) * 0.50)
            if fed_cash > ca_limit:
                return value(fed_cash - ca_limit, evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_68",
    type="money",
    mode="user_entry",
)
def gifts_by_cash_or_check_additions_line_11(context):
    amount = fact(
        context,
        "gifts_by_cash_or_check_additions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 11 Gifts by cash or check - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 11. Column C. Additions."),
                embedded("11 Gifts by cash or check 11"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 11. Column C. Additions."),
            embedded("11 Gifts by cash or check 11"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_69",
    type="money",
    mode="user_entry",
)
def gifts_other_than_by_cash_or_check_federal_amount_line_12(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_federal_amount",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 12 Other than by cash or check. - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 12. Other than by cash or check. Column A. Federal Amounts."),
                embedded("12 Other than by cash or check. 12"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 12. Other than by cash or check. Column A. Federal Amounts."),
            embedded("12 Other than by cash or check. 12"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_70",
    type="money",
    mode="user_entry",
)
def gifts_other_than_by_cash_or_check_subtractions_line_12(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_subtractions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 12 Other than by cash or check. - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 12. Column B. Subtractions."),
                embedded("12 Other than by cash or check. 12"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 12. Column B. Subtractions."),
            embedded("12 Other than by cash or check. 12"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_71",
    type="money",
    mode="user_entry",
)
def gifts_other_than_by_cash_or_check_additions_line_12(context):
    amount = fact(
        context,
        "gifts_other_than_by_cash_or_check_additions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 12 Other than by cash or check. - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 12. Column C. Additions."),
                embedded("12 Other than by cash or check. 12"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 12. Column C. Additions."),
            embedded("12 Other than by cash or check. 12"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_72",
    type="money",
    mode="user_entry",
)
def gifts_carryover_from_prior_year_federal_amount_line_13(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_federal_amount",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 13 Carryover from prior year. - Column A Federal Amounts",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 13. Carryover from prior year. Column A. Federal Amounts."),
                embedded("13 Carryover from prior year. 13"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 13. Carryover from prior year. Column A. Federal Amounts."),
            embedded("13 Carryover from prior year. 13"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_73",
    type="money",
    mode="user_entry",
)
def gifts_carryover_from_prior_year_subtractions_line_13(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_subtractions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 13 Carryover from prior year. - Column B Subtractions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 13. Column B. Subtractions."),
                embedded("13 Carryover from prior year. 13"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 13. Column B. Subtractions."),
            embedded("13 Carryover from prior year. 13"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_4.field_74",
    type="money",
    mode="user_entry",
)
def gifts_carryover_from_prior_year_additions_line_13(context):
    amount = fact(
        context,
        "gifts_carryover_from_prior_year_additions",
        type="money",
        label="Part III Adjustments to Federal Itemized Deductions - Gifts to Charity 13 Carryover from prior year. - Column C Additions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Line 13. Column C. Additions."),
                embedded("13 Carryover from prior year. 13"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Line 13. Column C. Additions."),
            embedded("13 Carryover from prior year. 13"),
        ],
    )

@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_75", type="money", mode="calculated", provides="total_gifts_to_charity_federal_amount")
def total_gifts_to_charity_federal_amount_line_14(context):
    e1 = embedded("14 Add line 11 through line 13")
    e2 = embedded("Federal Amounts")
    a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_66", type="money")
    b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_69", type="money")
    c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_72", type="money")
    if a_raw is None and b_raw is None and c_raw is None:
        return no_value(evidence=[e1, e2])
    a = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_66", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_69", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_72", type="money", blank="zero")
    return value(a + b + c, evidence=[e1, e2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_76", type="money", mode="calculated", provides="ca_scheduleca540nr_total_gifts_to_charity_subtractions")
def total_gifts_to_charity_subtractions_line_14(context):
    e1 = embedded("14 Add line 11 through line 13")
    e2 = embedded("Subtractions")
    a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_67", type="money")
    b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_70", type="money")
    c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_73", type="money")
    if a_raw is None and b_raw is None and c_raw is None:
        return no_value(evidence=[e1, e2])
    a = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_67", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_70", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_73", type="money", blank="zero")
    return value(a + b + c, evidence=[e1, e2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_4.field_77", type="money", mode="calculated", provides="ca_scheduleca540nr_total_gifts_to_charity_additions")
def total_gifts_to_charity_additions_line_14(context):
    e1 = embedded("14 Add line 11 through line 13")
    e2 = embedded("Additions")
    a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_68", type="money")
    b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_71", type="money")
    c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_74", type="money")
    if a_raw is None and b_raw is None and c_raw is None:
        return no_value(evidence=[e1, e2])
    a = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_68", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_71", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_74", type="money", blank="zero")
    return value(a + b + c, evidence=[e1, e2])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_1", type="money", mode="user_entry")
def casualty_and_theft_losses_federal_amount_line_15(context):
    amount = fact(
        context,
        "casualty_and_theft_losses_federal_amount",
        type="money",
        label="Casualty or theft losses - federal amount",
        description="Part III line 15, Column A: casualty or theft loss(es) (other than net qualified disaster losses) from federal Schedule A (Form 1040)",
    )
    if amount is None:
        return no_value(evidence=[
            embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
            embedded("Attach federal Form 4684. See instructions"),
            embedded("Federal Amounts"),
        ])
    return value(amount, evidence=[
        embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
        embedded("Attach federal Form 4684. See instructions"),
        embedded("Federal Amounts"),
    ])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_2", type="money", mode="user_entry")
def casualty_and_theft_losses_subtractions_line_15(context):
    amount = fact(
        context,
        "casualty_and_theft_losses_subtractions",
        type="money",
        label="Casualty or theft losses - California subtraction",
        description="Part III line 15, Column B: amount by which the federal casualty/theft loss exceeds the California amount figured on a federal Form 4684 completed with California amounts",
    )
    if amount is None:
        return no_value(evidence=[
            embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
            embedded("Subtractions"),
            instruction("ca.source_documents.2025_540nr_ca_instructions.section_0028", "Enter\nthe diﬀerence between the federal and California amount in column B or column C."),
        ])
    return value(amount, evidence=[
        embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
        embedded("Subtractions"),
        instruction("ca.source_documents.2025_540nr_ca_instructions.section_0028", "Enter\nthe diﬀerence between the federal and California amount in column B or column C."),
    ])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_3", type="money", mode="user_entry")
def casualty_and_theft_losses_additions_line_15(context):
    amount = fact(
        context,
        "casualty_and_theft_losses_additions",
        type="money",
        label="Casualty or theft losses - California addition",
        description="Part III line 15, Column C: amount by which the California casualty/theft loss (federal Form 4684 completed with California amounts) exceeds the federal amount",
    )
    if amount is None:
        return no_value(evidence=[
            embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
            embedded("Additions"),
            instruction("ca.source_documents.2025_540nr_ca_instructions.section_0028", "Enter\nthe diﬀerence between the federal and California amount in column B or column C."),
        ])
    return value(amount, evidence=[
        embedded("15 Casualty or theft loss(es) (other than net qualified disaster losses)."),
        embedded("Additions"),
        instruction("ca.source_documents.2025_540nr_ca_instructions.section_0028", "Enter\nthe diﬀerence between the federal and California amount in column B or column C."),
    ])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_5.field_4', type='money', mode='user_entry')
def other_itemized_deductions_federal_amount_line_16(context):
    amount = fact(context, 'other_itemized_deductions_federal_amount', type='money', label='Part III Adjustments to Federal Itemized Deductions - Other Itemized Deductions 16 Other—from list in federal instructions - Column A Federal Amounts')
    evidence = [embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Federal Amounts')]
    if amount is None:
        return no_value(evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Federal Amounts')])
    return value(amount, evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Federal Amounts')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_5.field_5', type='money', mode='user_entry')
def other_itemized_deductions_subtractions_line_16(context):
    amount = fact(context, 'other_itemized_deductions_subtractions', type='money', label='Part III Adjustments to Federal Itemized Deductions - Other Itemized Deductions 16 Other—from list in federal instructions - Column B Subtractions')
    evidence = [embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Subtractions')]
    if amount is None:
        return no_value(evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Subtractions')])
    return value(amount, evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Subtractions')])

@field_rule(target='ca.source_documents.2025_540nr_ca.page_5.field_6', type='money', mode='user_entry')
def other_itemized_deductions_additions_line_16(context):
    amount = fact(context, 'other_itemized_deductions_additions', type='money', label='Part III Adjustments to Federal Itemized Deductions - Other Itemized Deductions 16 Other—from list in federal instructions - Column C Additions')
    evidence = [embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Additions')]
    if amount is None:
        return no_value(evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Additions')])
    return value(amount, evidence=[embedded('16 Other—from list in federal instructions'), embedded('16'), embedded('Additions')])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_7", type="money", mode="calculated", provides="itemized_deductions_subtotal_federal_amount")
def itemized_deductions_subtotal_federal_amount_line_17(context):
    e1 = embedded("17 Add lines 4, 7, 10, 14, 15, and 16 in columns A, B, and C")
    e2 = embedded("Federal Amounts")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_33", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_47", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_63", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_75", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_1", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_4", type="money")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None:
        return no_value(evidence=[e1, e2])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_33", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_47", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_63", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_75", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_1", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_4", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_8", type="money", mode="calculated", provides="itemized_deductions_subtotal_subtractions")
def itemized_deductions_subtotal_subtractions_line_17(context):
    e1 = embedded("17 Add lines 4, 7, 10, 14, 15, and 16 in columns A, B, and C")
    e2 = embedded("Subtractions")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_48", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_64", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_76", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_2", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_5", type="money")
    if r2 is None and r3 is None and r4 is None and r5 is None and r6 is None:
        return no_value(evidence=[e1, e2])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_48", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_64", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_76", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_2", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_5", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_9", type="money", mode="calculated", provides="itemized_deductions_subtotal_additions")
def itemized_deductions_subtotal_additions_line_17(context):
    e1 = embedded("17 Add lines 4, 7, 10, 14, 15, and 16 in columns A, B, and C")
    e2 = embedded("Additions")
    r1 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_34", type="money")
    r2 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_49", type="money")
    r3 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_65", type="money")
    r4 = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_77", type="money")
    r5 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_3", type="money")
    r6 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_6", type="money")
    if r1 is None and r2 is None and r3 is None and r4 is None and r5 is None and r6 is None:
        return no_value(evidence=[e1, e2])
    total = sum([
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_34", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_49", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_65", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_4.field_77", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_3", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_ca.page_5.field_6", type="money", blank="zero"),
    ])
    return value(total, evidence=[e1, e2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_10", type="money", mode="calculated", provides="itemized_deductions_subtotal")
def itemized_deductions_total_line_18(context):
    e1 = embedded("18 Total Combine line 17 column A less column B plus column C")
    a_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_7", type="money")
    b_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_8", type="money")
    c_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_9", type="money")
    if a_raw is None and b_raw is None and c_raw is None:
        return no_value(evidence=[e1])
    a = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_7", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_8", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_9", type="money", blank="zero")
    return value((a - b) + c, evidence=[e1])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_11", type="money", mode="user_entry")
def unreimbursed_employee_expenses_line_19(context):
    e1 = embedded("19 Unreimbursed employee expenses: job travel, union dues, job education, etc.")
    e2 = embedded("Attach federal Form 2106 if required. See instructions")
    e3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0030",
        "Enter the amount from line 10 of federal Form 2106 on line 19.",
    )
    amount = fact(
        context,
        "unreimbursed_employee_expenses",
        type="money",
        label="Unreimbursed employee expenses (federal Form 2106, line 10, California amounts)",
        description="Amount from line 10 of a federal Form 2106 prepared using California amounts (external federal form)",
    )
    if amount is None:
        return no_value(evidence=[e1, e2, e3])
    return value(amount, evidence=[e1, e2, e3])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_12", type="money", mode="user_entry")
def tax_preparation_fees_line_20(context):
    amount = fact(
        context,
        "tax_preparation_fees",
        type="money",
        label="Tax preparation fees",
        description="Fees you paid for preparation of your tax return, including electronic filing fees",
    )
    src = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0030",
        "Enter the fees you paid for preparation of your tax return, including fees paid for ﬁling your return electronically.",
    )
    if amount is None:
        return no_value(evidence=[embedded("20 Tax preparation fees."), src])
    return value(amount, evidence=[embedded("20 Tax preparation fees."), src])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_13", type="text", mode="user_entry")
def other_miscellaneous_deductions_type_line_21(context):
    kind = fact(
        context,
        "other_miscellaneous_deductions_type",
        type="text",
        label="Other expenses (investment, safe deposit box, etc.) - type",
        description="List the type of each other miscellaneous expense on line 21",
    )
    src = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0030",
        "List the type of each expense next to line 21 and enter the total of these expenses on line 21.",
    )
    if kind is None:
        return no_value(evidence=[embedded("21 Other expenses: investment, safe deposit box, etc. List type"), src])
    return value(kind, evidence=[embedded("21 Other expenses: investment, safe deposit box, etc. List type"), src])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_14", type="money", mode="user_entry")
def other_miscellaneous_deductions_amount_line_21(context):
    amount = fact(
        context,
        "other_miscellaneous_deductions_amount",
        type="money",
        label="Other expenses (investment, safe deposit box, etc.) - total amount",
        description="Total amount paid to produce or collect taxable income and manage or protect property held for earning income",
    )
    src = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0030",
        "List the type of each expense next to line 21 and enter the total of these expenses on line 21.",
    )
    if amount is None:
        return no_value(evidence=[embedded("21 Other expenses: investment, safe deposit box, etc. List type"), src])
    return value(amount, evidence=[embedded("21 Other expenses: investment, safe deposit box, etc. List type"), src])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_15", type="money", mode="calculated", provides="total_job_and_miscellaneous_expenses")
def total_job_and_miscellaneous_expenses_line_22(context):
    l19_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_11", type="money")
    l20_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_12", type="money")
    l21_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_14", type="money")
    ev = embedded("22 Add line 19 through line 21")
    if l19_raw is None and l20_raw is None and l21_raw is None:
        return no_value(evidence=[ev])
    l19 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_11", type="money", blank="zero")
    l20 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_12", type="money", blank="zero")
    l21 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_14", type="money", blank="zero")
    return value(l19 + l20 + l21, evidence=[ev])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_16", type="money", mode="calculated", provides="miscellaneous_deductions_federal_agi")
def miscellaneous_deductions_federal_agi_line_23(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI) from Form 540NR, line 13",
    )
    if agi is None:
        agi = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_24", type="money")
    ev = embedded("23 Enter amount from federal Form 1040 or 1040-SR, line 11b")
    if agi is None:
        return no_value(evidence=[ev])
    return value(agi, evidence=[ev])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_17", type="money", mode="calculated", provides="miscellaneous_deductions_agi_limitation")
def miscellaneous_deductions_agi_limitation_line_24(context):
    ev = embedded("24 Multiply line 23 by 2% (0.02). If less than zero, enter 0")
    line_23 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_16", type="money")
    if line_23 is None:
        return no_value(evidence=[ev])
    result = round_dollars(line_23 * 0.02)
    return value(max(result, dollars(0)), evidence=[ev])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_18", type="money", mode="calculated", provides="net_miscellaneous_deductions")
def net_miscellaneous_deductions_line_25(context):
    ev = embedded("25 Subtract line 24 from line 22. If line 24 is more than line 22, enter 0.")
    line_22 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_15", type="money")
    if line_22 is None:
        return no_value(evidence=[ev])
    line_24 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_17", type="money", blank="zero")
    if line_24 > line_22:
        return value(dollars(0), evidence=[ev])
    return value(line_22 - line_24, evidence=[ev])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_19", type="money", mode="calculated", provides="total_itemized_deductions")
def total_itemized_deductions_line_26(context):
    ev = embedded("26 Total Itemized Deductions Add line 18 and line 25.")
    l18_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_10", type="money")
    l25_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_18", type="money")
    if l18_raw is None and l25_raw is None:
        return no_value(evidence=[ev])
    l18 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_10", type="money", blank="zero")
    l25 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_18", type="money", blank="zero")
    return value(l18 + l25, evidence=[ev])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_20", type="text", mode="user_entry")
def other_itemized_deductions_adjustments_type_line_27(context):
    ev1 = embedded("27 Other adjustments. See instructions. Specify.")
    ev2 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0031",
        "Nontaxable income expenses – If, on federal Schedule A (Form 1040), you claim expenses related to producing\nincome taxed under federal law but not taxed by California, enter the amount as a negative number on line 27.",
    )
    kind = fact(
        context,
        "other_itemized_deductions_adjustments_type",
        type="text",
        label="Other itemized deduction adjustments - description",
        description="Specify the type of other adjustment on Part III line 27 (e.g., adoption cost credit, nontaxable income expenses, state legislator travel, utility loan interest)",
    )
    if kind is None:
        return no_value(evidence=[ev1, ev2])
    return value(kind, evidence=[ev1, ev2])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_21", type="money", mode="user_entry")
def other_itemized_deductions_adjustments_amount_line_27(context):
    ev1 = embedded("27 Other adjustments. See instructions. Specify.")
    ev2 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0031",
        "You may claim expenses related to producing income taxed by California law but not taxed under federal law by\nentering the amount as a positive number on line 27.",
    )
    amount = fact(
        context,
        "other_itemized_deductions_adjustments_amount",
        type="money",
        label="Other itemized deduction adjustments - amount",
        description="Part III line 27 amount; enter decreases (e.g., adoption cost credit claimed, nontaxable income expenses) as negative numbers and increases as positive numbers",
    )
    if amount is None:
        return no_value(evidence=[ev1, ev2])
    return value(amount, evidence=[ev1, ev2])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_22", type="money", mode="calculated", provides="total_itemized_deductions_combined")
def total_itemized_deductions_combined_line_28(context):
    ev = embedded("28 Combine line 26 and line 27.")
    l26_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_19", type="money")
    l27_raw = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_21", type="money")
    if l26_raw is None and l27_raw is None:
        return no_value(evidence=[ev])
    l26 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_19", type="money", blank="zero")
    l27 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_21", type="money", blank="zero")
    return value(l26 + l27, evidence=[ev])

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_23",
    type="money",
    mode="calculated",
    provides="schedule_ca_540nr_itemized_deductions_after_agi_limitation",
)
def california_itemized_deductions_after_agi_limitation_line_29(context):
    ev_form_q = embedded(
        "29 Is your federal AGI (Form 540NR, line 13) more than the amount shown below for your filing status?"
    )
    ev_form_no = embedded("No Transfer the amount on line 28 to line 29.")
    ev_form_yes = embedded(
        "Yes Complete the Itemized Deductions Worksheet in the instructions for Schedule CA (540NR), line 29"
    )
    ev_sec32_q = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0032",
        "Is the amount on Form 540NR, line 13 more than the amount shown below for your filing status?",
    )
    ev_sec32_branch = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0032",
        "NO\tTransfer the amount from line 28 to line 29. Do not complete the Itemized Deductions Worksheet.\n"
        "YES\tComplete the Itemized Deductions Worksheet at the end of this line instructions.",
    )
    ev_sec32_mil = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0032",
        "Military pay of a servicemember domiciled outside of California cannot be used to reduce the amount of this\n"
        "deduction. Modify your federal AGI used to compute this limitation by subtracting your military pay from federal\n"
        "AGI. Get FTB Pub. 1032 for more information.",
    )
    ev_ws_1 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "1. Amount from Schedule CA (540NR), Part III, line 28.",
    )
    ev_ws_2 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15 plus any gambling losses included\n"
        "on line 16, if applicable (or on Schedule A (Form 1040-NR), line 6 plus any investment interest expense and\n"
        "gambling losses included on line 7, as applicable).",
    )
    ev_ws_3 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "3. Subtract line 2 from line 1.\n\n"
        "If the result is zero, STOP. Enter the amount from line 1 above on Schedule CA (540NR), Part III, line 29.",
    )
    ev_ws_4 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "4. Multiply line 3 by 80% (.80).",
    )
    ev_ws_5 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "5. Enter the amount from Form 540NR, line 13.",
    )
    ev_ws_6 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "6. Enter the amount from line 29 instructions for your filing status.",
    )
    ev_ws_7 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "7. Subtract line 6 from line 5.\n\n"
        "If the result is zero or less, STOP. Enter the amount from line 1 above on Schedule CA (540NR), Part III, line 29.",
    )
    ev_ws_8 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "8. Multiply line 7 by 6% (.06).",
    )
    ev_ws_9 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "9. Compare line 4 and line 8. Enter the smaller amount here.",
    )
    ev_ws_10 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0033",
        "10. Total itemized deductions. Subtract line 9 from line 1.\n\n"
        "Enter the result here and on Schedule CA (540NR), Part III, line 29.",
    )

    line_28 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_5.field_22",
        type="money",
    )
    if line_28 is None:
        return no_value(evidence=[ev_form_q, ev_sec32_q, ev_sec32_branch])

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[ev_form_q, ev_sec32_q, ev_sec32_branch])

    threshold = lookup(
        context,
        "ca.scheduleca540nr.itemized_deductions_thresholds",
        keys=[filing_status],
        type="money",
        column="threshold_amount",
    )
    if threshold is None:
        return no_value(evidence=[ev_form_q, ev_sec32_q, ev_sec32_branch])

    federal_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI)",
        description="Federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (Form 540NR, line 13)",
    )
    if federal_agi is None:
        federal_agi = field(
            context,
            "ca.source_documents.2025_540nr_ca.page_4.field_24",
            type="money",
        )
    if federal_agi is None:
        return no_value(evidence=[ev_form_q, ev_sec32_q, ev_sec32_branch])

    taxpayer_domicile = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_9",
        type="text",
    )
    spouse_domicile = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_10",
        type="text",
    )
    taxpayer_military_stationed = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_11",
        type="text",
    )
    spouse_military_stationed = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_1.field_12",
        type="text",
    )
    taxpayer_non_ca_military = (
        taxpayer_military_stationed is not None
        and taxpayer_military_stationed != ""
        and taxpayer_domicile not in ("CA", "ca", "Ca", "cA")
    )
    spouse_non_ca_military = (
        spouse_military_stationed is not None
        and spouse_military_stationed != ""
        and spouse_domicile not in ("CA", "ca", "Ca", "cA")
    )

    modified_federal_agi = federal_agi
    if taxpayer_non_ca_military or spouse_non_ca_military:
        military_pay = fact(
            context,
            "military_pay_included_in_federal_agi",
            type="money",
            label="Military pay included in federal AGI",
            description="Military pay of a servicemember domiciled outside of California included in federal AGI (see FTB Pub. 1032)",
        )
        if military_pay is not None:
            modified_federal_agi = federal_agi - military_pay

    if modified_federal_agi <= threshold:
        return value(
            line_28,
            evidence=[
                ev_form_q,
                ev_form_no,
                ev_sec32_q,
                ev_sec32_branch,
                ev_sec32_mil,
            ],
        )

    ws_line_1 = line_28
    sched_a_line_4 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_33",
        type="money",
        blank="zero",
    )
    sched_a_line_9 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_60",
        type="money",
        blank="zero",
    )
    sched_a_line_15 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_5.field_1",
        type="money",
        blank="zero",
    )
    sched_a_line_16 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_5.field_4",
        type="money",
        blank="zero",
    )

    gambling_losses = dollars(0)
    if sched_a_line_16 > dollars(0):
        gambling_losses_input = fact(
            context,
            "federal_schedule_a_line_16_gambling_losses",
            type="money",
            label="Gambling losses included on federal Schedule A (Form 1040), line 16",
            description="Gambling losses included on federal Schedule A (Form 1040), line 16 (or Schedule A (Form 1040-NR), line 7)",
        )
        if gambling_losses_input is not None:
            gambling_losses = gambling_losses_input

    ws_line_2 = sched_a_line_4 + sched_a_line_9 + sched_a_line_15 + gambling_losses
    ws_line_3 = ws_line_1 - ws_line_2
    if ws_line_3 <= dollars(0):
        return value(
            ws_line_1,
            evidence=[
                ev_form_q,
                ev_form_yes,
                ev_sec32_q,
                ev_sec32_branch,
                ev_sec32_mil,
                ev_ws_1,
                ev_ws_2,
                ev_ws_3,
            ],
        )

    ws_line_4 = round_dollars(ws_line_3 * 0.80)
    ws_line_5 = modified_federal_agi
    ws_line_6 = threshold
    ws_line_7 = ws_line_5 - ws_line_6
    if ws_line_7 <= dollars(0):
        return value(
            ws_line_1,
            evidence=[
                ev_form_q,
                ev_form_yes,
                ev_sec32_q,
                ev_sec32_branch,
                ev_sec32_mil,
                ev_ws_1,
                ev_ws_2,
                ev_ws_3,
                ev_ws_4,
                ev_ws_5,
                ev_ws_6,
                ev_ws_7,
            ],
        )

    ws_line_8 = round_dollars(ws_line_7 * 0.06)
    ws_line_9 = min(ws_line_4, ws_line_8)
    ws_line_10 = ws_line_1 - ws_line_9
    return value(
        ws_line_10,
        evidence=[
            ev_form_q,
            ev_form_yes,
            ev_sec32_q,
            ev_sec32_branch,
            ev_sec32_mil,
            ev_ws_1,
            ev_ws_2,
            ev_ws_3,
            ev_ws_4,
            ev_ws_5,
            ev_ws_6,
            ev_ws_7,
            ev_ws_8,
            ev_ws_9,
            ev_ws_10,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_24",
    type="money",
    mode="calculated",
    provides="allowable_deductions",
)
def allowable_deductions_line_30(context):
    e_line_30 = embedded(
        "30 Enter the larger of the amount on line 29 or your standard deduction shown below:"
    )
    e_native = embedded(
        "Line 30 . Enter the larger of the amount on line 29 or your standard deduction shown below. Single, married or R D P filing separately. See instructions. $5,706 . Married or R D P filing jointly, head of household, or qualifying surviving spouse or R D P $11,412 ."
    )
    i_mfs = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0034",
        "If your ﬁling status is married/RDP ﬁling separately and your spouse itemizes, enter the amount from line 29 (even if\n"
        "the standard deduction is larger).",
    )
    i_dep = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0032",
        "Also, if someone else can claim you as a dependent, claim the greater of the standard deduction or your itemized\n"
        "deductions. See the \"California Standard Deduction Worksheet for Dependents\" in your California 540NR Booklet\n"
        "to figure your standard deduction.",
    )

    line_29 = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_5.field_23",
        type="money",
        blank="zero",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[e_line_30, e_native])

    mfs_force_standard = False
    if filing_status == "married_filing_separately":
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
        )
        if spouse_itemizes is True:
            return value(line_29, evidence=[e_line_30, e_native, i_mfs])
        mfs_force_standard = True

    if filing_status in ("single", "married_filing_separately"):
        standard_deduction = dollars(5706)
    else:
        standard_deduction = dollars(11412)

    can_be_claimed = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Can someone claim you (or your spouse/RDP) as a dependent?",
    )
    if can_be_claimed is True:
        earned_income = fact(
            context,
            "dependent_standard_deduction_earned_income",
            type="money",
            label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
        )
        if earned_income is None:
            wages_fb = fact(
                context,
                "wages_salaries_tips",
                type="money",
                label="Wages, salaries, tips, etc.",
            )
            if wages_fb is not None and wages_fb > dollars(0):
                earned_income = wages_fb + dollars(450)
        ws_line_1 = (
            round_dollars(earned_income) if earned_income is not None else dollars(0)
        )
        ws_line_2 = dollars(1350)
        ws_line_3 = max(ws_line_1, ws_line_2)
        ws_line_4 = standard_deduction
        dependent_standard_deduction = min(ws_line_3, ws_line_4)
        if mfs_force_standard:
            return value(
                dependent_standard_deduction,
                evidence=[e_line_30, e_native, i_mfs, i_dep],
            )
        return value(
            max(line_29, dependent_standard_deduction),
            evidence=[e_line_30, e_native, i_dep],
        )

    if mfs_force_standard:
        return value(
            standard_deduction,
            evidence=[e_line_30, e_native, i_mfs],
        )
    return value(
        max(line_29, standard_deduction),
        evidence=[e_line_30, e_native],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_25",
    type="money",
    mode="copied",
)
def part_iv_california_agi_line_1(context):
    e1 = embedded("Part Four.")
    e2 = embedded(
        "California AGI Enter your California AGI from Part II, line 27, column E"
    )
    i1 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0035",
        "Enter your California AGI from Part II, line 27, column E.",
    )
    ca_agi = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_28",
        type="money",
    )
    if ca_agi is None:
        return no_value(evidence=[e1, e2, i1])
    return value(ca_agi, evidence=[e1, e2, i1])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_26",
    type="money",
    mode="copied",
)
def part_iv_deductions_line_2(context):
    e1 = embedded("Part Four.")
    e2 = embedded("Enter your deductions from line 30")
    deductions = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_5.field_24",
        type="money",
    )
    if deductions is None:
        return no_value(evidence=[e1, e2])
    return value(deductions, evidence=[e1, e2])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_27",
    type="text",
    mode="calculated",
    provides="ca_deduction_percentage_integer_part",
)
def part_iv_deduction_percentage_integer_part_line_3(context):
    e1 = embedded(
        "Deduction Percentage Divide Part II, line 27, column E by Part II, line 27, column D. Carry the decimal"
    )
    e2 = embedded(
        "to four places. If the result is greater than 1.0000, enter 1.0000. If less than zero, enter -0-"
    )
    e3 = embedded(
        "Line 3 . Deduction Percentage. Divide Part two, line 27, column E by Part two, line 27, column D. Carry the decimal  to four places. If the result is greater than 1.0000, enter 1.0000 . If less than zero, enter 0 . Enter one digit before the decimal point."
    )
    i1 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0035",
        "Divide Part II, line 27, column E by Part II, line 27, column D. Carry the decimal to four places. This number may not\n"
        "be greater than 1.0000. If the result is greater than 1.0000, enter 1.0000.",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_28",
        type="money",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_27",
        type="money",
    )
    if col_e is None or col_d is None or col_d == dollars(0):
        return no_value(evidence=[e1, e2, e3, i1])

    rounded = round_rate(col_e / col_d, 4)
    capped = min(max(rounded, 0), 1)
    if capped >= 1:
        return value(text("1"), evidence=[e1, e2, e3, i1])
    return value(text("0"), evidence=[e1, e2, e3, i1])


@field_rule(
    target="ca.source_documents.2025_540nr_ca.page_5.field_28",
    type="text",
    mode="calculated",
    provides="ca_deduction_percentage_fractional_part",
)
def part_iv_deduction_percentage_fractional_part_line_3(context):
    e1 = embedded(
        "Deduction Percentage Divide Part II, line 27, column E by Part II, line 27, column D. Carry the decimal"
    )
    e2 = embedded(
        "to four places. If the result is greater than 1.0000, enter 1.0000. If less than zero, enter -0-"
    )
    e3 = embedded(
        "Line 3 . Deduction Percentage. Enter 4 digits after the decimal point."
    )
    i1 = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0035",
        "Divide Part II, line 27, column E by Part II, line 27, column D. Carry the decimal to four places. This number may not\n"
        "be greater than 1.0000. If the result is greater than 1.0000, enter 1.0000.",
    )
    col_e = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_28",
        type="money",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_540nr_ca.page_4.field_27",
        type="money",
    )
    if col_e is None or col_d is None or col_d == dollars(0):
        return no_value(evidence=[e1, e2, e3, i1])

    rounded = round_rate(col_e / col_d, 4)
    capped = min(max(rounded, 0), 1)
    if capped <= 0 or capped >= 1:
        return value(text("0000"), evidence=[e1, e2, e3, i1])

    scaled = capped
    for _ in (1, 1, 1, 1):
        scaled = sum(
            (
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
                scaled,
            )
        )
    frac_int = whole_number(round_rate(scaled, 0))
    digits = (
        digit(frac_int, 1, 4)
        + digit(frac_int, 2, 4)
        + digit(frac_int, 3, 4)
        + digit(frac_int, 4, 4)
    )
    return value(text(digits), evidence=[e1, e2, e3, i1])

@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_29", type="money", mode="calculated", provides="ca_itemized_or_standard_deductions")
def part_iv_line_4_ca_itemized_or_standard_deductions(context):
    ev_line = embedded("California Itemized/Standard Deductions Multiply line 2 by the percentage on line 3")
    ev_four = embedded("4")
    ev_pct = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0035",
        "Divide Part II, line 27, column E by Part II, line 27, column D. Carry the decimal to four places. This number may not\nbe greater than 1.0000. If the result is greater than 1.0000, enter 1.0000.",
    )
    ev_ten = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0017",
        "Subtract line 26 from Section B, line 10 in column E.",
    )
    line_2 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_26", type="money")
    col_e = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_28", type="money")
    col_d = field(context, "ca.source_documents.2025_540nr_ca.page_4.field_27", type="money")
    if line_2 is None or col_e is None or col_d is None or col_d == dollars(0):
        return no_value(evidence=[ev_line, ev_pct])
    ratio = col_e / col_d
    if ratio > 1:
        ratio = 1
    if ratio < 0:
        ratio = 0
    scale = 1
    for i in range(4):
        scale = scale * 10
    scaled = round_dollars(dollars(ratio * scale))
    pct = scaled / dollars(scale)
    return value(round_dollars(line_2 * pct), evidence=[ev_line, ev_four, ev_pct, ev_ten])


@field_rule(target="ca.source_documents.2025_540nr_ca.page_5.field_30", type="money", mode="calculated", provides="california_taxable_income")
def part_iv_line_5_california_taxable_income(context):
    ev_line = embedded("California Taxable Income Subtract line 4 from line 1. Transfer this amount to Form 540NR, line 35. If less than\nzero, enter -0-")
    ev_ins = instruction(
        "ca.source_documents.2025_540nr_ca_instructions.section_0035",
        "Subtract line 4 from line 1. If less than zero, enter -0-. Enter this amount on Form 540NR, line 35.",
    )
    line_1 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_25", type="money")
    if line_1 is None:
        return no_value(evidence=[ev_line, ev_ins])
    line_4 = field(context, "ca.source_documents.2025_540nr_ca.page_5.field_29", type="money", blank="zero")
    result = line_1 - line_4
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[ev_line, ev_ins])
