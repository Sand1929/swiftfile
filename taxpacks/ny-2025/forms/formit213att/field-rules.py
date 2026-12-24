@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_1", type="text", mode="copied")
def name_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    if name is None:
        return no_value(evidence=[embedded("Name(s) as shown on return")])
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if ssn is None:
        return no_value(evidence=[embedded("Your Social Security number (SSN)")])
    return value(ssn, evidence=[embedded("Your Social Security number (SSN)")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def qualifying_child_1_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_1", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def qualifying_child_1_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_1", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def qualifying_child_1_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_1", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def qualifying_child_1_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_1", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def qualifying_child_1_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_1", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_8", type="date", mode="user_entry")
def qualifying_child_1_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_1", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def qualifying_child_2_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_2", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def qualifying_child_2_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_2", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def qualifying_child_2_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_2", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def qualifying_child_2_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_2", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def qualifying_child_2_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_2", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_14", type="date", mode="user_entry")
def qualifying_child_2_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_2", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def qualifying_child_3_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_3", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def qualifying_child_3_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_3", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def qualifying_child_3_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_3", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def qualifying_child_3_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_3", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def qualifying_child_3_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_3", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_20", type="date", mode="user_entry")
def qualifying_child_3_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_3", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def qualifying_child_4_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_4", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_22", type="text", mode="user_entry")
def qualifying_child_4_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_4", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def qualifying_child_4_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_4", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def qualifying_child_4_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_4", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def qualifying_child_4_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_4", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_26", type="date", mode="user_entry")
def qualifying_child_4_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_4", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def qualifying_child_5_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_5", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def qualifying_child_5_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_5", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def qualifying_child_5_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_5", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_30", type="text", mode="user_entry")
def qualifying_child_5_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_5", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def qualifying_child_5_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_5", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_32", type="date", mode="user_entry")
def qualifying_child_5_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_5", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_33", type="text", mode="user_entry")
def qualifying_child_6_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_6", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_34", type="text", mode="user_entry")
def qualifying_child_6_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_6", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_35", type="text", mode="user_entry")
def qualifying_child_6_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_6", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_36", type="text", mode="user_entry")
def qualifying_child_6_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_6", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_37", type="text", mode="user_entry")
def qualifying_child_6_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_6", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_38", type="date", mode="user_entry")
def qualifying_child_6_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_6", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_39", type="text", mode="user_entry")
def qualifying_child_7_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_7", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_40", type="text", mode="user_entry")
def qualifying_child_7_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_7", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_41", type="text", mode="user_entry")
def qualifying_child_7_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_7", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_42", type="text", mode="user_entry")
def qualifying_child_7_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_7", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_43", type="text", mode="user_entry")
def qualifying_child_7_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_7", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_44", type="date", mode="user_entry")
def qualifying_child_7_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_7", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_45", type="text", mode="user_entry")
def qualifying_child_8_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_8", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_46", type="text", mode="user_entry")
def qualifying_child_8_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_8", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_47", type="text", mode="user_entry")
def qualifying_child_8_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_8", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_48", type="text", mode="user_entry")
def qualifying_child_8_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_8", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_49", type="text", mode="user_entry")
def qualifying_child_8_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_8", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_50", type="date", mode="user_entry")
def qualifying_child_8_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_8", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_51", type="text", mode="user_entry")
def qualifying_child_9_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_9", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_52", type="text", mode="user_entry")
def qualifying_child_9_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_9", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_53", type="text", mode="user_entry")
def qualifying_child_9_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_9", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_54", type="text", mode="user_entry")
def qualifying_child_9_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_9", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_55", type="text", mode="user_entry")
def qualifying_child_9_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_9", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_56", type="date", mode="user_entry")
def qualifying_child_9_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_9", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_57", type="text", mode="user_entry")
def qualifying_child_10_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_10", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_58", type="text", mode="user_entry")
def qualifying_child_10_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_10", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_59", type="text", mode="user_entry")
def qualifying_child_10_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_10", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_60", type="text", mode="user_entry")
def qualifying_child_10_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_10", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_61", type="text", mode="user_entry")
def qualifying_child_10_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_10", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_62", type="date", mode="user_entry")
def qualifying_child_10_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_10", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_63", type="text", mode="user_entry")
def qualifying_child_11_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_11", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_64", type="text", mode="user_entry")
def qualifying_child_11_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_11", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_65", type="text", mode="user_entry")
def qualifying_child_11_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_11", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_66", type="text", mode="user_entry")
def qualifying_child_11_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_11", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_67", type="text", mode="user_entry")
def qualifying_child_11_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_11", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_68", type="date", mode="user_entry")
def qualifying_child_11_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_11", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_69", type="text", mode="user_entry")
def qualifying_child_12_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_12", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_70", type="text", mode="user_entry")
def qualifying_child_12_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_12", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_71", type="text", mode="user_entry")
def qualifying_child_12_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_12", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_72", type="text", mode="user_entry")
def qualifying_child_12_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_12", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_73", type="text", mode="user_entry")
def qualifying_child_12_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_12", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_74", type="date", mode="user_entry")
def qualifying_child_12_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_12", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_75", type="text", mode="user_entry")
def qualifying_child_13_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_13", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_76", type="text", mode="user_entry")
def qualifying_child_13_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_13", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_77", type="text", mode="user_entry")
def qualifying_child_13_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_13", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_78", type="text", mode="user_entry")
def qualifying_child_13_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_13", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_79", type="text", mode="user_entry")
def qualifying_child_13_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_13", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_80", type="date", mode="user_entry")
def qualifying_child_13_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_13", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_81", type="text", mode="user_entry")
def qualifying_child_14_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_14", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_82", type="text", mode="user_entry")
def qualifying_child_14_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_14", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_83", type="text", mode="user_entry")
def qualifying_child_14_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_14", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_84", type="text", mode="user_entry")
def qualifying_child_14_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_14", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_85", type="text", mode="user_entry")
def qualifying_child_14_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_14", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_86", type="date", mode="user_entry")
def qualifying_child_14_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_14", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_87", type="text", mode="user_entry")
def qualifying_child_15_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_15", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_88", type="text", mode="user_entry")
def qualifying_child_15_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_15", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_89", type="text", mode="user_entry")
def qualifying_child_15_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_15", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_90", type="text", mode="user_entry")
def qualifying_child_15_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_15", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_91", type="text", mode="user_entry")
def qualifying_child_15_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_15", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_92", type="date", mode="user_entry")
def qualifying_child_15_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_15", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_93", type="text", mode="user_entry")
def qualifying_child_16_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_16", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_94", type="text", mode="user_entry")
def qualifying_child_16_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_16", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_95", type="text", mode="user_entry")
def qualifying_child_16_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_16", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_96", type="text", mode="user_entry")
def qualifying_child_16_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_16", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_97", type="text", mode="user_entry")
def qualifying_child_16_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_16", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_98", type="date", mode="user_entry")
def qualifying_child_16_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_16", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_99", type="text", mode="user_entry")
def qualifying_child_17_first_name(context):
    first_name = fact(context, "qualifying_child_first_name.child_17", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_100", type="text", mode="user_entry")
def qualifying_child_17_middle_initial(context):
    mi = fact(context, "qualifying_child_middle_initial.child_17", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_101", type="text", mode="user_entry")
def qualifying_child_17_last_name(context):
    last_name = fact(context, "qualifying_child_last_name.child_17", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_102", type="text", mode="user_entry")
def qualifying_child_17_suffix(context):
    suffix = fact(context, "qualifying_child_name_suffix.child_17", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_103", type="text", mode="user_entry")
def qualifying_child_17_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_17", type="text", label="SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(ssn, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ny.source_documents.it213att_2025_fill_in.page_1.field_104", type="date", mode="user_entry")
def qualifying_child_17_date_of_birth(context):
    dob = fact(context, "qualifying_child_date_of_birth.child_17", type="date", label="Date of birth (mmddyyyy)")
    if dob is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(dob, evidence=[embedded("Date of birth")])
