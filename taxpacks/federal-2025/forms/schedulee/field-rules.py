@field_rule(
    target="federal.source_documents.f1040se.page_1.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    if name is None:
        return no_value(evidence=[embedded("Name(s) shown on return")])
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Your social security number")])
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_3",
    type="choice",
    mode="choice",
)
def payments_requiring_1099_yes(context):
    selected = choice(
        context,
        "made_payments_requiring_1099",
        label="Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions"),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_4",
    type="choice",
    mode="choice",
)
def payments_requiring_1099_no(context):
    selected = choice(
        context,
        "made_payments_requiring_1099",
        label="Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions"),
            embedded("No"),
        ]
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_5",
    type="choice",
    mode="choice",
)
def filed_required_1099_yes(context):
    line_a = choice(
        context,
        "made_payments_requiring_1099",
        label="Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if line_a != "yes":
        return no_value(
            evidence=[
                embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
                embedded("Yes"),
            ]
        )
    selected = choice(
        context,
        "filed_required_1099",
        label="If \u201cYes,\u201d did you or will you file required Form(s) 1099?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_6",
    type="choice",
    mode="choice",
)
def filed_required_1099_no(context):
    line_a = choice(
        context,
        "made_payments_requiring_1099",
        label="Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if line_a != "yes":
        return no_value(
            evidence=[
                embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
                embedded("No"),
            ]
        )
    selected = choice(
        context,
        "filed_required_1099",
        label="If \u201cYes,\u201d did you or will you file required Form(s) 1099?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("If \u201cYes,\u201d did you or will you file required Form(s) 1099?"),
            embedded("No"),
        ]
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_7",
    type="text",
    mode="user_entry",
)
def rental_property_address_property_a(context):
    address = fact(
        context,
        "rental_property_address.property_a",
        type="text",
        label="Physical address of each property (street, city, state, ZIP code) A",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded("Physical address of each property (street, city, state, ZIP code)"),
            ]
        )
    return value(
        address,
        evidence=[
            embedded("Physical address of each property (street, city, state, ZIP code)"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_8",
    type="text",
    mode="user_entry",
)
def rental_property_address_property_b(context):
    address = fact(
        context,
        "rental_property_address.property_b",
        type="text",
        label="Physical address of each property (street, city, state, ZIP code) B",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded("Physical address of each property (street, city, state, ZIP code)"),
            ]
        )
    return value(
        address,
        evidence=[
            embedded("Physical address of each property (street, city, state, ZIP code)"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_9",
    type="text",
    mode="user_entry",
)
def rental_property_address_property_c(context):
    address = fact(
        context,
        "rental_property_address.property_c",
        type="text",
        label="Physical address of each property (street, city, state, ZIP code) C",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded("Physical address of each property (street, city, state, ZIP code)"),
            ]
        )
    return value(
        address,
        evidence=[
            embedded("Physical address of each property (street, city, state, ZIP code)"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_10",
    type="text",
    mode="user_entry",
)
def property_type_code_property_a(context):
    code = fact(
        context,
        "property_type_code.property_a",
        type="text",
        label="Type of Property (from list below) A",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Type of Property"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Type of Property"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_11",
    type="text",
    mode="user_entry",
)
def property_type_code_property_b(context):
    code = fact(
        context,
        "property_type_code.property_b",
        type="text",
        label="Type of Property (from list below) B",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Type of Property"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Type of Property"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_12",
    type="text",
    mode="user_entry",
)
def property_type_code_property_c(context):
    code = fact(
        context,
        "property_type_code.property_c",
        type="text",
        label="Type of Property (from list below) C",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Type of Property"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Type of Property"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_13",
    type="whole_number",
    mode="user_entry",
)
def fair_rental_days_property_a(context):
    days = fact(
        context,
        "fair_rental_days.property_a",
        type="whole_number",
        label="Fair Rental Days A",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Fair Rental"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Fair Rental"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_14",
    type="whole_number",
    mode="user_entry",
)
def personal_use_days_property_a(context):
    days = fact(
        context,
        "personal_use_days.property_a",
        type="whole_number",
        label="Personal Use Days A",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Personal Use"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Personal Use"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_15",
    type="boolean",
    mode="user_entry",
)
def qualified_joint_venture_property_a(context):
    is_qjv = fact(
        context,
        "qualified_joint_venture.property_a",
        type="boolean",
        label="Check the QJV box only if you meet the requirements to file as a qualified joint venture A",
    )
    if is_qjv is None:
        return no_value(
            evidence=[
                embedded("QJV"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
                ),
            ]
        )
    return value(
        is_qjv,
        evidence=[
            embedded("QJV"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_16",
    type="whole_number",
    mode="user_entry",
)
def fair_rental_days_property_b(context):
    days = fact(
        context,
        "fair_rental_days.property_b",
        type="whole_number",
        label="Fair Rental Days B",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Fair Rental"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Fair Rental"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_17",
    type="whole_number",
    mode="user_entry",
)
def personal_use_days_property_b(context):
    days = fact(
        context,
        "personal_use_days.property_b",
        type="whole_number",
        label="Personal Use Days B",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Personal Use"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Personal Use"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_18",
    type="boolean",
    mode="user_entry",
)
def qualified_joint_venture_property_b(context):
    is_qjv = fact(
        context,
        "qualified_joint_venture.property_b",
        type="boolean",
        label="Check the QJV box only if you meet the requirements to file as a qualified joint venture B",
    )
    if is_qjv is None:
        return no_value(
            evidence=[
                embedded("QJV"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
                ),
            ]
        )
    return value(
        is_qjv,
        evidence=[
            embedded("QJV"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_19",
    type="whole_number",
    mode="user_entry",
)
def fair_rental_days_property_c(context):
    days = fact(
        context,
        "fair_rental_days.property_c",
        type="whole_number",
        label="Fair Rental Days C",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Fair Rental"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Fair Rental"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_20",
    type="whole_number",
    mode="user_entry",
)
def personal_use_days_property_c(context):
    days = fact(
        context,
        "personal_use_days.property_c",
        type="whole_number",
        label="Personal Use Days C",
    )
    if days is None:
        return no_value(
            evidence=[
                embedded("Personal Use"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
                ),
            ]
        )
    return value(
        days,
        evidence=[
            embedded("Personal Use"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "For each property listed on line 1a, report the number of days\nin the year each property was rented at fair rental value and the\nnumber of days of personal use.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def qualified_joint_venture_property_c(context):
    is_qjv = fact(
        context,
        "qualified_joint_venture.property_c",
        type="boolean",
        label="Check the QJV box only if you meet the requirements to file as a qualified joint venture C",
    )
    if is_qjv is None:
        return no_value(
            evidence=[
                embedded("QJV"),
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
                ),
            ]
        )
    return value(
        is_qjv,
        evidence=[
            embedded("QJV"),
            instruction(
                "federal.source_documents.i1040se.section_0022",
                "Check the box for “QJV” if you owned the property as a\nmember of a QJV reporting income not subject to\nself-employment tax.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_22",
    type="text",
    mode="user_entry",
)
def other_property_type_description(context):
    desc = fact(
        context,
        "other_property_type_description",
        type="text",
        label="Type of Property: 8 Other (describe)",
    )
    if desc is None:
        return no_value(
            evidence=[
                embedded("8 Other (describe)"),
                instruction(
                    "federal.source_documents.i1040se.section_0021",
                    "Other. Enter code “8” if the property is not one of the other types\nlisted on the form. Attach a statement to your return describing\nthe property.",
                ),
            ]
        )
    return value(
        desc,
        evidence=[
            embedded("8 Other (describe)"),
            instruction(
                "federal.source_documents.i1040se.section_0021",
                "Other. Enter code “8” if the property is not one of the other types\nlisted on the form. Attach a statement to your return describing\nthe property.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_23",
    type="money",
    mode="user_entry",
)
def rents_received_property_a(context):
    rents = fact(
        context,
        "rents_received.property_a",
        type="money",
        label="Rents received A",
    )
    if rents is None:
        return no_value(
            evidence=[
                embedded("Rents received"),
                instruction(
                    "federal.source_documents.i1040se.section_0023",
                    "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
                ),
            ]
        )
    return value(
        rents,
        evidence=[
            embedded("Rents received"),
            instruction(
                "federal.source_documents.i1040se.section_0023",
                "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_24",
    type="money",
    mode="user_entry",
)
def rents_received_property_b(context):
    rents = fact(
        context,
        "rents_received.property_b",
        type="money",
        label="Rents received B",
    )
    if rents is None:
        return no_value(
            evidence=[
                embedded("Rents received"),
                instruction(
                    "federal.source_documents.i1040se.section_0023",
                    "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
                ),
            ]
        )
    return value(
        rents,
        evidence=[
            embedded("Rents received"),
            instruction(
                "federal.source_documents.i1040se.section_0023",
                "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_25",
    type="money",
    mode="user_entry",
)
def rents_received_property_c(context):
    rents = fact(
        context,
        "rents_received.property_c",
        type="money",
        label="Rents received C",
    )
    if rents is None:
        return no_value(
            evidence=[
                embedded("Rents received"),
                instruction(
                    "federal.source_documents.i1040se.section_0023",
                    "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
                ),
            ]
        )
    return value(
        rents,
        evidence=[
            embedded("Rents received"),
            instruction(
                "federal.source_documents.i1040se.section_0023",
                "If you received rental income from real estate (including personal\nproperty leased with real estate), report the income on line 3.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_26",
    type="money",
    mode="user_entry",
)
def royalties_received_property_a(context):
    royalties = fact(
        context,
        "royalties_received.property_a",
        type="money",
        label="Royalties received A",
    )
    if royalties is None:
        return no_value(
            evidence=[
                embedded("Royalties received"),
                instruction(
                    "federal.source_documents.i1040se.section_0024",
                    "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
                ),
            ]
        )
    return value(
        royalties,
        evidence=[
            embedded("Royalties received"),
            instruction(
                "federal.source_documents.i1040se.section_0024",
                "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_27",
    type="money",
    mode="user_entry",
)
def royalties_received_property_b(context):
    royalties = fact(
        context,
        "royalties_received.property_b",
        type="money",
        label="Royalties received B",
    )
    if royalties is None:
        return no_value(
            evidence=[
                embedded("Royalties received"),
                instruction(
                    "federal.source_documents.i1040se.section_0024",
                    "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
                ),
            ]
        )
    return value(
        royalties,
        evidence=[
            embedded("Royalties received"),
            instruction(
                "federal.source_documents.i1040se.section_0024",
                "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_28",
    type="money",
    mode="user_entry",
)
def royalties_received_property_c(context):
    royalties = fact(
        context,
        "royalties_received.property_c",
        type="money",
        label="Royalties received C",
    )
    if royalties is None:
        return no_value(
            evidence=[
                embedded("Royalties received"),
                instruction(
                    "federal.source_documents.i1040se.section_0024",
                    "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
                ),
            ]
        )
    return value(
        royalties,
        evidence=[
            embedded("Royalties received"),
            instruction(
                "federal.source_documents.i1040se.section_0024",
                "Report on line 4 royalties from oil, gas, or mineral properties (not\nincluding operating interests); copyrights; name, image, and\nlikeness (NIL) rights (such as licensing and merchandising\nagreements); and patents.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_29",
    type="money",
    mode="user_entry",
)
def advertising_expense_property_a(context):
    amount = fact(
        context,
        "advertising_expense.property_a",
        type="money",
        label="Advertising A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Advertising"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Advertising"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_30",
    type="money",
    mode="user_entry",
)
def advertising_expense_property_b(context):
    amount = fact(
        context,
        "advertising_expense.property_b",
        type="money",
        label="Advertising B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Advertising"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Advertising"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_31",
    type="money",
    mode="user_entry",
)
def advertising_expense_property_c(context):
    amount = fact(
        context,
        "advertising_expense.property_c",
        type="money",
        label="Advertising C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Advertising"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Advertising"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_32",
    type="money",
    mode="user_entry",
)
def auto_and_travel_expense_property_a(context):
    amount = fact(
        context,
        "auto_and_travel_expense.property_a",
        type="money",
        label="Auto and travel (see instructions) A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Auto and travel (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0026",
                    "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Auto and travel (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0026",
                "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_33",
    type="money",
    mode="user_entry",
)
def auto_and_travel_expense_property_b(context):
    amount = fact(
        context,
        "auto_and_travel_expense.property_b",
        type="money",
        label="Auto and travel (see instructions) B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Auto and travel (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0026",
                    "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Auto and travel (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0026",
                "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_34",
    type="money",
    mode="user_entry",
)
def auto_and_travel_expense_property_c(context):
    amount = fact(
        context,
        "auto_and_travel_expense.property_c",
        type="money",
        label="Auto and travel (see instructions) C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Auto and travel (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0026",
                    "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Auto and travel (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0026",
                "You can deduct ordinary and necessary auto and travel\nexpenses related to your rental activities, including 50% of meal\nexpenses incurred while traveling away from home.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_35",
    type="money",
    mode="user_entry",
)
def cleaning_and_maintenance_expense_property_a(context):
    amount = fact(
        context,
        "cleaning_and_maintenance_expense.property_a",
        type="money",
        label="Cleaning and maintenance A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Cleaning and maintenance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Cleaning and maintenance"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_36",
    type="money",
    mode="user_entry",
)
def cleaning_and_maintenance_expense_property_b(context):
    amount = fact(
        context,
        "cleaning_and_maintenance_expense.property_b",
        type="money",
        label="Cleaning and maintenance B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Cleaning and maintenance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Cleaning and maintenance"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_37",
    type="money",
    mode="user_entry",
)
def cleaning_and_maintenance_expense_property_c(context):
    amount = fact(
        context,
        "cleaning_and_maintenance_expense.property_c",
        type="money",
        label="Cleaning and maintenance C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Cleaning and maintenance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Cleaning and maintenance"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_38",
    type="money",
    mode="user_entry",
)
def commissions_expense_property_a(context):
    amount = fact(
        context,
        "commissions_expense.property_a",
        type="money",
        label="Commissions A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Commissions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Commissions"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_39",
    type="money",
    mode="user_entry",
)
def commissions_expense_property_b(context):
    amount = fact(
        context,
        "commissions_expense.property_b",
        type="money",
        label="Commissions B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Commissions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Commissions"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_40",
    type="money",
    mode="user_entry",
)
def commissions_expense_property_c(context):
    amount = fact(
        context,
        "commissions_expense.property_c",
        type="money",
        label="Commissions C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Commissions"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Commissions"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_41",
    type="money",
    mode="user_entry",
)
def insurance_expense_property_a(context):
    amount = fact(
        context,
        "insurance_expense.property_a",
        type="money",
        label="Insurance A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Insurance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Insurance"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_42",
    type="money",
    mode="user_entry",
)
def insurance_expense_property_b(context):
    amount = fact(
        context,
        "insurance_expense.property_b",
        type="money",
        label="Insurance B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Insurance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Insurance"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_43",
    type="money",
    mode="user_entry",
)
def insurance_expense_property_c(context):
    amount = fact(
        context,
        "insurance_expense.property_c",
        type="money",
        label="Insurance C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Insurance"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Insurance"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_44",
    type="money",
    mode="user_entry",
)
def legal_and_professional_fees_expense_property_a(context):
    amount = fact(
        context,
        "legal_and_professional_fees_expense.property_a",
        type="money",
        label="Legal and other professional fees A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Legal and other professional fees"),
                instruction(
                    "federal.source_documents.i1040se.section_0027",
                    "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Legal and other professional fees"),
            instruction(
                "federal.source_documents.i1040se.section_0027",
                "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_45",
    type="money",
    mode="user_entry",
)
def legal_and_professional_fees_expense_property_b(context):
    amount = fact(
        context,
        "legal_and_professional_fees_expense.property_b",
        type="money",
        label="Legal and other professional fees B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Legal and other professional fees"),
                instruction(
                    "federal.source_documents.i1040se.section_0027",
                    "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Legal and other professional fees"),
            instruction(
                "federal.source_documents.i1040se.section_0027",
                "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_46",
    type="money",
    mode="user_entry",
)
def legal_and_professional_fees_expense_property_c(context):
    amount = fact(
        context,
        "legal_and_professional_fees_expense.property_c",
        type="money",
        label="Legal and other professional fees C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Legal and other professional fees"),
                instruction(
                    "federal.source_documents.i1040se.section_0027",
                    "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Legal and other professional fees"),
            instruction(
                "federal.source_documents.i1040se.section_0027",
                "Include on line 10 fees for tax advice and the preparation of tax\nforms related to your rental real estate or royalty properties.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_47",
    type="money",
    mode="user_entry",
)
def management_fees_expense_property_a(context):
    amount = fact(
        context,
        "management_fees_expense.property_a",
        type="money",
        label="Management fees A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Management fees"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Management fees"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_48",
    type="money",
    mode="user_entry",
)
def management_fees_expense_property_b(context):
    amount = fact(
        context,
        "management_fees_expense.property_b",
        type="money",
        label="Management fees B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Management fees"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Management fees"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_49",
    type="money",
    mode="user_entry",
)
def management_fees_expense_property_c(context):
    amount = fact(
        context,
        "management_fees_expense.property_c",
        type="money",
        label="Management fees C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Management fees"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Management fees"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_50",
    type="money",
    mode="user_entry",
)
def mortgage_interest_expense_property_a(context):
    amount = fact(
        context,
        "mortgage_interest_expense.property_a",
        type="money",
        label="Mortgage interest paid to banks, etc. (see instructions) A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Mortgage interest paid to banks, etc. (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Mortgage interest paid to banks, etc. (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_51",
    type="money",
    mode="user_entry",
)
def mortgage_interest_expense_property_b(context):
    amount = fact(
        context,
        "mortgage_interest_expense.property_b",
        type="money",
        label="Mortgage interest paid to banks, etc. (see instructions) B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Mortgage interest paid to banks, etc. (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Mortgage interest paid to banks, etc. (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_52",
    type="money",
    mode="user_entry",
)
def mortgage_interest_expense_property_c(context):
    amount = fact(
        context,
        "mortgage_interest_expense.property_c",
        type="money",
        label="Mortgage interest paid to banks, etc. (see instructions) C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Mortgage interest paid to banks, etc. (see instructions)"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Mortgage interest paid to banks, etc. (see instructions)"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "If you have a mortgage on your rental property,\nenter on line 12 the amount of interest you paid for 2025 to banks\nor other financial institutions.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_53",
    type="money",
    mode="user_entry",
)
def other_interest_expense_property_a(context):
    amount = fact(
        context,
        "other_interest_expense.property_a",
        type="money",
        label="Other interest A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other interest"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other interest"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_54",
    type="money",
    mode="user_entry",
)
def other_interest_expense_property_b(context):
    amount = fact(
        context,
        "other_interest_expense.property_b",
        type="money",
        label="Other interest B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other interest"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other interest"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_55",
    type="money",
    mode="user_entry",
)
def other_interest_expense_property_c(context):
    amount = fact(
        context,
        "other_interest_expense.property_c",
        type="money",
        label="Other interest C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other interest"),
                instruction(
                    "federal.source_documents.i1040se.section_0028",
                    "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other interest"),
            instruction(
                "federal.source_documents.i1040se.section_0028",
                "Note: If the recipient was not a financial institution or you did not\nreceive a Form 1098 from the recipient, report your deductible\nmortgage interest on line 13.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_56",
    type="money",
    mode="user_entry",
)
def repairs_expense_property_a(context):
    amount = fact(
        context,
        "repairs_expense.property_a",
        type="money",
        label="Repairs A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Repairs"),
                instruction(
                    "federal.source_documents.i1040se.section_0029",
                    "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Repairs"),
            instruction(
                "federal.source_documents.i1040se.section_0029",
                "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_57",
    type="money",
    mode="user_entry",
)
def repairs_expense_property_b(context):
    amount = fact(
        context,
        "repairs_expense.property_b",
        type="money",
        label="Repairs B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Repairs"),
                instruction(
                    "federal.source_documents.i1040se.section_0029",
                    "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Repairs"),
            instruction(
                "federal.source_documents.i1040se.section_0029",
                "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_58",
    type="money",
    mode="user_entry",
)
def repairs_expense_property_c(context):
    amount = fact(
        context,
        "repairs_expense.property_c",
        type="money",
        label="Repairs C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Repairs"),
                instruction(
                    "federal.source_documents.i1040se.section_0029",
                    "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Repairs"),
            instruction(
                "federal.source_documents.i1040se.section_0029",
                "You can deduct the amounts paid for repairs and maintenance.\nHowever, you cannot deduct the cost of improvements.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_59",
    type="money",
    mode="user_entry",
)
def supplies_expense_property_a(context):
    amount = fact(
        context,
        "supplies_expense.property_a",
        type="money",
        label="Supplies A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Supplies"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Supplies"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_60",
    type="money",
    mode="user_entry",
)
def supplies_expense_property_b(context):
    amount = fact(
        context,
        "supplies_expense.property_b",
        type="money",
        label="Supplies B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Supplies"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Supplies"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_61",
    type="money",
    mode="user_entry",
)
def supplies_expense_property_c(context):
    amount = fact(
        context,
        "supplies_expense.property_c",
        type="money",
        label="Supplies C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Supplies"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Supplies"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_62",
    type="money",
    mode="user_entry",
)
def taxes_expense_property_a(context):
    amount = fact(
        context,
        "taxes_expense.property_a",
        type="money",
        label="Taxes A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxes"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxes"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_63",
    type="money",
    mode="user_entry",
)
def taxes_expense_property_b(context):
    amount = fact(
        context,
        "taxes_expense.property_b",
        type="money",
        label="Taxes B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxes"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxes"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_64",
    type="money",
    mode="user_entry",
)
def taxes_expense_property_c(context):
    amount = fact(
        context,
        "taxes_expense.property_c",
        type="money",
        label="Taxes C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxes"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxes"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_65",
    type="money",
    mode="user_entry",
)
def utilities_expense_property_a(context):
    amount = fact(
        context,
        "utilities_expense.property_a",
        type="money",
        label="Utilities A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Utilities"),
                instruction(
                    "federal.source_documents.i1040se.section_0030",
                    "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Utilities"),
            instruction(
                "federal.source_documents.i1040se.section_0030",
                "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_66",
    type="money",
    mode="user_entry",
)
def utilities_expense_property_b(context):
    amount = fact(
        context,
        "utilities_expense.property_b",
        type="money",
        label="Utilities B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Utilities"),
                instruction(
                    "federal.source_documents.i1040se.section_0030",
                    "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Utilities"),
            instruction(
                "federal.source_documents.i1040se.section_0030",
                "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_67",
    type="money",
    mode="user_entry",
)
def utilities_expense_property_c(context):
    amount = fact(
        context,
        "utilities_expense.property_c",
        type="money",
        label="Utilities C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Utilities"),
                instruction(
                    "federal.source_documents.i1040se.section_0030",
                    "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Utilities"),
            instruction(
                "federal.source_documents.i1040se.section_0030",
                "You can deduct the cost of ordinary and necessary telephone\ncalls related to your rental activities or royalty income (for\nexample, calls to the renter).",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_68",
    type="money",
    mode="user_entry",
)
def depreciation_or_depletion_expense_property_a(context):
    amount = fact(
        context,
        "depreciation_or_depletion_expense.property_a",
        type="money",
        label="Depreciation expense or depletion A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Depreciation expense or depletion"),
                instruction(
                    "federal.source_documents.i1040se.section_0031",
                    "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Depreciation expense or depletion"),
            instruction(
                "federal.source_documents.i1040se.section_0031",
                "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_69",
    type="money",
    mode="user_entry",
)
def depreciation_or_depletion_expense_property_b(context):
    amount = fact(
        context,
        "depreciation_or_depletion_expense.property_b",
        type="money",
        label="Depreciation expense or depletion B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Depreciation expense or depletion"),
                instruction(
                    "federal.source_documents.i1040se.section_0031",
                    "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Depreciation expense or depletion"),
            instruction(
                "federal.source_documents.i1040se.section_0031",
                "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_70",
    type="money",
    mode="user_entry",
)
def depreciation_or_depletion_expense_property_c(context):
    amount = fact(
        context,
        "depreciation_or_depletion_expense.property_c",
        type="money",
        label="Depreciation expense or depletion C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Depreciation expense or depletion"),
                instruction(
                    "federal.source_documents.i1040se.section_0031",
                    "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Depreciation expense or depletion"),
            instruction(
                "federal.source_documents.i1040se.section_0031",
                "See the Instructions for Form 4562 to figure the amount of\ndepreciation to enter on line 18.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_71",
    type="text",
    mode="user_entry",
)
def other_expenses_description(context):
    desc = fact(
        context,
        "other_expenses_description",
        type="text",
        label="Other (list)",
    )
    if desc is None:
        return no_value(
            evidence=[
                embedded("Other (list)"),
                instruction(
                    "federal.source_documents.i1040se.section_0032",
                    "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
                ),
            ]
        )
    return value(
        desc,
        evidence=[
            embedded("Other (list)"),
            instruction(
                "federal.source_documents.i1040se.section_0032",
                "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_72",
    type="money",
    mode="user_entry",
)
def other_expenses_amount_property_a(context):
    amount = fact(
        context,
        "other_expenses_amount.property_a",
        type="money",
        label="Other expenses A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other (list)"),
                instruction(
                    "federal.source_documents.i1040se.section_0032",
                    "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other (list)"),
            instruction(
                "federal.source_documents.i1040se.section_0032",
                "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_73",
    type="money",
    mode="user_entry",
)
def other_expenses_amount_property_b(context):
    amount = fact(
        context,
        "other_expenses_amount.property_b",
        type="money",
        label="Other expenses B",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other (list)"),
                instruction(
                    "federal.source_documents.i1040se.section_0032",
                    "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other (list)"),
            instruction(
                "federal.source_documents.i1040se.section_0032",
                "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_74",
    type="money",
    mode="user_entry",
)
def other_expenses_amount_property_c(context):
    amount = fact(
        context,
        "other_expenses_amount.property_c",
        type="money",
        label="Other expenses C",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other (list)"),
                instruction(
                    "federal.source_documents.i1040se.section_0032",
                    "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other (list)"),
            instruction(
                "federal.source_documents.i1040se.section_0032",
                "Enter on line 19 any ordinary and necessary expenses not listed\non lines 5 through 18.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_75",
    type="money",
    mode="calculated",
    provides="total_expenses_property_a",
)
def total_expenses_property_a(context):
    line_5 = field(context, "federal.source_documents.f1040se.page_1.field_29", type="money", blank="zero")
    line_6 = field(context, "federal.source_documents.f1040se.page_1.field_32", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040se.page_1.field_35", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040se.page_1.field_38", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f1040se.page_1.field_41", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f1040se.page_1.field_44", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040se.page_1.field_47", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f1040se.page_1.field_50", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f1040se.page_1.field_53", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f1040se.page_1.field_56", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f1040se.page_1.field_59", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f1040se.page_1.field_62", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040se.page_1.field_65", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f1040se.page_1.field_68", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040se.page_1.field_72", type="money", blank="zero")

    total = (
        line_5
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
        + line_16
        + line_17
        + line_18
        + line_19
    )

    source = embedded("Total expenses. Add lines 5 through 19")

    if total > dollars(0):
        return value(total, evidence=[source])

    address = field(context, "federal.source_documents.f1040se.page_1.field_7", type="text")
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_10", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_23", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_26", type="money")

    if address is not None or prop_type is not None or rents is not None or royalties is not None:
        return value(dollars(0), evidence=[source])

    return no_value(evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_76",
    type="money",
    mode="calculated",
    provides="total_expenses_property_b",
)
def total_expenses_property_b(context):
    line_5 = field(context, "federal.source_documents.f1040se.page_1.field_30", type="money", blank="zero")
    line_6 = field(context, "federal.source_documents.f1040se.page_1.field_33", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040se.page_1.field_36", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040se.page_1.field_39", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f1040se.page_1.field_42", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f1040se.page_1.field_45", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040se.page_1.field_48", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f1040se.page_1.field_51", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f1040se.page_1.field_54", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f1040se.page_1.field_57", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f1040se.page_1.field_60", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f1040se.page_1.field_63", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040se.page_1.field_66", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f1040se.page_1.field_69", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040se.page_1.field_73", type="money", blank="zero")

    total = (
        line_5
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
        + line_16
        + line_17
        + line_18
        + line_19
    )

    source = embedded("Total expenses. Add lines 5 through 19")

    if total > dollars(0):
        return value(total, evidence=[source])

    address = field(context, "federal.source_documents.f1040se.page_1.field_8", type="text")
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_11", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_24", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_27", type="money")

    if address is not None or prop_type is not None or rents is not None or royalties is not None:
        return value(dollars(0), evidence=[source])

    return no_value(evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_77",
    type="money",
    mode="calculated",
    provides="total_expenses_property_c",
)
def total_expenses_property_c(context):
    line_5 = field(context, "federal.source_documents.f1040se.page_1.field_31", type="money", blank="zero")
    line_6 = field(context, "federal.source_documents.f1040se.page_1.field_34", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040se.page_1.field_37", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040se.page_1.field_40", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f1040se.page_1.field_43", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f1040se.page_1.field_46", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040se.page_1.field_49", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f1040se.page_1.field_52", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f1040se.page_1.field_55", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f1040se.page_1.field_58", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f1040se.page_1.field_61", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f1040se.page_1.field_64", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040se.page_1.field_67", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f1040se.page_1.field_70", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040se.page_1.field_74", type="money", blank="zero")

    total = (
        line_5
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
        + line_16
        + line_17
        + line_18
        + line_19
    )

    source = embedded("Total expenses. Add lines 5 through 19")

    if total > dollars(0):
        return value(total, evidence=[source])

    address = field(context, "federal.source_documents.f1040se.page_1.field_9", type="text")
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_12", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_25", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_28", type="money")

    if address is not None or prop_type is not None or rents is not None or royalties is not None:
        return value(dollars(0), evidence=[source])

    return no_value(evidence=[source])

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_78",
    type="money",
    mode="calculated",
    provides="rental_or_royalty_income_or_loss_property_a",
)
def rental_or_royalty_income_or_loss_property_a(context):
    line_20 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_75",
        type="money",
    )
    source = embedded("Subtract line 20 from line 3 (rents) and/or 4 (royalties). If")
    if line_20 is None:
        return no_value(evidence=[source])

    line_3 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_26",
        type="money",
        blank="zero",
    )

    result = (line_3 + line_4) - line_20
    if result < dollars(0):
        not_at_risk = fact(
            context,
            "property_a_amounts_not_at_risk_form_6198",
            type="boolean",
            label="Do you have amounts in property A for which you are not at risk (requiring Form 6198)?",
        )
        if not_at_risk:
            ded_6198 = fact(
                context,
                "property_a_deductible_loss_form_6198",
                type="money",
                label="Deductible loss for property A from Form 6198",
            )
            if ded_6198 is not None:
                return value(max(result, min(dollars(0), -abs(ded_6198))), evidence=[source])
            return value(dollars(0), evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_79",
    type="money",
    mode="calculated",
    provides="rental_or_royalty_income_or_loss_property_b",
)
def rental_or_royalty_income_or_loss_property_b(context):
    line_20 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_76",
        type="money",
    )
    source = embedded("Subtract line 20 from line 3 (rents) and/or 4 (royalties). If")
    if line_20 is None:
        return no_value(evidence=[source])

    line_3 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_27",
        type="money",
        blank="zero",
    )

    result = (line_3 + line_4) - line_20
    if result < dollars(0):
        not_at_risk = fact(
            context,
            "property_b_amounts_not_at_risk_form_6198",
            type="boolean",
            label="Do you have amounts in property B for which you are not at risk (requiring Form 6198)?",
        )
        if not_at_risk:
            ded_6198 = fact(
                context,
                "property_b_deductible_loss_form_6198",
                type="money",
                label="Deductible loss for property B from Form 6198",
            )
            if ded_6198 is not None:
                return value(max(result, min(dollars(0), -abs(ded_6198))), evidence=[source])
            return value(dollars(0), evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_80",
    type="money",
    mode="calculated",
    provides="rental_or_royalty_income_or_loss_property_c",
)
def rental_or_royalty_income_or_loss_property_c(context):
    line_20 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_77",
        type="money",
    )
    source = embedded("Subtract line 20 from line 3 (rents) and/or 4 (royalties). If")
    if line_20 is None:
        return no_value(evidence=[source])

    line_3 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "federal.source_documents.f1040se.page_1.field_28",
        type="money",
        blank="zero",
    )

    result = (line_3 + line_4) - line_20
    if result < dollars(0):
        not_at_risk = fact(
            context,
            "property_c_amounts_not_at_risk_form_6198",
            type="boolean",
            label="Do you have amounts in property C for which you are not at risk (requiring Form 6198)?",
        )
        if not_at_risk:
            ded_6198 = fact(
                context,
                "property_c_deductible_loss_form_6198",
                type="money",
                label="Deductible loss for property C from Form 6198",
            )
            if ded_6198 is not None:
                return value(max(result, min(dollars(0), -abs(ded_6198))), evidence=[source])
            return value(dollars(0), evidence=[source])
    return value(result, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_81",
    type="money",
    mode="user_entry",
)
def deductible_rental_real_estate_loss_property_a(context):
    label_ev = embedded("Deductible rental real estate loss after limitation, if any,")
    royalty_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "Do not complete line 22 if the amount on line 21 is from royalty\nproperties.",
    )
    limit_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "You may need to\ncomplete Form 8582 to figure the amount of loss, if any, to enter\non line 22.",
    )
    exception_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "you meet the exception for certain rental real estate activities\n(explained earlier), you do not have to complete Form 8582.\nEnter the (loss) from line 21 on line 22.",
    )
    prior_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "If you have an unallowed rental real estate loss from a prior\nyear that after completing Form 8582 you can include this year,\ninclude that loss on line 22.",
    )
    line_21 = field(context, "federal.source_documents.f1040se.page_1.field_78", type="money")
    if line_21 is None:
        return no_value(evidence=[label_ev])
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_10", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_23", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_26", type="money")
    if prop_type in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        return no_value(evidence=[label_ev, royalty_ev])
    no_rents = rents is None or rents == dollars(0)
    if (prop_type is None or prop_type == "") and royalties is not None and no_rents:
        return no_value(evidence=[label_ev, royalty_ev])
    if line_21 < dollars(0):
        treatment = choice(
            context,
            "rental_real_estate_loss_treatment.property_a",
            label="How is the rental real estate loss for property A treated?",
            description="Choose whether the property A loss is a passive loss limited on Form 8582, or is not passive / meets the exception for certain rental real estate activities.",
            options={
                "form_8582": "Passive loss limited on Form 8582",
                "not_passive_or_exception": "Not passive, or meets the rental real estate exception",
            },
        )
        if treatment == "not_passive_or_exception":
            return value(abs(line_21), evidence=[label_ev, exception_ev])
        if treatment is None:
            return no_value(evidence=[label_ev, limit_ev])
    amount = fact(
        context,
        "deductible_rental_real_estate_loss.property_a",
        type="money",
        label="Deductible rental real estate loss for property A allowed on Form 8582",
        description="Loss allowed after the Form 8582 limitation, including any prior-year unallowed loss allowed this year. Enter as a positive amount; leave blank if none.",
    )
    if amount is None or amount == dollars(0):
        return no_value(evidence=[label_ev, limit_ev, prior_ev])
    return value(abs(amount), evidence=[label_ev, limit_ev, prior_ev])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_82",
    type="money",
    mode="user_entry",
)
def deductible_rental_real_estate_loss_property_b(context):
    label_ev = embedded("Deductible rental real estate loss after limitation, if any,")
    royalty_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "Do not complete line 22 if the amount on line 21 is from royalty\nproperties.",
    )
    limit_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "You may need to\ncomplete Form 8582 to figure the amount of loss, if any, to enter\non line 22.",
    )
    exception_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "you meet the exception for certain rental real estate activities\n(explained earlier), you do not have to complete Form 8582.\nEnter the (loss) from line 21 on line 22.",
    )
    prior_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "If you have an unallowed rental real estate loss from a prior\nyear that after completing Form 8582 you can include this year,\ninclude that loss on line 22.",
    )
    line_21 = field(context, "federal.source_documents.f1040se.page_1.field_79", type="money")
    if line_21 is None:
        return no_value(evidence=[label_ev])
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_11", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_24", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_27", type="money")
    if prop_type in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        return no_value(evidence=[label_ev, royalty_ev])
    no_rents = rents is None or rents == dollars(0)
    if (prop_type is None or prop_type == "") and royalties is not None and no_rents:
        return no_value(evidence=[label_ev, royalty_ev])
    if line_21 < dollars(0):
        treatment = choice(
            context,
            "rental_real_estate_loss_treatment.property_b",
            label="How is the rental real estate loss for property B treated?",
            description="Choose whether the property B loss is a passive loss limited on Form 8582, or is not passive / meets the exception for certain rental real estate activities.",
            options={
                "form_8582": "Passive loss limited on Form 8582",
                "not_passive_or_exception": "Not passive, or meets the rental real estate exception",
            },
        )
        if treatment == "not_passive_or_exception":
            return value(abs(line_21), evidence=[label_ev, exception_ev])
        if treatment is None:
            return no_value(evidence=[label_ev, limit_ev])
    amount = fact(
        context,
        "deductible_rental_real_estate_loss.property_b",
        type="money",
        label="Deductible rental real estate loss for property B allowed on Form 8582",
        description="Loss allowed after the Form 8582 limitation, including any prior-year unallowed loss allowed this year. Enter as a positive amount; leave blank if none.",
    )
    if amount is None or amount == dollars(0):
        return no_value(evidence=[label_ev, limit_ev, prior_ev])
    return value(abs(amount), evidence=[label_ev, limit_ev, prior_ev])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_83",
    type="money",
    mode="user_entry",
)
def deductible_rental_real_estate_loss_property_c(context):
    label_ev = embedded("Deductible rental real estate loss after limitation, if any,")
    royalty_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "Do not complete line 22 if the amount on line 21 is from royalty\nproperties.",
    )
    limit_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "You may need to\ncomplete Form 8582 to figure the amount of loss, if any, to enter\non line 22.",
    )
    exception_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "you meet the exception for certain rental real estate activities\n(explained earlier), you do not have to complete Form 8582.\nEnter the (loss) from line 21 on line 22.",
    )
    prior_ev = instruction(
        "federal.source_documents.i1040se.section_0034",
        "If you have an unallowed rental real estate loss from a prior\nyear that after completing Form 8582 you can include this year,\ninclude that loss on line 22.",
    )
    line_21 = field(context, "federal.source_documents.f1040se.page_1.field_80", type="money")
    if line_21 is None:
        return no_value(evidence=[label_ev])
    prop_type = field(context, "federal.source_documents.f1040se.page_1.field_12", type="text")
    rents = field(context, "federal.source_documents.f1040se.page_1.field_25", type="money")
    royalties = field(context, "federal.source_documents.f1040se.page_1.field_28", type="money")
    if prop_type in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        return no_value(evidence=[label_ev, royalty_ev])
    no_rents = rents is None or rents == dollars(0)
    if (prop_type is None or prop_type == "") and royalties is not None and no_rents:
        return no_value(evidence=[label_ev, royalty_ev])
    if line_21 < dollars(0):
        treatment = choice(
            context,
            "rental_real_estate_loss_treatment.property_c",
            label="How is the rental real estate loss for property C treated?",
            description="Choose whether the property C loss is a passive loss limited on Form 8582, or is not passive / meets the exception for certain rental real estate activities.",
            options={
                "form_8582": "Passive loss limited on Form 8582",
                "not_passive_or_exception": "Not passive, or meets the rental real estate exception",
            },
        )
        if treatment == "not_passive_or_exception":
            return value(abs(line_21), evidence=[label_ev, exception_ev])
        if treatment is None:
            return no_value(evidence=[label_ev, limit_ev])
    amount = fact(
        context,
        "deductible_rental_real_estate_loss.property_c",
        type="money",
        label="Deductible rental real estate loss for property C allowed on Form 8582",
        description="Loss allowed after the Form 8582 limitation, including any prior-year unallowed loss allowed this year. Enter as a positive amount; leave blank if none.",
    )
    if amount is None or amount == dollars(0):
        return no_value(evidence=[label_ev, limit_ev, prior_ev])
    return value(abs(amount), evidence=[label_ev, limit_ev, prior_ev])

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_84",
    type="money",
    mode="calculated",
    provides="total_rents_received",
)
def total_rents_received_all_properties(context):
    raw_3a = field(context, "federal.source_documents.f1040se.page_1.field_23", type="money")
    raw_3b = field(context, "federal.source_documents.f1040se.page_1.field_24", type="money")
    raw_3c = field(context, "federal.source_documents.f1040se.page_1.field_25", type="money")
    source = embedded("Total of all amounts reported on line 3 for all rental properties")
    if raw_3a is None and raw_3b is None and raw_3c is None:
        return no_value(evidence=[source])
    val_a = field(context, "federal.source_documents.f1040se.page_1.field_23", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_1.field_24", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_1.field_25", type="money", blank="zero")
    return value(val_a + val_b + val_c, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_85",
    type="money",
    mode="calculated",
    provides="total_royalties_received",
)
def total_royalties_received_all_properties(context):
    raw_4a = field(context, "federal.source_documents.f1040se.page_1.field_26", type="money")
    raw_4b = field(context, "federal.source_documents.f1040se.page_1.field_27", type="money")
    raw_4c = field(context, "federal.source_documents.f1040se.page_1.field_28", type="money")
    source = embedded("Total of all amounts reported on line 4 for all royalty properties")
    if raw_4a is None and raw_4b is None and raw_4c is None:
        return no_value(evidence=[source])
    val_a = field(context, "federal.source_documents.f1040se.page_1.field_26", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_1.field_27", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_1.field_28", type="money", blank="zero")
    return value(val_a + val_b + val_c, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_86",
    type="money",
    mode="calculated",
    provides="total_mortgage_interest_expense",
)
def total_mortgage_interest_expense_all_properties(context):
    raw_12a = field(context, "federal.source_documents.f1040se.page_1.field_50", type="money")
    raw_12b = field(context, "federal.source_documents.f1040se.page_1.field_51", type="money")
    raw_12c = field(context, "federal.source_documents.f1040se.page_1.field_52", type="money")
    source = embedded("Total of all amounts reported on line 12 for all properties")
    if raw_12a is None and raw_12b is None and raw_12c is None:
        return no_value(evidence=[source])
    val_a = field(context, "federal.source_documents.f1040se.page_1.field_50", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_1.field_51", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_1.field_52", type="money", blank="zero")
    return value(val_a + val_b + val_c, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_87",
    type="money",
    mode="calculated",
    provides="total_depreciation_or_depletion_expense",
)
def total_depreciation_or_depletion_expense_all_properties(context):
    raw_18a = field(context, "federal.source_documents.f1040se.page_1.field_68", type="money")
    raw_18b = field(context, "federal.source_documents.f1040se.page_1.field_69", type="money")
    raw_18c = field(context, "federal.source_documents.f1040se.page_1.field_70", type="money")
    source = embedded("Total of all amounts reported on line 18 for all properties")
    if raw_18a is None and raw_18b is None and raw_18c is None:
        return no_value(evidence=[source])
    val_a = field(context, "federal.source_documents.f1040se.page_1.field_68", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_1.field_69", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_1.field_70", type="money", blank="zero")
    return value(val_a + val_b + val_c, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_88",
    type="money",
    mode="calculated",
    provides="total_expenses_all_properties",
)
def total_expenses_all_properties_line_23e(context):
    raw_20a = field(context, "federal.source_documents.f1040se.page_1.field_75", type="money")
    raw_20b = field(context, "federal.source_documents.f1040se.page_1.field_76", type="money")
    raw_20c = field(context, "federal.source_documents.f1040se.page_1.field_77", type="money")
    source = embedded("Total of all amounts reported on line 20 for all properties")
    if raw_20a is None and raw_20b is None and raw_20c is None:
        return no_value(evidence=[source])
    val_a = field(context, "federal.source_documents.f1040se.page_1.field_75", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_1.field_76", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_1.field_77", type="money", blank="zero")
    return value(val_a + val_b + val_c, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040se.page_1.field_89",
    type="money",
    mode="calculated",
    provides="rental_and_royalty_positive_income",
)
def rental_and_royalty_positive_income_line_24(context):
    raw_21a = field(
        context,
        "federal.source_documents.f1040se.page_1.field_78",
        type="money",
    )
    raw_21b = field(
        context,
        "federal.source_documents.f1040se.page_1.field_79",
        type="money",
    )
    raw_21c = field(
        context,
        "federal.source_documents.f1040se.page_1.field_80",
        type="money",
    )
    source = embedded("Income. Add positive amounts shown on line 21. Do not include any losses")
    if raw_21a is None and raw_21b is None and raw_21c is None:
        return no_value(evidence=[source])

    total = dollars(0)
    has_positive = False
    if raw_21a is not None and raw_21a > dollars(0):
        total = total + raw_21a
        has_positive = True
    if raw_21b is not None and raw_21b > dollars(0):
        total = total + raw_21b
        has_positive = True
    if raw_21c is not None and raw_21c > dollars(0):
        total = total + raw_21c
        has_positive = True

    if has_positive:
        return value(total, evidence=[source, embedded("24")])
    return no_value(evidence=[source, embedded("24")])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_90",
    type="money",
    mode="calculated",
    provides="total_rental_real_estate_and_royalty_losses",
)
def total_rental_real_estate_and_royalty_losses_line_25(context):
    source = embedded(
        "Losses. Add royalty losses from line 21 and rental real estate losses from line 22. Enter total losses here"
    )

    raw_21a = field(
        context,
        "federal.source_documents.f1040se.page_1.field_78",
        type="money",
    )
    raw_21b = field(
        context,
        "federal.source_documents.f1040se.page_1.field_79",
        type="money",
    )
    raw_21c = field(
        context,
        "federal.source_documents.f1040se.page_1.field_80",
        type="money",
    )
    raw_22a = field(
        context,
        "federal.source_documents.f1040se.page_1.field_81",
        type="money",
    )
    raw_22b = field(
        context,
        "federal.source_documents.f1040se.page_1.field_82",
        type="money",
    )
    raw_22c = field(
        context,
        "federal.source_documents.f1040se.page_1.field_83",
        type="money",
    )

    if (
        raw_21a is None
        and raw_21b is None
        and raw_21c is None
        and raw_22a is None
        and raw_22b is None
        and raw_22c is None
    ):
        return no_value(evidence=[source])

    type_a = field(context, "federal.source_documents.f1040se.page_1.field_10", type="text")
    royalties_a = field(context, "federal.source_documents.f1040se.page_1.field_26", type="money")
    rents_a = field(context, "federal.source_documents.f1040se.page_1.field_23", type="money")
    is_royalty_a = False
    if type_a in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        is_royalty_a = True
    elif (type_a is None or type_a == "") and royalties_a is not None and (rents_a is None or rents_a == dollars(0)):
        is_royalty_a = True

    loss_a = dollars(0)
    if is_royalty_a:
        if raw_21a is not None and raw_21a < dollars(0):
            loss_a = -raw_21a
    else:
        if raw_22a is not None:
            loss_a = abs(raw_22a)

    type_b = field(context, "federal.source_documents.f1040se.page_1.field_11", type="text")
    royalties_b = field(context, "federal.source_documents.f1040se.page_1.field_27", type="money")
    rents_b = field(context, "federal.source_documents.f1040se.page_1.field_24", type="money")
    is_royalty_b = False
    if type_b in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        is_royalty_b = True
    elif (type_b is None or type_b == "") and royalties_b is not None and (rents_b is None or rents_b == dollars(0)):
        is_royalty_b = True

    loss_b = dollars(0)
    if is_royalty_b:
        if raw_21b is not None and raw_21b < dollars(0):
            loss_b = -raw_21b
    else:
        if raw_22b is not None:
            loss_b = abs(raw_22b)

    type_c = field(context, "federal.source_documents.f1040se.page_1.field_12", type="text")
    royalties_c = field(context, "federal.source_documents.f1040se.page_1.field_28", type="money")
    rents_c = field(context, "federal.source_documents.f1040se.page_1.field_25", type="money")
    is_royalty_c = False
    if type_c in ("6", "Royalties", "royalties", "Royalty", "royalty", "ROYALTIES", "ROYALTY"):
        is_royalty_c = True
    elif (type_c is None or type_c == "") and royalties_c is not None and (rents_c is None or rents_c == dollars(0)):
        is_royalty_c = True

    loss_c = dollars(0)
    if is_royalty_c:
        if raw_21c is not None and raw_21c < dollars(0):
            loss_c = -raw_21c
    else:
        if raw_22c is not None:
            loss_c = abs(raw_22c)

    total_losses = loss_a + loss_b + loss_c
    if total_losses > dollars(0):
        return value(total_losses, evidence=[source, embedded("25")])
    return no_value(evidence=[source, embedded("25")])


@field_rule(
    target="federal.source_documents.f1040se.page_1.field_91",
    type="money",
    mode="calculated",
    provides="total_rental_real_estate_and_royalty_income_or_loss",
)
def total_rental_real_estate_and_royalty_income_or_loss_line_26(context):
    source = embedded(
        "Total rental real estate and royalty income or (loss). Combine lines 24 and 25. Enter the result"
    )

    line_24_raw = field(context, "federal.source_documents.f1040se.page_1.field_89", type="money")
    line_25_raw = field(context, "federal.source_documents.f1040se.page_1.field_90", type="money")

    raw_21a = field(context, "federal.source_documents.f1040se.page_1.field_78", type="money")
    raw_21b = field(context, "federal.source_documents.f1040se.page_1.field_79", type="money")
    raw_21c = field(context, "federal.source_documents.f1040se.page_1.field_80", type="money")
    raw_22a = field(context, "federal.source_documents.f1040se.page_1.field_81", type="money")
    raw_22b = field(context, "federal.source_documents.f1040se.page_1.field_82", type="money")
    raw_22c = field(context, "federal.source_documents.f1040se.page_1.field_83", type="money")

    if (
        line_24_raw is None
        and line_25_raw is None
        and raw_21a is None
        and raw_21b is None
        and raw_21c is None
        and raw_22a is None
        and raw_22b is None
        and raw_22c is None
    ):
        return no_value(evidence=[source])

    line_24 = field(context, "federal.source_documents.f1040se.page_1.field_89", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f1040se.page_1.field_90", type="money", blank="zero")

    result = line_24 - line_25
    return value(
        result,
        evidence=[
            source,
            embedded(
                "here. If Parts II, III, and IV, and line 40 on page 2 do not apply to you, also enter this amount on"
            ),
            embedded(
                "Schedule 1 (Form 1040), line 5. Otherwise, include this amount in the total on line 41 on page 2"
            ),
            embedded("26"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return_page_2(context):
    source = embedded(
        "Name(s) shown on return. Do not enter name and social security number if shown on other side."
    )
    p1_name = field(context, "federal.source_documents.f1040se.page_1.field_1", type="text")
    if p1_name is not None and p1_name != "":
        return no_value(evidence=[source])
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_2",
    type="text",
    mode="copied",
)
def taxpayer_social_security_number_page_2(context):
    source = embedded("Your social security number")
    inst = instruction(
        "federal.source_documents.i1040se.section_0016",
        "If you are a fiduciary filing Schedule E\nwith Form 1041, enter the estate’s or trust’s employer\nidentification number (EIN) in the space for “Your social security\nnumber.”",
    )
    p1_ssn = field(context, "federal.source_documents.f1040se.page_1.field_2", type="text")
    if p1_ssn is not None and p1_ssn != "":
        return no_value(evidence=[source, inst])
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    if ssn is None:
        return no_value(evidence=[source, inst])
    return value(ssn, evidence=[source, inst])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_3",
    type="choice",
    mode="choice",
)
def reporting_prior_year_unallowed_loss_or_unreimbursed_expenses_yes(context):
    selected = choice(
        context,
        "reporting_prior_year_unallowed_loss_or_unreimbursed_expenses",
        label="Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("27"),
                embedded(
                    "Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a"
                ),
                embedded(
                    "passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses? If you answered \u201cYes,\u201d"
                ),
                embedded("see instructions before completing this section"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("27"),
            embedded(
                "Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a"
            ),
            embedded(
                "passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses? If you answered \u201cYes,\u201d"
            ),
            embedded("see instructions before completing this section"),
            embedded("Yes"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_4",
    type="choice",
    mode="choice",
)
def reporting_prior_year_unallowed_loss_or_unreimbursed_expenses_no(context):
    selected = choice(
        context,
        "reporting_prior_year_unallowed_loss_or_unreimbursed_expenses",
        label="Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("27"),
                embedded(
                    "Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a"
                ),
                embedded(
                    "passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses? If you answered \u201cYes,\u201d"
                ),
                embedded("see instructions before completing this section"),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("27"),
            embedded(
                "Are you reporting any loss not allowed in a prior year due to the at-risk or basis limitations, a prior year unallowed loss from a"
            ),
            embedded(
                "passive activity (if that loss was not reported on Form 8582), or unreimbursed partnership expenses? If you answered \u201cYes,\u201d"
            ),
            embedded("see instructions before completing this section"),
            embedded("No"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_5",
    type="text",
    mode="user_entry",
)
def partnership_or_s_corporation_name_a(context):
    name = fact(
        context,
        "entity_name.entity_a",
        type="text",
        label="(a) Name A",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_6",
    type="text",
    mode="user_entry",
)
def entity_type_code_a(context):
    code = fact(
        context,
        "entity_type_code.entity_a",
        type="text",
        label="(b) Enter P for partnership; S for S corporation A",
    )
    source = embedded("(b) Enter P for")
    if code is None:
        return no_value(evidence=[source])
    return value(code, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_7",
    type="boolean",
    mode="user_entry",
)
def is_foreign_partnership_a(context):
    is_foreign = fact(
        context,
        "is_foreign_partnership.entity_a",
        type="boolean",
        label="(c) Check if foreign partnership A",
    )
    source = embedded("(c) Check if")
    if is_foreign is None:
        return no_value(evidence=[source, embedded("foreign"), embedded("partnership")])
    return value(is_foreign, evidence=[source, embedded("foreign"), embedded("partnership")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_8",
    type="text",
    mode="user_entry",
)
def entity_ein_a(context):
    ein = fact(
        context,
        "entity_ein.entity_a",
        type="text",
        label="(d) Employer identification number A",
    )
    source = embedded("(d) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_9",
    type="boolean",
    mode="user_entry",
)
def is_basis_computation_required_a(context):
    required = fact(
        context,
        "is_basis_computation_required.entity_a",
        type="boolean",
        label="(e) Check if basis computation is required A",
    )
    source = embedded("(e) Check if")
    if required is None:
        return no_value(evidence=[source, embedded("basis computation"), embedded("is required")])
    return value(required, evidence=[source, embedded("basis computation"), embedded("is required")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_10",
    type="boolean",
    mode="user_entry",
)
def is_any_amount_not_at_risk_a(context):
    not_at_risk = fact(
        context,
        "is_any_amount_not_at_risk.entity_a",
        type="boolean",
        label="(f) Check if any amount is not at risk A",
    )
    source = embedded("(f) Check if")
    if not_at_risk is None:
        return no_value(evidence=[source, embedded("any amount is"), embedded("not at risk")])
    return value(not_at_risk, evidence=[source, embedded("any amount is"), embedded("not at risk")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_11",
    type="text",
    mode="user_entry",
)
def partnership_or_s_corporation_name_b(context):
    name = fact(
        context,
        "entity_name.entity_b",
        type="text",
        label="(a) Name B",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_12",
    type="text",
    mode="user_entry",
)
def entity_type_code_b(context):
    code = fact(
        context,
        "entity_type_code.entity_b",
        type="text",
        label="(b) Enter P for partnership; S for S corporation B",
    )
    source = embedded("(b) Enter P for")
    if code is None:
        return no_value(evidence=[source])
    return value(code, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_13",
    type="boolean",
    mode="user_entry",
)
def is_foreign_partnership_b(context):
    is_foreign = fact(
        context,
        "is_foreign_partnership.entity_b",
        type="boolean",
        label="(c) Check if foreign partnership B",
    )
    source = embedded("(c) Check if")
    if is_foreign is None:
        return no_value(evidence=[source, embedded("foreign"), embedded("partnership")])
    return value(is_foreign, evidence=[source, embedded("foreign"), embedded("partnership")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_14",
    type="text",
    mode="user_entry",
)
def entity_ein_b(context):
    ein = fact(
        context,
        "entity_ein.entity_b",
        type="text",
        label="(d) Employer identification number B",
    )
    source = embedded("(d) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_15",
    type="boolean",
    mode="user_entry",
)
def is_basis_computation_required_b(context):
    required = fact(
        context,
        "is_basis_computation_required.entity_b",
        type="boolean",
        label="(e) Check if basis computation is required B",
    )
    source = embedded("(e) Check if")
    if required is None:
        return no_value(evidence=[source, embedded("basis computation"), embedded("is required")])
    return value(required, evidence=[source, embedded("basis computation"), embedded("is required")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_16",
    type="boolean",
    mode="user_entry",
)
def is_any_amount_not_at_risk_b(context):
    not_at_risk = fact(
        context,
        "is_any_amount_not_at_risk.entity_b",
        type="boolean",
        label="(f) Check if any amount is not at risk B",
    )
    source = embedded("(f) Check if")
    if not_at_risk is None:
        return no_value(evidence=[source, embedded("any amount is"), embedded("not at risk")])
    return value(not_at_risk, evidence=[source, embedded("any amount is"), embedded("not at risk")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_17",
    type="text",
    mode="user_entry",
)
def partnership_or_s_corporation_name_c(context):
    name = fact(
        context,
        "entity_name.entity_c",
        type="text",
        label="(a) Name C",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_18",
    type="text",
    mode="user_entry",
)
def entity_type_code_c(context):
    code = fact(
        context,
        "entity_type_code.entity_c",
        type="text",
        label="(b) Enter P for partnership; S for S corporation C",
    )
    source = embedded("(b) Enter P for")
    if code is None:
        return no_value(evidence=[source])
    return value(code, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_19",
    type="boolean",
    mode="user_entry",
)
def is_foreign_partnership_c(context):
    is_foreign = fact(
        context,
        "is_foreign_partnership.entity_c",
        type="boolean",
        label="(c) Check if foreign partnership C",
    )
    source = embedded("(c) Check if")
    if is_foreign is None:
        return no_value(evidence=[source, embedded("foreign"), embedded("partnership")])
    return value(is_foreign, evidence=[source, embedded("foreign"), embedded("partnership")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_20",
    type="text",
    mode="user_entry",
)
def entity_ein_c(context):
    ein = fact(
        context,
        "entity_ein.entity_c",
        type="text",
        label="(d) Employer identification number C",
    )
    source = embedded("(d) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_21",
    type="boolean",
    mode="user_entry",
)
def is_basis_computation_required_c(context):
    required = fact(
        context,
        "is_basis_computation_required.entity_c",
        type="boolean",
        label="(e) Check if basis computation is required C",
    )
    source = embedded("(e) Check if")
    if required is None:
        return no_value(evidence=[source, embedded("basis computation"), embedded("is required")])
    return value(required, evidence=[source, embedded("basis computation"), embedded("is required")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_22",
    type="boolean",
    mode="user_entry",
)
def is_any_amount_not_at_risk_c(context):
    not_at_risk = fact(
        context,
        "is_any_amount_not_at_risk.entity_c",
        type="boolean",
        label="(f) Check if any amount is not at risk C",
    )
    source = embedded("(f) Check if")
    if not_at_risk is None:
        return no_value(evidence=[source, embedded("any amount is"), embedded("not at risk")])
    return value(not_at_risk, evidence=[source, embedded("any amount is"), embedded("not at risk")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_23",
    type="text",
    mode="user_entry",
)
def partnership_or_s_corporation_name_d(context):
    name = fact(
        context,
        "entity_name.entity_d",
        type="text",
        label="(a) Name D",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_24",
    type="text",
    mode="user_entry",
)
def entity_type_code_d(context):
    code = fact(
        context,
        "entity_type_code.entity_d",
        type="text",
        label="(b) Enter P for partnership; S for S corporation D",
    )
    source = embedded("(b) Enter P for")
    if code is None:
        return no_value(evidence=[source])
    return value(code, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_25",
    type="boolean",
    mode="user_entry",
)
def is_foreign_partnership_d(context):
    is_foreign = fact(
        context,
        "is_foreign_partnership.entity_d",
        type="boolean",
        label="(c) Check if foreign partnership D",
    )
    source = embedded("(c) Check if")
    if is_foreign is None:
        return no_value(evidence=[source, embedded("foreign"), embedded("partnership")])
    return value(is_foreign, evidence=[source, embedded("foreign"), embedded("partnership")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_26",
    type="text",
    mode="user_entry",
)
def entity_ein_d(context):
    ein = fact(
        context,
        "entity_ein.entity_d",
        type="text",
        label="(d) Employer identification number D",
    )
    source = embedded("(d) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_27",
    type="boolean",
    mode="user_entry",
)
def is_basis_computation_required_d(context):
    required = fact(
        context,
        "is_basis_computation_required.entity_d",
        type="boolean",
        label="(e) Check if basis computation is required D",
    )
    source = embedded("(e) Check if")
    if required is None:
        return no_value(evidence=[source, embedded("basis computation"), embedded("is required")])
    return value(required, evidence=[source, embedded("basis computation"), embedded("is required")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_28",
    type="boolean",
    mode="user_entry",
)
def is_any_amount_not_at_risk_d(context):
    not_at_risk = fact(
        context,
        "is_any_amount_not_at_risk.entity_d",
        type="boolean",
        label="(f) Check if any amount is not at risk D",
    )
    source = embedded("(f) Check if")
    if not_at_risk is None:
        return no_value(evidence=[source, embedded("any amount is"), embedded("not at risk")])
    return value(not_at_risk, evidence=[source, embedded("any amount is"), embedded("not at risk")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_29",
    type="money",
    mode="user_entry",
)
def passive_loss_allowed_a(context):
    amount = fact(
        context,
        "passive_loss_allowed.entity_a",
        type="money",
        label="(g) Passive loss allowed (attach Form 8582 if required) A",
    )
    source = embedded("(g) Passive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_30",
    type="money",
    mode="user_entry",
)
def passive_income_a(context):
    amount = fact(
        context,
        "passive_income.entity_a",
        type="money",
        label="(h) Passive income from Schedule K-1 A",
    )
    source = embedded("(h) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_31",
    type="money",
    mode="user_entry",
)
def nonpassive_loss_allowed_a(context):
    amount = fact(
        context,
        "nonpassive_loss_allowed.entity_a",
        type="money",
        label="(i) Nonpassive loss allowed (see Schedule K-1) A",
    )
    source = embedded("(i) Nonpassive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(see Schedule K-1)")])
    return value(amount, evidence=[source, embedded("(see Schedule K-1)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_32",
    type="money",
    mode="user_entry",
)
def section_179_expense_deduction_a(context):
    amount = fact(
        context,
        "section_179_expense_deduction.entity_a",
        type="money",
        label="(j) Section 179 expense deduction from Form 4562 A",
    )
    source = embedded("(j) Section 179 expense")
    if amount is None:
        return no_value(evidence=[source, embedded("deduction from Form 4562")])
    return value(amount, evidence=[source, embedded("deduction from Form 4562")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_33",
    type="money",
    mode="user_entry",
)
def nonpassive_income_a(context):
    amount = fact(
        context,
        "nonpassive_income.entity_a",
        type="money",
        label="(k) Nonpassive income from Schedule K-1 A",
    )
    source = embedded("(k) Nonpassive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_34",
    type="money",
    mode="user_entry",
)
def passive_loss_allowed_b(context):
    amount = fact(
        context,
        "passive_loss_allowed.entity_b",
        type="money",
        label="(g) Passive loss allowed (attach Form 8582 if required) B",
    )
    source = embedded("(g) Passive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_35",
    type="money",
    mode="user_entry",
)
def passive_income_b(context):
    amount = fact(
        context,
        "passive_income.entity_b",
        type="money",
        label="(h) Passive income from Schedule K-1 B",
    )
    source = embedded("(h) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_36",
    type="money",
    mode="user_entry",
)
def nonpassive_loss_allowed_b(context):
    amount = fact(
        context,
        "nonpassive_loss_allowed.entity_b",
        type="money",
        label="(i) Nonpassive loss allowed (see Schedule K-1) B",
    )
    source = embedded("(i) Nonpassive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(see Schedule K-1)")])
    return value(amount, evidence=[source, embedded("(see Schedule K-1)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_37",
    type="money",
    mode="user_entry",
)
def section_179_expense_deduction_b(context):
    amount = fact(
        context,
        "section_179_expense_deduction.entity_b",
        type="money",
        label="(j) Section 179 expense deduction from Form 4562 B",
    )
    source = embedded("(j) Section 179 expense")
    if amount is None:
        return no_value(evidence=[source, embedded("deduction from Form 4562")])
    return value(amount, evidence=[source, embedded("deduction from Form 4562")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_38",
    type="money",
    mode="user_entry",
)
def nonpassive_income_b(context):
    amount = fact(
        context,
        "nonpassive_income.entity_b",
        type="money",
        label="(k) Nonpassive income from Schedule K-1 B",
    )
    source = embedded("(k) Nonpassive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_39",
    type="money",
    mode="user_entry",
)
def passive_loss_allowed_c(context):
    amount = fact(
        context,
        "passive_loss_allowed.occurrence_3",
        type="money",
        label="(g) Passive loss allowed (attach Form 8582 if required) C",
    )
    source = embedded("(g) Passive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_40",
    type="money",
    mode="user_entry",
)
def passive_income_c(context):
    amount = fact(
        context,
        "passive_income.occurrence_3",
        type="money",
        label="(h) Passive income from Schedule K-1 C",
    )
    source = embedded("(h) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_41",
    type="money",
    mode="user_entry",
)
def nonpassive_loss_allowed_c(context):
    amount = fact(
        context,
        "nonpassive_loss_allowed.occurrence_3",
        type="money",
        label="(i) Nonpassive loss allowed (see Schedule K-1) C",
    )
    source = embedded("(i) Nonpassive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(see Schedule K-1)")])
    return value(amount, evidence=[source, embedded("(see Schedule K-1)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_42",
    type="money",
    mode="user_entry",
)
def section_179_expense_deduction_c(context):
    amount = fact(
        context,
        "section_179_expense_deduction.occurrence_3",
        type="money",
        label="(j) Section 179 expense deduction from Form 4562 C",
    )
    source = embedded("(j) Section 179 expense")
    if amount is None:
        return no_value(evidence=[source, embedded("deduction from Form 4562")])
    return value(amount, evidence=[source, embedded("deduction from Form 4562")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_43",
    type="money",
    mode="user_entry",
)
def nonpassive_income_c(context):
    amount = fact(
        context,
        "nonpassive_income.occurrence_3",
        type="money",
        label="(k) Nonpassive income from Schedule K-1 C",
    )
    source = embedded("(k) Nonpassive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_44",
    type="money",
    mode="user_entry",
)
def passive_loss_allowed_d(context):
    amount = fact(
        context,
        "passive_loss_allowed.occurrence_4",
        type="money",
        label="(g) Passive loss allowed (attach Form 8582 if required) D",
    )
    source = embedded("(g) Passive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_45",
    type="money",
    mode="user_entry",
)
def passive_income_d(context):
    amount = fact(
        context,
        "passive_income.occurrence_4",
        type="money",
        label="(h) Passive income from Schedule K-1 D",
    )
    source = embedded("(h) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_46",
    type="money",
    mode="user_entry",
)
def nonpassive_loss_allowed_d(context):
    amount = fact(
        context,
        "nonpassive_loss_allowed.occurrence_4",
        type="money",
        label="(i) Nonpassive loss allowed (see Schedule K-1) D",
    )
    source = embedded("(i) Nonpassive loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(see Schedule K-1)")])
    return value(amount, evidence=[source, embedded("(see Schedule K-1)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_47",
    type="money",
    mode="user_entry",
)
def section_179_expense_deduction_d(context):
    amount = fact(
        context,
        "section_179_expense_deduction.occurrence_4",
        type="money",
        label="(j) Section 179 expense deduction from Form 4562 D",
    )
    source = embedded("(j) Section 179 expense")
    if amount is None:
        return no_value(evidence=[source, embedded("deduction from Form 4562")])
    return value(amount, evidence=[source, embedded("deduction from Form 4562")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_48",
    type="money",
    mode="user_entry",
)
def nonpassive_income_d(context):
    amount = fact(
        context,
        "nonpassive_income.occurrence_4",
        type="money",
        label="(k) Nonpassive income from Schedule K-1 D",
    )
    source = embedded("(k) Nonpassive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_49",
    type="text",
    mode="informational",
)
def line_29a_totals_passive_loss_allowed_shaded(context):
    return no_value(evidence=[embedded("29a Totals"), embedded("(g) Passive loss allowed")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_50",
    type="money",
    mode="calculated",
    provides="total_passive_income",
)
def line_29a_total_passive_income(context):
    ev1 = embedded("29a Totals")
    ev2 = embedded("(h) Passive income")
    ev3 = embedded("from Schedule K-1")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_30", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_35", type="money")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_40", type="money")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_45", type="money")
    if raw_a is None and raw_b is None and raw_c is None and raw_d is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_30", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_35", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_2.field_40", type="money", blank="zero")
    val_d = field(context, "federal.source_documents.f1040se.page_2.field_45", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_51",
    type="text",
    mode="informational",
)
def line_29a_totals_nonpassive_loss_allowed_shaded(context):
    return no_value(evidence=[embedded("29a Totals"), embedded("(i) Nonpassive loss allowed")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_52",
    type="text",
    mode="informational",
)
def line_29a_totals_section_179_shaded(context):
    return no_value(evidence=[embedded("29a Totals"), embedded("(j) Section 179 expense")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_53",
    type="money",
    mode="calculated",
    provides="total_nonpassive_income",
)
def line_29a_total_nonpassive_income(context):
    ev1 = embedded("29a Totals")
    ev2 = embedded("(k) Nonpassive income")
    ev3 = embedded("from Schedule K-1")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_33", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_38", type="money")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_43", type="money")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_48", type="money")
    if raw_a is None and raw_b is None and raw_c is None and raw_d is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_33", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_38", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_2.field_43", type="money", blank="zero")
    val_d = field(context, "federal.source_documents.f1040se.page_2.field_48", type="money", blank="zero")
    return value(val_a + val_b + val_c + val_d, evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_54",
    type="money",
    mode="calculated",
    provides="total_passive_loss_allowed",
)
def line_29b_total_passive_loss_allowed(context):
    ev1 = embedded("b Totals")
    ev2 = embedded("(g) Passive loss allowed")
    ev3 = embedded("(attach Form 8582 if required)")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_29", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_34", type="money")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_39", type="money")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_44", type="money")
    if raw_a is None and raw_b is None and raw_c is None and raw_d is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_29", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_34", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_2.field_39", type="money", blank="zero")
    val_d = field(context, "federal.source_documents.f1040se.page_2.field_44", type="money", blank="zero")
    return value(abs(val_a) + abs(val_b) + abs(val_c) + abs(val_d), evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_55",
    type="text",
    mode="informational",
)
def line_29b_totals_passive_income_shaded(context):
    return no_value(evidence=[embedded("b Totals"), embedded("(h) Passive income")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_56",
    type="money",
    mode="calculated",
    provides="total_nonpassive_loss_allowed",
)
def line_29b_total_nonpassive_loss_allowed(context):
    ev1 = embedded("b Totals")
    ev2 = embedded("(i) Nonpassive loss allowed")
    ev3 = embedded("(see Schedule K-1)")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_31", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_36", type="money")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_41", type="money")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_46", type="money")
    if raw_a is None and raw_b is None and raw_c is None and raw_d is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_31", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_36", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_2.field_41", type="money", blank="zero")
    val_d = field(context, "federal.source_documents.f1040se.page_2.field_46", type="money", blank="zero")
    return value(abs(val_a) + abs(val_b) + abs(val_c) + abs(val_d), evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_57",
    type="money",
    mode="calculated",
    provides="total_section_179_expense_deduction",
)
def line_29b_total_section_179_expense_deduction(context):
    ev1 = embedded("b Totals")
    ev2 = embedded("(j) Section 179 expense")
    ev3 = embedded("deduction from Form 4562")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_32", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_37", type="money")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_42", type="money")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_47", type="money")
    if raw_a is None and raw_b is None and raw_c is None and raw_d is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_32", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_37", type="money", blank="zero")
    val_c = field(context, "federal.source_documents.f1040se.page_2.field_42", type="money", blank="zero")
    val_d = field(context, "federal.source_documents.f1040se.page_2.field_47", type="money", blank="zero")
    return value(abs(val_a) + abs(val_b) + abs(val_c) + abs(val_d), evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_58",
    type="text",
    mode="informational",
)
def line_29b_totals_nonpassive_income_shaded(context):
    return no_value(evidence=[embedded("b Totals"), embedded("(k) Nonpassive income")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_59",
    type="money",
    mode="calculated",
    provides="total_partnership_and_s_corp_income",
)
def line_30_total_partnership_and_s_corp_income(context):
    source = embedded("Add columns (h) and (k) of line 29a")
    raw_h = field(context, "federal.source_documents.f1040se.page_2.field_50", type="money")
    raw_k = field(context, "federal.source_documents.f1040se.page_2.field_53", type="money")
    if raw_h is None and raw_k is None:
        return no_value(evidence=[source])
    col_h = field(context, "federal.source_documents.f1040se.page_2.field_50", type="money", blank="zero")
    col_k = field(context, "federal.source_documents.f1040se.page_2.field_53", type="money", blank="zero")
    return value(col_h + col_k, evidence=[source, embedded("30")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_60",
    type="money",
    mode="calculated",
    provides="total_partnership_and_s_corp_losses",
)
def line_31_total_partnership_and_s_corp_losses(context):
    source = embedded("Add columns (g), (i), and (j) of line 29b")
    raw_g = field(context, "federal.source_documents.f1040se.page_2.field_54", type="money")
    raw_i = field(context, "federal.source_documents.f1040se.page_2.field_56", type="money")
    raw_j = field(context, "federal.source_documents.f1040se.page_2.field_57", type="money")
    if raw_g is None and raw_i is None and raw_j is None:
        return no_value(evidence=[source])
    col_g = field(context, "federal.source_documents.f1040se.page_2.field_54", type="money", blank="zero")
    col_i = field(context, "federal.source_documents.f1040se.page_2.field_56", type="money", blank="zero")
    col_j = field(context, "federal.source_documents.f1040se.page_2.field_57", type="money", blank="zero")
    return value(abs(col_g) + abs(col_i) + abs(col_j), evidence=[source, embedded("31")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_61",
    type="money",
    mode="calculated",
    provides="total_partnership_and_s_corp_income_or_loss",
)
def line_32_total_partnership_and_s_corp_income_or_loss(context):
    source = embedded("Total partnership and S corporation income or (loss). Combine lines 30 and 31")
    raw_30 = field(context, "federal.source_documents.f1040se.page_2.field_59", type="money")
    raw_31 = field(context, "federal.source_documents.f1040se.page_2.field_60", type="money")
    if raw_30 is None and raw_31 is None:
        return no_value(evidence=[source])
    line_30 = field(context, "federal.source_documents.f1040se.page_2.field_59", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f1040se.page_2.field_60", type="money", blank="zero")
    return value(line_30 - line_31, evidence=[source, embedded("32")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_62",
    type="text",
    mode="user_entry",
)
def estate_or_trust_name_a(context):
    name = fact(
        context,
        "estate_or_trust_name.a",
        type="text",
        label="(a) Name A",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_63",
    type="text",
    mode="user_entry",
)
def estate_or_trust_ein_a(context):
    ein = fact(
        context,
        "estate_or_trust_ein.a",
        type="text",
        label="(b) Employer identification number A",
    )
    source = embedded("(b) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_64",
    type="text",
    mode="user_entry",
)
def estate_or_trust_name_b(context):
    name = fact(
        context,
        "estate_or_trust_name.b",
        type="text",
        label="(a) Name B",
    )
    source = embedded("(a) Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_65",
    type="text",
    mode="user_entry",
)
def estate_or_trust_ein_b(context):
    ein = fact(
        context,
        "estate_or_trust_ein.b",
        type="text",
        label="(b) Employer identification number B",
    )
    source = embedded("(b) Employer")
    if ein is None:
        return no_value(evidence=[source, embedded("identification number")])
    return value(ein, evidence=[source, embedded("identification number")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_66",
    type="money",
    mode="user_entry",
)
def passive_deduction_or_loss_allowed_estate_or_trust_a(context):
    amount = fact(
        context,
        "passive_deduction_or_loss_allowed.estate_or_trust_a",
        type="money",
        label="(c) Passive deduction or loss allowed (attach Form 8582 if required) A",
    )
    source = embedded("(c) Passive deduction or loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_67",
    type="money",
    mode="user_entry",
)
def passive_income_estate_or_trust_a(context):
    amount = fact(
        context,
        "passive_income.estate_or_trust_a",
        type="money",
        label="(d) Passive income from Schedule K-1 A",
    )
    source = embedded("(d) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_68",
    type="money",
    mode="user_entry",
)
def nonpassive_deduction_or_loss_estate_or_trust_a(context):
    amount = fact(
        context,
        "nonpassive_deduction_or_loss.estate_or_trust_a",
        type="money",
        label="(e) Deduction or loss from Schedule K-1 A",
    )
    source = embedded("(e) Deduction or loss")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_69",
    type="money",
    mode="user_entry",
)
def other_income_estate_or_trust_a(context):
    amount = fact(
        context,
        "other_income.estate_or_trust_a",
        type="money",
        label="(f) Other income from Schedule K-1 A",
    )
    source = embedded("(f) Other income from")
    if amount is None:
        return no_value(evidence=[source, embedded("Schedule K-1")])
    return value(amount, evidence=[source, embedded("Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_70",
    type="money",
    mode="user_entry",
)
def passive_deduction_or_loss_allowed_estate_or_trust_b(context):
    amount = fact(
        context,
        "passive_deduction_or_loss_allowed.estate_or_trust_b",
        type="money",
        label="(c) Passive deduction or loss allowed (attach Form 8582 if required) B",
    )
    source = embedded("(c) Passive deduction or loss allowed")
    if amount is None:
        return no_value(evidence=[source, embedded("(attach Form 8582 if required)")])
    return value(amount, evidence=[source, embedded("(attach Form 8582 if required)")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_71",
    type="money",
    mode="user_entry",
)
def passive_income_estate_or_trust_b(context):
    amount = fact(
        context,
        "passive_income.estate_or_trust_b",
        type="money",
        label="(d) Passive income from Schedule K-1 B",
    )
    source = embedded("(d) Passive income")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_72",
    type="money",
    mode="user_entry",
)
def nonpassive_deduction_or_loss_estate_or_trust_b(context):
    amount = fact(
        context,
        "nonpassive_deduction_or_loss.estate_or_trust_b",
        type="money",
        label="(e) Deduction or loss from Schedule K-1 B",
    )
    source = embedded("(e) Deduction or loss")
    if amount is None:
        return no_value(evidence=[source, embedded("from Schedule K-1")])
    return value(amount, evidence=[source, embedded("from Schedule K-1")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_73",
    type="money",
    mode="user_entry",
)
def other_income_estate_or_trust_b(context):
    amount = fact(
        context,
        "other_income.estate_or_trust_b",
        type="money",
        label="(f) Other income from Schedule K-1 B",
    )
    source = embedded("(f) Other income from")
    if amount is None:
        return no_value(evidence=[source, embedded("Schedule K-1")])
    return value(amount, evidence=[source, embedded("Schedule K-1")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_74",
    type="money",
    mode="informational",
)
def line_34a_totals_passive_deduction_shaded(context):
    return no_value(evidence=[embedded("34a Totals"), embedded("(c) Passive deduction or loss allowed")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_75",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_passive_income",
)
def line_34a_total_estate_trust_passive_income(context):
    ev1 = embedded("34a Totals")
    ev2 = embedded("(d) Passive income")
    ev3 = embedded("from Schedule K-1")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_67", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_71", type="money")
    if raw_a is None and raw_b is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_67", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_71", type="money", blank="zero")
    return value(val_a + val_b, evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_76",
    type="money",
    mode="informational",
)
def line_34a_totals_deduction_or_loss_shaded(context):
    return no_value(evidence=[embedded("34a Totals"), embedded("(e) Deduction or loss")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_77",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_other_income",
)
def line_34a_total_estate_trust_other_income(context):
    ev1 = embedded("34a Totals")
    ev2 = embedded("(f) Other income from")
    ev3 = embedded("Schedule K-1")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_69", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_73", type="money")
    if raw_a is None and raw_b is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_69", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_73", type="money", blank="zero")
    return value(val_a + val_b, evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_78",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_passive_deduction_or_loss_allowed",
)
def line_34b_total_estate_trust_passive_deduction(context):
    ev1 = embedded("b Totals")
    ev2 = embedded("(c) Passive deduction or loss allowed")
    ev3 = embedded("(attach Form 8582 if required)")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_66", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_70", type="money")
    if raw_a is None and raw_b is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_66", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_70", type="money", blank="zero")
    return value(abs(val_a) + abs(val_b), evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_79",
    type="money",
    mode="informational",
)
def line_34b_totals_passive_income_shaded(context):
    return no_value(evidence=[embedded("b Totals"), embedded("(d) Passive income")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_80",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_nonpassive_deduction_or_loss",
)
def line_34b_total_estate_trust_deduction_or_loss(context):
    ev1 = embedded("b Totals")
    ev2 = embedded("(e) Deduction or loss")
    ev3 = embedded("from Schedule K-1")
    raw_a = field(context, "federal.source_documents.f1040se.page_2.field_68", type="money")
    raw_b = field(context, "federal.source_documents.f1040se.page_2.field_72", type="money")
    if raw_a is None and raw_b is None:
        return no_value(evidence=[ev1, ev2, ev3])
    val_a = field(context, "federal.source_documents.f1040se.page_2.field_68", type="money", blank="zero")
    val_b = field(context, "federal.source_documents.f1040se.page_2.field_72", type="money", blank="zero")
    return value(abs(val_a) + abs(val_b), evidence=[ev1, ev2, ev3])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_81",
    type="money",
    mode="informational",
)
def line_34b_totals_other_income_shaded(context):
    return no_value(evidence=[embedded("b Totals"), embedded("(f) Other income from")])

@field_rule(
    target="federal.source_documents.f1040se.page_2.field_82",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_income",
)
def line_35_total_estate_and_trust_income(context):
    source = embedded("Add columns (d) and (f) of line 34a")
    raw_d = field(context, "federal.source_documents.f1040se.page_2.field_75", type="money")
    raw_f = field(context, "federal.source_documents.f1040se.page_2.field_77", type="money")
    if raw_d is None and raw_f is None:
        return no_value(evidence=[source])
    col_d = field(context, "federal.source_documents.f1040se.page_2.field_75", type="money", blank="zero")
    col_f = field(context, "federal.source_documents.f1040se.page_2.field_77", type="money", blank="zero")
    return value(col_d + col_f, evidence=[source, embedded("35")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_83",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_losses",
)
def line_36_total_estate_and_trust_losses(context):
    source = embedded("Add columns (c) and (e) of line 34b")
    raw_c = field(context, "federal.source_documents.f1040se.page_2.field_78", type="money")
    raw_e = field(context, "federal.source_documents.f1040se.page_2.field_80", type="money")
    if raw_c is None and raw_e is None:
        return no_value(evidence=[source])
    col_c = field(context, "federal.source_documents.f1040se.page_2.field_78", type="money", blank="zero")
    col_e = field(context, "federal.source_documents.f1040se.page_2.field_80", type="money", blank="zero")
    return value(abs(col_c) + abs(col_e), evidence=[source, embedded("36 ( )")])


@field_rule(
    target="federal.source_documents.f1040se.page_2.field_84",
    type="money",
    mode="calculated",
    provides="total_estate_and_trust_income_or_loss",
)
def line_37_total_estate_and_trust_income_or_loss(context):
    source = embedded("Total estate and trust income or (loss). Combine lines 35 and 36")
    note = instruction(
        "federal.source_documents.i1040se.section_0043",
        "Do not include this amount in the total on line 37.",
    )
    raw_35 = field(context, "federal.source_documents.f1040se.page_2.field_82", type="money")
    raw_36 = field(context, "federal.source_documents.f1040se.page_2.field_83", type="money")
    if raw_35 is None and raw_36 is None:
        return no_value(evidence=[source])
    line_35 = field(context, "federal.source_documents.f1040se.page_2.field_82", type="money", blank="zero")
    line_36 = field(context, "federal.source_documents.f1040se.page_2.field_83", type="money", blank="zero")
    return value(line_35 - line_36, evidence=[source, embedded("37"), note])

@field_rule(target='federal.source_documents.f1040se.page_2.field_85', type='text', mode='user_entry')
def remic_name_line_38(context):
    name = fact(context, 'remic_name', type='text', label='(a) Name')
    source = embedded('(a) Name')
    if name is None:
        return no_value(evidence=[source, embedded('38')])
    return value(name, evidence=[source, embedded('38')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_86', type='text', mode='user_entry')
def remic_ein_line_38(context):
    ein = fact(context, 'remic_ein', type='text', label='(b) Employer identification number')
    source = embedded('(b) Employer')
    if ein is None:
        return no_value(evidence=[source, embedded('identification number')])
    return value(ein, evidence=[source, embedded('identification number')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_87', type='money', mode='user_entry')
def remic_excess_inclusion_line_38(context):
    amount = fact(context, 'remic_excess_inclusion', type='money', label='(c) Excess inclusion from Schedules Q, line 2c (see instructions)')
    evidence = [embedded('(c) Excess inclusion from'), embedded('Schedules Q, line 2c'), embedded('(see instructions)'), instruction('federal.source_documents.i1040se.section_0044', 'Column (c). Report the total of the amounts shown on\nSchedule(s) Q (Form 1066), line 2c.')]
    if amount is None:
        return no_value(evidence=[embedded('(c) Excess inclusion from'), embedded('Schedules Q, line 2c'), embedded('(see instructions)'), instruction('federal.source_documents.i1040se.section_0044', 'Column (c). Report the total of the amounts shown on\nSchedule(s) Q (Form 1066), line 2c.')])
    return value(amount, evidence=[embedded('(c) Excess inclusion from'), embedded('Schedules Q, line 2c'), embedded('(see instructions)'), instruction('federal.source_documents.i1040se.section_0044', 'Column (c). Report the total of the amounts shown on\nSchedule(s) Q (Form 1066), line 2c.')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_88', type='money', mode='user_entry')
def remic_taxable_income_or_loss_line_38(context):
    amount = fact(context, 'remic_taxable_income_or_loss', type='money', label='(d) Taxable income (net loss) from Schedules Q, line 1b')
    evidence = [embedded('(d) Taxable income'), embedded('(net loss) from'), embedded('Schedules Q, line 1b')]
    if amount is None:
        return no_value(evidence=[embedded('(d) Taxable income'), embedded('(net loss) from'), embedded('Schedules Q, line 1b')])
    return value(amount, evidence=[embedded('(d) Taxable income'), embedded('(net loss) from'), embedded('Schedules Q, line 1b')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_89', type='money', mode='user_entry')
def remic_income_line_38(context):
    amount = fact(context, 'remic_income', type='money', label='(e) Income from Schedules Q, line 3b')
    evidence = [embedded('(e) Income from'), embedded('Schedules Q, line 3b'), instruction('federal.source_documents.i1040se.section_0044', 'Column (e). Report the amount(s) shown on Schedule(s) Q\n(Form 1066), line 3b.')]
    if amount is None:
        return no_value(evidence=[embedded('(e) Income from'), embedded('Schedules Q, line 3b'), instruction('federal.source_documents.i1040se.section_0044', 'Column (e). Report the amount(s) shown on Schedule(s) Q\n(Form 1066), line 3b.')])
    return value(amount, evidence=[embedded('(e) Income from'), embedded('Schedules Q, line 3b'), instruction('federal.source_documents.i1040se.section_0044', 'Column (e). Report the amount(s) shown on Schedule(s) Q\n(Form 1066), line 3b.')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_90', type='money', mode='calculated', provides='total_remic_income_or_loss')
def total_remic_income_or_loss_line_39(context):
    source = embedded('Combine columns (d) and (e) only. Enter the result here and include in the total on line 41 below')
    inst = instruction('federal.source_documents.i1040se.section_0044', 'Do not include the amount shown in column (c) in the\ntotal on Schedule E, line 39.')
    raw_d = field(context, 'federal.source_documents.f1040se.page_2.field_88', type='money')
    raw_e = field(context, 'federal.source_documents.f1040se.page_2.field_89', type='money')
    if raw_d is None and raw_e is None:
        return no_value(evidence=[source, embedded('39'), inst])
    col_d = field(context, 'federal.source_documents.f1040se.page_2.field_88', type='money', blank='zero')
    col_e = field(context, 'federal.source_documents.f1040se.page_2.field_89', type='money', blank='zero')
    return value(col_d + col_e, evidence=[source, embedded('39'), inst])

@field_rule(target='federal.source_documents.f1040se.page_2.field_91', type='money', mode='user_entry')
def net_farm_rental_income_or_loss_line_40(context):
    amount = fact(context, 'net_farm_rental_income_or_loss', type='money', label='Net farm rental income or (loss) from Form 4835. Also, complete line 42 below')
    source = embedded('Net farm rental income or (loss) from Form 4835. Also, complete line 42 below')
    if amount is None:
        return no_value(evidence=[source, embedded('40')])
    return value(amount, evidence=[source, embedded('40')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_92', type='money', mode='calculated', provides='total_supplemental_income_or_loss')
def total_supplemental_income_or_loss_line_41(context):
    source = embedded('Total income or (loss). Combine lines 26, 32, 37, 39, and 40. Enter the result here and on Schedule')
    raw_26 = field(context, 'federal.source_documents.f1040se.page_1.field_91', type='money')
    raw_32 = field(context, 'federal.source_documents.f1040se.page_2.field_61', type='money')
    raw_37 = field(context, 'federal.source_documents.f1040se.page_2.field_84', type='money')
    raw_39 = field(context, 'federal.source_documents.f1040se.page_2.field_90', type='money')
    raw_40 = field(context, 'federal.source_documents.f1040se.page_2.field_91', type='money')
    if raw_26 is None and raw_32 is None and (raw_37 is None) and (raw_39 is None) and (raw_40 is None):
        return no_value(evidence=[source, embedded('1 (Form 1040), line 5'), embedded('41')])
    val_26 = field(context, 'federal.source_documents.f1040se.page_1.field_91', type='money', blank='zero')
    val_32 = field(context, 'federal.source_documents.f1040se.page_2.field_61', type='money', blank='zero')
    val_37 = field(context, 'federal.source_documents.f1040se.page_2.field_84', type='money', blank='zero')
    val_39 = field(context, 'federal.source_documents.f1040se.page_2.field_90', type='money', blank='zero')
    val_40 = field(context, 'federal.source_documents.f1040se.page_2.field_91', type='money', blank='zero')
    total = val_26 + val_32 + val_37 + val_39 + val_40
    return value(total, evidence=[source, embedded('1 (Form 1040), line 5'), embedded('41')])

@field_rule(target='federal.source_documents.f1040se.page_2.field_93', type='money', mode='user_entry')
def gross_farming_and_fishing_income_line_42(context):
    amount = fact(context, 'gross_farming_and_fishing_income', type='money', label='Reconciliation of farming and fishing income. Enter your gross farming and fishing income reported on Form 4835, line 7; Schedule K-1 (Form 1065), box 14, code B; Schedule K-1 (Form 1120-S), box 17, code AN; and Schedule K-1 (Form 1041), box 14, code F. See instructions')
    source = embedded('Reconciliation of farming and fishing income. Enter your gross')
    inst = instruction('federal.source_documents.i1040se.section_0045', 'Special estimated tax rules may apply if you have gross farming\nor fishing income.')
    evidence_list = [source, embedded('farming and fishing income reported on Form 4835, line 7; Schedule K-1'), embedded('(Form 1065), box 14, code B; Schedule K-1 (Form 1120-S), box 17, code'), embedded('AN; and Schedule K-1 (Form 1041), box 14, code F. See instructions'), embedded('42'), inst]
    if amount is None:
        return no_value(evidence=[source, embedded('farming and fishing income reported on Form 4835, line 7; Schedule K-1'), embedded('(Form 1065), box 14, code B; Schedule K-1 (Form 1120-S), box 17, code'), embedded('AN; and Schedule K-1 (Form 1041), box 14, code F. See instructions'), embedded('42'), inst])
    return value(amount, evidence=[source, embedded('farming and fishing income reported on Form 4835, line 7; Schedule K-1'), embedded('(Form 1065), box 14, code B; Schedule K-1 (Form 1120-S), box 17, code'), embedded('AN; and Schedule K-1 (Form 1041), box 14, code F. See instructions'), embedded('42'), inst])

@field_rule(target='federal.source_documents.f1040se.page_2.field_94', type='money', mode='user_entry')
def real_estate_professionals_net_income_or_loss_line_43(context):
    amount = fact(context, 'real_estate_professionals_net_income_or_loss', type='money', label='Reconciliation for real estate professionals. If you were a real estate professional (see instructions), enter the net income or (loss) you reported anywhere on Form 1040, Form 1040-SR, or Form 1040-NR from all rental real estate activities in which you materially participated under the passive activity loss rules')
    source = embedded('Reconciliation for real estate professionals. If you were a real estate')
    inst = instruction('federal.source_documents.i1040se.section_0013', 'If you were a real estate professional for 2025, complete\nSchedule E, line 43.')
    evidence_list = [source, embedded('professional (see instructions), enter the net income or (loss) you'), embedded('reported anywhere on Form 1040, Form 1040-SR, or Form 1040-NR'), embedded('from all rental real estate activities in which you materially participated'), embedded('under the passive activity loss rules'), embedded('43'), inst]
    if amount is None:
        return no_value(evidence=[source, embedded('professional (see instructions), enter the net income or (loss) you'), embedded('reported anywhere on Form 1040, Form 1040-SR, or Form 1040-NR'), embedded('from all rental real estate activities in which you materially participated'), embedded('under the passive activity loss rules'), embedded('43'), inst])
    return value(amount, evidence=[source, embedded('professional (see instructions), enter the net income or (loss) you'), embedded('reported anywhere on Form 1040, Form 1040-SR, or Form 1040-NR'), embedded('from all rental real estate activities in which you materially participated'), embedded('under the passive activity loss rules'), embedded('43'), inst])
