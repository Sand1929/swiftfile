@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_1", type="text", mode="user_entry")
def schedule_cb_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(first_name, evidence=[embedded("FIRST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_2", type="text", mode="user_entry")
def schedule_cb_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(middle_initial, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_3", type="text", mode="user_entry")
def schedule_cb_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(last_name, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_4", type="text", mode="user_entry")
def schedule_cb_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_5", type="text", mode="user_entry")
def schedule_cb_principal_residence_street_address(context):
    address = fact(
        context,
        "principal_residence_street_address",
        type="text",
        label="Address of principal residence in Massachusetts",
    )
    return value(
        address,
        evidence=[embedded("ADDRESS OF PRINCIPAL RESIDENCE IN MASSACHUSETTS (DO NOT ENTER PO BOX)")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_6",
    type="text",
    mode="user_entry",
)
def schedule_cb_principal_residence_city(context):
    city = fact(
        context,
        "principal_residence_city",
        type="text",
        label="City or town of principal residence",
    )
    return value(city, evidence=[embedded("CITY/TOWN")])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_cb_principal_residence_state(context):
    state = fact(
        context,
        "principal_residence_state",
        type="text",
        label="State of principal residence",
    )
    return value(state, evidence=[embedded("STATE")])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_8",
    type="text",
    mode="user_entry",
)
def schedule_cb_principal_residence_zip(context):
    zip_code = fact(
        context,
        "principal_residence_zip",
        type="text",
        label="ZIP code of principal residence",
    )
    return value(zip_code, evidence=[embedded("ZIP")])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_9",
    type="choice",
    mode="choice",
)
def schedule_cb_living_quarters_homeowner(context):
    status = choice(
        context,
        "living_quarters_status",
        label="Living quarters status during 2025",
        options={
            "homeowner": "Homeowner",
            "renter": "Renter",
        },
    )
    if status == "homeowner":
        return value("homeowner", evidence=[embedded("Living quarters status during 2025:")])
    return no_value(evidence=[embedded("Living quarters status during 2025:")])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_10",
    type="choice",
    mode="choice",
)
def schedule_cb_living_quarters_renter(context):
    status = choice(
        context,
        "living_quarters_status",
        label="Living quarters status during 2025",
        options={
            "homeowner": "Homeowner",
            "renter": "Renter",
        },
    )
    if status == "renter":
        return value("renter", evidence=[embedded("Living quarters status during 2025:")])
    return no_value(evidence=[embedded("Living quarters status during 2025:")])

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule_cb_principal_residence_assessed_value(context):
    form_text = embedded(
        "Homeowners only, enter assessed value of principal residence as of January 1, 2025. If over $1,298,000,"
    )
    homeowner = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner != "homeowner":
        return no_value(evidence=[form_text])
    assessed_value = fact(
        context,
        "principal_residence_assessed_value",
        type="money",
        label="Assessed value of principal residence as of January 1, 2025",
        description=(
            "Assessed value of your Massachusetts principal residence as of January 1, 2025. "
            "If you own a multi-family home, mixed-use property, or more than one acre of land, "
            "enter only the assessed value of your principal residence and immediately surrounding "
            "land up to one acre."
        ),
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Enter the amount of the assessed value of your\nprincipal residence as of January 1, 2025.",
    )
    return value(assessed_value, evidence=[form_text, instr])

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_12",
    type="money",
    mode="calculated",
    provides="massachusetts_adjusted_gross_income",
)
def schedule_cb_massachusetts_adjusted_gross_income(context):
    form_text = embedded(
        "Massachusetts adjusted gross income (from line 20 of Schedule CB, line 3 worksheet on reverse)"
    )
    ev_line_1 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "1. Enter your total 5.0% income from Form 1, line 10 or Form 1-NR/PY,\nline 12. Not less than 0*",
    )
    ev_abandoned = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "*Add back any Abandoned Building Renovation deduction claimed on\nSchedule(s) C and/or E.",
    )
    ev_line_2 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "2. Enter the total of Schedule Y, lines 2 through 9b and\nline 10",
    )
    ev_line_3 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "3. Subtract line 2 from line 1. Not less than 0.",
    )
    ev_line_5 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "5. Enter any income from a partnership, trust or S corporation not reported\non Form 1 or Form 1-NR/PY",
    )
    ev_line_6 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "6. Add lines 3 through 5. Not less than 0",
    )
    ev_line_7 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "7. Enter the amount from Schedule B, line 9. If there is no entry\nin Schedule B, line 9, enter the amount from Form 1, line 20\nor Form 1-NR/PY, line 24.",
    )
    ev_line_8 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "8. Enter the amounts from Schedule B, lines 6a and 6b",
    )
    ev_line_9 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "9. Add lines 7 and 8.",
    )
    ev_line_10 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "10. Enter the amount from Schedule B, line 15",
    )
    ev_line_11 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "11. Add lines 9 and 10.",
    )
    ev_part_3 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "Part 3. Complete only if you have long-term capital gains or capital gain\ndistributions. Otherwise, enter 0 on line 18 and go to Part 4.",
    )
    ev_line_12 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "12. Enter any gains (not including any losses) included in U.S. Schedule D,\nlines 8a and 8b, col. h",
    )
    ev_line_13 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "13. Enter any gains (not including any losses) included in U.S. Schedule D,\nline 9, col. h",
    )
    ev_line_14 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "14. Enter any gains (not including any losses) included in U.S. Schedule D,\nline 10, col. h",
    )
    ev_line_15 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "15. Enter any gains (not including any losses) included in U.S. Schedule D,\nline 11, col. h",
    )
    ev_line_16 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "16. Enter any gains (not including any losses) included in U.S. Schedule D,\nline 12, col. h",
    )
    ev_line_17 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "17. Enter any gains included in U.S. Schedule D, line 13,\ncol. h. If U.S. Schedule D not filed, enter the amount from\nU.S. Form 1040, line 7a",
    )
    ev_line_18 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "18. Add lines 12 through 17",
    )
    ev_line_19 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "19. Part-year residents, enter any income earned while a nonresident\nnot included in lines 1 through 18 above. Not less than 0.",
    )
    ev_line_20 = instruction(
        "ma.source_documents.2025_schedule_cb.section_0003",
        "20. Add lines 6, 11, 18 and 19. Enter the result here and on\nSchedule CB, line 3",
    )

    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    # Part 1: 5.0% income, Schedule Y adjustments, and unreported pass-through income
    form1_5pct = semantic_value(
        context, "return.total_5_percent_income", type="money", blank="zero"
    )
    form1_5pct_is_loss = semantic_value(
        context, "return.total_5_percent_income_is_loss", type="boolean"
    )
    nrpy_5pct = semantic_value(
        context, "total_5_percent_income", type="money", blank="zero"
    )
    nrpy_5pct_is_loss = semantic_value(
        context, "total_5_percent_income_is_loss", type="boolean"
    )
    signed_form1_5pct = -abs(form1_5pct) if form1_5pct_is_loss else form1_5pct
    signed_nrpy_5pct = -abs(nrpy_5pct) if nrpy_5pct_is_loss else nrpy_5pct
    if is_full_year:
        signed_5pct = signed_form1_5pct if form1_5pct != dollars(0) else signed_nrpy_5pct
    else:
        signed_5pct = signed_nrpy_5pct if nrpy_5pct != dollars(0) else signed_form1_5pct

    abandoned_building_addback = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        blank="zero",
    )
    sched_c_net = semantic_value(context, "net_profit_or_loss", type="money")
    sched_c_abandoned = dollars(0)
    if sched_c_net is not None and sched_c_net != dollars(0):
        sched_c_abandoned_in = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
            description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
        )
        if sched_c_abandoned_in is not None:
            sched_c_abandoned = abs(sched_c_abandoned_in)
    line_1 = max(
        dollars(0),
        signed_5pct + abs(abandoned_building_addback) + sched_c_abandoned,
    )

    sched_y_line_2 = semantic_value(
        context, "penalty_early_savings_withdrawal_deduction", type="money", blank="zero"
    )
    sched_y_line_3 = semantic_value(
        context, "deductible_alimony_paid", type="money", blank="zero"
    )
    sched_y_line_4a = semantic_value(
        context, "firefighter_police_officer_excludible_income", type="money", blank="zero"
    )
    sched_y_line_4b = semantic_value(
        context, "income_exempt_under_us_tax_treaty", type="money", blank="zero"
    )
    sched_y_line_5 = semantic_value(
        context, "moving_expenses_armed_forces_deduction", type="money", blank="zero"
    )
    sched_y_line_6 = semantic_value(
        context, "medical_savings_account_deduction", type="money", blank="zero"
    )
    sched_y_line_7 = semantic_value(
        context, "self_employed_health_insurance_deduction", type="money", blank="zero"
    )
    sched_y_line_8 = semantic_value(
        context, "health_savings_accounts_deduction", type="money", blank="zero"
    )
    sched_y_line_9a = semantic_value(
        context, "certain_qualified_deductions_from_us_form_1040", type="money", blank="zero"
    )
    sched_y_line_9b = semantic_value(
        context, "certain_business_expenses_from_us_form_1040", type="money", blank="zero"
    )
    sched_y_line_10 = semantic_value(
        context, "student_loan_interest_deduction", type="money", blank="zero"
    )
    line_2 = (
        sched_y_line_2
        + sched_y_line_3
        + sched_y_line_4a
        + sched_y_line_4b
        + sched_y_line_5
        + sched_y_line_6
        + sched_y_line_7
        + sched_y_line_8
        + sched_y_line_9a
        + sched_y_line_9b
        + sched_y_line_10
    )

    line_3 = max(dollars(0), line_1 - line_2)

    line_5_input = fact(
        context,
        "schedule_cb.unreported_passthrough_income",
        type="money",
        label="Income from a partnership, trust, or S corporation not reported on Form 1 or Form 1-NR/PY",
        description="Enter any income from a partnership, trust, or S corporation not reported on Form 1 or Form 1-NR/PY (enter 0 if none).",
    )
    line_5 = line_5_input if line_5_input is not None else dollars(0)
    line_6 = max(dollars(0), line_3 + line_5)

    # Part 2: Interest, dividends, short-term capital gains, collectibles, and installment sales
    sched_b_line_9 = semantic_value(
        context, "net_interest_and_dividend_income", type="money"
    )
    if sched_b_line_9 is not None:
        line_7 = sched_b_line_9
    else:
        sched_b_line_38 = semantic_value(
            context, "taxable_interest_and_dividends", type="money"
        )
        nrpy_line_24 = semantic_value(
            context, "interest_dividends_total_mass_taxable", type="money"
        )
        if not is_full_year and nrpy_line_24 is not None:
            line_7 = nrpy_line_24
        elif sched_b_line_38 is not None:
            line_7 = sched_b_line_38
        else:
            line_7 = dollars(0)

    sched_b_line_6a = fact(
        context,
        "excluded_interest_and_dividends",
        type="money",
        label="Other interest and dividends excluded on Schedule B, line 6a",
        description=(
            "Enter excluded interest and dividends from Schedule B, line 6a, including "
            "interest on U.S. or Commonwealth debt obligations and interest and dividends "
            "taxed directly to Massachusetts estates and trusts (enter 0 if none)."
        ),
    )
    sched_b_line_6a_val = sched_b_line_6a if sched_b_line_6a is not None else dollars(0)

    if not is_full_year:
        sched_b_line_6b = fact(
            context,
            "part_year_nonresident_excluded_interest_and_dividends",
            type="money",
            label="Part-year/nonresident excluded interest and dividends (Schedule B, line 6b)",
            description="Part-year residents and nonresidents only: enter the amount from Schedule B, line 6b (enter 0 if none).",
        )
        sched_b_line_6b_val = (
            sched_b_line_6b if sched_b_line_6b is not None else dollars(0)
        )
    else:
        sched_b_line_6b_val = dollars(0)

    line_8 = sched_b_line_6a_val + sched_b_line_6b_val
    line_9 = line_7 + line_8
    line_10 = semantic_value(
        context, "net_short_term_capital_gains_before_losses", type="money", blank="zero"
    )
    line_11 = line_9 + line_10

    # Part 3: Long-term capital gains and capital gain distributions (gross gains only)
    has_ltcg = fact(
        context,
        "schedule_cb.has_long_term_capital_gains_or_distributions",
        type="boolean",
        label="Did you have long-term capital gains or capital gain distributions?",
        description="Answer Yes if you have long-term capital gains or capital gain distributions reported on U.S. Schedule D or U.S. Form 1040, line 7a.",
    )
    if has_ltcg:
        line_12_input = fact(
            context,
            "schedule_cb.us_schedule_d_lines_8a_8b_gains_only",
            type="money",
            label="Gross gains from U.S. Schedule D, lines 8a and 8b, col. h",
            description="Enter any gains (not including any losses) included in U.S. Schedule D, lines 8a and 8b, col. h (enter 0 if none).",
        )
        line_13_input = fact(
            context,
            "schedule_cb.us_schedule_d_line_9_gains_only",
            type="money",
            label="Gross gains from U.S. Schedule D, line 9, col. h",
            description="Enter any gains (not including any losses) included in U.S. Schedule D, line 9, col. h (enter 0 if none).",
        )
        line_14_input = fact(
            context,
            "schedule_cb.us_schedule_d_line_10_gains_only",
            type="money",
            label="Gross gains from U.S. Schedule D, line 10, col. h",
            description="Enter any gains (not including any losses) included in U.S. Schedule D, line 10, col. h (enter 0 if none).",
        )
        line_15_input = fact(
            context,
            "schedule_cb.us_schedule_d_line_11_gains_only",
            type="money",
            label="Gross gains from U.S. Schedule D, line 11, col. h",
            description="Enter any gains (not including any losses) included in U.S. Schedule D, line 11, col. h (enter 0 if none).",
        )
        line_16_input = fact(
            context,
            "schedule_cb.us_schedule_d_line_12_gains_only",
            type="money",
            label="Gross gains from U.S. Schedule D, line 12, col. h",
            description="Enter any gains (not including any losses) included in U.S. Schedule D, line 12, col. h (enter 0 if none).",
        )
        line_17_input = fact(
            context,
            "us_schedule_d_line_13_or_1040_line_7a_amount",
            type="money",
            label="Gains from U.S. Schedule D, line 13, col. h or U.S. Form 1040, line 7a",
            description=(
                "Enter any gains included in U.S. Schedule D, line 13, col. h. "
                "If U.S. Schedule D was not filed, enter the capital gain distributions "
                "from U.S. Form 1040, line 7a (enter 0 if none)."
            ),
        )
        line_12 = max(dollars(0), line_12_input) if line_12_input is not None else dollars(0)
        line_13 = max(dollars(0), line_13_input) if line_13_input is not None else dollars(0)
        line_14 = max(dollars(0), line_14_input) if line_14_input is not None else dollars(0)
        line_15 = max(dollars(0), line_15_input) if line_15_input is not None else dollars(0)
        line_16 = max(dollars(0), line_16_input) if line_16_input is not None else dollars(0)
        line_17 = max(dollars(0), line_17_input) if line_17_input is not None else dollars(0)
        line_18 = line_12 + line_13 + line_14 + line_15 + line_16 + line_17
    else:
        line_18 = dollars(0)

    # Part 4: Nonresident-period income for part-year residents and total Massachusetts AGI
    if not is_full_year:
        line_19_input = fact(
            context,
            "schedule_cb.part_year_nonresident_period_income",
            type="money",
            label="Income earned while a nonresident not included in lines 1 through 18",
            description=(
                "Part-year residents only: enter any income earned while a nonresident "
                "not included in lines 1 through 18 of the Schedule CB, Line 3 worksheet (not less than 0)."
            ),
        )
        line_19 = max(dollars(0), line_19_input) if line_19_input is not None else dollars(0)
    else:
        line_19 = dollars(0)

    line_20 = line_6 + line_11 + line_18 + line_19
    return value(
        line_20,
        evidence=[
            form_text,
            ev_line_1,
            ev_abandoned,
            ev_line_2,
            ev_line_3,
            ev_line_5,
            ev_line_6,
            ev_line_7,
            ev_line_8,
            ev_line_9,
            ev_line_10,
            ev_line_11,
            ev_part_3,
            ev_line_12,
            ev_line_13,
            ev_line_14,
            ev_line_15,
            ev_line_16,
            ev_line_17,
            ev_line_18,
            ev_line_19,
            ev_line_20,
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_13", type="money", mode="user_entry")
def schedule_cb_social_security_benefits(context):
    benefits = fact(
        context,
        "social_security_benefits_before_medicare",
        type="money",
        label="Social Security benefits received in 2025 (before Medicare premiums)",
        description=(
            "Full amount of Social Security benefits received in 2025, from Form 1099. "
            "Include retirement, disability, dependent, survivorship and insurance benefits. "
            "Do not subtract Medicare premiums withheld from the payments."
        ),
    )
    return value(
        benefits,
        evidence=[
            embedded("Full amount of Social Security benefits received before Medicare premiums (from Form 1099)"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Enter in line 4 the amount of Social Security ben\u00ad\nefits received in 2025.",
            ),
        ],
    )


@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_14", type="money", mode="user_entry")
def schedule_cb_untaxed_pensions_annuities(context):
    amount = fact(
        context,
        "untaxed_pensions_annuities_ira_keogh_distributions",
        type="money",
        label="Pensions, annuities and IRA/Keogh distributions not taxed on your Massachusetts return",
        description=(
            "Amount of pension, annuity and IRA/Keogh distributions that were not taxed on your "
            "Massachusetts return."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("Pensions/annuities/IRA/Keogh distributions not taxed on your Massachusetts tax return"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Enter in line 5 the amount of pension, annuities,\nIRA/Keogh distributions not taxed on your Massa\u00ad\nchusetts Form 1.",
            ),
        ],
    )


@field_rule(target="ma.source_documents.2025_schedule_cb.page_1.field_15", type="money", mode="user_entry")
def schedule_cb_miscellaneous_income(context):
    amount = fact(
        context,
        "miscellaneous_income_cash_public_assistance",
        type="money",
        label="Miscellaneous income, including cash public assistance",
        description=(
            "Miscellaneous income received during 2025, including cash public assistance. This includes "
            "food stamps, welfare payments, disability income, gifts, sick pay, worker's compensation "
            "and return of capital."
        ),
    )
    return value(
        amount,
        evidence=[
            embedded("Miscellaneous income, including cash public assistance"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Enter the amount of miscellaneous income, in\u00ad\ncluding cash public assistance, received during\n2025.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_16",
    type="money",
    mode="calculated",
    provides="massachusetts_total_income",
)
def schedule_cb_massachusetts_total_income(context):
    line_3 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_12", type="money", blank="zero")
    line_4 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_13", type="money", blank="zero")
    line_5 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_14", type="money", blank="zero")
    line_6 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_15", type="money", blank="zero")
    total = line_3 + line_4 + line_5 + line_6
    return value(total, evidence=[embedded("Massachusetts total income. Add lines 3 through 6")])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_17",
    type="money",
    mode="calculated",
    provides="additional_exemptions",
)
def schedule_cb_additional_exemptions(context):
    f1_dependents = semantic_value(context, "return.exemptions.dependents", type="money", blank="zero")
    f1_age = semantic_value(context, "return.exemptions.age_65_or_over", type="money", blank="zero")
    f1_blind = semantic_value(context, "return.exemptions.blindness", type="money", blank="zero")
    nr_dependents = semantic_value(context, "dependent_exemption_amount", type="money", blank="zero")
    nr_age = semantic_value(context, "age_65_or_over_exemption_amount", type="money", blank="zero")
    nr_blind = semantic_value(context, "blindness_exemption_amount", type="money", blank="zero")
    total = f1_dependents + f1_age + f1_blind + nr_dependents + nr_age + nr_blind
    return value(
        total,
        evidence=[
            embedded("Combine Form 1, lines 2b through 2d or Form 1-NR/PY, lines 4b through 4d"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "The exemptions allowed\nwhich decrease the total income amount are those\nallowed for blindness, dependents and taxpayers\nwho are at least age 65 by the end of the tax year.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_18",
    type="money",
    mode="calculated",
    provides="qualifying_income",
)
def schedule_cb_qualifying_income(context):
    line_7 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_16", type="money", blank="zero")
    line_8 = field(context, "ma.source_documents.2025_schedule_cb.page_1.field_17", type="money", blank="zero")
    qualifying_income = max(dollars(0), line_7 - line_8)
    return value(
        qualifying_income,
        evidence=[embedded("Qualifying income. Subtract line 8 from line 7.")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_19",
    type="money",
    mode="calculated",
    provides="real_estate_taxes_paid",
)
def schedule_cb_real_estate_taxes_paid(context):
    form_line = embedded(
        "Real estate taxes paid in calendar year 2025 for your principal residence (see instructions)"
    )
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    land_exceeds_one_acre = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_34",
        type="boolean",
    )
    if land_exceeds_one_acre:
        ws_1 = fact(
            context,
            "schedule_cb.excess_acreage_land_value",
            type="money",
            label="Land value of property",
            description="Assessed land value of the property for Schedule CB, Line 10 Property in Excess of One Acre Worksheet, line 1.",
        )
        ws_2 = fact(
            context,
            "schedule_cb.excess_acreage_total_property_value",
            type="money",
            label="Total value of property",
            description="Total assessed value of the property (land and buildings) for Schedule CB, Line 10 Property in Excess of One Acre Worksheet, line 2.",
        )
        ws_5 = fact(
            context,
            "schedule_cb.excess_acreage_total_acres",
            type="rate",
            label="Total acreage of the property",
            description="Total acreage of the property in acres (for properties in excess of one acre) for Schedule CB, Line 10 Property in Excess of One Acre Worksheet, line 5.",
        )
        ws_8 = fact(
            context,
            "schedule_cb.excess_acreage_total_real_estate_tax_paid",
            type="money",
            label="Total real estate tax paid in 2025 for the entire property",
            description="Total real estate tax paid in calendar year 2025 for the entire property (including Community Preservation Act, Cape Cod Open Space Land Acquisition Program, and tax-levying district payments) for Schedule CB, Line 10 Property in Excess of One Acre Worksheet, line 8.",
        )
        ws_intro = instruction(
            "ma.source_documents.2025_schedule_cb.section_0004",
            "Complete only if your property is in excess of one acre.",
        )
        ws_ref = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "If your property is in excess of one acre, please\nsee the Schedule CB Line 10 Property in Excess\nof One Acre Real Estate Tax Calculation Worksheet\nin the Schedule CB instructions.",
        )
        if ws_1 is None or ws_2 is None or ws_5 is None or ws_8 is None:
            return no_value(evidence=[form_line, homeowner_rule, ws_ref, ws_intro])
        if ws_2 <= dollars(0) or ws_5 <= 0:
            return no_value(evidence=[form_line, homeowner_rule, ws_ref, ws_intro])

        ws_3 = ws_1 / ws_2
        ws_9 = round_dollars((ws_8 * ws_3) / ws_5)
        ws_10 = round_dollars(ws_8 - (ws_8 * ws_3))
        ws_11 = ws_9 + ws_10
        return value(
            ws_11,
            evidence=[
                form_line,
                homeowner_rule,
                ws_ref,
                ws_intro,
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "1. Enter the land value of property",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "2. Enter the total value of property",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "3. Divide line 1 by line 2",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "4. Subtract line 3 from \u201c1\u201d.",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "5. Enter the total acreage of the property",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "6. Divide \u201c1\u201d by the amount in line 5.",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "7. Multiply line 6 by line 3.",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "8. Enter the total real estate tax paid",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "9. Multiply line 7 by line 8",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "10. Multiply line 4 by line 8.",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_cb.section_0004",
                    "11. Add lines 9 and 10. Enter the result here and on\nSchedule CB, line 10",
                ),
            ],
        )

    taxes_paid = record(
        context,
        "schedule_cb.principal_residence_real_estate_taxes_paid_records",
        type="money",
        label="Real estate taxes paid in calendar year 2025 for your principal residence (from property tax bills and payment records)",
        description=(
            "Amount of real estate taxes paid in calendar year 2025 for your principal residence from your "
            "property tax bills and payment records, including Community Preservation Act, Cape Cod Open Space "
            "Land Acquisition Program, and tax-levying district payments (pro-rated for your principal residence "
            "portion if multi-use or multi-family)."
        ),
    )
    direct_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Enter the amount of real estate taxes paid in cal\u00ad\nendar year 2025.",
    )
    prorate_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you own a multi-family home, mixed-use prop\u00ad\nerty, or your principal residence has a land area in\nexcess of one acre, see TIR 01-19 for information\non how to prorate real estate taxes paid.",
    )
    if taxes_paid is None:
        return no_value(evidence=[form_line, homeowner_rule, direct_rule, prorate_rule])
    return value(taxes_paid, evidence=[form_line, homeowner_rule, direct_rule, prorate_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_20",
    type="money",
    mode="calculated",
    provides="real_estate_tax_adjustments",
)
def schedule_cb_real_estate_tax_adjustments(context):
    form_line = embedded(
        "Adjustments to real estate taxes (from line 4 of Schedule CB, line 11 worksheet on reverse)"
    )
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    ws_1 = fact(
        context,
        "schedule_cb.real_estate_tax_abatement_or_exemption",
        type="money",
        label="Real estate tax abatements (including Senior Work Program) or exemptions received in 2025",
        description=(
            "Amount of any real estate tax abatement (including Senior Work Program) or exemption "
            "granted by a city or town received in 2025. Do not include amounts if they were already "
            "reflected on your tax bill and you did not pay them."
        ),
    )
    ws_2 = fact(
        context,
        "schedule_cb.late_real_estate_tax_interest_paid",
        type="money",
        label="Interest paid due to late real estate tax payments in 2025",
        description="Any interest charges paid in 2025 due to late or delinquent real estate tax payments.",
    )
    ws_3 = fact(
        context,
        "schedule_cb.betterment_or_special_assessment_paid",
        type="money",
        label="Betterments or special assessments paid in 2025",
        description="Amount of any betterment or special assessment levied upon the property and paid in 2025.",
    )

    line_1 = ws_1 if ws_1 is not None else dollars(0)
    line_2 = ws_2 if ws_2 is not None else dollars(0)
    line_3 = ws_3 if ws_3 is not None else dollars(0)
    line_4 = line_1 + line_2 + line_3

    return value(
        line_4,
        evidence=[
            form_line,
            homeowner_rule,
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "Enter the amount from line 4 of the Adjustments\nto Real Estate Taxes Paid Worksheet for Schedule\nCB, line 11, on page 2 of Schedule CB.",
            ),
            instruction(
                "ma.source_documents.2025_schedule_cb.section_0005",
                "1. Enter the amount of any real estate tax abatement, including senior\nwork program, or exemption received in 2025. Do not exclude\namounts if they were already reflected on your tax bill and you\ndid not pay them.",
            ),
            instruction(
                "ma.source_documents.2025_schedule_cb.section_0005",
                "2. Enter any interest amount paid due to late real estate tax\npayments in 2025",
            ),
            instruction(
                "ma.source_documents.2025_schedule_cb.section_0005",
                "3. Enter the amount of any betterment or special assessment\npaid in 2025.",
            ),
            instruction(
                "ma.source_documents.2025_schedule_cb.section_0005",
                "4. Add lines 1 through 3. Enter result here and on Schedule CB,\nline 11",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_21",
    type="money",
    mode="calculated",
    provides="real_estate_taxes_less_adjustments",
)
def schedule_cb_real_estate_taxes_less_adjustments(context):
    form_line = embedded("Subtract line 11 from line 10")
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_20",
        type="money",
        blank="zero",
    )
    net_real_estate_taxes = max(dollars(0), line_10 - line_11)
    return value(net_real_estate_taxes, evidence=[form_line, homeowner_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_22",
    type="money",
    mode="calculated",
    provides="half_of_water_and_sewer_charges_paid",
)
def schedule_cb_half_of_water_and_sewer_charges_paid(context):
    form_line = embedded("Enter 50% (.50) of water and sewer use charges paid in 2025")
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    community_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Contact your town official to determine if your\ncommunity has elected to include water and sewer\ndebt charges in the property tax assessment.",
    )
    water_sewer_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "include 50% of the actual water\nand sewer use charges, including stormwater\nfees, paid during the taxable year. If they have\nelected to include those charges in the property\ntax assessment, enter 0 in line 13. If they have\nnot elected to include those charges, enter 50%\nof your actual water and sewer use charges paid\nin 2025 in line 13.",
    )
    prorate_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "see TIR 01-19 for information\non how to prorate water and sewer use charges.",
    )

    community_includes_debt = fact(
        context,
        "schedule_cb.community_includes_water_sewer_debt_in_property_tax",
        type="boolean",
        label="Did your community elect to include water and sewer debt charges in the property tax assessment?",
        description=(
            "Indicate whether your city or town elected to include water and sewer debt charges in "
            "the property tax assessment. If yes, enter 0 on Schedule CB, line 13."
        ),
    )
    if community_includes_debt:
        return value(
            dollars(0),
            evidence=[form_line, homeowner_rule, community_rule, water_sewer_rule],
        )

    charges = fact(
        context,
        "schedule_cb.water_and_sewer_use_charges_paid",
        type="money",
        label="Actual water and sewer use charges paid in 2025 (including stormwater fees)",
        description=(
            "Actual water and sewer use charges, including stormwater fees, paid in 2025 for your "
            "principal residence. If you own a multi-family home, mixed-use property, or your "
            "principal residence has a land area in excess of one acre, enter only the prorated "
            "portion attributable to your principal residence (see TIR 01-19)."
        ),
    )
    if charges is None:
        return no_value(
            evidence=[form_line, homeowner_rule, community_rule, water_sewer_rule, prorate_rule]
        )

    return value(
        round_dollars(charges * 0.50),
        evidence=[form_line, homeowner_rule, community_rule, water_sewer_rule, prorate_rule],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_23",
    type="money",
    mode="calculated",
    provides="total_qualifying_homeowner_real_estate_and_water_charges",
)
def schedule_cb_total_qualifying_homeowner_real_estate_and_water_charges(context):
    form_line = embedded("Add lines 12 and 13")
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_22",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_13, evidence=[form_line, homeowner_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_24",
    type="money",
    mode="calculated",
    provides="income_threshold_homeowner",
)
def schedule_cb_income_threshold_homeowner(context):
    form_line = embedded("Income threshold. Multiply line 9 by 10% (.10)")
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_18",
        type="money",
        blank="zero",
    )
    return value(round_dollars(line_9 * 0.10), evidence=[form_line, homeowner_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_25",
    type="money",
    mode="calculated",
    provides="homeowner_credit_before_limit",
)
def schedule_cb_homeowner_credit_before_limit(context):
    form_line = embedded(
        "Subtract line 15 from line 14. If line 15 is equal to or greater than line 14, you do not qualify for this credit"
    )
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    line_14 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_24",
        type="money",
        blank="zero",
    )
    if line_15 >= line_14:
        return no_value(evidence=[form_line, homeowner_rule])
    return value(line_14 - line_15, evidence=[form_line, homeowner_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_26",
    type="money",
    mode="calculated",
    provides="circuit_breaker_credit_homeowner",
)
def schedule_cb_circuit_breaker_credit_homeowner(context):
    form_line = embedded(
        "Enter the lesser of line 16 or $2,820 here and on Form 1, line 44 or Form 1-NR/PY, line 48"
    )
    homeowner_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    assessed_value_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "If the assessed value is over $1,298,000,\nyou do not qualify for the credit.",
    )
    income_limit_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0001",
        "not exceed $75,000 for a single filer who is not\nthe head of a household, $94,000 for a head of\nhousehold, or $112,000 for taxpayers filing jointly.\nNo credit is allowed for a married taxpayer unless\na joint return is filed.",
    )

    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_line, homeowner_rule])

    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_25",
        type="money",
    )
    if line_16 is None or line_16 <= dollars(0):
        return no_value(evidence=[form_line, homeowner_rule])

    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_11",
        type="money",
    )
    if line_2 is not None and line_2 > dollars(1298000):
        return no_value(evidence=[form_line, homeowner_rule, assessed_value_rule])

    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    if filing_status == "single":
        income_limit = dollars(75000)
    elif filing_status == "head_of_household":
        income_limit = dollars(94000)
    elif filing_status == "married_filing_jointly":
        income_limit = dollars(112000)
    else:
        return no_value(evidence=[form_line, homeowner_rule, income_limit_rule])

    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_18",
        type="money",
        blank="zero",
    )
    if line_9 > income_limit:
        return no_value(evidence=[form_line, homeowner_rule, income_limit_rule])

    credit = min(line_16, dollars(2820))
    return value(
        credit,
        evidence=[form_line, homeowner_rule, assessed_value_rule, income_limit_rule],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_cb_total_rent_paid(context):
    form_text = embedded(
        "Enter total amount of rent paid for your principal residence in 2025: a."
    )
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_text, renter_rule])

    rent_paid = fact(
        context,
        "total_rent_paid",
        type="money",
        label="Total rent paid for your principal Massachusetts residence in 2025",
        description=(
            "Total amount of rent paid for your principal Massachusetts residence in 2025. "
            "If you received any federal and/or state rent subsidy, or you rent from a "
            "tax-exempt entity, you do not qualify for the Circuit Breaker Credit."
        ),
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Enter in line 18a the total amount of rent paid for\nyour principal Massachusetts residence in 2025.",
    )
    return value(rent_paid, evidence=[form_text, renter_rule, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_28",
    type="money",
    mode="calculated",
    provides="qualifying_rent_paid",
)
def schedule_cb_qualifying_rent_paid(context):
    form_line = embedded("0 0 \u00f7 4 = 18")
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    calc_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Divide that amount by 4 (25%) and enter the result\nin line 18.",
    )
    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_line, renter_rule])

    line_18a = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_27",
        type="money",
    )
    if line_18a is None:
        return no_value(evidence=[form_line, renter_rule, calc_rule])

    return value(round_dollars(line_18a / 4), evidence=[form_line, renter_rule, calc_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_29",
    type="text",
    mode="user_entry",
)
def schedule_cb_landlord_name_and_address(context):
    form_text = embedded("Landlord\u2019s name and address")
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_text, renter_rule])

    landlord = fact(
        context,
        "landlord_name_and_address",
        type="text",
        label="Landlord's name and address",
        description="Name and address of your landlord for your principal Massachusetts residence in 2025.",
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "In the space provided, be sure to enter\nyour landlord\u2019s name and address.",
    )
    return value(landlord, evidence=[form_text, renter_rule, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_30",
    type="money",
    mode="calculated",
    provides="income_threshold_renter",
)
def schedule_cb_income_threshold_renter(context):
    form_line = embedded("Income threshold. Multiply line 9 by 10% (.10)")
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_line, renter_rule])

    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_18",
        type="money",
        blank="zero",
    )
    return value(round_dollars(line_9 * 0.10), evidence=[form_line, renter_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_31",
    type="money",
    mode="calculated",
    provides="renter_credit_before_limit",
)
def schedule_cb_renter_credit_before_limit(context):
    form_line = embedded(
        "Subtract line 19 from line 18. If line 19 is equal to or greater than line 18, you do not qualify for this credit"
    )
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_line, renter_rule])

    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_30",
        type="money",
        blank="zero",
    )
    if line_19 >= line_18:
        return no_value(evidence=[form_line, renter_rule])
    return value(line_18 - line_19, evidence=[form_line, renter_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_32",
    type="money",
    mode="calculated",
    provides="circuit_breaker_credit_renter",
)
def schedule_cb_circuit_breaker_credit_renter(context):
    form_line = embedded(
        "Enter the lesser of line 20 or $2,820 here and on Form 1, line 44 or Form 1-NR/PY, line 48"
    )
    renter_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you filled in the Homeowner oval in line 1, com\u00ad\nplete lines 10 through 17, if you filled in the Renter\noval in line 1, go to line 18.",
    )
    renter_disqual_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If you received\nany federal and/or state rent subsidy, or you rent\nfrom a tax-exempt entity, you do not qualify for the\nCircuit Breaker Credit.",
    )
    income_limit_rule = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0001",
        "not exceed $75,000 for a single filer who is not\nthe head of a household, $94,000 for a head of\nhousehold, or $112,000 for taxpayers filing jointly.\nNo credit is allowed for a married taxpayer unless\na joint return is filed.",
    )

    renter_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_10",
        type="choice",
    )
    if renter_status != "renter":
        return no_value(evidence=[form_line, renter_rule])

    received_subsidy = fact(
        context,
        "schedule_cb.received_rent_subsidy",
        type="boolean",
        label="Did you receive any federal and/or state rent subsidy during 2025?",
        description=(
            "Answer Yes if you received any federal and/or state rent subsidy during 2025. "
            "Renters who received a federal or state rent subsidy do not qualify for the Circuit Breaker Credit."
        ),
    )
    rented_from_tax_exempt = fact(
        context,
        "schedule_cb.rented_from_tax_exempt_entity",
        type="boolean",
        label="Did you rent from a tax-exempt entity during 2025?",
        description=(
            "Answer Yes if you rented your principal residence from a tax-exempt entity during 2025. "
            "Renters who rent from a tax-exempt entity do not qualify for the Circuit Breaker Credit."
        ),
    )
    if received_subsidy or rented_from_tax_exempt:
        return no_value(evidence=[form_line, renter_rule, renter_disqual_rule])

    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_31",
        type="money",
    )
    if line_20 is None or line_20 <= dollars(0):
        return no_value(evidence=[form_line, renter_rule])

    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    if filing_status == "single":
        income_limit = dollars(75000)
    elif filing_status == "head_of_household":
        income_limit = dollars(94000)
    elif filing_status == "married_filing_jointly":
        income_limit = dollars(112000)
    else:
        return no_value(evidence=[form_line, renter_rule, income_limit_rule])

    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_18",
        type="money",
        blank="zero",
    )
    if line_9 > income_limit:
        return no_value(evidence=[form_line, renter_rule, income_limit_rule])

    credit = min(line_20, dollars(2820))
    return value(
        credit,
        evidence=[form_line, renter_rule, renter_disqual_rule, income_limit_rule],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_33",
    type="boolean",
    mode="user_entry",
)
def schedule_cb_principal_residence_multi_use_or_multi_family(context):
    form_text = embedded("Homeowner. Fill in if: multi-use or multi-family property")
    instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Homeowners must fill in the appropriate oval to\nindicate if they owned a multi-use or multi-family\nproperty or if their land exceeds one acre.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_text, instr])

    is_multi = fact(
        context,
        "principal_residence_multi_use_or_multi_family",
        type="boolean",
        label="Was your principal residence a multi-use or multi-family property?",
        description=(
            "Homeowners only: indicate whether your principal residence was a multi-use "
            "or multi-family property during 2025."
        ),
    )
    return value(is_multi, evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_cb.page_1.field_34",
    type="boolean",
    mode="user_entry",
)
def schedule_cb_principal_residence_land_exceeds_one_acre(context):
    form_text = embedded("land exceeds one acre (see instructions)")
    instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Homeowners must fill in the appropriate oval to\nindicate if they owned a multi-use or multi-family\nproperty or if their land exceeds one acre.",
    )
    homeowner_status = field(
        context,
        "ma.source_documents.2025_schedule_cb.page_1.field_9",
        type="choice",
    )
    if homeowner_status != "homeowner":
        return no_value(evidence=[form_text, instr])

    exceeds_one_acre = fact(
        context,
        "principal_residence_land_exceeds_one_acre",
        type="boolean",
        label="Did the land of your principal residence exceed one acre?",
        description=(
            "Homeowners only: indicate whether the land area of your principal residence "
            "exceeds one acre."
        ),
    )
    return value(exceeds_one_acre, evidence=[form_text, instr])
