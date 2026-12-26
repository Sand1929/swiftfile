@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_ssn_copy(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(ssn, evidence=[embedded("Your Social Security number (SSN)")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_name_copy(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_3", type="whole_number", mode="user_entry")
def child_credit_qualifying_children_under_age_4(context):
    count = fact(
        context,
        "child_credit_qualifying_children_under_age_4_count",
        type="whole_number",
        label="Number of qualifying children under age 4",
    )
    return value(count, evidence=[embedded("1 Number of qualifying children under age 4")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_4", type="money", mode="calculated",
            provides="child_credit_children_under_age_4_amount")
def child_credit_children_under_age_4(context):
    source = embedded("2 Multiply line 1 by 1,000")
    line_1 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_3", type="whole_number", blank="zero")
    return value(line_1 * dollars(1000), evidence=[source])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_5", type="whole_number", mode="user_entry")
def child_credit_qualifying_children_age_4_to_16(context):
    count = fact(
        context,
        "child_credit_qualifying_children_age_4_to_16_count",
        type="whole_number",
        label="Number of qualifying children at least 4 years old but under age 17",
    )
    return value(count, evidence=[embedded("3 Number of qualifying children at least 4 years old but under age 17")])

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_6",
    type="money",
    mode="calculated",
    provides="child_credit_children_age_4_to_16_amount",
)
def child_credit_children_age_4_to_16(context):
    source = embedded("4 Multiply line 3 by 330")
    line_3 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_5", type="whole_number", blank="zero")
    return value(line_3 * dollars(330), evidence=[source])

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_7",
    type="money",
    mode="calculated",
    provides="child_credit_tentative_amount",
)
def child_credit_tentative_amount(context):
    source = embedded("5 Add lines 2 and 4")
    line_2 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_4", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_6", type="money", blank="zero")
    return value(line_2 + line_4, evidence=[source])

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_8",
    type="money",
    mode="calculated",
    provides="federal_agi_rounded_down_thousand",
)
def federal_agi_rounded_down_thousand(context):
    source = instruction(
        "ny.source_documents.it213i_2025.section_0006",
        "Line 6: Round down the amount from Form IT-201, line 19 to\nthe nearest $1,000. If the amount is zero or less, enter 0.",
    )
    fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi is None:
        return no_value(evidence=[source])
    if fagi <= dollars(0):
        return value(dollars(0), evidence=[source])
    thousand = dollars(1000)
    rounded = fagi - (fagi % thousand)
    return value(rounded, evidence=[source])

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_9",
    type="money",
    mode="calculated",
    provides="child_credit_agi_excess_over_threshold",
)
def child_credit_agi_excess_over_threshold(context):
    main_ev = embedded("7 Is the amount on line 6 less than the amount for your filing status?:")
    line_6 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_8", type="money")
    if line_6 is None:
        return no_value(evidence=[main_ev])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_jointly":
        threshold = dollars(110000)
        thresh_ev = embedded("Married filing a joint return - $110,000")
    elif status in ("single", "head_of_household", "qualifying_surviving_spouse"):
        threshold = dollars(75000)
        thresh_ev = embedded("Single, head of household or qualifying surviving spouse - $75,000")
    elif status == "married_filing_separately":
        threshold = dollars(55000)
        thresh_ev = embedded("Married filing a separate return - $55,000")
    else:
        return no_value(evidence=[main_ev])

    if line_6 < threshold:
        return value(dollars(0), evidence=[main_ev, thresh_ev, embedded("If yes, enter 0")])
    return value(
        line_6 - threshold,
        evidence=[
            main_ev,
            thresh_ev,
            embedded("If no, subtract the amount for your filing status from line 6 and enter the result"),
        ],
    )

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_10",
    type="money",
    mode="calculated",
    provides="child_credit_phaseout_amount",
)
def child_credit_phaseout_amount(context):
    source = embedded("8 Multiply line 7 by 1.65% (.0165)")
    line_7 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_9", type="money")
    if line_7 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_7 * 0.0165), evidence=[source])

@field_rule(
    target="ny.source_documents.it213_2025_fill_in.page_1.field_11",
    type="money",
    mode="calculated",
    provides="empire_state_child_credit",
)
def child_credit_final_amount(context):
    source = embedded("9 Subtract line 8 from line 5. This is your Empire State child credit (see instructions)")
    line_1 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_3", type="whole_number")
    line_3 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_5", type="whole_number")
    if line_1 is None and line_3 is None:
        return no_value(evidence=[source])
    line_5 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_7", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it213_2025_fill_in.page_1.field_10", type="money", blank="zero")
    return value(max(dollars(0), line_5 - line_8), evidence=[source])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def qualifying_child_first_name_child_1(context):
    name = fact(
        context,
        "qualifying_child_first_name.child_1",
        type="text",
        label="First name",
    )
    return value(name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_1(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_1",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_1(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_1",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_15", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_1(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_1",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_1(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_1",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def qualifying_child_last_name_child_1(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_1",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_2(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_2",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def qualifying_child_first_name_child_2(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.child_2",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_20", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_2(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_2",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_2(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_2",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_22", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_2(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_2",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def qualifying_child_last_name_child_2(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_2",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def qualifying_child_first_name_child_3(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.child_3",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_25", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_3(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_3",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_26", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_3(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_3",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_3(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_3",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def qualifying_child_last_name_child_3(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_3",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_3(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_3",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_30", type="text", mode="user_entry")
def qualifying_child_first_name_child_4(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.child_4",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_4(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_4",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_32", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_4(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_4",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_33", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_4(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_4",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_34", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_4(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_4",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_35", type="text", mode="user_entry")
def qualifying_child_last_name_child_4(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_4",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_36", type="text", mode="user_entry")
def qualifying_child_first_name_child_5(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.child_5",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_37", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_5(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_5",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_38", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_5(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_5",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_39", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_5(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_5",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_40", type="text", mode="user_entry")
def qualifying_child_last_name_child_5(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_5",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_41", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_5(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_5",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_42", type="text", mode="user_entry")
def qualifying_child_first_name_child_6(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.child_6",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_43", type="text", mode="user_entry")
def qualifying_child_last_name_child_6(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.child_6",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_44", type="text", mode="user_entry")
def qualifying_child_name_suffix_child_6(context):
    suffix = fact(
        context,
        "qualifying_child_name_suffix.child_6",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_45", type="date", mode="user_entry")
def qualifying_child_date_of_birth_child_6(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.child_6",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_46", type="text", mode="user_entry")
def qualifying_child_middle_initial_child_6(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.child_6",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213_2025_fill_in.page_1.field_47", type="text", mode="user_entry")
def qualifying_child_ssn_or_itin_child_6(context):
    ssn = fact(
        context,
        "qualifying_child_ssn_or_itin.child_6",
        type="text",
        label="SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("SSN or ITIN")])
