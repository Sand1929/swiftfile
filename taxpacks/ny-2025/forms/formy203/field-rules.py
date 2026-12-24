@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_1",
    type="date",
    mode="user_entry",
)
def fiscal_year_beginning_date(context):
    val = fact(
        context,
        "fiscal_year_begin_date",
        type="date",
        label="Fiscal year beginning date",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_2",
    type="date",
    mode="user_entry",
)
def fiscal_year_ending_date(context):
    val = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="Fiscal year ending date",
    )
    if val is None:
        return no_value(evidence=[embedded("and ending")])
    return value(val, evidence=[embedded("and ending")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_3",
    type="text",
    mode="copied",
)
def name_as_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on Form IT-201 or IT-203",
    )
    if val is None:
        return no_value(
            evidence=[embedded("Name as shown on Form IT-201 or IT-203")]
        )
    return value(
        val, evidence=[embedded("Name as shown on Form IT-201 or IT-203")]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_4",
    type="text",
    mode="copied",
)
def taxpayer_social_security_number(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_5",
    type="choice",
    mode="choice",
)
def yonkers_resident_part_year_yes(context):
    res = choice(
        context,
        "yonkers_resident_part_year",
        label="Were you a Yonkers resident for any part of the taxable year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "yes":
        return value(
            "yes",
            evidence=[
                embedded(
                    "A Were you a Yonkers resident for any part of the taxable year? (mark an X in the appropriate box)"
                ),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "A Were you a Yonkers resident for any part of the taxable year? (mark an X in the appropriate box)"
            ),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_6",
    type="choice",
    mode="choice",
)
def yonkers_resident_part_year_no(context):
    res = choice(
        context,
        "yonkers_resident_part_year",
        label="Were you a Yonkers resident for any part of the taxable year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "no":
        return value(
            "no",
            evidence=[
                embedded(
                    "A Were you a Yonkers resident for any part of the taxable year? (mark an X in the appropriate box)"
                ),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "A Were you a Yonkers resident for any part of the taxable year? (mark an X in the appropriate box)"
            ),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_7",
    type="date",
    mode="user_entry",
)
def yonkers_residence_period_from(context):
    val = fact(
        context,
        "yonkers_residence_period_start_date",
        type="date",
        label="Period of Yonkers residence from",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "If Yes: 1. Give period of Yonkers residence. From (mmddyyyy)"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "If Yes: 1. Give period of Yonkers residence. From (mmddyyyy)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_8",
    type="date",
    mode="user_entry",
)
def yonkers_residence_period_to(context):
    val = fact(
        context,
        "yonkers_residence_period_end_date",
        type="date",
        label="Period of Yonkers residence to",
    )
    if val is None:
        return no_value(evidence=[embedded("to (mmddyyyy)")])
    return value(val, evidence=[embedded("to (mmddyyyy)")])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_9",
    type="choice",
    mode="choice",
)
def yonkers_reporting_resident_income_tax_surcharge_yes(context):
    res = choice(
        context,
        "yonkers_reporting_resident_income_tax_surcharge",
        label="Are you reporting Yonkers resident income tax surcharge on your New York State return?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "yes":
        return value(
            "yes",
            evidence=[
                embedded(
                    "2. Are you reporting Yonkers resident income tax surcharge on"
                ),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "2. Are you reporting Yonkers resident income tax surcharge on"
            ),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_10",
    type="choice",
    mode="choice",
)
def yonkers_reporting_resident_income_tax_surcharge_no(context):
    res = choice(
        context,
        "yonkers_reporting_resident_income_tax_surcharge",
        label="Are you reporting Yonkers resident income tax surcharge on your New York State return?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "no":
        return value(
            "no",
            evidence=[
                embedded(
                    "2. Are you reporting Yonkers resident income tax surcharge on"
                ),
                embedded("No"),
                embedded("(submit explanation)"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "2. Are you reporting Yonkers resident income tax surcharge on"
            ),
            embedded("No"),
            embedded("(submit explanation)"),
        ]
    )

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_11",
    type="choice",
    mode="choice",
)
def yonkers_maintained_living_quarters_yes(context):
    res = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain an apartment or other living quarters in Yonkers during any part of the year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "yes":
        return value(
            "yes",
            evidence=[
                embedded(
                    "B Did you or your spouse maintain an apartment or other living quarters"
                ),
                embedded(
                    "in Yonkers during any part of the year?...................................................................................... Yes"
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "B Did you or your spouse maintain an apartment or other living quarters"
            ),
            embedded(
                "in Yonkers during any part of the year?...................................................................................... Yes"
            ),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_12",
    type="choice",
    mode="choice",
)
def yonkers_maintained_living_quarters_no(context):
    res = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain an apartment or other living quarters in Yonkers during any part of the year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "no":
        return value(
            "no",
            evidence=[
                embedded(
                    "B Did you or your spouse maintain an apartment or other living quarters"
                ),
                embedded(
                    "in Yonkers during any part of the year?......................................................................................"
                ),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "B Did you or your spouse maintain an apartment or other living quarters"
            ),
            embedded(
                "in Yonkers during any part of the year?......................................................................................"
            ),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_13",
    type="whole_number",
    mode="user_entry",
)
def yonkers_living_quarters_days_spent(context):
    val = fact(
        context,
        "yonkers_living_quarters_days_spent",
        type="whole_number",
        label="Number of days spent in Yonkers during 2025",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "If Yes, give address below and enter the number of days spent in Yonkers during 2025:"
                ),
                embedded("days"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "If Yes, give address below and enter the number of days spent in Yonkers during 2025:"
            ),
            embedded("days"),
        ],
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def yonkers_living_quarters_address(context):
    val = fact(
        context,
        "yonkers_living_quarters_address",
        type="text",
        label="Address of Yonkers living quarters",
    )
    if val is None:
        return no_value(evidence=[embedded("Address:")])
    return value(val, evidence=[embedded("Address:")])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_15",
    type="choice",
    mode="choice",
)
def yonkers_reporting_self_employment_income_yes(context):
    res = choice(
        context,
        "yonkers_reporting_self_employment_income",
        label="Are you reporting income from self-employment (on line 2 below)?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "yes":
        return value(
            "yes",
            evidence=[
                embedded(
                    "C Are you reporting income from self-employment (on line 2 below)?......... Yes"
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "C Are you reporting income from self-employment (on line 2 below)?......... Yes"
            ),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_16",
    type="choice",
    mode="choice",
)
def yonkers_reporting_self_employment_income_no(context):
    res = choice(
        context,
        "yonkers_reporting_self_employment_income",
        label="Are you reporting income from self-employment (on line 2 below)?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if res == "no":
        return value(
            "no",
            evidence=[
                embedded(
                    "C Are you reporting income from self-employment (on line 2 below)?........."
                ),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "C Are you reporting income from self-employment (on line 2 below)?........."
            ),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def business_name(context):
    val = fact(
        context,
        "business_name",
        type="text",
        label="Business name",
    )
    if val is None:
        return no_value(evidence=[embedded("Business name")])
    return value(val, evidence=[embedded("Business name")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def business_address(context):
    val = fact(
        context,
        "business_address",
        type="text",
        label="Business address",
    )
    if val is None:
        return no_value(evidence=[embedded("Business address")])
    return value(val, evidence=[embedded("Business address")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def business_employer_identification_number(context):
    val = fact(
        context,
        "business_ein",
        type="text",
        label="Employer identification number",
    )
    if val is None:
        return no_value(
            evidence=[embedded("Employer identification number")]
        )
    return value(
        val, evidence=[embedded("Employer identification number")]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def principal_business_activity(context):
    val = fact(
        context,
        "principal_business_activity",
        type="text",
        label="Principal business activity",
    )
    if val is None:
        return no_value(
            evidence=[embedded("Principal business activity")]
        )
    return value(
        val, evidence=[embedded("Principal business activity")]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_21",
    type="choice",
    mode="choice",
)
def form_of_business_sole_proprietorship(context):
    res = choice(
        context,
        "form_of_business",
        label="Form of business",
        options={
            "sole_proprietorship": "Sole proprietorship",
            "partnership": "Partnership",
            "other": "Other",
        },
    )
    if res == "sole_proprietorship":
        return value(
            "sole_proprietorship",
            evidence=[
                embedded("Form of business: Sole proprietorship")
            ],
        )
    return no_value(
        evidence=[embedded("Form of business: Sole proprietorship")]
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_22",
    type="choice",
    mode="choice",
)
def form_of_business_partnership(context):
    res = choice(
        context,
        "form_of_business",
        label="Form of business",
        options={
            "sole_proprietorship": "Sole proprietorship",
            "partnership": "Partnership",
            "other": "Other",
        },
    )
    if res == "partnership":
        return value(
            "partnership",
            evidence=[embedded("Partnership")],
        )
    return no_value(evidence=[embedded("Partnership")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_23",
    type="choice",
    mode="choice",
)
def form_of_business_other(context):
    res = choice(
        context,
        "form_of_business",
        label="Form of business",
        options={
            "sole_proprietorship": "Sole proprietorship",
            "partnership": "Partnership",
            "other": "Other",
        },
    )
    if res == "other":
        return value(
            "other",
            evidence=[embedded("Other")],
        )
    return no_value(evidence=[embedded("Other")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def form_of_business_other_explanation(context):
    val = fact(
        context,
        "form_of_business_other_explanation",
        type="text",
        label="Form of business other explanation",
    )
    if val is None:
        return no_value(evidence=[embedded("(explain)")])
    return value(val, evidence=[embedded("(explain)")])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def gross_wages_and_other_employee_compensation(context):
    val = fact(
        context,
        "gross_wages_and_other_employee_compensation",
        type="money",
        label="Gross wages and other employee compensation",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1 Gross wages and other employee compensation")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1 Gross wages and other employee compensation")
        ],
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def net_earnings_from_self_employment(context):
    val = fact(
        context,
        "net_earnings_from_self_employment",
        type="money",
        label="Net earnings from self-employment",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "2 Net earnings from self-employment (see instructions; if claiming an allocation, include amount from"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "2 Net earnings from self-employment (see instructions; if claiming an allocation, include amount from"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_27",
    type="money",
    mode="calculated",
    provides="total_gross_wages_and_net_earnings",
)
def total_gross_wages_and_net_earnings(context):
    line_1 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_25",
        type="money",
    )
    line_2 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_26",
        type="money",
    )
    ev = embedded("3 Add lines 1 and 2")
    if line_1 is None and line_2 is None:
        return no_value(evidence=[ev])
    val_1 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_25",
        type="money",
        blank="zero",
    )
    val_2 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_26",
        type="money",
        blank="zero",
    )
    return value(val_1 + val_2, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_28",
    type="money",
    mode="user_entry",
)
def startup_ny_wages(context):
    val = fact(
        context,
        "startup_ny_wages",
        type="money",
        label="START-UP NY wages",
    )
    if val is None:
        return no_value(evidence=[embedded("3a START-UP NY wages")])
    return value(val, evidence=[embedded("3a START-UP NY wages")])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_29",
    type="money",
    mode="calculated",
    provides="wages_and_net_earnings_less_startup_ny",
)
def wages_and_net_earnings_less_startup_ny(context):
    line_3 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_27",
        type="money",
    )
    ev = embedded("3b Subtract line 3a from line 3")
    if line_3 is None:
        return no_value(evidence=[ev])
    line_3a = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_28",
        type="money",
        blank="zero",
    )
    return value(line_3 - line_3a, evidence=[ev])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_30",
    type="money",
    mode="calculated",
    provides="allowable_exclusion",
)
def allowable_exclusion(context):
    ev_line4 = embedded(
        "4 Allowable exclusion (see instructions; use Exclusion table below)"
    )
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0006",
        "Line 4\u2003 Allowable exclusion \u2013 Enter your allowable exclusion. You are\nallowed an exclusion against the total amount of wages and net earnings\nfrom self-employment allocated to Yonkers (line 3b amount). Use the\nExclusion table on the front of Form Y-203 to find your exclusion.",
    )
    ev_excess = embedded(
        "* If the total of wages and net earnings (amount from line 3b)\nexceeds $30,000 for the year, there is no exclusion amount."
    )
    ev_12 = embedded("12")

    line_3b = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_29",
        type="money",
    )
    if line_3b is None:
        return no_value(evidence=[ev_line4])

    if line_3b > dollars(30000):
        return value(dollars(0), evidence=[ev_excess, ev_line4])

    if line_3b <= dollars(0):
        return value(dollars(0), evidence=[ev_line4])

    months = fact(
        context,
        "yonkers_nonresidence_months",
        type="whole_number",
        label="Number of months of Yonkers nonresidence or short tax year",
    )
    if months is None:
        lived = fact(
            context,
            "taxpayer_months_lived_in_yonkers",
            type="whole_number",
            label="Number of months you lived in Yonkers in 2025",
        )
        if lived is None:
            lived = fact(
                context,
                "yonkers_months_lived_taxpayer",
                type="whole_number",
                label="Number of months you lived in Yonkers in 2025",
            )
        if lived is not None:
            months = whole_number(12) - lived

    if months is None:
        part_year_yes = field(
            context,
            "ny.source_documents.y203_2025_fill_in.page_1.field_5",
            type="choice",
        )
        if part_year_yes != "yes":
            months = whole_number(12)

    if months is None:
        return no_value(evidence=[ev_line4])

    if months <= 0:
        return value(dollars(0), evidence=[ev_line4])

    if months > 12:
        months = whole_number(12)

    exclusion = lookup(
        context,
        "ny.formy203.exclusion_table",
        keys=[months, line_3b],
        type="money",
        column="exclusion_amount",
    )
    if exclusion is None:
        return no_value(evidence=[ev_line4, ev_instr])

    return value(exclusion, evidence=[ev_line4, ev_instr, ev_12])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_31",
    type="money",
    mode="calculated",
    provides="taxable_amount",
)
def yonkers_taxable_amount(context):
    line_3b = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_29",
        type="money",
    )
    ev = embedded(
        "5 Taxable amount (subtract line 4 from line 3b; if line 4 is more than line 3b, enter 0)................................."
    )
    if line_3b is None:
        return no_value(evidence=[ev])
    line_4 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_30",
        type="money",
        blank="zero",
    )
    if line_4 > line_3b:
        return value(dollars(0), evidence=[ev])
    return value(line_3b - line_4, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_1.field_32",
    type="money",
    mode="calculated",
    provides="total_nonresident_earnings_tax",
)
def yonkers_total_nonresident_earnings_tax(context):
    line_5 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_1.field_31",
        type="money",
    )
    ev = embedded(
        "6 Total nonresident earnings tax (multiply line 5 by 0.5% [0.005])."
    )
    if line_5 is None:
        return no_value(evidence=[ev])
    tax = round_dollars(line_5 * 0.005)
    return value(tax, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_1",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_total_days(context):
    val = fact(
        context,
        "schedule_a_total_days",
        type="whole_number",
        label="Total days (Schedule A, line 7)",
    )
    ev = embedded(
        "7 Total days (see instructions)...................................................................................................................................."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_2",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_saturdays_sundays_not_worked(context):
    val = fact(
        context,
        "schedule_a_saturdays_sundays_not_worked",
        type="whole_number",
        label="Saturdays and Sundays (not worked)",
    )
    ev = embedded(
        "8 Saturdays and Sundays (not worked)............................................."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_3",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_holidays_not_worked(context):
    val = fact(
        context,
        "schedule_a_holidays_not_worked",
        type="whole_number",
        label="Holidays (not worked)",
    )
    ev = embedded(
        "9 Holidays (not worked)....................................................................."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_4",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_sick_leave_days(context):
    val = fact(
        context,
        "schedule_a_sick_leave_days",
        type="whole_number",
        label="Sick leave",
    )
    ev = embedded(
        "10 Sick leave .................................................................................... 10"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_5",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_vacation_days(context):
    val = fact(
        context,
        "schedule_a_vacation_days",
        type="whole_number",
        label="Vacation",
    )
    ev = embedded(
        "11 Vacation........................................................................................ 11"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_6",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_other_nonworking_days(context):
    val = fact(
        context,
        "schedule_a_other_nonworking_days",
        type="whole_number",
        label="Other nonworking days",
    )
    ev = embedded(
        "12 Other nonworking days ................................................................ 12"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_7",
    type="whole_number",
    mode="calculated",
    provides="schedule_a_total_nonworking_days",
)
def schedule_a_total_nonworking_days(context):
    ev = embedded(
        "13 Total nonworking days (add lines 8 through 12)....................................................................................................... 13"
    )
    line_7 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_1",
        type="whole_number",
    )
    line_8 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_2",
        type="whole_number",
    )
    line_9 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_3",
        type="whole_number",
    )
    line_10 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_4",
        type="whole_number",
    )
    line_11 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_5",
        type="whole_number",
    )
    line_12 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_6",
        type="whole_number",
    )

    if (
        line_7 is None
        and line_8 is None
        and line_9 is None
        and line_10 is None
        and line_11 is None
        and line_12 is None
    ):
        return no_value(evidence=[ev])

    val_8 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_2",
        type="whole_number",
        blank="zero",
    )
    val_9 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_3",
        type="whole_number",
        blank="zero",
    )
    val_10 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_4",
        type="whole_number",
        blank="zero",
    )
    val_11 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_5",
        type="whole_number",
        blank="zero",
    )
    val_12 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_6",
        type="whole_number",
        blank="zero",
    )
    return value(val_8 + val_9 + val_10 + val_11 + val_12, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_8",
    type="whole_number",
    mode="calculated",
    provides="schedule_a_total_days_worked_in_year",
)
def schedule_a_total_days_worked_in_year(context):
    ev = embedded(
        "14 Total days worked in year at this job (subtract line 13 from line 7)........................................................................... 14"
    )
    line_7 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_1",
        type="whole_number",
    )
    if line_7 is None:
        return no_value(evidence=[ev])
    line_13 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_7",
        type="whole_number",
        blank="zero",
    )
    return value(line_7 - line_13, evidence=[ev])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_9",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_days_worked_outside_yonkers(context):
    val = fact(
        context,
        "schedule_a_days_worked_outside_yonkers",
        type="whole_number",
        label="15 Total days included in line 14 worked outside of Yonkers",
    )
    ev = embedded(
        "15 Total days included in line 14 worked outside of Yonkers .................................................. 15"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_10",
    type="whole_number",
    mode="user_entry",
)
def schedule_a_days_worked_at_home(context):
    val = fact(
        context,
        "schedule_a_days_worked_at_home",
        type="whole_number",
        label="16 Enter number of days worked at home included in line 15 amount",
    )
    ev = embedded(
        "16 Enter number of days worked at home included in line 15 amount.................................... 16"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_11",
    type="whole_number",
    mode="calculated",
    provides="schedule_a_days_worked_outside_yonkers_less_home",
)
def schedule_a_days_worked_outside_yonkers_less_home(context):
    ev = embedded(
        "17 Subtract line 16 from line 15................................................................................................................................. 17"
    )
    line_15 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_9",
        type="whole_number",
    )
    if line_15 is None:
        return no_value(evidence=[ev])
    line_16 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_10",
        type="whole_number",
        blank="zero",
    )
    return value(line_15 - line_16, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_12",
    type="whole_number",
    mode="calculated",
    provides="schedule_a_days_worked_in_yonkers",
)
def schedule_a_days_worked_in_yonkers(context):
    ev = embedded(
        "18 Days worked in Yonkers (subtract line 17 from line 14)............................................................................................. 18"
    )
    line_14 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_8",
        type="whole_number",
    )
    if line_14 is None:
        return no_value(evidence=[ev])
    line_17 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_11",
        type="whole_number",
        blank="zero",
    )
    return value(line_14 - line_17, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_13",
    type="whole_number",
    mode="copied",
)
def schedule_a_days_from_line_14(context):
    ev = embedded(
        "19 Enter number of days from line 14 above ............................................................................................................ 19"
    )
    val = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_8",
        type="whole_number",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_14",
    type="rate",
    mode="calculated",
    provides="schedule_a_yonkers_allocation_rate",
)
def schedule_a_yonkers_allocation_rate(context):
    ev = embedded(
        "20 Divide line 18 by line 19; round the result to the fourth decimal place"
    )
    line_18 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_12",
        type="whole_number",
    )
    line_19 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_13",
        type="whole_number",
    )
    if line_18 is None or line_19 is None:
        return no_value(evidence=[ev])
    if line_19 <= 0:
        return no_value(evidence=[ev])
    res = round_rate(min(max(0, line_18), line_19) / line_19, 4)
    return value(res, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def schedule_a_gross_wages_to_be_allocated(context):
    ev = embedded(
        "21 Gross wages and other employee compensation to be allocated"
    )
    val = fact(
        context,
        "schedule_a_gross_wages_to_be_allocated",
        type="money",
        label="21 Gross wages and other employee compensation to be allocated",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="schedule_a_allocated_wage_and_salary_income",
)
def schedule_a_allocated_wage_and_salary_income(context):
    ev = embedded(
        "22 Yonkers allocated wage and salary income (multiply line 20 by line 21)."
    )
    ev_line1 = embedded("Include this amount on line 1.")
    line_20 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_14",
        type="rate",
    )
    line_21 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_15",
        type="money",
    )
    if line_20 is None or line_21 is None:
        return no_value(evidence=[ev, ev_line1])
    res = round_dollars(line_20 * line_21)
    return value(res, evidence=[ev, ev_line1])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_17",
    type="text",
    mode="user_entry",
)
def schedule_b_business_street_address_1(context):
    ev1 = embedded(
        "Schedule B – List all places, both in and out of Yonkers, where you carry on business"
    )
    ev2 = embedded("Street address")
    val = fact(
        context,
        "schedule_b_business_street_address.business_location_1",
        type="text",
        label="Street address",
    )
    if val is None:
        return no_value(evidence=[ev1, ev2])
    return value(val, evidence=[ev1, ev2])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_18",
    type="text",
    mode="user_entry",
)
def schedule_b_business_city_and_state_1(context):
    ev1 = embedded(
        "Schedule B – List all places, both in and out of Yonkers, where you carry on business"
    )
    ev2 = embedded("City and state")
    val = fact(
        context,
        "schedule_b_business_city_and_state.business_location_1",
        type="text",
        label="City and state",
    )
    if val is None:
        return no_value(evidence=[ev1, ev2])
    return value(val, evidence=[ev1, ev2])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def schedule_b_business_description_1(context):
    ev1 = embedded(
        "Schedule B – List all places, both in and out of Yonkers, where you carry on business"
    )
    ev2 = embedded("Description (see instructions)")
    val = fact(
        context,
        "schedule_b_business_description.business_location_1",
        type="text",
        label="Description (see instructions)",
    )
    if val is None:
        return no_value(evidence=[ev1, ev2])
    return value(val, evidence=[ev1, ev2])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_20",
    type="text",
    mode="user_entry",
)
def schedule_b_business_street_address_2(context):
    ev = embedded("Street address")
    val = fact(
        context,
        "schedule_b_business_street_address.business_location_2",
        type="text",
        label="Street address",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_21",
    type="text",
    mode="user_entry",
)
def schedule_b_business_city_and_state_2(context):
    ev = embedded("City and state")
    val = fact(
        context,
        "schedule_b_business_city_and_state.business_location_2",
        type="text",
        label="City and state",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_22",
    type="text",
    mode="user_entry",
)
def schedule_b_business_description_2(context):
    ev = embedded("Description (see instructions)")
    val = fact(
        context,
        "schedule_b_business_description.business_location_2",
        type="text",
        label="Description (see instructions)",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_23",
    type="text",
    mode="user_entry",
)
def schedule_b_business_street_address_3(context):
    ev = embedded("Street address")
    val = fact(
        context,
        "schedule_b_business_street_address.business_location_3",
        type="text",
        label="Street address",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_24",
    type="text",
    mode="user_entry",
)
def schedule_b_business_city_and_state_3(context):
    ev = embedded("City and state")
    val = fact(
        context,
        "schedule_b_business_city_and_state.business_location_3",
        type="text",
        label="City and state",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def schedule_b_business_description_3(context):
    ev = embedded("Description (see instructions)")
    val = fact(
        context,
        "schedule_b_business_description.business_location_3",
        type="text",
        label="Description (see instructions)",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_26",
    type="text",
    mode="user_entry",
)
def schedule_b_business_street_address_4(context):
    ev = embedded("Street address")
    val = fact(
        context,
        "schedule_b_business_street_address.business_location_4",
        type="text",
        label="Street address",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_27",
    type="text",
    mode="user_entry",
)
def schedule_b_business_city_and_state_4(context):
    ev = embedded("City and state")
    val = fact(
        context,
        "schedule_b_business_city_and_state.business_location_4",
        type="text",
        label="City and state",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_28",
    type="text",
    mode="user_entry",
)
def schedule_b_business_description_4(context):
    ev = embedded("Description (see instructions)")
    val = fact(
        context,
        "schedule_b_business_description.business_location_4",
        type="text",
        label="Description (see instructions)",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_29', type='money', mode='user_entry')
def schedule_c_real_property_owned_totals(context):
    val = fact(context, 'schedule_c_real_property_owned_totals', type='money', label='23 Real property owned - Column 1 Totals – in and out of Yonkers')
    ev = [embedded('23 Real property owned......................... 23'), embedded('Totals – in and out'), embedded('of Yonkers')]
    if val is None:
        return no_value(evidence=[embedded('23 Real property owned......................... 23'), embedded('Totals – in and out'), embedded('of Yonkers')])
    return value(val, evidence=[embedded('23 Real property owned......................... 23'), embedded('Totals – in and out'), embedded('of Yonkers')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_30', type='money', mode='user_entry')
def schedule_c_real_property_owned_yonkers(context):
    val = fact(context, 'schedule_c_real_property_owned_yonkers', type='money', label='23 Real property owned - Column 2 Yonkers amount')
    ev = [embedded('23 Real property owned......................... 23'), embedded('Yonkers amount')]
    if val is None:
        return no_value(evidence=[embedded('23 Real property owned......................... 23'), embedded('Yonkers amount')])
    return value(val, evidence=[embedded('23 Real property owned......................... 23'), embedded('Yonkers amount')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_31', type='money', mode='user_entry')
def schedule_c_real_property_rented_totals(context):
    val = fact(context, 'schedule_c_real_property_rented_totals', type='money', label='24 Real property rented from others - Column 1 Totals – in and out of Yonkers')
    ev = [embedded('24 Real property rented from others...... 24'), embedded('Totals – in and out'), embedded('of Yonkers')]
    if val is None:
        return no_value(evidence=[embedded('24 Real property rented from others...... 24'), embedded('Totals – in and out'), embedded('of Yonkers')])
    return value(val, evidence=[embedded('24 Real property rented from others...... 24'), embedded('Totals – in and out'), embedded('of Yonkers')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_32', type='money', mode='user_entry')
def schedule_c_real_property_rented_yonkers(context):
    val = fact(context, 'schedule_c_real_property_rented_yonkers', type='money', label='24 Real property rented from others - Column 2 Yonkers amount')
    ev = [embedded('24 Real property rented from others...... 24'), embedded('Yonkers amount')]
    if val is None:
        return no_value(evidence=[embedded('24 Real property rented from others...... 24'), embedded('Yonkers amount')])
    return value(val, evidence=[embedded('24 Real property rented from others...... 24'), embedded('Yonkers amount')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_33', type='money', mode='user_entry')
def schedule_c_tangible_personal_property_owned_totals(context):
    val = fact(context, 'schedule_c_tangible_personal_property_owned_totals', type='money', label='25 Tangible personal property owned - Column 1 Totals – in and out of Yonkers')
    ev = [embedded('25 Tangible personal property owned.... 25'), embedded('Totals – in and out'), embedded('of Yonkers')]
    if val is None:
        return no_value(evidence=[embedded('25 Tangible personal property owned.... 25'), embedded('Totals – in and out'), embedded('of Yonkers')])
    return value(val, evidence=[embedded('25 Tangible personal property owned.... 25'), embedded('Totals – in and out'), embedded('of Yonkers')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_34', type='money', mode='user_entry')
def schedule_c_tangible_personal_property_owned_yonkers(context):
    val = fact(context, 'schedule_c_tangible_personal_property_owned_yonkers', type='money', label='25 Tangible personal property owned - Column 2 Yonkers amount')
    ev = [embedded('25 Tangible personal property owned.... 25'), embedded('Yonkers amount')]
    if val is None:
        return no_value(evidence=[embedded('25 Tangible personal property owned.... 25'), embedded('Yonkers amount')])
    return value(val, evidence=[embedded('25 Tangible personal property owned.... 25'), embedded('Yonkers amount')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_35', type='money', mode='user_entry')
def schedule_c_tangible_personal_property_rented_totals(context):
    val = fact(context, 'schedule_c_tangible_personal_property_rented_totals', type='money', label='25a Tangible personal property rented from others - Column 1 Totals – in and out of Yonkers')
    ev = [embedded('25a Tangible personal property rented from others 25a'), embedded('Totals – in and out'), embedded('of Yonkers')]
    if val is None:
        return no_value(evidence=[embedded('25a Tangible personal property rented from others 25a'), embedded('Totals – in and out'), embedded('of Yonkers')])
    return value(val, evidence=[embedded('25a Tangible personal property rented from others 25a'), embedded('Totals – in and out'), embedded('of Yonkers')])

@field_rule(target='ny.source_documents.y203_2025_fill_in.page_2.field_36', type='money', mode='user_entry')
def schedule_c_tangible_personal_property_rented_yonkers(context):
    val = fact(context, 'schedule_c_tangible_personal_property_rented_yonkers', type='money', label='25a Tangible personal property rented from others - Column 2 Yonkers amount')
    ev = [embedded('25a Tangible personal property rented from others 25a'), embedded('Yonkers amount')]
    if val is None:
        return no_value(evidence=[embedded('25a Tangible personal property rented from others 25a'), embedded('Yonkers amount')])
    return value(val, evidence=[embedded('25a Tangible personal property rented from others 25a'), embedded('Yonkers amount')])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="schedule_c_property_totals",
)
def schedule_c_property_totals(context):
    ev = embedded("26 Property percentage (add lines 23")
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Line 26 – Add lines 23 through 25a in Columns 1 and 2 and enter the\ntotals on line 26.",
    )
    ev_col = embedded("Column 1")

    f29 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_29",
        type="money",
    )
    f31 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_31",
        type="money",
    )
    f33 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_33",
        type="money",
    )
    f35 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_35",
        type="money",
    )

    if f29 is None and f31 is None and f33 is None and f35 is None:
        return no_value(evidence=[ev, ev_instr, ev_col])

    v29 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_29",
        type="money",
        blank="zero",
    )
    v31 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_31",
        type="money",
        blank="zero",
    )
    v33 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_33",
        type="money",
        blank="zero",
    )
    v35 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_35",
        type="money",
        blank="zero",
    )

    return value(v29 + v31 + v33 + v35, evidence=[ev, ev_instr, ev_col])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_38",
    type="money",
    mode="calculated",
    provides="schedule_c_property_yonkers",
)
def schedule_c_property_yonkers(context):
    ev = embedded("26 Property percentage (add lines 23")
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Line 26 – Add lines 23 through 25a in Columns 1 and 2 and enter the\ntotals on line 26.",
    )
    ev_col = embedded("Column 2")

    f30 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_30",
        type="money",
    )
    f32 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_32",
        type="money",
    )
    f34 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_34",
        type="money",
    )
    f36 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_36",
        type="money",
    )

    if f30 is None and f32 is None and f34 is None and f36 is None:
        return no_value(evidence=[ev, ev_instr, ev_col])

    v30 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_30",
        type="money",
        blank="zero",
    )
    v32 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    v34 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_34",
        type="money",
        blank="zero",
    )
    v36 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_36",
        type="money",
        blank="zero",
    )

    return value(v30 + v32 + v34 + v36, evidence=[ev, ev_instr, ev_col])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_39",
    type="rate",
    mode="calculated",
    provides="schedule_c_property_percentage",
)
def schedule_c_property_percentage(context):
    ev = embedded("26 Property percentage (add lines 23")
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Divide the Column 2 total by the Column 1 total and round the result to\nthe fourth decimal place.",
    )
    ev_col = embedded("Column 3")

    col_1 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_37",
        type="money",
    )
    col_2 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_38",
        type="money",
    )

    if col_1 is None or col_2 is None:
        return no_value(evidence=[ev, ev_instr, ev_col])

    if col_1 <= 0:
        return no_value(evidence=[ev, ev_instr, ev_col])

    res = round_rate(col_2 / col_1, 4)
    return value(res, evidence=[ev, ev_instr, ev_col])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_40",
    type="money",
    mode="user_entry",
)
def schedule_c_payroll_totals(context):
    val = fact(
        context,
        "schedule_c_payroll_totals",
        type="money",
        label="27 Payroll percentage (see instructions) - Column 1 Totals – in and out of Yonkers",
    )
    ev1 = embedded("27 Payroll percentage (see instructions)")
    ev2 = embedded("Column 1")
    ev3 = embedded("Totals – in and out")
    ev4 = embedded("of Yonkers")
    if val is None:
        return no_value(evidence=[ev1, ev2, ev3, ev4])
    return value(val, evidence=[ev1, ev2, ev3, ev4])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_41",
    type="money",
    mode="user_entry",
)
def schedule_c_payroll_yonkers(context):
    val = fact(
        context,
        "schedule_c_payroll_yonkers",
        type="money",
        label="27 Payroll percentage (see instructions) - Column 2 Yonkers amount",
    )
    ev1 = embedded("27 Payroll percentage (see instructions)")
    ev2 = embedded("Column 2")
    ev3 = embedded("Yonkers amount")
    if val is None:
        return no_value(evidence=[ev1, ev2, ev3])
    return value(val, evidence=[ev1, ev2, ev3])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_42",
    type="rate",
    mode="calculated",
    provides="schedule_c_payroll_percentage",
)
def schedule_c_payroll_percentage(context):
    ev = embedded("27 Payroll percentage (see instructions)")
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Divide the Column 2 total by the Column 1 total. Round the result to the\nfourth decimal place and enter it as a percentage in Column 3.",
    )
    ev_col = embedded("Column 3")

    col_1 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_40",
        type="money",
    )
    col_2 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_41",
        type="money",
    )

    if col_1 is None or col_2 is None:
        return no_value(evidence=[ev, ev_instr, ev_col])

    if col_1 <= 0:
        return no_value(evidence=[ev, ev_instr, ev_col])

    res = round_rate(col_2 / col_1, 4)
    return value(res, evidence=[ev, ev_instr, ev_col])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_43",
    type="money",
    mode="user_entry",
)
def schedule_c_gross_income_totals(context):
    val = fact(
        context,
        "schedule_c_gross_income_totals",
        type="money",
        label="28 Gross income percentage (see instructions) - Column 1 Totals – in and out of Yonkers",
    )
    ev1 = embedded("28 Gross income percentage (see instructions) 28")
    ev2 = embedded("Column 1")
    ev3 = embedded("Totals – in and out")
    ev4 = embedded("of Yonkers")
    if val is None:
        return no_value(evidence=[ev1, ev2, ev3, ev4])
    return value(val, evidence=[ev1, ev2, ev3, ev4])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_44",
    type="money",
    mode="user_entry",
)
def schedule_c_gross_income_yonkers(context):
    val = fact(
        context,
        "schedule_c_gross_income_yonkers",
        type="money",
        label="28 Gross income percentage (see instructions) - Column 2 Yonkers amount",
    )
    ev1 = embedded("28 Gross income percentage (see instructions) 28")
    ev2 = embedded("Column 2")
    ev3 = embedded("Yonkers amount")
    if val is None:
        return no_value(evidence=[ev1, ev2, ev3])
    return value(val, evidence=[ev1, ev2, ev3])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_45",
    type="rate",
    mode="calculated",
    provides="schedule_c_gross_income_percentage",
)
def schedule_c_gross_income_percentage(context):
    ev = embedded("28 Gross income percentage (see instructions) 28")
    ev_instr = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Divide the Column 2 total by the Column 1 total. Round the result to the\nfourth decimal place",
    )
    ev_col = embedded("Column 3")

    col_1 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_43",
        type="money",
    )
    col_2 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_44",
        type="money",
    )

    if col_1 is None or col_2 is None:
        return no_value(evidence=[ev, ev_instr, ev_col])

    if col_1 <= 0:
        return no_value(evidence=[ev, ev_instr, ev_col])

    res = round_rate(col_2 / col_1, 4)
    return value(res, evidence=[ev, ev_instr, ev_col])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_46",
    type="rate",
    mode="calculated",
    provides="schedule_c_total_percentages",
)
def schedule_c_total_percentages(context):
    ev = embedded(
        "29 Total of percentages (add lines 26, 27, and 28, Column 3)............................................................................... 29"
    )
    line_26 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_39",
        type="rate",
    )
    line_27 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_42",
        type="rate",
    )
    line_28 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_45",
        type="rate",
    )

    if line_26 is None and line_27 is None and line_28 is None:
        return no_value(evidence=[ev])

    total = 0
    if line_26 is not None:
        total = total + line_26
    if line_27 is not None:
        total = total + line_27
    if line_28 is not None:
        total = total + line_28

    return value(round_rate(total, 4), evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_47",
    type="rate",
    mode="calculated",
    provides="schedule_c_business_allocation_percentage",
)
def schedule_c_business_allocation_percentage(context):
    ev1 = embedded(
        "30 Business allocation percentage (divide total percentages on line 29 by three, or by actual number of"
    )
    ev2 = embedded(
        "percentages if less than three)..................................................................................................................... 30"
    )
    ev3 = instruction(
        "ny.source_documents.y203i_2025.section_0012",
        "Line 30\u2003 Business allocation percentage \u2013 Divide the amount on\nline 29 by three (or by the actual number of percentages if less than\nthree). Round the result to the fourth decimal place and enter it as a\npercentage.",
    )
    line_29 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_46",
        type="rate",
    )
    if line_29 is None:
        return no_value(evidence=[ev1, ev2, ev3])

    line_26 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_39",
        type="rate",
    )
    line_27 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_42",
        type="rate",
    )
    line_28 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_45",
        type="rate",
    )

    count = 0
    if line_26 is not None:
        count = count + 1
    if line_27 is not None:
        count = count + 1
    if line_28 is not None:
        count = count + 1

    if count == 0:
        return no_value(evidence=[ev1, ev2, ev3])

    res = round_rate(line_29 / count, 4)
    return value(res, evidence=[ev1, ev2, ev3])

@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_48",
    type="money",
    mode="user_entry",
)
def schedule_c_net_earnings_to_be_allocated(context):
    val = fact(
        context,
        "schedule_c_net_earnings_to_be_allocated",
        type="money",
        label="31 Net earnings from self-employment to be allocated (see instructions)",
    )
    ev = embedded(
        "31 Net earnings from self-employment to be allocated (see instructions).............................................. 31"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ny.source_documents.y203_2025_fill_in.page_2.field_49",
    type="money",
    mode="calculated",
    provides="schedule_c_allocated_net_earnings_from_self_employment",
)
def schedule_c_allocated_net_earnings_from_self_employment(context):
    ev = embedded(
        "32 Allocated net earnings from self-employment (multiply line 31 by line 30; enter here and include on line 2). 32"
    )
    line_30 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_47",
        type="rate",
    )
    line_31 = field(
        context,
        "ny.source_documents.y203_2025_fill_in.page_2.field_48",
        type="money",
    )
    if line_30 is None or line_31 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_31 * line_30), evidence=[ev])
