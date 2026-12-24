@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name_copied(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on your Form IT-203",
    )
    cite = embedded("Name(s) as shown on your Form IT-203")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn_copied(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    cite = embedded("Your Social Security number")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def convicted_of_public_corruption_yes(context):
    selected = choice(
        context,
        "convicted_of_public_corruption",
        label="Have you (or an entity of which you are an owner) been convicted of Bribery Involving Public Servants and Related Offenses, Corrupting the Government, or Defrauding the Government?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("496, or section 195.20)? (see instructions)............................................................................................................. Yes")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def convicted_of_public_corruption_no(context):
    selected = choice(
        context,
        "convicted_of_public_corruption",
        label="Have you (or an entity of which you are an owner) been convicted of Bribery Involving Public Servants and Related Offenses, Corrupting the Government, or Defrauding the Government?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("No")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_5", type="money", mode="copied")
def resident_credit_amount(context):
    cite = embedded("1 Resident credit ............................................................................................................................")
    val_r = semantic_value(context, "resident_credit_allowable", type="money")
    val_c = semantic_value(context, "resident_credit_applied", type="money")
    if val_r is not None or val_c is not None:
        return value((val_r or dollars(0)) + (val_c or dollars(0)), evidence=[cite])
    val = fact(
        context,
        "resident_credit",
        type="money",
        label="Resident credit",
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_6", type="money", mode="user_entry")
def accumulation_distribution_credit_line_2(context):
    val = fact(
        context,
        "accumulation_distribution_credit",
        type="money",
        label="Accumulation distribution credit (submit computation)",
    )
    cite = embedded("2 Accumulation distribution credit (submit computation)....................................................................")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def other_nonrefundable_non_carryover_credit_code_line_3a(context):
    val = fact(
        context,
        "other_nonrefundable_non_carryover_credit_code_3a",
        type="text",
        label="Other nonrefundable, non-carryover credits - Code",
    )
    cite = embedded("3a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_8", type="money", mode="user_entry")
def other_nonrefundable_non_carryover_credit_amount_line_3a(context):
    val = fact(
        context,
        "other_nonrefundable_non_carryover_credit_amount_3a",
        type="money",
        label="Other nonrefundable, non-carryover credits - Amount",
    )
    cite = embedded("3a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def other_nonrefundable_non_carryover_credit_code_line_3b(context):
    val = fact(
        context,
        "other_nonrefundable_non_carryover_credit_code_3b",
        type="text",
        label="Other nonrefundable, non-carryover credits - Code",
    )
    cite = embedded("3b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def other_nonrefundable_non_carryover_credit_amount_line_3b(context):
    val = fact(
        context,
        "other_nonrefundable_non_carryover_credit_amount_3b",
        type="money",
        label="Other nonrefundable, non-carryover credits - Amount",
    )
    cite = embedded("3b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_11", type="money", mode="calculated",
            provides="total_other_nonrefundable_non_carryover_credits")
def total_other_nonrefundable_non_carryover_credits_line_3(context):
    raw_3a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_8", type="money")
    raw_3b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_10", type="money")
    cite = embedded("Total other nonrefundable, non-carryover credits (add lines 3a and 3b)")
    if raw_3a is None and raw_3b is None:
        return no_value(evidence=[cite])
    amt_3a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_8", type="money", blank="zero")
    amt_3b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_10", type="money", blank="zero")
    return value(amt_3a + amt_3b, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_12", type="money", mode="copied")
def long_term_care_insurance_credit_line_4(context):
    val = semantic_value(context, "credit_used_current_year", type="money")
    cite = embedded("4 Long-term care insurance credit .................................................................................................")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_13", type="money", mode="user_entry")
def investment_credit_line_5(context):
    val = fact(
        context,
        "investment_credit",
        type="money",
        label="Investment credit",
    )
    cite = embedded("5 Investment credit ........................................................................................................................")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_14", type="money", mode="copied")
def part_year_solar_energy_system_equipment_credit_line_6(context):
    val = semantic_value(context, "solar_equipment_credit_applied_current_year", type="money")
    cite = embedded("6 Part-year solar energy system equipment credit ........................................................................")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7a(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7a",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7a(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7a",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7b(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7b",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_18", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7b(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7b",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7c(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7c",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7c(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7c",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7d(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7d",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_22", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7d(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7d",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7e(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7e",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7e(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7e",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7f(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7f",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7f(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7f",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7g(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7g",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_28", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7g(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7g",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7h(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7h",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7h(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7h",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7i(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7i",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_32", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7i(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7i",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_33", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7j(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7j",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_34", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7j(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7j",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_35", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7k(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7k",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_36", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7k(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7k",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_37", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7l(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7l",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_38", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7l(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7l",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_39", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7m(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7m",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7m")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_40", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7m(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7m",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7m")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_41", type="text", mode="user_entry")
def other_nonrefundable_carryover_credit_code_line_7n(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_code_7n",
        type="text",
        label="Other nonrefundable, carryover credits - Code",
    )
    cite = embedded("7n")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_42", type="money", mode="user_entry")
def other_nonrefundable_carryover_credit_amount_line_7n(context):
    val = fact(
        context,
        "other_nonrefundable_carryover_credit_amount_7n",
        type="money",
        label="Other nonrefundable, carryover credits - Amount",
    )
    cite = embedded("7n")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_43", type="money", mode="calculated",
            provides="it203_att_total_other_nonrefundable_carryover_credits")
def total_other_nonrefundable_carryover_credits_line_7(context):
    raw_7a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_16", type="money")
    raw_7b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_18", type="money")
    raw_7c = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_20", type="money")
    raw_7d = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_22", type="money")
    raw_7e = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_24", type="money")
    raw_7f = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_26", type="money")
    raw_7g = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_28", type="money")
    raw_7h = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_30", type="money")
    raw_7i = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_32", type="money")
    raw_7j = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_34", type="money")
    raw_7k = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_36", type="money")
    raw_7l = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_38", type="money")
    raw_7m = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_40", type="money")
    raw_7n = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_42", type="money")
    cite = embedded("Total other nonrefundable, carryover credits (add lines 7a through 7n)")
    if (
        raw_7a is None and raw_7b is None and raw_7c is None and raw_7d is None
        and raw_7e is None and raw_7f is None and raw_7g is None and raw_7h is None
        and raw_7i is None and raw_7j is None and raw_7k is None and raw_7l is None
        and raw_7m is None and raw_7n is None
    ):
        return no_value(evidence=[cite])
    amt_7a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_16", type="money", blank="zero")
    amt_7b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_18", type="money", blank="zero")
    amt_7c = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_20", type="money", blank="zero")
    amt_7d = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_22", type="money", blank="zero")
    amt_7e = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_24", type="money", blank="zero")
    amt_7f = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_26", type="money", blank="zero")
    amt_7g = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_28", type="money", blank="zero")
    amt_7h = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_30", type="money", blank="zero")
    amt_7i = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_32", type="money", blank="zero")
    amt_7j = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_34", type="money", blank="zero")
    amt_7k = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_36", type="money", blank="zero")
    amt_7l = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_38", type="money", blank="zero")
    amt_7m = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_40", type="money", blank="zero")
    amt_7n = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_42", type="money", blank="zero")
    total = (
        amt_7a + amt_7b + amt_7c + amt_7d + amt_7e + amt_7f + amt_7g
        + amt_7h + amt_7i + amt_7j + amt_7k + amt_7l + amt_7m + amt_7n
    )
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_44", type="money", mode="calculated",
            provides="it203_att_total_nys_nonrefundable_credits_used")
def total_nys_nonrefundable_credits_used_line_8(context):
    raw_1 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_5", type="money")
    raw_2 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_6", type="money")
    raw_3 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_11", type="money")
    raw_4 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_12", type="money")
    raw_5 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_13", type="money")
    raw_6 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_14", type="money")
    raw_7 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_43", type="money")
    cite = embedded("(add lines 1 through 7; enter here and on Form IT-203, line 47)")
    if (
        raw_1 is None and raw_2 is None and raw_3 is None and raw_4 is None
        and raw_5 is None and raw_6 is None and raw_7 is None
    ):
        return no_value(evidence=[cite])
    amt_1 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_5", type="money", blank="zero")
    amt_2 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_6", type="money", blank="zero")
    amt_3 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_11", type="money", blank="zero")
    amt_4 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_12", type="money", blank="zero")
    amt_5 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_13", type="money", blank="zero")
    amt_6 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_14", type="money", blank="zero")
    amt_7 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_43", type="money", blank="zero")
    total = amt_1 + amt_2 + amt_3 + amt_4 + amt_5 + amt_6 + amt_7
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_45", type="money", mode="copied")
def part_year_resident_refundable_nys_child_and_dependent_care_credit_line_9(context):
    val = semantic_value(context, "nys_part_year_resident_refundable_credit", type="money")
    cite = embedded("9 Part‑year resident refundable New York State child and dependent care credit......................... 9")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_46", type="money", mode="copied")
def part_year_resident_refundable_nyc_child_and_dependent_care_credit_line_9a(context):
    val = semantic_value(context, "part_year_nyc_resident_refundable_credit_it203", type="money")
    cite = embedded("9a Part‑year resident refundable New York City child and dependent care credit 9a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_47", type="text", mode="user_entry")
def part_year_resident_refundable_nys_earned_income_credit_form_number_line_10(context):
    val = fact(
        context,
        "part_year_resident_refundable_nys_earned_income_credit_form_number",
        type="text",
        label="Part‑year resident refundable New York State earned income credit - form number",
    )
    cite = embedded("10 Part‑year resident refundable New York State earned income credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_48", type="money", mode="copied")
def part_year_resident_refundable_nys_earned_income_credit_amount_line_10(context):
    val = semantic_value(context, "part_year_resident_allowable_eic", type="money")
    cite = embedded("10 Part‑year resident refundable New York State earned income credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_49", type="text", mode="user_entry")
def part_year_resident_refundable_nyc_earned_income_credit_form_number_line_11(context):
    val = fact(
        context,
        "part_year_resident_refundable_nyc_earned_income_credit_form_number",
        type="text",
        label="Part-year resident refundable New York City earned income credit - form number",
    )
    cite = embedded("11 Part-year resident refundable New York City earned income credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_50", type="money", mode="copied")
def part_year_resident_refundable_nyc_earned_income_credit_amount_line_11(context):
    val = semantic_value(context, "it215_nyc_eic", type="money")
    cite = embedded("11 Part-year resident refundable New York City earned income credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_51", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12a(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12a",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_52", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12a(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12a",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_53", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12b(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12b",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_54", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12b(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12b",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_55", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12c(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12c",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_56", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12c(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12c",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_57", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12d(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12d",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_58", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12d(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12d",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_59", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12e(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12e",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_60", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12e(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12e",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_61", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12f(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12f",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_62", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12f(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12f",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_63", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12g(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12g",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_64", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12g(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12g",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_65", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12h(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12h",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_66", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12h(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12h",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_67", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12i(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12i",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_68", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12i(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12i",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_69", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12j(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12j",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_70", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12j(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12j",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_71", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12k(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12k",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_72", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12k(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12k",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_73", type="text", mode="user_entry")
def other_nys_refundable_credit_code_line_12l(context):
    val = fact(
        context,
        "other_nys_refundable_credit_code_12l",
        type="text",
        label="Other NY State refundable credits - Code",
    )
    cite = embedded("12l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_74", type="money", mode="user_entry")
def other_nys_refundable_credit_amount_line_12l(context):
    val = fact(
        context,
        "other_nys_refundable_credit_amount_12l",
        type="money",
        label="Other NY State refundable credits - Amount",
    )
    cite = embedded("12l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_75", type="money", mode="calculated",
            provides="total_other_nys_refundable_credits")
def total_other_nys_refundable_credits_line_12(context):
    raw_12a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_52", type="money")
    raw_12b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_54", type="money")
    raw_12c = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_56", type="money")
    raw_12d = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_58", type="money")
    raw_12e = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_60", type="money")
    raw_12f = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_62", type="money")
    raw_12g = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_64", type="money")
    raw_12h = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_66", type="money")
    raw_12i = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_68", type="money")
    raw_12j = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_70", type="money")
    raw_12k = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_72", type="money")
    raw_12l = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_74", type="money")
    cite = embedded("Total other refundable credits (add lines 12a through 12l)")
    if (
        raw_12a is None and raw_12b is None and raw_12c is None and raw_12d is None
        and raw_12e is None and raw_12f is None and raw_12g is None and raw_12h is None
        and raw_12i is None and raw_12j is None and raw_12k is None and raw_12l is None
    ):
        return no_value(evidence=[cite])
    amt_12a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_52", type="money", blank="zero")
    amt_12b = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_54", type="money", blank="zero")
    amt_12c = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_56", type="money", blank="zero")
    amt_12d = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_58", type="money", blank="zero")
    amt_12e = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_60", type="money", blank="zero")
    amt_12f = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_62", type="money", blank="zero")
    amt_12g = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_64", type="money", blank="zero")
    amt_12h = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_66", type="money", blank="zero")
    amt_12i = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_68", type="money", blank="zero")
    amt_12j = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_70", type="money", blank="zero")
    amt_12k = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_72", type="money", blank="zero")
    amt_12l = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_74", type="money", blank="zero")
    total = (
        amt_12a + amt_12b + amt_12c + amt_12d + amt_12e + amt_12f
        + amt_12g + amt_12h + amt_12i + amt_12j + amt_12k + amt_12l
    )
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_76", type="money", mode="calculated",
            provides="refundable_credits_lines_9_through_12")
def refundable_credits_lines_9_through_12(context):
    raw_9 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_45", type="money")
    raw_9a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_46", type="money")
    raw_10 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_48", type="money")
    raw_11 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_50", type="money")
    raw_12 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_75", type="money")
    cite = embedded("13 Add lines 9 through 12")
    if (
        raw_9 is None and raw_9a is None and raw_10 is None
        and raw_11 is None and raw_12 is None
    ):
        return no_value(evidence=[cite])
    amt_9 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_45", type="money", blank="zero")
    amt_9a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_46", type="money", blank="zero")
    amt_10 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_48", type="money", blank="zero")
    amt_11 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_50", type="money", blank="zero")
    amt_12 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_75", type="money", blank="zero")
    total = amt_9 + amt_9a + amt_10 + amt_11 + amt_12
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_77", type="money", mode="copied")
def nys_claim_of_right_credit_line_14(context):
    val = semantic_value(context, "nys_claim_of_right_credit", type="money")
    cite = embedded("14 New York State claim of right credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_78", type="money", mode="copied")
def nyc_claim_of_right_credit_line_15(context):
    val = semantic_value(context, "nyc_resident_claim_of_right_credit", type="money")
    cite = embedded("15 New York City claim of right credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_79", type="money", mode="copied")
def yonkers_claim_of_right_credit_line_16(context):
    val = fact(
        context,
        "yonkers_claim_of_right_credit",
        type="money",
        label="Yonkers claim of right credit",
    )
    cite = embedded("16 Yonkers claim of right credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_80", type="money", mode="copied")
def mctmt_claim_of_right_credit_line_16a(context):
    val = semantic_value(context, "mctmt_claim_of_right_credit", type="money")
    cite = embedded("16a MCTMT (metropolitan commuter transportation mobility tax) claim of right credit")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_1.field_81", type="money", mode="calculated",
            provides="total_nys_nyc_yonkers_mctmt_refundable_credits")
def total_nys_nyc_yonkers_mctmt_refundable_credits_line_17(context):
    raw_13 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_76", type="money")
    raw_14 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_77", type="money")
    raw_15 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_78", type="money")
    raw_16 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_79", type="money")
    raw_16a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_80", type="money")
    cite = embedded("(add lines 13 through 16a; enter here and on Form IT-203, line 61)................................................... 17")
    if (
        raw_13 is None and raw_14 is None and raw_15 is None
        and raw_16 is None and raw_16a is None
    ):
        return no_value(evidence=[cite])
    amt_13 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_76", type="money", blank="zero")
    amt_14 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_77", type="money", blank="zero")
    amt_15 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_78", type="money", blank="zero")
    amt_16 = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_79", type="money", blank="zero")
    amt_16a = field(context, "ny.source_documents.it203att_2025_fill_in.page_1.field_80", type="money", blank="zero")
    total = amt_13 + amt_14 + amt_15 + amt_16 + amt_16a
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_1", type="text", mode="copied")
def taxpayer_ssn_page_2(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    cite = instruction(
        "ny.source_documents.it203i_2025.section_0002",
        "Enter your name and Social Security number exactly as you\nentered them on your Form IT-203.",
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_2", type="money", mode="user_entry")
def nys_tax_on_capital_gain_portion_of_lump_sum_distributions_line_18(context):
    val = fact(
        context,
        "nys_tax_on_capital_gain_portion_of_lump_sum_distributions",
        type="money",
        label="NY State tax on capital gain portion of lump‑sum distributions (Form IT-230-I, worksheet C, line 7)",
    )
    cite = embedded("18 NY State tax on capital gain portion of lump\u2011sum distributions (Form IT-230-I, worksheet C, line 7) 18")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_3", type="text", mode="user_entry")
def other_nys_tax_code_line_19a(context):
    val = fact(
        context,
        "other_nys_tax_code_19a",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_4", type="money", mode="user_entry")
def other_nys_tax_amount_line_19a(context):
    val = fact(
        context,
        "other_nys_tax_amount_19a",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19a")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_5", type="text", mode="user_entry")
def other_nys_tax_code_line_19b(context):
    val = fact(
        context,
        "other_nys_tax_code_19b",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_6", type="money", mode="user_entry")
def other_nys_tax_amount_line_19b(context):
    val = fact(
        context,
        "other_nys_tax_amount_19b",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19b")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_7", type="text", mode="user_entry")
def other_nys_tax_code_line_19c(context):
    val = fact(
        context,
        "other_nys_tax_code_19c",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_8", type="money", mode="user_entry")
def other_nys_tax_amount_line_19c(context):
    val = fact(
        context,
        "other_nys_tax_amount_19c",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19c")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_9", type="text", mode="user_entry")
def other_nys_tax_code_line_19d(context):
    val = fact(
        context,
        "other_nys_tax_code_19d",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_10", type="money", mode="user_entry")
def other_nys_tax_amount_line_19d(context):
    val = fact(
        context,
        "other_nys_tax_amount_19d",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19d")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_11", type="text", mode="user_entry")
def other_nys_tax_code_line_19e(context):
    val = fact(
        context,
        "other_nys_tax_code_19e",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_12", type="money", mode="user_entry")
def other_nys_tax_amount_line_19e(context):
    val = fact(
        context,
        "other_nys_tax_amount_19e",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19e")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_13", type="text", mode="user_entry")
def other_nys_tax_code_line_19f(context):
    val = fact(
        context,
        "other_nys_tax_code_19f",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_14", type="money", mode="user_entry")
def other_nys_tax_amount_line_19f(context):
    val = fact(
        context,
        "other_nys_tax_amount_19f",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19f")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_15", type="text", mode="user_entry")
def other_nys_tax_code_line_19g(context):
    val = fact(
        context,
        "other_nys_tax_code_19g",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_16", type="money", mode="user_entry")
def other_nys_tax_amount_line_19g(context):
    val = fact(
        context,
        "other_nys_tax_amount_19g",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19g")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_17", type="text", mode="user_entry")
def other_nys_tax_code_line_19h(context):
    val = fact(
        context,
        "other_nys_tax_code_19h",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_18", type="money", mode="user_entry")
def other_nys_tax_amount_line_19h(context):
    val = fact(
        context,
        "other_nys_tax_amount_19h",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19h")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_19", type="text", mode="user_entry")
def other_nys_tax_code_line_19i(context):
    val = fact(
        context,
        "other_nys_tax_code_19i",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_20", type="money", mode="user_entry")
def other_nys_tax_amount_line_19i(context):
    val = fact(
        context,
        "other_nys_tax_amount_19i",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19i")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_21", type="text", mode="user_entry")
def other_nys_tax_code_line_19j(context):
    val = fact(
        context,
        "other_nys_tax_code_19j",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_22", type="money", mode="user_entry")
def other_nys_tax_amount_line_19j(context):
    val = fact(
        context,
        "other_nys_tax_amount_19j",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19j")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_23", type="text", mode="user_entry")
def other_nys_tax_code_line_19k(context):
    val = fact(
        context,
        "other_nys_tax_code_19k",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_24", type="money", mode="user_entry")
def other_nys_tax_amount_line_19k(context):
    val = fact(
        context,
        "other_nys_tax_amount_19k",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19k")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_25", type="text", mode="user_entry")
def other_nys_tax_code_line_19l(context):
    val = fact(
        context,
        "other_nys_tax_code_19l",
        type="text",
        label="Other New York State taxes - Code",
    )
    cite = embedded("19l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_26", type="money", mode="user_entry")
def other_nys_tax_amount_line_19l(context):
    val = fact(
        context,
        "other_nys_tax_amount_19l",
        type="money",
        label="Other New York State taxes - Amount",
    )
    cite = embedded("19l")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_27", type="money", mode="calculated",
            provides="it203att_total_other_nys_taxes")
def total_other_nys_taxes_line_19(context):
    raw_19a = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_4", type="money")
    raw_19b = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_6", type="money")
    raw_19c = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_8", type="money")
    raw_19d = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_10", type="money")
    raw_19e = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_12", type="money")
    raw_19f = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_14", type="money")
    raw_19g = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_16", type="money")
    raw_19h = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_18", type="money")
    raw_19i = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_20", type="money")
    raw_19j = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_22", type="money")
    raw_19k = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_24", type="money")
    raw_19l = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_26", type="money")
    cite = embedded("Total other New York State taxes (add lines 19a through 19l)")
    if (
        raw_19a is None and raw_19b is None and raw_19c is None and raw_19d is None
        and raw_19e is None and raw_19f is None and raw_19g is None and raw_19h is None
        and raw_19i is None and raw_19j is None and raw_19k is None and raw_19l is None
    ):
        return no_value(evidence=[cite])
    amt_19a = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_4", type="money", blank="zero")
    amt_19b = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_6", type="money", blank="zero")
    amt_19c = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_8", type="money", blank="zero")
    amt_19d = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_10", type="money", blank="zero")
    amt_19e = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_12", type="money", blank="zero")
    amt_19f = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_14", type="money", blank="zero")
    amt_19g = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_16", type="money", blank="zero")
    amt_19h = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_18", type="money", blank="zero")
    amt_19i = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_20", type="money", blank="zero")
    amt_19j = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_22", type="money", blank="zero")
    amt_19k = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_24", type="money", blank="zero")
    amt_19l = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_26", type="money", blank="zero")
    total = (
        amt_19a + amt_19b + amt_19c + amt_19d + amt_19e + amt_19f
        + amt_19g + amt_19h + amt_19i + amt_19j + amt_19k + amt_19l
    )
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_28", type="money", mode="calculated",
            provides="other_nys_taxes_lines_18_and_19")
def other_nys_taxes_lines_18_and_19(context):
    raw_18 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_2", type="money")
    raw_19 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_27", type="money")
    cite = embedded("20 Add lines 18 and 19..................................................................................................................... 20")
    if raw_18 is None and raw_19 is None:
        return no_value(evidence=[cite])
    amt_18 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_2", type="money", blank="zero")
    amt_19 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_27", type="money", blank="zero")
    return value(amt_18 + amt_19, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_29", type="money", mode="copied")
def amount_from_form_it203_line_47_copied(context):
    val = semantic_value(context, "it203_nys_nonrefundable_credits", type="money")
    if val is None:
        val = fact(
            context,
            "amount_from_form_it203_line_47",
            type="money",
            label="Enter amount from Form IT-203, line 47",
        )
    cite = embedded("21 Enter amount from Form IT-203, line 47........................... 21")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_30", type="money", mode="copied")
def allocated_nys_tax_copied(context):
    val = semantic_value(context, "allocated_new_york_state_tax", type="money")
    cite = embedded("22 Enter amount from Form IT-203, line 46 22")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_31", type="money", mode="calculated",
            provides="excess_credits_over_tax")
def excess_credits_over_tax_line_23(context):
    raw_21 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_29", type="money")
    raw_22 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_30", type="money")
    cite = embedded("23 Subtract line 22 from line 21 (if line 22 is more than line 21, leave blank).......................................... 23")
    if raw_21 is None and raw_22 is None:
        return no_value(evidence=[cite])
    amt_21 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_29", type="money", blank="zero")
    amt_22 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_30", type="money", blank="zero")
    if amt_22 > amt_21:
        return no_value(evidence=[cite])
    return value(amt_21 - amt_22, evidence=[cite])

@field_rule(target="ny.source_documents.it203att_2025_fill_in.page_2.field_32", type="money", mode="calculated",
            provides="tax_after_excess_credits")
def tax_after_excess_credits_line_24(context):
    raw_20 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_28", type="money")
    cite = embedded("24 Subtract line 23 from line 20 (if line 23 is more than line 20, leave blank).......................................... 24")
    if raw_20 is None:
        return no_value(evidence=[cite])
    amt_20 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_28", type="money")
    amt_23 = field(context, "ny.source_documents.it203att_2025_fill_in.page_2.field_31", type="money", blank="zero")
    if amt_23 > amt_20:
        return no_value(evidence=[cite])
    return value(amt_20 - amt_23, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203att_2025_fill_in.page_2.field_33",
    type="money",
    mode="copied",
)
def nys_separate_tax_on_lump_sum_distributions_line_25(context):
    val = semantic_value(
        context,
        "tax_on_lump_sum_distribution_ten_year_option_nys",
        type="money",
    )
    if val is None:
        val = fact(
            context,
            "nys_separate_tax_on_lump_sum_distributions",
            type="money",
            label="New York State separate tax on lump-sum distributions (Form IT-230)",
        )
    cite = embedded(
        "(Form IT-230).....................................................................  25"
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203att_2025_fill_in.page_2.field_34",
    type="money",
    mode="copied",
)
def resident_credit_against_separate_tax_line_26(context):
    val = fact(
        context,
        "resident_credit_against_separate_tax_on_lump_sum_distributions",
        type="money",
        label="Resident credit against separate tax on lump-sum distributions",
    )
    cite = embedded(
        "distributions ....................................................................  26"
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203att_2025_fill_in.page_2.field_35",
    type="money",
    mode="calculated",
    provides="separate_tax_on_lump_sum_distributions_less_resident_credit",
)
def separate_tax_less_resident_credit_line_27(context):
    raw_25 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_33",
        type="money",
    )
    raw_26 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_34",
        type="money",
    )
    cite = embedded(
        "27 Subtract line 26 from line 25 .......................................................................................................  27"
    )
    if raw_25 is None and raw_26 is None:
        return no_value(evidence=[cite])
    amt_25 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_33",
        type="money",
        blank="zero",
    )
    amt_26 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_34",
        type="money",
        blank="zero",
    )
    if amt_26 > amt_25:
        return value(amt_25 - amt_25, evidence=[cite])
    return value(amt_25 - amt_26, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203att_2025_fill_in.page_2.field_36",
    type="money",
    mode="calculated",
    provides="other_nys_taxes_lines_24_and_27",
)
def other_nys_taxes_lines_24_and_27_line_29(context):
    raw_24 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_32",
        type="money",
    )
    raw_27 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_35",
        type="money",
    )
    cite = embedded(
        "29 Add lines 24 and 27 ....................................................................................................................  29"
    )
    if raw_24 is None and raw_27 is None:
        return no_value(evidence=[cite])
    amt_24 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    amt_27 = field(
        context,
        "ny.source_documents.it203att_2025_fill_in.page_2.field_35",
        type="money",
        blank="zero",
    )
    return value(amt_24 + amt_27, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203att_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="excess_child_and_dependent_care_credit",
)
def excess_child_and_dependent_care_credit_line_30(context):
    val = semantic_value(
        context,
        "it216_excess_child_and_dependent_care_credit",
        type="money",
    )
    cite = embedded(
        "30 Excess child and dependent care credit .....................................................................................  30"
    )
    if val is not None:
        if val > 0:
            return value(val, evidence=[cite])
        return no_value(evidence=[cite])
    child_care = fact(
        context,
        "nys_child_and_dependent_care_credit",
        type="money",
        label="New York State child and dependent care credit",
    )
    tax_less_hh = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if child_care is not None and tax_less_hh is not None:
        if child_care > tax_less_hh:
            return value(child_care - tax_less_hh, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target='ny.source_documents.it203att_2025_fill_in.page_2.field_38', type='money', mode='calculated', provides='tax_after_excess_child_and_dependent_care_credit')
def tax_after_excess_child_and_dependent_care_credit_line_31(context):
    raw_29 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_36', type='money')
    cite = embedded('31 Subtract line 30 from line 29 (if line 30 is more than line 29, leave blank)..........................................  31')
    if raw_29 is None:
        return no_value(evidence=[cite])
    amt_29 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_36', type='money')
    amt_30 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_37', type='money', blank='zero')
    if amt_30 > amt_29:
        return no_value(evidence=[cite])
    return value(amt_29 - amt_30, evidence=[cite])

@field_rule(target='ny.source_documents.it203att_2025_fill_in.page_2.field_39', type='money', mode='calculated', provides='nys_earned_income_credit')
def nys_earned_income_credit_line_32(context):
    cite = embedded('32 New York State earned income credit .............................................................................................  32')
    val = semantic_value(context, 'mfs_allowable_nys_eic', type='money')
    if val is None:
        val = semantic_value(context, 'it215_allowable_nys_eic', type='money')
    if val is not None:
        if val > 0:
            return value(val, evidence=[cite])
        return no_value(evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target='ny.source_documents.it203att_2025_fill_in.page_2.field_40', type='money', mode='calculated', provides='it203_net_other_nys_taxes')
def it203_net_other_nys_taxes_line_33(context):
    cite = [embedded('33 Net other New York State taxes (subtract line 32 from line 31; if line 32 is more than line 31, leave'), embedded('blank; otherwise, enter the result here and on Form IT-203, line 49)...................................................  33')]
    raw_31 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_38', type='money')
    if raw_31 is None:
        return no_value(evidence=[embedded('33 Net other New York State taxes (subtract line 32 from line 31; if line 32 is more than line 31, leave'), embedded('blank; otherwise, enter the result here and on Form IT-203, line 49)...................................................  33')])
    amt_31 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_38', type='money')
    amt_32 = field(context, 'ny.source_documents.it203att_2025_fill_in.page_2.field_39', type='money', blank='zero')
    if amt_32 > amt_31:
        return no_value(evidence=[embedded('33 Net other New York State taxes (subtract line 32 from line 31; if line 32 is more than line 31, leave'), embedded('blank; otherwise, enter the result here and on Form IT-203, line 49)...................................................  33')])
    return value(amt_31 - amt_32, evidence=[embedded('33 Net other New York State taxes (subtract line 32 from line 31; if line 32 is more than line 31, leave'), embedded('blank; otherwise, enter the result here and on Form IT-203, line 49)...................................................  33')])
